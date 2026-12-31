"""Rule questions with `plan` and `verify` (US-027, C-15)."""

import asyncio
import json
import logging
import traceback
from collections.abc import Sequence
from typing import Any

import pytest

from borrowbay.app import library_search
from borrowbay.documents.retrieval import LibrarySearch, Retrieval
from borrowbay.lab import INSTRUMENTS
from borrowbay.llm.port import LlmFailureKind, Statement
from borrowbay.schedule.reader import ScheduleReader
from borrowbay.settings import Settings
from borrowbay.turns.messages import MessageTurns
from tests.support import views
from tests.support.app import Chat, build, client, open_chat, review_of
from tests.support.llm import Held, ScriptedLlm
from tests.support.proposals import answer, cancellation, checked, rule_question
from tests.support.schedule import all_rows
from tests.support.views import M1, NOT_FOUND, P1, P2, P3

QUESTION = "How long is a booking, and what fits the camera?"
MESSAGE = "Tell me the booking length and what fits the camera"
NOT_CONFIRMED = (
    "I couldn\N{RIGHT SINGLE QUOTATION MARK}t confirm the rest in the lab documents."
)
REST = "The rest is not in the lab documents."
UNCHECKED = "A planted-claim of the model."
TWO = answer("answered", ("Two hours.", ["P2"]), (UNCHECKED, ["M1"]))
FAILURES = {
    "timeout": LlmFailureKind.TIMEOUT,
    "not available": LlmFailureKind.UNAVAILABLE,
    "not valid": '{"searches": [], "results": []}',
}


@pytest.fixture
def searched(monkeypatch: pytest.MonkeyPatch) -> list[tuple[list[str], str]]:
    """The search texts and the question of each search in the library."""
    searches: list[tuple[list[str], str]] = []
    search = LibrarySearch.search

    async def watched(
        self: LibrarySearch, texts: Sequence[str], question: str
    ) -> Retrieval:
        searches.append((list(texts), question))
        return await search(self, texts, question)

    monkeypatch.setattr(LibrarySearch, "search", watched)
    return searches


def ask(chat: Chat, llm: ScriptedLlm, raw: str, **values: Any) -> Any:
    llm.will_give(rule_question(question=QUESTION, **values))
    llm.will_compose(raw)
    return chat.send(MESSAGE)["reply"]


def sources(passages: Sequence[Any]) -> list[str]:
    return [passage.passage_id for passage in passages]


# The searches


@pytest.mark.ac("AC-027-01", "AC-027-09")
@pytest.mark.parametrize(
    ("planned", "found"),
    [
        (("penalty",), {"P1"}),
        (("penalty", "badge"), {"P1", "P3"}),
        (("penalty", "badge", "tripod"), {"P1", "P3", "M1"}),
    ],
)
def test_each_planned_search_is_made(
    chat: Chat,
    llm: ScriptedLlm,
    searched: list[tuple[list[str], str]],
    planned: tuple[str, ...],
    found: set[str],
) -> None:
    llm.will_plan(json.dumps({"searches": planned}))

    reply = ask(chat, llm, answer("answered", ("No.", ["P1"])), equipment="LCR-01")

    assert searched == [(list(planned), QUESTION)]
    (plan,) = llm.plan_requests
    assert plan.question == QUESTION
    assert plan.instruments == INSTRUMENTS
    (compose,) = llm.compose_requests
    assert (compose.message, compose.question) == (MESSAGE, QUESTION)
    assert set(sources(compose.passages)) == found
    (verify,) = llm.verify_requests
    assert verify.statements == (Statement("No.", ("P1",)),)
    assert verify.passages == compose.passages
    assert llm.calls == 4
    assert reply["citations"] == [P1]


@pytest.mark.ac("AC-027-01")
def test_search_that_is_there_twice_counts_once(
    chat: Chat, llm: ScriptedLlm, searched: list[tuple[list[str], str]]
) -> None:
    llm.will_plan(json.dumps({"searches": ["penalty", "badge", " penalty "]}))

    ask(chat, llm, answer("not_found"))

    assert [texts for texts, _ in searched] == [["penalty", "badge"]]


@pytest.mark.ac("AC-027-01")
@pytest.mark.parametrize("failure", FAILURES)
def test_without_a_plan_there_is_one_search_and_no_error(
    chat: Chat,
    llm: ScriptedLlm,
    searched: list[tuple[list[str], str]],
    caplog: pytest.LogCaptureFixture,
    failure: str,
) -> None:
    llm.will_plan(FAILURES[failure])

    reply = ask(
        chat, llm, answer("answered", ("Two hours.", ["P2"])), equipment="LCR-01"
    )

    assert searched == [([f"{MESSAGE} LCR meter"], QUESTION)]
    assert reply["text"] == "Two hours."
    assert reply["citations"] == [P2]
    assert [line for line in caplog.messages if "plan" in line] == [
        "Search fallback: no_plan"
    ]
    assert chat.entries[0]["decision"] == "answered: 1 source cited"
    assert llm.calls == 4


@pytest.mark.ac("AC-027-01", "AC-003-02")
def test_planned_search_without_a_passage_ends_the_turn(
    chat: Chat, llm: ScriptedLlm
) -> None:
    llm.will_give(rule_question(question=QUESTION))
    llm.will_plan(("cafeteria", "zeppelin"))

    assert chat.send(MESSAGE)["reply"] == NOT_FOUND
    assert llm.calls == 2


@pytest.mark.ac("AC-027-01")
def test_keyword_mode_searches_all_planned_texts(
    settings: Settings, llm: ScriptedLlm
) -> None:
    keyword = settings.model_copy(update={"retrieval_mode": "keyword"})
    app, parts = build(keyword, llm)
    llm.will_plan(("penalty", "tripod"))

    with client(app) as http:
        chat = open_chat(http, keyword, parts)
        reply = ask(chat, llm, answer("answered", ("Yes.", ["P1", "M1"])))

    assert set(sources(llm.compose_requests[0].passages)) == {"P1", "M1"}
    assert reply["text"] == "Yes."


# The statements that stay

THREE = [("One.", ["P2"]), ("Two.", ["M1", "P1"]), ("Three.", ["P1"])]


@pytest.mark.ac("AC-027-05", "AC-027-06")
@pytest.mark.parametrize(
    ("status", "supported", "text", "citations"),
    [
        ("answered", (True, True, True), "One. Two. Three.", ["P1", "P2", "M1"]),
        ("partial", (True, True, True), f"One. Two. Three. {REST}", ["P1", "P2", "M1"]),
        ("answered", (True, False, True), f"One. Three. {NOT_CONFIRMED}", ["P1", "P2"]),
        ("partial", (True, False, True), f"One. Three. {NOT_CONFIRMED}", ["P1", "P2"]),
        ("answered", (False, True, False), f"Two. {NOT_CONFIRMED}", ["P1", "M1"]),
        ("answered", (True, False, False), f"One. {NOT_CONFIRMED}", ["P2"]),
        ("answered", (False, False, False), NOT_FOUND["text"], []),
        ("partial", (False, False, False), NOT_FOUND["text"], []),
    ],
)
def test_only_supported_statements_and_their_sources_are_shown(
    chat: Chat,
    llm: ScriptedLlm,
    status: str,
    supported: tuple[bool, ...],
    text: str,
    citations: list[str],
) -> None:
    llm.will_plan(("penalty", "oscilloscope", "tripod"))
    llm.will_verify(checked(*supported))

    reply = ask(chat, llm, answer(status, *THREE))

    order = sources(llm.compose_requests[0].passages)
    by_id = {citation["id"]: citation for citation in (P1, P2, P3, M1)}
    expected = sorted(citations, key=order.index)
    assert reply == {
        "kind": "answer",
        "text": text,
        "citations": [by_id[name] for name in expected],
        "evidence": views.SomeEvidence(),
    }
    (entry,) = chat.entries
    assert entry["source_ids"] == expected
    number = len(citations)
    assert entry["decision"] == (
        f"answered: {number} source{'s' if number > 1 else ''} cited"
        if number
        else "not_found: no statement was confirmed"
    )


@pytest.mark.ac("AC-027-06")
@pytest.mark.parametrize(
    ("status", "said"),
    [
        ("answered", NOT_FOUND["text"]),
        ("partial", "I couldn't  FIND that in the lab documents"),
    ],
)
def test_rest_that_is_the_fixed_sentence_has_no_source(
    chat: Chat, llm: ScriptedLlm, status: str, said: str
) -> None:
    llm.will_verify(checked(False, True))

    reply = ask(chat, llm, answer(status, (UNCHECKED, ["M1"]), (said, ["P2"])))

    assert reply == NOT_FOUND
    (entry,) = chat.entries
    assert entry["source_ids"] == []
    assert entry["decision"].startswith("not_found: ")


@pytest.mark.ac("AC-027-05")
def test_removed_text_is_in_no_output(
    chat: Chat,
    llm: ScriptedLlm,
    caplog: pytest.LogCaptureFixture,
    capfd: pytest.CaptureFixture[str],
) -> None:
    caplog.set_level(logging.DEBUG)
    llm.will_verify(checked(True, False))

    reply = ask(chat, llm, TWO)

    assert reply["text"] == f"Two hours. {NOT_CONFIRMED}"
    expect_unseen(chat, reply, caplog, capfd)


def expect_unseen(
    chat: Chat,
    result: Any,
    caplog: pytest.LogCaptureFixture,
    capfd: pytest.CaptureFixture[str],
) -> None:
    printed = capfd.readouterr()
    outputs = [result, chat.entries, chat.state(), caplog.text, *printed]
    for output in outputs:
        assert "planted" not in str(output)


@pytest.mark.ac("AC-027-06")
@pytest.mark.task("BR-49")
@pytest.mark.parametrize(
    "raw",
    [
        answer("not_found", (UNCHECKED, ["P2"])),
        answer("answered", ("I couldn't  FIND that in the lab documents", ["P2"])),
    ],
)
def test_answer_that_was_not_found_is_not_checked(
    chat: Chat, llm: ScriptedLlm, raw: str
) -> None:
    assert ask(chat, llm, raw) == NOT_FOUND
    assert llm.verify_requests == []
    assert chat.entries[0]["decision"] == "not_found: the passages do not answer"


# A check that failed


@pytest.mark.ac("AC-027-07")
@pytest.mark.parametrize(
    ("result", "reply"),
    [
        (LlmFailureKind.TIMEOUT, views.NO_REPLY),
        (LlmFailureKind.UNAVAILABLE, views.NO_REPLY),
        (checked(True), views.NOT_USABLE),
        ("Supported.", views.NOT_USABLE),
        (RuntimeError("no such call"), views.NOT_USABLE),
        ((True,), views.NOT_USABLE),
    ],
)
def test_failed_check_shows_an_error_and_retry_is_a_new_turn(
    chat: Chat,
    llm: ScriptedLlm,
    caplog: pytest.LogCaptureFixture,
    capfd: pytest.CaptureFixture[str],
    result: Any,
    reply: dict[str, Any],
) -> None:
    caplog.set_level(logging.DEBUG)
    before = all_rows(chat.database)
    llm.will_plan(("oscilloscope", "tripod"), ("two hours",))
    llm.will_verify(result, checked(True))

    failed = ask(chat, llm, TWO)

    assert failed == reply
    expect_unseen(chat, failed, caplog, capfd)
    (entry,) = chat.entries
    is_internal = isinstance(result, RuntimeError | tuple)
    assert entry["decision"].startswith(
        "failed_internal: " if is_internal else "failed_llm: "
    )
    assert entry["proposed_operation"] == {"type": "SEARCH_DOCUMENTS"}
    assert entry["source_ids"] == []

    llm.will_give(rule_question(question="Another question?"))
    llm.will_compose(answer("answered", ("At most two hours.", ["P2"])))
    second = chat.retry()["reply"]

    assert second["text"] == "At most two hours."
    assert llm.calls == 8
    assert llm.plan_requests[1].question == "Another question?"
    assert sources(llm.compose_requests[1].passages) == ["P2"]
    assert llm.verify_requests[1].statements == (
        Statement("At most two hours.", ("P2",)),
    )
    assert all_rows(chat.database) == before


# The comparison without `plan` and `verify`


@pytest.mark.task("BR-51")
def test_steps_of_a3(
    settings: Settings, llm: ScriptedLlm, searched: list[tuple[list[str], str]]
) -> None:
    compose_only = settings.model_copy(update={"answer_steps": "compose"})
    app, parts = build(compose_only, llm)

    with client(app) as http:
        chat = open_chat(http, compose_only, parts)
        reply = ask(chat, llm, TWO, equipment="LCR-01")

    assert reply["text"] == f"Two hours. {UNCHECKED}"
    assert reply["citations"] == [P2, M1]
    assert searched == [([f"{MESSAGE} LCR meter"], QUESTION)]
    assert llm.plan_requests == []
    assert llm.verify_requests == []


# A turn that the session left


@pytest.mark.ac("AC-027-09")
@pytest.mark.parametrize(
    ("step", "calls"), [("plan", 2), ("failed plan", 2), ("compose", 3), ("verify", 4)]
)
def test_late_result_changes_nothing_and_asks_nothing_more(
    chat: Chat,
    llm: ScriptedLlm,
    searched: list[tuple[list[str], str]],
    step: str,
    calls: int,
) -> None:
    held: Held[Any] = {
        "plan": Held(("penalty",)),
        "failed plan": Held(LlmFailureKind.UNAVAILABLE),
        "compose": Held(TWO),
        "verify": Held(checked(True, True)),
    }[step]
    llm.will_give(rule_question(question=QUESTION))
    if "plan" in step:
        llm.will_plan(held)
    else:
        llm.will_compose(held if step == "compose" else TWO)
    if step == "verify":
        llm.will_verify(held)

    with chat.pending(MESSAGE, held) as turn:
        chat.switch("leo")

    assert turn.result()["reply"] == views.DISCARDED
    assert llm.calls == calls
    assert len(searched) == ("plan" not in step)
    assert [entry["decision"].partition(":")[0] for entry in chat.entries] == [
        "discarded"
    ]
    assert "planted" not in str(chat.state())


@pytest.mark.ac("AC-027-09")
@pytest.mark.parametrize("step", ["plan", "verify"])
def test_cancelled_turn_leaves_nothing(
    settings: Settings, llm: ScriptedLlm, step: str
) -> None:
    _, parts = build(settings, llm)
    messages = MessageTurns(
        sessions=parts.sessions,
        llm=parts.llm,
        reader=ScheduleReader(parts.connect_read),
        search=library_search(settings, parts),
        log=parts.log,
        clock=parts.clock,
        ids=parts.ids,
    )
    held: Held[Any] = Held(LlmFailureKind.TIMEOUT)
    llm.will_give(rule_question(question=QUESTION))
    if step == "plan":
        llm.will_plan(held)
    else:
        llm.will_compose(TWO)
        llm.will_verify(held)

    async def cancel() -> None:
        session = parts.sessions.start()
        turn = asyncio.create_task(messages.send(session.session_id, 1, MESSAGE))
        await asyncio.to_thread(held.wait_for_call)
        turn.cancel()
        with pytest.raises(asyncio.CancelledError) as cancelled:
            await turn
        for frame, _ in traceback.walk_tb(cancelled.value.__traceback__):
            if "borrowbay" in str(frame.f_globals["__name__"]):
                assert "planted" not in repr(frame.f_locals)
        assert (session.active_turn_id, session.retry) == (None, None)
        assert "planted" not in str(session)

    asyncio.run(cancel())

    assert llm.calls == (2 if step == "plan" else 4)
    assert "planted" not in settings.log_path.read_text(encoding="utf-8")


@pytest.mark.ac("AC-001-10")
@pytest.mark.task("BR-51")
def test_checked_answer_changes_no_booking(chat: Chat, llm: ScriptedLlm) -> None:
    review_of(chat, llm, cancellation(booking_id="B101"))
    before = all_rows(chat.database)
    llm.will_plan(("oscilloscope", "tripod"))
    llm.will_verify(checked(True, False))

    assert ask(chat, llm, TWO)["citations"] == [P2]

    assert chat.state().pending_action is None
    assert all_rows(chat.database) == before
