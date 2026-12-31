"""Member switch and Reset in the server, by criterion (US-021, US-022)."""

import datetime as dt
from typing import Any

import pytest

from borrowbay.llm.port import NoOperation, Proposal
from borrowbay.session import Context
from tests.support import views
from tests.support.app import Chat, ask, bookings_of, review_of
from tests.support.client import TwoSessions
from tests.support.faults import Faults, write_fails_at
from tests.support.llm import Held, ScriptedLlm
from tests.support.proposals import (
    answer,
    booking_list,
    cancellation,
    reservation,
    rule_question,
)
from tests.support.schedule import booked_row

CAMERA_AT_10 = reservation(equipment="CAM-01", start_time=dt.time(10))
B101 = booked_row("B101", "maya", "OSC-01", 14)
STARTING = [
    B101,
    booked_row("B102", "maya", "CAM-01", 15),
    booked_row("B201", "leo", "LOG-01", 16),
]
CLOSED = {
    "kind": "review_closed",
    "reason": "not_open",
    "text": "This review is closed. This action changed nothing.",
}
REVIEWS = pytest.mark.parametrize(
    "asked", [CAMERA_AT_10, cancellation(booking_id="B101")], ids=["reserve", "cancel"]
)


def context_of_next_message(chat: Chat, llm: ScriptedLlm) -> Context:
    llm.will_give(NoOperation())
    chat.send("Hello")
    context: Context = llm.requests[-1].context
    return context


# US-021


@pytest.mark.ac("AC-021-01")
def test_first_member_is_maya(chat: Chat) -> None:
    assert chat.http.post("/api/sessions").json()["session"]["member_id"] == "maya"


@pytest.mark.ac("AC-021-02", "AC-021-03", "AC-021-05", "AC-021-06", "AC-021-07")
@REVIEWS
def test_switch_closes_the_review_and_clears_the_context(
    chat: Chat, llm: ScriptedLlm, asked: Proposal
) -> None:
    review_id = review_of(chat, llm, asked)

    result = chat.switch("leo")

    assert result["session"]["member_id"] == "leo"
    assert result["reply"]["text"] == (
        "You are now Leo. The chat and any open review were cleared."
    )
    assert chat.state().pending_action is None
    assert chat.confirm(review_id)["reply"] == CLOSED
    assert context_of_next_message(chat, llm) == Context()
    assert bookings_of(chat) == STARTING


@pytest.mark.ac("AC-021-08")
def test_repeated_confirm_after_a_switch_names_no_booking(
    chat: Chat, llm: ScriptedLlm
) -> None:
    review_id = review_of(chat, llm, CAMERA_AT_10)
    chat.confirm(review_id)
    chat.switch("leo")

    assert chat.confirm(review_id)["reply"] == CLOSED
    assert bookings_of(chat) == [*STARTING, booked_row("B202", "maya", "CAM-01", 10)]


@pytest.mark.ac("AC-021-09")
def test_next_requests_are_of_the_new_member(chat: Chat, llm: ScriptedLlm) -> None:
    chat.switch("leo")

    listed = ask(chat, llm, booking_list())["bookings"]
    review = ask(chat, llm, CAMERA_AT_10)

    assert [item["booking_id"] for item in listed] == ["B201"]
    assert review["member_name"] == "Leo"


@pytest.mark.ac("AC-021-10", "AC-021-13", "AC-022-11")
@pytest.mark.parametrize("act", [lambda chat: chat.switch("leo"), Chat.reset])
@pytest.mark.parametrize("asked", [booking_list(), CAMERA_AT_10])
def test_late_reply_has_no_content_and_the_next_message_works(
    chat: Chat, llm: ScriptedLlm, act: Any, asked: Proposal
) -> None:
    held = Held(asked)
    llm.will_give(held)

    with chat.pending("For Maya", held) as turn:
        act(chat)
        assert ask(chat, llm, booking_list())["kind"] == "bookings"

    assert turn.result()["reply"] == views.DISCARDED
    assert chat.state().pending_action is None


@pytest.mark.ac("AC-021-11")
def test_first_member_returns_to_an_empty_session(chat: Chat, llm: ScriptedLlm) -> None:
    review_id = review_of(chat, llm, CAMERA_AT_10)

    chat.switch("leo")
    chat.switch("maya")

    assert chat.state().pending_action is None
    assert chat.confirm(review_id)["reply"] == CLOSED
    assert context_of_next_message(chat, llm) == Context()


@pytest.mark.ac("AC-021-12")
def test_same_member_keeps_the_review_open(chat: Chat, llm: ScriptedLlm) -> None:
    review_id = review_of(chat, llm, CAMERA_AT_10)

    chat.switch("maya")

    assert chat.confirm(review_id)["reply"]["kind"] == "saved"


# US-022


@pytest.mark.ac("AC-022-03", "AC-022-10")
def test_reset_restores_the_starting_schedule(two: TwoSessions, llm: Any) -> None:
    two.maya.confirm(review_of(two.maya, llm, CAMERA_AT_10))
    logic = reservation(equipment="LOG-01", start_time=dt.time(9))
    two.leo.confirm(review_of(two.leo, llm, logic))
    two.leo.confirm(review_of(two.leo, llm, cancellation(booking_id="B203")))
    assert len(bookings_of(two.leo)) == 5

    result = two.leo.reset()

    assert result["session"]["member_id"] == "maya"
    assert bookings_of(two.leo) == STARTING


@pytest.mark.ac("AC-022-04", "AC-022-05")
@pytest.mark.parametrize("is_booked_again", [False, True])
def test_reset_restores_a_cancelled_booking_in_its_slot(
    two: TwoSessions, llm: ScriptedLlm, is_booked_again: bool
) -> None:
    two.maya.confirm(review_of(two.maya, llm, cancellation(booking_id="B101")))
    if is_booked_again:
        slot = reservation(equipment="OSC-01", start_time=dt.time(14))
        two.leo.confirm(review_of(two.leo, llm, slot))
    assert B101 not in bookings_of(two.maya)

    two.maya.reset()

    assert bookings_of(two.maya) == STARTING


@pytest.mark.ac("AC-022-06", "AC-022-07", "AC-022-09")
@REVIEWS
def test_reset_clears_the_session_and_closes_its_review(
    chat: Chat, llm: ScriptedLlm, asked: Proposal
) -> None:
    review_id = review_of(chat, llm, asked)

    text = chat.reset()["reply"]["text"]

    assert text == "Demo reset. The three starting bookings are active again."
    assert chat.state().pending_action is None
    assert chat.confirm(review_id)["reply"] == CLOSED
    assert context_of_next_message(chat, llm) == Context()
    assert bookings_of(chat) == STARTING


@pytest.mark.ac("AC-022-08")
@REVIEWS
def test_repeated_confirm_after_a_reset_saves_nothing(
    chat: Chat, llm: ScriptedLlm, asked: Proposal
) -> None:
    review_id = review_of(chat, llm, asked)
    chat.confirm(review_id)
    chat.reset()

    assert chat.confirm(review_id)["reply"] == CLOSED
    assert bookings_of(chat) == STARTING


@pytest.mark.ac("AC-022-13", "AC-022-14", "AC-024-17")
def test_reset_that_is_not_saved_can_be_sent_again(
    two: TwoSessions, llm: ScriptedLlm, faults: Faults
) -> None:
    chat = two.maya
    chat.confirm(review_of(chat, llm, cancellation(booking_id="B101")))
    review_id = review_of(chat, llm, CAMERA_AT_10)
    before, entries = bookings_of(chat), chat.entries
    faults.write = write_fails_at(chat.database, "INSERT INTO booking")

    failed = chat.reset()

    assert failed["reply"]["text"] == (
        "BorrowBay could not reset the demo. Nothing changed."
    )
    assert failed["session"]["member_id"] == "maya"
    assert bookings_of(chat) == before
    assert chat.state().pending_action is not None
    faults.end()

    assert chat.reset()["reply"]["kind"] == "demo_reset"

    assert bookings_of(chat) == STARTING
    assert chat.entries == entries
    assert chat.confirm(review_id)["reply"] == CLOSED


# US-023, US-028


@pytest.mark.ac("AC-028-07")
@pytest.mark.parametrize("act", [lambda chat: chat.switch("leo"), Chat.reset])
def test_result_of_a_switch_or_a_reset_has_no_evidence(
    chat: Chat, llm: ScriptedLlm, act: Any
) -> None:
    llm.will_plan(("badge",))
    llm.will_compose(answer("answered", ("At the front desk.", ["P3"])))
    question = rule_question(question="Where do I collect the camera?")
    assert ask(chat, llm, question)["evidence"]
    entries = chat.entries

    assert set(act(chat)["reply"]) == {"kind", "text"}
    assert chat.entries == entries
