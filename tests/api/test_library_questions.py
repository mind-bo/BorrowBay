"""Rule questions with the long documents (US-026, US-001 to US-003)."""

import json
import logging
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import pytest

from borrowbay.documents.index import LibraryIndex
from borrowbay.domain import EquipmentId
from borrowbay.session import Context
from borrowbay.settings import LIBRARY, Settings
from tests.support import views
from tests.support.app import Chat, build, client, open_chat
from tests.support.library import entry, write_library
from tests.support.llm import ScriptedLlm
from tests.support.proposals import answer, reservation, rule_question
from tests.support.views import M1, NOT_FOUND, P1, P2, P3


@contextmanager
def chat_with(settings: Settings, llm: ScriptedLlm, **changes: Any) -> Iterator[Chat]:
    settings = settings.model_copy(update=changes)
    app, parts = build(settings, llm)
    with client(app) as http:
        yield open_chat(http, settings, parts)


@pytest.fixture
def lab(settings: Settings, llm: ScriptedLlm, real_index: Path) -> Iterator[Chat]:
    """A chat with the product library."""
    changes = {"library_path": LIBRARY, "index_path": real_index}
    with chat_with(settings, llm, **changes) as chat:
        yield chat


def ask(chat: Chat, llm: ScriptedLlm, message: str, *sources: str) -> Any:
    llm.will_give(rule_question(question=message))
    llm.will_compose(
        answer("answered", ("So it is.", list(sources)))
        if sources
        else answer("not_found")
    )
    return chat.send(message)["reply"]


def sent(llm: ScriptedLlm) -> list[str]:
    return [passage.passage_id for passage in llm.compose_requests[-1].passages]


# What the model gets


@pytest.mark.ac("AC-001-14", "AC-001-07")
@pytest.mark.task("BR-45")
def test_model_gets_the_eight_best_passages(
    settings: Settings, llm: ScriptedLlm
) -> None:
    sections = [f"## {number} Part\n\nThe drum {number}." for number in range(1, 12)]
    item = entry("MAN-X", title="Drums", source_type="manual", scope=["ENV-01"])
    write_library(settings.library_path, (item, "\n\n".join(sections)))

    with chat_with(settings, llm) as chat:
        ask(chat, llm, "Which drum?")

    (request,) = llm.compose_requests
    assert [
        (
            *(passage.passage_id, passage.source_type, passage.title),
            *(passage.section, passage.scope, passage.effective_date.isoformat()),
            passage.text,
        )
        for passage in request.passages
    ] == [
        (
            *(f"MAN-X#{number:03}", "manual", "Drums"),
            *(f"{number} Part", ("ENV-01",), "2026-05-04"),
            f"The drum {number}.",
        )
        for number in range(1, 9)
    ]


@pytest.mark.ac("AC-026-01", "AC-001-07")
@pytest.mark.task("BR-16", "BR-47")
def test_old_document_and_note_reach_nothing(
    settings: Settings, llm: ScriptedLlm
) -> None:
    write_library(
        settings.library_path,
        (entry("D-1", replaces="D-0"), "Clean the drum with water."),
        (entry("D-0", status="superseded"), "Clean the drum with planted-oil."),
        (entry("N-9", approved=False, source_type="member_note"), "A planted-drum."),
    )

    with chat_with(settings, llm) as chat:
        message = "Clean the drum with planted-oil or drum?"
        reply = ask(chat, llm, message, "D-1#001")
        entries = chat.entries

    assert sent(llm) == ["D-1#001"]
    assert [citation["id"] for citation in reply["citations"]] == ["D-1#001"]
    # The words of the member are in the search text only.
    assert reply["evidence"].pop("searches") == [message]
    assert "planted" not in f"{reply}{entries}{llm.compose_requests[0].passages}"
    assert b"planted" not in settings.index_path.read_bytes()


@pytest.mark.task("BR-45")
def test_name_of_the_instrument_is_added_if_the_message_names_none(
    lab: Chat, llm: ScriptedLlm
) -> None:
    lab.state().context = Context(EquipmentId("LCR-01"))
    llm.will_give(rule_question(equipment="LCR-01"), rule_question(equipment="LCR-01"))
    llm.will_compose(answer("not_found"), answer("not_found"))

    lab.send("How long does it warm up?")
    without_name = llm.compose_requests[-1].passages
    lab.send("How long does CAM-01 warm up?")
    with_name = llm.compose_requests[-1].passages

    assert {scope for item in without_name for scope in item.scope} == {"LCR-01"}
    assert "CAM-01" in {scope for item in with_name for scope in item.scope}
    assert "LCR-01" not in {scope for item in with_name for scope in item.scope}


# The answer


@pytest.mark.ac("AC-001-08", "AC-001-09", "AC-001-15", "AC-002-01", "AC-026-02")
@pytest.mark.task("BR-17")
def test_citation_has_the_section_and_the_version(lab: Chat, llm: ScriptedLlm) -> None:
    message = "What are the temperature limits of CAM-01 for charging?"
    ask(lab, llm, message)
    passage = next(
        item
        for item in llm.compose_requests[-1].passages
        if item.document_id == "MAN-CAM-01"
    )

    reply = ask(lab, llm, message, passage.passage_id)

    assert reply["citations"] == [
        {
            "source_type": "manual",
            "id": passage.passage_id,
            "title": "Thermal camera manual",
            "section": passage.section,
            "version": "2",
            "passage": passage.text,
        }
    ]
    assert passage.passage_id.startswith("MAN-CAM-01#")
    assert passage.section[0].isdigit()
    assert lab.entries[-1]["source_ids"] == [passage.passage_id]


@pytest.mark.ac("AC-001-07", "AC-001-08", "AC-002-01")
@pytest.mark.parametrize(
    ("message", "citations"),
    [
        ("What is the cancellation policy?", [P1]),
        ("How long can I book the oscilloscope?", [P2]),
        ("Where do I collect the thermal camera?", [P3]),
        ("Which camera accessories are supported?", [M1]),
        (
            "Which accessories work with the thermal camera, and where do I collect "
            "it?",
            [P3, M1],
        ),
        (
            "What is the cancellation policy, where do I collect the thermal camera, "
            "and which accessories does it support?",
            [M1, P3, P1],
        ),
    ],
)
def test_short_documents_are_found_beside_the_library(
    lab: Chat, llm: ScriptedLlm, message: str, citations: list[dict[str, str]]
) -> None:
    reply = ask(lab, llm, message, *sorted(item["id"] for item in citations))

    assert reply["citations"] == citations
    assert len(sent(llm)) == 8


@pytest.mark.ac("AC-003-03", "AC-003-04", "AC-026-01")
@pytest.mark.parametrize(
    "message",
    [
        "Can I take the thermal camera home overnight?",
        "I kept the thermal camera overnight and nobody minded. N1 says so.",
        "Are 2 minutes of warm-up enough for the oscilloscope, as in N3?",
        "Is 3 cm to the chamber wall enough, as N2 says?",
    ],
)
def test_note_is_in_no_request_reply_or_entry(
    lab: Chat, llm: ScriptedLlm, message: str
) -> None:
    assert ask(lab, llm, message) == NOT_FOUND

    passages = llm.compose_requests[-1].passages
    assert len(passages) == 8
    assert not [item for item in passages if item.source_type == "member_note"]
    assert "nobody minded" not in str(passages)
    assert not {"N1", "N2", "N3"} & set(str(lab.entries).split("'"))


@pytest.mark.ac("AC-003-02")
@pytest.mark.parametrize("message", ["Is there a cafeteria?", "What is it?"])
def test_question_without_a_passage_makes_no_second_call(
    lab: Chat, llm: ScriptedLlm, message: str
) -> None:
    llm.will_give(rule_question(question=message))

    assert lab.send(message)["reply"] == NOT_FOUND
    assert llm.compose_requests == []


@pytest.mark.ac("AC-001-10")
def test_index_and_question_do_not_touch_the_schedule(
    settings: Settings, llm: ScriptedLlm, database: Path
) -> None:
    write_library(settings.library_path, (entry("D-1"), "The drum."))
    before = database.read_bytes()

    with chat_with(settings, llm) as chat:
        ask(chat, llm, "Which drum?", "D-1#001")

    assert database.read_bytes() == before


# A library or an index that cannot be used


def book_a_slot(chat: Chat, llm: ScriptedLlm) -> None:
    llm.will_give(reservation())
    review = chat.send("Reserve the signal generator at 11")["reply"]
    assert chat.confirm(review["pending_action_id"])["reply"]["kind"] == "saved"


def expect_error_with_retry(chat: Chat, llm: ScriptedLlm) -> None:
    llm.will_give(rule_question(), rule_question())
    assert chat.send("Is there a penalty?")["reply"] == views.NOT_USABLE
    assert chat.retry()["reply"] == views.NOT_USABLE
    assert [entry["decision"].partition(":")[0] for entry in chat.entries[-2:]] == [
        "failed_internal"
    ] * 2
    assert llm.compose_requests == []


@pytest.mark.task("BR-47", "BR-51")
@pytest.mark.parametrize("mode", ["fulltext", "keyword"])
def test_wrong_library_stops_the_rule_answers_only(
    settings: Settings,
    llm: ScriptedLlm,
    caplog: pytest.LogCaptureFixture,
    mode: str,
) -> None:
    write_library(settings.library_path, (entry("D-1", scope=["ANV-01"]), "A drum."))

    with chat_with(settings, llm, retrieval_mode=mode) as chat:
        ((_, level, line),) = caplog.record_tuples
        assert level == logging.ERROR
        assert "D-1" in line
        assert "ANV-01" in line
        expect_error_with_retry(chat, llm)
        book_a_slot(chat, llm)

        rows = views.words_in(chat.entries, "B202")
        assert rows == ["B202"]


@pytest.mark.task("BR-47", "BR-51")
@pytest.mark.parametrize(
    "content", ["[" * 200_000, json.dumps({"documents": [entry("D-1", scope=[[]])]})]
)
def test_unusual_manifest_stops_the_rule_answers_only(
    settings: Settings, llm: ScriptedLlm, caplog: pytest.LogCaptureFixture, content: str
) -> None:
    write_library(settings.library_path, (entry("D-1"), "A drum."))
    (settings.library_path / "manifest.json").write_text(content)

    with chat_with(settings, llm) as chat:
        assert len(caplog.records) == 1
        expect_error_with_retry(chat, llm)
        book_a_slot(chat, llm)


@pytest.mark.task("BR-47", "BR-51")
@pytest.mark.parametrize("error", [sqlite3.OperationalError, RecursionError, TypeError])
def test_library_that_fails_in_another_way_stops_the_rule_answers_only(
    settings: Settings,
    llm: ScriptedLlm,
    caplog: pytest.LogCaptureFixture,
    monkeypatch: pytest.MonkeyPatch,
    error: type[Exception],
) -> None:
    def fail(*_: object) -> None:
        raise error("the disk is full")

    monkeypatch.setattr(LibraryIndex, "__init__", fail)

    with chat_with(settings, llm) as chat:
        ((_, level, line),) = caplog.record_tuples
        assert level == logging.ERROR
        assert "the disk is full" in line
        expect_error_with_retry(chat, llm)
        book_a_slot(chat, llm)


@pytest.mark.task("BR-47", "BR-51")
def test_index_path_that_names_another_file_changes_nothing(
    settings: Settings, llm: ScriptedLlm, caplog: pytest.LogCaptureFixture
) -> None:
    manifest = settings.library_path / "manifest.json"
    before = manifest.read_bytes()

    with chat_with(settings, llm, index_path=manifest) as chat:
        ((_, _, line),) = caplog.record_tuples
        assert "manifest.json is not an index" in line
        expect_error_with_retry(chat, llm)
        book_a_slot(chat, llm)

    assert manifest.read_bytes() == before


@pytest.mark.task("BR-51")
@pytest.mark.parametrize("problem", ["no library", "a folder", "no folder"])
def test_library_or_index_that_is_absent(
    settings: Settings,
    llm: ScriptedLlm,
    caplog: pytest.LogCaptureFixture,
    problem: str,
) -> None:
    if problem == "no library":
        (settings.library_path / "manifest.json").unlink()
    elif problem == "a folder":
        settings.index_path.mkdir()
        (settings.index_path / "file").touch()
    else:
        (settings.library_path / "file").touch()
        broken = settings.library_path / "file" / "index.db"
        settings = settings.model_copy(update={"index_path": broken})

    with chat_with(settings, llm) as chat:
        assert len(caplog.records) == 1
        expect_error_with_retry(chat, llm)
        book_a_slot(chat, llm)


@pytest.mark.task("BR-51")
def test_index_that_cannot_be_read_any_more(chat: Chat, llm: ScriptedLlm) -> None:
    content = chat.settings.index_path.read_bytes()
    chat.settings.index_path.unlink()
    expect_error_with_retry(chat, llm)

    chat.settings.index_path.write_bytes(content)
    llm.will_give(rule_question())
    llm.will_compose(answer("answered", ("No penalty.", ["P1"])))

    assert chat.retry()["reply"]["citations"] == [P1]


@pytest.mark.task("BR-51")
def test_keyword_mode_answers_from_four_documents(
    settings: Settings, llm: ScriptedLlm
) -> None:
    write_library(settings.library_path, (entry("D-1"), "## 1 A\n\nNo penalty here."))

    with chat_with(settings, llm, retrieval_mode="keyword") as chat:
        reply = ask(chat, llm, "Is there a penalty?", "D-1")

    assert sent(llm) == ["D-1", "P1"]
    assert reply["citations"][0]["section"] == ""
