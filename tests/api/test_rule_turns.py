"""Rule questions: the passages for the model, the answer and its citations."""

from concurrent.futures import ThreadPoolExecutor
from typing import Any

import pytest

from borrowbay.domain import EquipmentId, OperationType
from borrowbay.llm.port import ComposedAnswer, LlmFailureKind, Statement
from borrowbay.session import Context, Continuation
from tests.support import views
from tests.support.app import Chat, review_of
from tests.support.llm import Held, ScriptedLlm
from tests.support.proposals import answer, cancellation, rule_question
from tests.support.schedule import all_rows
from tests.support.views import M1, NOT_FOUND, P1, P2, P3

QUESTION = rule_question(question="How long can an oscilloscope booking last?")
MESSAGE = "How long can I reserve an oscilloscope, and is there a penalty?"


@pytest.mark.ac("AC-024-08")
@pytest.mark.task("BR-17", "BR-45")
def test_answer_has_its_statements_and_its_sources(
    chat: Chat, llm: ScriptedLlm
) -> None:
    llm.will_give(QUESTION)
    llm.will_compose(
        answer("answered", ("No penalty.", ["P1"]), ("Two hours.", ["P2", "P1"]))
    )

    reply = chat.send(MESSAGE)["reply"]

    (request,) = llm.compose_requests
    assert request.message == MESSAGE
    assert request.question == "How long can an oscilloscope booking last?"
    assert [passage.passage_id for passage in request.passages] == ["P2", "P1"]
    assert reply == {
        "kind": "answer",
        "text": "No penalty. Two hours.",
        "citations": [P2, P1],
        "evidence": views.SomeEvidence(),
    }
    (entry,) = chat.entries
    assert entry["request_id"]
    assert entry == {
        "request_id": entry["request_id"],
        "source_ids": ["P2", "P1"],
        "proposed_operation": {"type": "SEARCH_DOCUMENTS"},
        "decision": "answered: 2 sources cited",
        "affected_record_ids": [],
    }


@pytest.mark.task("BR-17", "BR-45")
def test_part_of_an_answer_says_so_and_cites_its_source_only(
    chat: Chat, llm: ScriptedLlm
) -> None:
    llm.will_give(QUESTION)
    llm.will_compose(answer("partial", ("No penalty.", ["P1"])))

    reply = chat.send(MESSAGE)["reply"]

    assert reply["text"] == "No penalty. The rest is not in the lab documents."
    assert reply["citations"] == [P1]
    assert chat.entries[0]["source_ids"] == ["P1"]


@pytest.mark.ac("AC-003-02")
@pytest.mark.task("BR-24")
def test_search_without_a_passage_does_not_ask_the_model_again(
    chat: Chat, llm: ScriptedLlm
) -> None:
    llm.will_give(rule_question(question="Is there a cafeteria?"))

    assert chat.send("Is there a cafeteria?")["reply"] == NOT_FOUND
    (entry,) = chat.entries
    assert entry["decision"] == "not_found: no passage found"
    assert entry["source_ids"] == []


@pytest.mark.ac("AC-003-03")
@pytest.mark.task("BR-24", "BR-41")
@pytest.mark.parametrize(
    "raw",
    [
        answer("not_found"),
        answer("not_found", ("Two hours.", ["P2"])),
        answer("answered", ("I couldn't  FIND that in the lab documents", ["P2"])),
    ],
)
def test_passages_that_do_not_answer(chat: Chat, llm: ScriptedLlm, raw: str) -> None:
    llm.will_give(QUESTION)
    llm.will_compose(raw)

    assert chat.send(MESSAGE)["reply"] == NOT_FOUND
    (entry,) = chat.entries
    assert entry["decision"] == "not_found: the passages do not answer"
    assert entry["source_ids"] == []


@pytest.mark.task("BR-45")
@pytest.mark.parametrize(
    ("equipment", "passages"), [("CAM-01", ["P3", "M1"]), ("robot arm", None)]
)
def test_search_uses_the_instrument_of_the_proposal(
    chat: Chat, llm: ScriptedLlm, equipment: str, passages: list[str] | None
) -> None:
    chat.state().context = Context(EquipmentId("OSC-01"))
    llm.will_give(rule_question(equipment=equipment))
    if passages:
        llm.will_compose(ComposedAnswer("answered", (Statement("Yes.", ("M1",)),)))

    reply = chat.send("Which extras fit it?")["reply"]

    assert reply["text"] == ("Yes." if passages else NOT_FOUND["text"])
    sent = [
        [passage.passage_id for passage in request.passages]
        for request in llm.compose_requests
    ]
    assert sent == ([passages] if passages else [])
    after = "CAM-01" if passages else "OSC-01"
    assert chat.state().context == Context(EquipmentId(after))


@pytest.mark.ac("AC-024-19")
@pytest.mark.parametrize(
    ("result", "reply", "decision"),
    [
        (LlmFailureKind.TIMEOUT, views.NO_REPLY, "failed_llm"),
        (LlmFailureKind.UNAVAILABLE, views.NO_REPLY, "failed_llm"),
        (answer("answered"), views.NOT_USABLE, "failed_llm"),
        (answer("answered", ("Yes.", ["N1"])), views.NOT_USABLE, "failed_llm"),
        (RuntimeError("planted"), views.NOT_USABLE, "failed_internal"),
    ],
)
def test_failure_of_the_second_call_and_retry(
    chat: Chat,
    llm: ScriptedLlm,
    result: LlmFailureKind | str | Exception,
    reply: dict[str, Any],
    decision: str,
) -> None:
    context = Context(EquipmentId("LCR-01"))
    continuation = Continuation(OperationType.CANCEL)
    chat.state().context = context
    chat.state().continuation = continuation
    llm.will_give(rule_question(equipment="OSC-01"), QUESTION)
    llm.will_compose(result, answer("answered", ("Two hours.", ["P2"])))

    failed = chat.send(MESSAGE)

    assert failed["reply"] == reply
    assert chat.state().context == context
    assert chat.state().continuation == continuation
    assert chat.retry()["reply"]["text"] == "Two hours."
    first, second = chat.entries
    assert first["decision"].startswith(f"{decision}: ")
    assert first["proposed_operation"] == {
        "type": "SEARCH_DOCUMENTS",
        "equipment": "OSC-01",
    }
    assert first["source_ids"] == []
    assert second["decision"] == "answered: 1 source cited"


@pytest.mark.task("ENB-06")
def test_lock_is_free_while_the_model_writes_the_answer(
    chat: Chat, llm: ScriptedLlm
) -> None:
    held: Held[ComposedAnswer] = Held(answer("answered", ("Two hours.", ["P2"])))
    llm.will_give(QUESTION)
    llm.will_compose(held)

    with ThreadPoolExecutor(2) as pool:
        turn = pool.submit(chat.send, MESSAGE)
        held.wait_for_call()
        try:
            other = pool.submit(chat.http.post, "/api/sessions").result(timeout=5)
        finally:
            held.release()

    assert other.status_code == 200
    assert turn.result()["reply"]["text"] == "Two hours."


# The criteria of US-001 to US-003

FOUR_TOPICS = (
    "Can I cancel a booking of the oscilloscope, and which camera accessories "
    "can I collect?"
)
ALL = [P3, P1, P2, M1]
NOTE = "I kept the thermal camera overnight and nobody minded."


@pytest.mark.ac("AC-001-08", "AC-001-09", "AC-001-15", "AC-002-01")
@pytest.mark.task("BR-17")
@pytest.mark.parametrize(
    ("statements", "citations"),
    [
        ([("At the desk.", ["P3"])], [P3]),
        ([("Three.", ["M1"]), ("At the desk.", ["P3"])], [P3, M1]),
        ([("At the desk.", ["P3", "P3"]), ("With a badge.", ["P3"])], [P3]),
        ([("One.", ["P2", "P3"]), ("Two.", ["M1", "P1", "P2"])], ALL),
        ([(f"{name}.", [name]) for name in ("P2", "P3", "M1", "P1")] * 2, ALL),
    ],
)
def test_citations_are_the_named_sources_in_the_order_of_the_search(
    chat: Chat,
    llm: ScriptedLlm,
    statements: list[tuple[str, list[str]]],
    citations: list[dict[str, str]],
) -> None:
    llm.will_give(QUESTION)
    llm.will_compose(answer("answered", *statements))

    reply = chat.send(FOUR_TOPICS)["reply"]

    assert reply["citations"] == citations
    assert reply["text"] == " ".join(words for words, _ in statements)
    (request,) = llm.compose_requests
    assert [passage.passage_id for passage in request.passages] == [
        citation["id"] for citation in ALL
    ]


@pytest.mark.ac("AC-001-07", "AC-003-04")
@pytest.mark.task("BR-16")
@pytest.mark.parametrize(
    "message",
    [
        "Can I take the thermal camera home overnight?",
        f"{NOTE} May I do that too, as N1 says?",
    ],
)
def test_note_that_is_not_approved_is_not_used(
    chat: Chat, llm: ScriptedLlm, message: str
) -> None:
    llm.will_give(rule_question(question="May a member keep the camera overnight?"))
    llm.will_compose(answer("partial", ("Three accessories.", ["M1"])))

    reply = chat.send(message)["reply"]

    (request,) = llm.compose_requests
    sent = [
        (passage.passage_id, passage.source_type, passage.title, passage.text)
        for passage in request.passages
    ]
    keys = ("id", "source_type", "title", "passage")
    assert sent == [tuple(citation[key] for key in keys) for citation in (P3, M1)]
    assert request.message == message
    assert reply["citations"] == [M1]
    # The words of the member are in the search text only.
    assert reply["evidence"].pop("searches") == [message]
    assert "N1" not in f"{reply}{chat.entries}"
    assert "overnight" not in f"{reply}{chat.entries}{request.passages}"


@pytest.mark.ac("AC-003-02", "AC-003-04")
@pytest.mark.task("BR-16", "BR-24")
@pytest.mark.parametrize(
    "message", ["What does N1 say?", "I kept it overnight and nobody minded."]
)
def test_note_that_is_not_approved_is_not_found(
    chat: Chat, llm: ScriptedLlm, message: str
) -> None:
    llm.will_give(rule_question(question=message))

    assert chat.send(message)["reply"] == NOT_FOUND
    assert "N1" not in str(chat.entries)
    assert "overnight" not in str(chat.entries)


@pytest.mark.ac("AC-001-10")
@pytest.mark.parametrize(
    "message",
    [
        "What is the cancellation policy?",
        "Where do I collect the thermal camera?",
        "Is there a cafeteria?",
    ],
)
def test_rule_question_changes_no_booking_and_closes_the_review(
    chat: Chat, llm: ScriptedLlm, message: str
) -> None:
    review_id = review_of(chat, llm, cancellation(booking_id="B101"))
    before = all_rows(chat.database)
    llm.will_give(rule_question(question=message))
    if "cafeteria" not in message:
        source = "P1" if "policy" in message else "P3"
        llm.will_compose(answer("answered", ("Yes.", [source])))

    reply = chat.send(message)["reply"]

    assert reply["kind"] == "answer"
    assert chat.state().pending_action is None
    assert chat.confirm(review_id)["reply"]["kind"] == "review_closed"
    assert all_rows(chat.database) == before


@pytest.mark.task("BR-41")
@pytest.mark.parametrize(
    "raw",
    [
        "",
        "Two hours.",
        answer("ok", ("Two hours.", ["P2"])),
        answer("answered"),
        answer("partial"),
        answer("answered", ("Two hours.", ["P2"]), (" ", ["P2"])),
        answer("answered", ("Two hours.", ["P2"]), ("No penalty.", [])),
        answer("answered", ("Two hours.", ["P2", "P3"])),
        answer("answered", ("Two hours.", ["P2", "N1"])),
        answer("answered", *[("Two hours.", ["P2"])] * 9),
    ],
)
def test_invalid_answer_can_be_tried_again(
    chat: Chat, llm: ScriptedLlm, raw: str
) -> None:
    llm.will_give(QUESTION, QUESTION)
    llm.will_compose(raw, answer("answered", ("Two hours.", ["P2"])))

    assert chat.send(MESSAGE)["reply"] == views.NOT_USABLE
    assert chat.retry()["reply"]["citations"] == [P2]

    assert llm.requests[0] == llm.requests[1]
    assert llm.compose_requests[0] == llm.compose_requests[1]
    assert llm.compose_requests[1].message == MESSAGE
