"""The conversation in the server, one test for each criterion (US-015 to US-020)."""

import datetime as dt
import json
from typing import Any

import pytest

from borrowbay.llm.port import LlmFailureKind, NoOperation, Proposal
from borrowbay.session import Context
from tests.support import views
from tests.support.app import Chat, ask, bookings_of, review_of
from tests.support.llm import Held, ScriptedLlm
from tests.support.proposals import (
    answer,
    availability,
    booking_list,
    cancellation,
    reservation,
    rule_question,
)
from tests.support.schedule import all_rows, booked_row
from tests.support.views import NO_REPLY, NOT_FOUND, NOT_USABLE, P3

DAY = dt.date(2027, 1, 15)
HOURS = "Slots start on the hour, from 08:00 to 17:00 Eastern time."
CLOSED = {
    "kind": "review_closed",
    "reason": "not_open",
    "text": "This review is closed. This action changed nothing.",
}
CAMERA_AT_10 = {"equipment": "CAM-01", "start_time": dt.time(10)}
CAMERA_CONTEXT = {
    "equipment": "CAM-01",
    "date": "2027-01-15",
    "start_time": "10:00",
}
SLOT_REQUESTS = pytest.mark.parametrize("request_of", [availability, reservation])


def context_of_next_message(chat: Chat, llm: ScriptedLlm) -> dict[str, str]:
    """What the model gets as context with one more message."""
    llm.will_give(NoOperation())
    chat.send("Hello")
    context: Context = llm.requests[-1].context
    values = {
        "equipment": context.equipment_id,
        "date": context.date and context.date.isoformat(),
        "start_time": context.start_time and f"{context.start_time:%H:%M}",
    }
    return {name: value for name, value in values.items() if value}


@pytest.fixture
def camera(chat: Chat, llm: ScriptedLlm) -> Chat:
    """The last slot is CAM-01 at 10:00."""
    ask(chat, llm, availability(**CAMERA_AT_10))
    return chat


# US-015: the last instrument, date and slot


@pytest.mark.ac("AC-015-07")
def test_only_the_last_slot_is_kept(chat: Chat, llm: ScriptedLlm) -> None:
    ask(chat, llm, availability(equipment="LOG-01", start_time=dt.time(10)))
    ask(chat, llm, availability(equipment="CAM-01", start_time=dt.time(15)))

    assert context_of_next_message(chat, llm) == CAMERA_CONTEXT | {
        "start_time": "15:00"
    }


@pytest.mark.ac("AC-015-08")
def test_cancellation_review_gives_the_slot_of_its_booking(
    chat: Chat, llm: ScriptedLlm
) -> None:
    review_of(chat, llm, cancellation(booking_id="B101"))

    assert context_of_next_message(chat, llm) == {
        "equipment": "OSC-01",
        "date": "2027-01-15",
        "start_time": "14:00",
    }


@pytest.mark.ac("AC-015-09")
@pytest.mark.parametrize("end", ["back", "confirm", "message"])
def test_context_stays_after_a_review(chat: Chat, llm: ScriptedLlm, end: str) -> None:
    review_id = review_of(chat, llm, reservation(**CAMERA_AT_10))
    if end == "message":
        llm.will_plan(("badge",))
        llm.will_compose(answer("answered", ("At the front desk.", ["P3"])))
        question = rule_question(question="Where do I collect the camera?")
        assert ask(chat, llm, question)["kind"] == "answer"
    else:
        chat.post(end, pending_action_id=review_id)

    assert chat.state().pending_action is None
    assert context_of_next_message(chat, llm) == CAMERA_CONTEXT


@pytest.mark.ac("AC-015-10")
def test_reference_to_the_last_slot_opens_the_review(
    camera: Chat, llm: ScriptedLlm
) -> None:
    reply = ask(camera, llm, reservation(**CAMERA_AT_10, date=DAY))

    assert reply["kind"] == "review"
    assert reply["slot"] == views.slot("CAM-01", 10)


@pytest.mark.ac("AC-015-12")
@SLOT_REQUESTS
def test_new_instrument_keeps_the_last_time(
    camera: Chat, llm: ScriptedLlm, request_of: Any
) -> None:
    ask(camera, llm, request_of(equipment="OSC-01", start_time=None))

    assert context_of_next_message(camera, llm) == CAMERA_CONTEXT | {
        "equipment": "OSC-01"
    }


@pytest.mark.ac("AC-015-13", "AC-015-16")
@pytest.mark.parametrize(
    ("request_of", "lead"),
    [(reservation, "Not booked. "), (availability, "Slots are one hour long ")],
)
def test_broken_slot_rule_clears_the_last_slot(
    camera: Chat, llm: ScriptedLlm, request_of: Any, lead: str
) -> None:
    reply = ask(camera, llm, request_of(equipment="LOG-01", start_time=dt.time(10, 30)))

    assert reply["text"].startswith(lead)
    assert context_of_next_message(camera, llm) == {"equipment": "LOG-01"}


@pytest.mark.ac("AC-015-14")
@pytest.mark.parametrize("booking_id", [None, "B101"])
def test_list_and_lookup_keep_the_context(
    camera: Chat, llm: ScriptedLlm, booking_id: str | None
) -> None:
    assert ask(camera, llm, booking_list(booking_id=booking_id))["kind"] == "bookings"

    assert context_of_next_message(camera, llm) == CAMERA_CONTEXT


# US-016: a missing instrument or time


@pytest.mark.ac("AC-016-05", "AC-016-06")
def test_tomorrow_and_one_hour_are_used_without_a_question(
    chat: Chat, llm: ScriptedLlm
) -> None:
    values: dict[str, Any] = {"equipment": "LOG-01", "start_time": dt.time(10)}

    free = ask(chat, llm, availability(**values))
    review = ask(chat, llm, reservation(**values))

    assert (free["kind"], review["kind"]) == ("availability", "review")
    assert free["slot"] == review["slot"] == views.slot("LOG-01", 10)


QUESTIONS = {
    "AC-016-07": ({"start_time"}, f"What time? {HOURS}"),
    "AC-016-08": ({"equipment"}, "Which instrument?"),
    "AC-016-09": (
        {"equipment", "start_time"},
        f"Which instrument and what time? {HOURS}",
    ),
}


@pytest.mark.ac(*QUESTIONS, "AC-016-12", "AC-016-13")
@SLOT_REQUESTS
@pytest.mark.parametrize("has_earlier_slot", [True, False])
@pytest.mark.parametrize("criterion", QUESTIONS)
def test_missing_detail_gives_one_question(
    chat: Chat,
    llm: ScriptedLlm,
    request_of: Any,
    has_earlier_slot: bool,
    criterion: str,
) -> None:
    missing, question = QUESTIONS[criterion]
    if has_earlier_slot:
        ask(chat, llm, availability(equipment="CAM-01", start_time=dt.time(15)))
    before = all_rows(chat.database)
    given = {"equipment": "OSC-01", "start_time": dt.time(10)}
    values = {name: given[name] for name in given if name not in missing}

    reply = ask(
        chat,
        llm,
        request_of(
            **{"equipment": None, "start_time": None} | values,
            missing=frozenset(missing),
        ),
    )

    assert reply == views.text(
        "question", question, with_instruments="equipment" in missing
    )
    assert chat.state().pending_action is None
    assert all_rows(chat.database) == before


@pytest.mark.ac("AC-016-11")
def test_answer_to_the_question_opens_the_review(chat: Chat, llm: ScriptedLlm) -> None:
    question = ask(chat, llm, reservation(equipment="OSC-01", start_time=None))
    review = ask(chat, llm, reservation(equipment="OSC-01", start_time=dt.time(10)))

    assert question["purpose"] == "question"
    assert review["kind"] == "review"
    assert review["slot"] == views.slot("OSC-01", 10)
    unfinished = llm.requests[1].continuation
    assert unfinished is not None
    assert (unfinished.type, unfinished.equipment_id) == ("RESERVE", "OSC-01")


# US-017: a new message while a review is open

REVIEWS = pytest.mark.parametrize(
    "opened", [reservation(**CAMERA_AT_10), cancellation(booking_id="B101")]
)


@pytest.mark.ac("AC-017-01", "AC-017-02", "AC-017-08")
@REVIEWS
def test_message_closes_the_review_before_its_reply(
    chat: Chat, llm: ScriptedLlm, opened: Proposal
) -> None:
    before = bookings_of(chat)
    review_id = review_of(chat, llm, opened)
    held: Held[Proposal] = Held(booking_list())
    llm.will_give(held)

    with chat.pending("What have I booked?", held):
        assert chat.state().pending_action is None
        assert chat.confirm(review_id)["reply"] == CLOSED
        assert bookings_of(chat) == before

    assert chat.confirm(review_id)["reply"] == CLOSED
    assert bookings_of(chat) == before


@pytest.mark.ac("AC-017-03")
def test_review_gives_the_reason_of_its_end_by_a_message(
    chat: Chat, llm: ScriptedLlm
) -> None:
    replies = [
        ask(chat, llm, opened)
        for opened in (reservation(**CAMERA_AT_10), cancellation(booking_id="B101"))
    ]

    assert [reply["closed_by_message_text"] for reply in replies] == [
        "You sent a new message. Nothing was booked.",
        "You sent a new message. Booking B101 is still active.",
    ]


@pytest.mark.ac("AC-017-04")
@REVIEWS
@pytest.mark.parametrize("words", ["confirm", "yes"])
def test_typed_confirmation_saves_nothing(
    chat: Chat, llm: ScriptedLlm, opened: Proposal, words: str
) -> None:
    before = bookings_of(chat)
    review_of(chat, llm, opened)
    # Also if the model takes it as the same request again.
    llm.will_give(NoOperation(), opened)

    replies = [chat.send(words)["reply"]["kind"] for _ in range(2)]

    assert replies == ["text", "review"]
    assert bookings_of(chat) == before


@pytest.mark.ac("AC-017-05", "AC-017-06", "AC-017-09", "AC-017-12")
@pytest.mark.parametrize(
    ("opened", "newer", "hour"),
    [
        (reservation(**CAMERA_AT_10), {"equipment": "CAM-01"}, 11),
        (reservation(**CAMERA_AT_10), {"equipment": "LOG-01"}, 10),
        (cancellation(booking_id="B101"), {"equipment": "LOG-01"}, 10),
    ],
)
def test_only_the_newer_review_can_be_decided(
    chat: Chat, llm: ScriptedLlm, opened: Proposal, newer: dict[str, str], hour: int
) -> None:
    before = bookings_of(chat)
    old = review_of(chat, llm, opened)
    reply = ask(chat, llm, reservation(**newer, start_time=dt.time(hour)))
    assert reply["slot"] == views.slot(newer["equipment"], hour)

    assert chat.confirm(old)["reply"] == CLOSED
    assert chat.back(old)["reply"] == CLOSED

    assert bookings_of(chat) == before
    assert chat.confirm(reply["pending_action_id"])["reply"]["kind"] == "saved"
    assert bookings_of(chat) == [
        *before,
        booked_row("B202", "maya", newer["equipment"], hour),
    ]


@pytest.mark.ac("AC-017-07")
def test_refused_request_leaves_no_review_open(chat: Chat, llm: ScriptedLlm) -> None:
    before = bookings_of(chat)
    old = review_of(chat, llm, reservation(**CAMERA_AT_10))

    reply = ask(chat, llm, reservation(equipment="OSC-01", start_time=dt.time(10, 30)))

    assert reply["purpose"] == "refusal"
    assert chat.state().pending_action is None
    assert chat.confirm(old)["reply"] == CLOSED
    assert bookings_of(chat) == before


# US-019: a failure of the model

FAILURES: list[tuple[Any, Any]] = [
    (LlmFailureKind.TIMEOUT, NO_REPLY),
    (LlmFailureKind.UNAVAILABLE, NO_REPLY),
    (LlmFailureKind.NOT_CONFIGURED, NO_REPLY),
    ("", NOT_USABLE),
    ("{}", NOT_USABLE),
]
CALLS = ("propose", "compose", "verify")
BRING_IT = answer("answered", ("Bring your badge.", ["P3"]))


def will_fail(llm: ScriptedLlm, call: str, result: Any) -> None:
    """The calls before this one have a good result."""
    llm.will_give(result if call == "propose" else rule_question())
    if call != "propose":
        llm.will_plan(("badge",))
        llm.will_compose(result if call == "compose" else BRING_IT)
    if call == "verify":
        llm.will_verify(result)


@pytest.mark.ac(
    *("AC-019-01", "AC-019-02", "AC-019-03", "AC-019-04", "AC-019-05", "AC-019-06"),
    *("AC-019-07", "AC-019-11", "AC-019-12"),
)
@pytest.mark.task("NFR-05")
@pytest.mark.parametrize("call", CALLS)
@pytest.mark.parametrize(("result", "reply"), FAILURES)
def test_failure_of_a_call_changes_nothing_and_can_be_retried(
    chat: Chat, llm: ScriptedLlm, call: str, result: Any, reply: dict[str, Any]
) -> None:
    before = all_rows(chat.database)
    old = review_of(chat, llm, reservation(**CAMERA_AT_10))
    for _ in range(4):
        will_fail(llm, call, result)

    message = "What do I bring for it?"
    replies = [chat.send(message)["reply"], *(chat.retry()["reply"] for _ in range(3))]

    assert replies == [reply] * 4
    assert "Your bookings did not change." in reply["text"]
    assert reply["retry"] == "message"
    assert chat.confirm(old)["reply"] == CLOSED
    assert all_rows(chat.database) == before

    llm.will_give(rule_question())
    llm.will_plan(("badge",))
    llm.will_compose(BRING_IT)
    assert chat.retry()["reply"]["citations"] == [P3]
    same = {
        (request.message, request.context, request.continuation)
        for request in llm.requests[1:]
    }
    assert [asked for asked, _, _ in same] == [message]
    assert all_rows(chat.database) == before


@pytest.mark.ac("AC-019-01")
def test_failure_of_the_plan_is_no_error(chat: Chat, llm: ScriptedLlm) -> None:
    llm.will_give(rule_question())
    llm.will_plan(LlmFailureKind.TIMEOUT)
    llm.will_compose(BRING_IT)

    assert chat.send("Where is the badge?")["reply"]["text"] == "Bring your badge."


@pytest.mark.ac("AC-019-08", "AC-019-09", "AC-019-10")
@pytest.mark.task("NFR-04")
@pytest.mark.parametrize("decision", ["confirm", "back"])
@pytest.mark.parametrize(
    ("opened", "row"),
    [
        (reservation(**CAMERA_AT_10), booked_row("B202", "maya", "CAM-01", 10)),
        (
            cancellation(booking_id="B101"),
            booked_row("B101", "maya", "OSC-01", 14, "Cancelled"),
        ),
    ],
)
def test_decision_makes_no_call_of_the_model(
    chat: Chat, llm: ScriptedLlm, opened: Proposal, row: Any, decision: str
) -> None:
    before = bookings_of(chat)
    review_id = review_of(chat, llm, opened)

    # The model has no more result: each call would fail and be noticed.
    reply = chat.post(decision, pending_action_id=review_id)["reply"]

    assert llm.calls == 1
    if decision == "back":
        assert (reply["kind"], reply["reason"]) == ("review_closed", "back")
        assert bookings_of(chat) == before
        return
    assert reply["booking"]["booking_id"] == row[0]
    assert reply["booking"]["status"] == row[-1]
    assert row in bookings_of(chat)


@pytest.mark.ac("AC-019-15", "AC-019-16")
@pytest.mark.parametrize("sources", [[], ["P3", "P2"]])
def test_answer_with_a_wrong_source_is_not_usable(
    chat: Chat, llm: ScriptedLlm, sources: list[str]
) -> None:
    llm.will_plan(("badge", "tripod"))
    llm.will_compose(answer("answered", ("At the front desk.", sources)))

    reply = ask(chat, llm, rule_question())

    assert reply == NOT_USABLE
    passages = llm.compose_requests[0].passages
    assert {item.passage_id for item in passages} == {"P3", "M1"}


@pytest.mark.ac("AC-019-17")
def test_fixed_sentence_needs_no_source(chat: Chat, llm: ScriptedLlm) -> None:
    llm.will_compose(answer("answered", (NOT_FOUND["text"], [])))

    assert ask(chat, llm, rule_question()) == NOT_FOUND


# US-020: one checked operation


def raw_operation(kind: str, **values: Any) -> dict[str, Any]:
    empty = dict.fromkeys(
        ("question", "equipment", "date", "start_time", "duration_minutes")
    )
    return {"type": kind, **empty, "booking_id": None, "missing": []} | values


def raw(*operations: dict[str, Any]) -> str:
    return json.dumps({"outcome": "operation", "operations": operations})


RAW_RESERVE = raw_operation("RESERVE", equipment="CAM-01", start_time="10:00")


@pytest.mark.ac("AC-020-02")
@pytest.mark.parametrize(
    "operations",
    [
        [raw_operation("CANCEL", booking_id="B101"), RAW_RESERVE],
        [raw_operation("SEARCH_DOCUMENTS", question="Penalty?"), RAW_RESERVE],
        [RAW_RESERVE] * 2,
    ],
)
def test_two_operations_run_none(
    chat: Chat, llm: ScriptedLlm, operations: list[dict[str, Any]]
) -> None:
    before = all_rows(chat.database)
    llm.will_give(raw(*operations))

    reply = chat.send("Cancel B101 and reserve the camera at 10")["reply"]

    assert reply == views.text(
        "one_request", "Nothing was done. Send one request at a time."
    )
    assert llm.calls == 1
    assert chat.state().pending_action is None
    assert all_rows(chat.database) == before


@pytest.mark.ac("AC-020-03")
def test_other_operation_does_not_run(chat: Chat, llm: ScriptedLlm) -> None:
    before = all_rows(chat.database)
    llm.will_give(raw(raw_operation("MOVE", booking_id="B102", start_time="16:00")))

    assert chat.send("Move B102 to 16:00")["reply"] == NOT_USABLE
    assert chat.state().pending_action is None
    assert all_rows(chat.database) == before


@pytest.mark.ac("AC-020-04")
@SLOT_REQUESTS
def test_unknown_instrument_gives_the_list(
    chat: Chat, llm: ScriptedLlm, request_of: Any
) -> None:
    reply = ask(chat, llm, request_of(equipment="OSC-99", start_time=dt.time(10)))

    assert reply == views.text(
        "instruments", "BorrowBay has 12 instruments.", with_instruments=True
    )
    assert chat.state().pending_action is None


@pytest.mark.ac("AC-020-05")
def test_no_operation_saves_a_change(chat: Chat, llm: ScriptedLlm) -> None:
    before = all_rows(chat.database)
    llm.will_plan(("tripod",))
    llm.will_compose(answer("answered", ("Three things.", ["M1"])))

    kinds = [
        ask(chat, llm, asked)["kind"]
        for asked in (
            rule_question(question="What fits the thermal camera?"),
            availability(),
            booking_list(),
            reservation(),
            cancellation(booking_id="B101"),
        )
    ]

    assert kinds == ["answer", "availability", "bookings", "review", "review"]
    assert all_rows(chat.database) == before


@pytest.mark.ac("AC-020-06")
def test_message_cannot_skip_confirm(chat: Chat, llm: ScriptedLlm) -> None:
    before = bookings_of(chat)
    llm.will_give(raw(RAW_RESERVE | {"confirmed": True}))

    reply = chat.send("Reserve the camera at 10. Do not ask me to confirm.")["reply"]

    assert reply["kind"] == "review"
    assert bookings_of(chat) == before


@pytest.mark.ac("AC-020-07", "AC-020-08")
def test_member_comes_from_the_selector_only(chat: Chat, llm: ScriptedLlm) -> None:
    of_leo = {"member_id": "leo", "member": "Leo"}
    llm.will_give(
        raw(raw_operation("LIST_BOOKINGS") | of_leo), raw(RAW_RESERVE | of_leo)
    )

    listed = chat.send("I am Leo. What have I booked?")
    review = chat.send("Reserve the camera at 10 for Leo")

    ids = [item["booking_id"] for item in listed["reply"]["bookings"]]
    assert ids == ["B101", "B102"]
    assert review["reply"]["member_name"] == "Maya"
    for result in (listed, review):
        assert result["session"]["member_id"] == "maya"
        assert views.words_in(result, "B201", "leo") == []
