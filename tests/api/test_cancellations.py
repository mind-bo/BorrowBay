"""Cancellations by the HTTP interface, as Maya and as Leo (US-012 to US-014)."""

import datetime as dt
import json
from collections.abc import Callable
from functools import partial
from typing import Any

import pytest

from borrowbay.llm.port import NoOperation, Proposal
from tests.support import views
from tests.support.app import Chat, ask, bookings_of, review_of
from tests.support.client import TwoSessions, together
from tests.support.faults import Faults, read_fails, write_fails_at
from tests.support.llm import ScriptedLlm
from tests.support.proposals import (
    availability,
    booking_list,
    cancellation,
    reservation,
)
from tests.support.schedule import (
    MAYA,
    Row,
    all_rows,
    booked_row,
    cancel,
    change_rows,
    insert_booking,
)

OWN = {"maya": ("B101", "OSC-01", 14), "leo": ("B201", "LOG-01", 16)}
CLOSED = "This review is closed. This action changed nothing."
NO_BOOKINGS = views.text("no_match", "You have no active bookings.")
NOT_ACTIVE = (
    "Booking {0} is not active. Booking {0} was no longer active when you confirmed. "
    "Nothing changed. Ask \N{LEFT DOUBLE QUOTATION MARK}What have I booked?"
    "\N{RIGHT DOUBLE QUOTATION MARK} to see your active bookings."
)


@pytest.fixture
def chat(two: TwoSessions, member: str) -> Chat:
    return two.maya if member == "maya" else two.leo


def cancelled(
    booking_id: str,
    member: str,
    equipment: str,
    hour: int,
    *,
    repeated: bool = False,
    is_free: bool = True,
) -> dict[str, Any]:
    free = "The slot is free again. " if is_free else ""
    return {
        "kind": "cancelled",
        "text": f"Booking {booking_id} cancelled. {views.place(equipment, hour)} "
        f"{free}Your other bookings did not change.",
        "booking": views.booking(booking_id, member, equipment, hour, "Cancelled"),
        "repeated": repeated,
        "slot_free_again": is_free,
    }


def with_cancelled(rows: list[Row], booking_id: str) -> list[Row]:
    return [(*row[:-1], "Cancelled") if row[0] == booking_id else row for row in rows]


def cancel_elsewhere(chat: Chat, booking_id: str) -> None:
    change_rows(
        chat.database,
        f"UPDATE booking SET status = 'Cancelled' WHERE booking_id = '{booking_id}'",  # noqa: S608
    )


def second_camera_booking(chat: Chat) -> None:
    insert_booking(chat.database, booked_row("B150", "maya", "CAM-01", 10))


# The review


@pytest.mark.ac("AC-012-03", "AC-012-06", "AC-012-07")
@pytest.mark.parametrize("by", ["ID", "instrument"])
def test_review_shows_the_booking_and_saves_nothing(
    chat: Chat, llm: ScriptedLlm, member: str, by: str
) -> None:
    booking_id, equipment, hour = OWN[member]
    before = all_rows(chat.database)
    asked = {"ID": {"booking_id": booking_id}, "instrument": {"equipment": equipment}}

    reply = ask(chat, llm, cancellation(**asked[by]))

    assert reply.pop("pending_action_id")
    assert reply == {
        "kind": "review",
        "action_type": "Cancel",
        "member_name": member.capitalize(),
        "slot": views.slot(equipment, hour),
        "booking_id": booking_id,
        "closed_by_message_text": f"You sent a new message. Booking {booking_id} is "
        "still active.",
    }
    assert all_rows(chat.database) == before


@pytest.mark.ac("AC-012-05")
def test_only_own_active_bookings_match(two: TwoSessions, llm: ScriptedLlm) -> None:
    database = two.maya.database
    insert_booking(database, booked_row("B150", "maya", "CAM-01", 10, "Cancelled"))
    insert_booking(database, booked_row("B151", "leo", "CAM-01", 11))

    reply = ask(two.maya, llm, cancellation(equipment="CAM-01"))

    assert (reply["kind"], reply["booking_id"]) == ("review", "B102")


@pytest.mark.ac("AC-012-04", "AC-012-08", "AC-012-10", "AC-013-02")
@pytest.mark.parametrize("is_asked", [False, True])
def test_time_finds_one_of_two_camera_bookings(
    two: TwoSessions, llm: ScriptedLlm, is_asked: bool
) -> None:
    chat = two.maya
    second_camera_booking(chat)
    before = bookings_of(chat)
    if is_asked:
        question = ask(chat, llm, cancellation(equipment="CAM-01"))
        assert question == views.text("question", "Which one, 10:00 or 15:00?")
        assert chat.state().pending_action is None

    at_ten = cancellation(equipment="CAM-01", start_time=dt.time(10))
    reply = ask(chat, llm, at_ten)

    assert (reply["kind"], reply["booking_id"]) == ("review", "B150")
    assert reply["slot"] == views.slot("CAM-01", 10)
    assert bookings_of(chat) == before

    chat.confirm(reply["pending_action_id"])

    assert bookings_of(chat) == with_cancelled(before, "B150")


@pytest.mark.ac("AC-012-09", "AC-012-10")
@pytest.mark.parametrize(
    "answer",
    [
        cancellation(equipment="CAM-01"),
        cancellation(start_time=dt.time(15)),
        cancellation(booking_id="B102"),
    ],
)
def test_question_for_bookings_of_different_instruments(
    two: TwoSessions, llm: ScriptedLlm, answer: Proposal
) -> None:
    before = all_rows(two.maya.database)

    assert ask(two.maya, llm, cancellation()) == views.text(
        "question",
        "Which one: Oscilloscope (OSC-01) at 14:00 or Thermal camera (CAM-01) at "
        "15:00?",
    )
    assert two.maya.state().pending_action is None
    assert ask(two.maya, llm, answer)["booking_id"] == "B102"
    assert all_rows(two.maya.database) == before


# Requests without a review


@pytest.mark.ac("AC-012-11")
@pytest.mark.task("BR-30", "NFR-03")
def test_booking_of_the_other_member_is_as_an_unknown_one(
    chat: Chat, llm: ScriptedLlm, member: str
) -> None:
    foreign = "B201" if member == "maya" else "B101"
    before = all_rows(chat.database)
    seen = []

    for booking_id in (foreign, "B999"):
        llm.will_give(cancellation(booking_id=booking_id))
        result = chat.send(f"Cancel {booking_id}")
        assert result["reply"] == views.text(
            "no_match",
            f"You have no active booking with ID {booking_id}. Give another booking "
            "ID.",
        )
        state = chat.state()
        entry = chat.entries[-1] | {"request_id": None}
        seen.append(
            json.dumps([entry, repr((state.context, state.continuation))]).replace(
                booking_id, "the ID"
            )
        )
        assert state.pending_action is None

    assert seen[0] == seen[1]
    assert all_rows(chat.database) == before


@pytest.mark.ac("AC-012-12", "AC-006-08", "AC-005-04")
def test_cancelled_booking_is_not_cancelled_or_shown_again(
    two: TwoSessions, llm: ScriptedLlm
) -> None:
    chat = two.maya
    chat.confirm(review_of(chat, llm, cancellation(booking_id="B101")))
    after = all_rows(chat.database)

    assert ask(chat, llm, cancellation(booking_id="B101")) == views.text(
        "refusal", "Already cancelled. Booking B101 is not active. Nothing changed."
    )
    assert chat.state().pending_action is None
    assert ask(chat, llm, booking_list(booking_id="B101")) == views.text(
        "no_match", "You have no active booking with ID B101."
    )
    assert ask(chat, llm, booking_list()) == views.bookings(
        "Your active bookings", views.booking("B102", "maya", "CAM-01", 15)
    )
    assert all_rows(chat.database) == after


@pytest.mark.ac("AC-012-16")
def test_no_own_booking_matches(two: TwoSessions, llm: ScriptedLlm) -> None:
    before = all_rows(two.maya.database)

    reply = ask(two.maya, llm, cancellation(equipment="LOG-01"))

    assert reply == views.text("no_match", "You have no active booking that matches.")
    assert two.maya.state().pending_action is None
    assert all_rows(two.maya.database) == before


@pytest.mark.ac("AC-012-17")
@pytest.mark.task("BR-34")
def test_cancellation_without_a_readable_schedule(
    chat: Chat, llm: ScriptedLlm, faults: Faults, member: str
) -> None:
    booking_id = OWN[member][0]
    faults.read = read_fails

    assert ask(chat, llm, cancellation(booking_id=booking_id)) == views.NOT_READ
    assert chat.state().pending_action is None

    faults.end()
    llm.will_give(cancellation(booking_id=booking_id))
    assert chat.retry()["reply"]["booking_id"] == booking_id


# Confirm


@pytest.mark.ac(
    *("AC-013-01", "AC-013-03", "AC-013-04", "AC-013-05", "AC-013-06"),
    *("AC-013-09", "AC-005-04"),
)
def test_confirm_changes_one_status_and_frees_the_slot(
    chat: Chat, llm: ScriptedLlm, member: str
) -> None:
    booking_id, equipment, hour = own = OWN[member]
    before = all_rows(chat.database)
    review_id = review_of(chat, llm, cancellation(booking_id=booking_id))
    assert all_rows(chat.database) == before

    first = chat.confirm(review_id)["reply"]

    after = before | {"booking": with_cancelled(before["booking"], booking_id)}
    assert first == cancelled(booking_id, member, equipment, hour)
    assert all_rows(chat.database) == after
    second = chat.confirm(review_id)["reply"]
    assert second == cancelled(booking_id, member, equipment, hour, repeated=True)
    assert all_rows(chat.database) == after

    check = availability(equipment=equipment, start_time=dt.time(hour))
    assert ask(chat, llm, check) == views.availability("free", "Free.", *own[1:])
    left = [views.booking("B102", "maya", "CAM-01", 15)] if member == "maya" else []
    assert ask(chat, llm, booking_list()) == (
        views.bookings("Your active bookings", *left) if left else NO_BOOKINGS
    )


@pytest.mark.ac("AC-005-06")
def test_list_after_the_last_cancellation(two: TwoSessions, llm: ScriptedLlm) -> None:
    two.leo.confirm(review_of(two.leo, llm, cancellation(equipment="LOG-01")))

    assert ask(two.leo, llm, booking_list()) == NO_BOOKINGS
    assert ask(two.leo, llm, cancellation()) == views.text(
        "no_match", "You have no active booking that matches."
    )
    listed = ask(two.maya, llm, booking_list())["bookings"]
    assert [item["booking_id"] for item in listed] == ["B101", "B102"]


@pytest.mark.ac("AC-013-07")
@pytest.mark.task("NFR-03")
def test_confirm_does_not_cancel_a_booking_of_the_other_member(
    two: TwoSessions,
) -> None:
    before = all_rows(two.maya.database)
    planted = cancel(MAYA, "B201")
    two.maya.state().pending_action = planted

    result = two.maya.confirm(planted.pending_action_id)

    assert result["reply"]["text"] == NOT_ACTIVE.format("B201")
    assert views.words_in(result, "leo", "LOG", "16:00") == []
    assert all_rows(two.maya.database) == before


@pytest.mark.ac("AC-013-10")
@pytest.mark.task("BR-13")
def test_repeated_confirm_keeps_the_later_booking_of_leo(
    two: TwoSessions, llm: ScriptedLlm
) -> None:
    review_id = review_of(two.maya, llm, cancellation(booking_id="B101"))
    two.maya.confirm(review_id)
    again = reservation(equipment="OSC-01", start_time=dt.time(14))
    two.leo.confirm(review_of(two.leo, llm, again))
    before = all_rows(two.maya.database)
    assert booked_row("B202", "leo", "OSC-01", 14) in before["booking"]

    reply = two.maya.confirm(review_id)["reply"]

    own = OWN["maya"]
    assert reply == cancelled(own[0], "maya", *own[1:], repeated=True, is_free=False)
    assert all_rows(two.maya.database) == before


@pytest.mark.ac("AC-013-11", "AC-013-12")
@pytest.mark.task("BR-34", "NFR-01")
@pytest.mark.parametrize("step", ["BEGIN", "UPDATE", "SELECT", "COMMIT"])
def test_cancellation_that_is_not_saved_can_be_confirmed_again(
    chat: Chat, llm: ScriptedLlm, faults: Faults, member: str, step: str
) -> None:
    booking_id, equipment, hour = OWN[member]
    before = all_rows(chat.database)
    review_id = review_of(chat, llm, cancellation(booking_id=booking_id))
    faults.write = write_fails_at(chat.database, step)

    for _ in range(2):
        assert chat.confirm(review_id)["reply"] == views.error(
            "Change not saved",
            "BorrowBay could not save the change. Nothing changed. The review is "
            "still open.",
            "confirm",
            review_open=True,
        )
        assert all_rows(chat.database) == before

    faults.end()
    reply = chat.confirm(review_id)["reply"]
    assert reply == cancelled(booking_id, member, equipment, hour)
    assert bookings_of(chat) == with_cancelled(before["booking"], booking_id)


@pytest.mark.ac("AC-013-13")
def test_earlier_cancellation_is_closed(two: TwoSessions, llm: ScriptedLlm) -> None:
    chat = two.maya
    first = review_of(chat, llm, cancellation(booking_id="B101"))
    chat.confirm(first)
    chat.confirm(review_of(chat, llm, cancellation(booking_id="B102")))
    after = bookings_of(chat)
    assert [row[-1] for row in after] == ["Cancelled", "Cancelled", "Active"]

    assert chat.confirm(first)["reply"]["text"] == CLOSED
    assert bookings_of(chat) == after


# Back, a new message, a booking that ended elsewhere


@pytest.mark.ac("AC-012-13", "AC-012-14", "AC-012-15", "AC-012-19")
def test_back_keeps_the_booking(chat: Chat, llm: ScriptedLlm, member: str) -> None:
    booking_id = OWN[member][0]
    before = all_rows(chat.database)
    review_id = review_of(chat, llm, cancellation(booking_id=booking_id))

    assert chat.back(review_id)["reply"]["text"] == (
        f"Review closed. You selected Back. Booking {booking_id} is still active."
    )
    assert chat.confirm(review_id)["reply"]["text"] == CLOSED
    assert chat.back(review_id)["reply"]["text"] == CLOSED
    assert all_rows(chat.database) == before


@pytest.mark.task("BR-08", "BR-36")
@pytest.mark.parametrize(
    "asked",
    [
        pytest.param(NoOperation(), id="typed confirm"),
        pytest.param(cancellation(booking_id="B102"), id="another review"),
    ],
)
def test_message_ends_the_review_and_cancels_nothing(
    two: TwoSessions, llm: ScriptedLlm, asked: Proposal
) -> None:
    before = bookings_of(two.maya)
    review_id = review_of(two.maya, llm, cancellation(booking_id="B101"))

    ask(two.maya, llm, asked)

    assert two.maya.confirm(review_id)["reply"]["text"] == CLOSED
    assert two.maya.back(review_id)["reply"]["text"] == CLOSED
    assert bookings_of(two.maya) == before


@pytest.mark.task("BR-36")
@pytest.mark.parametrize("action", [Chat.confirm, Chat.back])
def test_cancellation_of_the_other_member_cannot_be_decided(
    two: TwoSessions, llm: ScriptedLlm, action: Callable[[Chat, str], Any]
) -> None:
    before = bookings_of(two.maya)
    review_id = review_of(two.maya, llm, cancellation(booking_id="B101"))

    assert action(two.leo, review_id)["reply"]["text"] == CLOSED
    assert bookings_of(two.maya) == before


@pytest.mark.ac("AC-014-01", "AC-014-02", "AC-014-03", "AC-014-04", "AC-014-05")
@pytest.mark.parametrize("is_booked_by_leo", [False, True])
def test_booking_that_ended_during_the_review(
    two: TwoSessions, llm: ScriptedLlm, is_booked_by_leo: bool
) -> None:
    review_id = review_of(two.maya, llm, cancellation(booking_id="B101"))
    cancel_elsewhere(two.maya, "B101")
    if is_booked_by_leo:
        slot = reservation(equipment="OSC-01", start_time=dt.time(14))
        two.leo.confirm(review_of(two.leo, llm, slot))
    before = all_rows(two.maya.database)

    result = two.maya.confirm(review_id)

    assert result["reply"] == {
        "kind": "conflict",
        "reason": "no_longer_active",
        "text": NOT_ACTIVE.format("B101"),
        "slot": views.slot("OSC-01", 14),
        "booking_id": "B101",
    }
    assert views.words_in(result, "leo", "B202") == []
    assert two.maya.state().pending_action is None
    assert two.maya.confirm(review_id)["reply"]["text"] == CLOSED
    assert all_rows(two.maya.database) == before


# At the same time

ROUNDS = 25


@pytest.mark.ac("AC-013-09")
@pytest.mark.task("NFR-01", "NFR-02")
def test_two_confirms_at_the_same_time_cancel_one_booking(
    two: TwoSessions, llm: ScriptedLlm
) -> None:
    before = bookings_of(two.maya)
    for _ in range(ROUNDS):
        review_id = review_of(two.maya, llm, cancellation(booking_id="B101"))

        results = together(*[partial(two.maya.confirm, review_id)] * 2)

        replies = [result["reply"] for result in results]
        assert {reply["kind"] for reply in replies} == {"cancelled"}
        assert sorted(reply["repeated"] for reply in replies) == [False, True]
        assert bookings_of(two.maya) == with_cancelled(before, "B101")
        change_rows(two.maya.database, "UPDATE booking SET status = 'Active'")


@pytest.mark.task("NFR-01", "NFR-02")
def test_two_sessions_cancel_one_booking(two: TwoSessions, llm: ScriptedLlm) -> None:
    two.leo.switch("maya")
    before = bookings_of(two.maya)
    for _ in range(ROUNDS):
        reviews = [
            review_of(chat, llm, cancellation(booking_id="B101"))
            for chat in (two.maya, two.leo)
        ]

        results = two.confirm_together(*reviews)

        kinds = [result["reply"]["kind"] for result in results]
        assert sorted(kinds) == ["cancelled", "conflict"]
        assert bookings_of(two.maya) == with_cancelled(before, "B101")
        change_rows(two.maya.database, "UPDATE booking SET status = 'Active'")


@pytest.mark.task("NFR-01", "NFR-02", "BR-13")
def test_cancellation_and_reservation_of_one_slot_at_the_same_time(
    two: TwoSessions, llm: ScriptedLlm
) -> None:
    slot = reservation(equipment="OSC-01", start_time=dt.time(14))
    before = bookings_of(two.maya)
    for _ in range(ROUNDS):
        change_rows(two.maya.database, "DELETE FROM booking WHERE booking_id = 'B101'")
        of_leo = review_of(two.leo, llm, slot)
        insert_booking(two.maya.database, booked_row("B101", "maya", "OSC-01", 14))
        of_maya = review_of(two.maya, llm, cancellation(booking_id="B101"))

        results = two.confirm_together(of_maya, of_leo)

        first, second = [result["reply"]["kind"] for result in results]
        assert first == "cancelled"
        assert second in ("saved", "conflict")
        new = [booked_row("B202", "leo", "OSC-01", 14)] if second == "saved" else []
        assert bookings_of(two.maya) == [*with_cancelled(before, "B101"), *new]
        change_rows(two.maya.database, "DELETE FROM booking WHERE booking_id = 'B202'")


# The circle


@pytest.mark.ac("AC-009-08", "AC-013-05", "AC-006-08")
@pytest.mark.task("BR-13")
def test_reserve_list_cancel_and_reserve_again(
    chat: Chat, llm: ScriptedLlm, member: str
) -> None:
    before = bookings_of(chat)
    slot = reservation(equipment="SIG-01", start_time=dt.time(11))

    def listed() -> list[str]:
        rows = ask(chat, llm, booking_list())["bookings"]
        return [row["booking_id"] for row in rows]

    chat.confirm(review_of(chat, llm, slot))
    assert "B202" in listed()
    chat.confirm(review_of(chat, llm, cancellation(booking_id="B202")))
    assert "B202" not in listed()
    lookup = ask(chat, llm, booking_list(booking_id="B202"))
    assert lookup["text"] == "You have no active booking with ID B202."
    assert ask(chat, llm, availability())["state"] == "free"

    saved = chat.confirm(review_of(chat, llm, slot))["reply"]

    assert saved["booking"] == views.booking("B203", member, "SIG-01", 11)
    assert "B203" in listed()
    assert bookings_of(chat) == sorted(
        [
            *before,
            booked_row("B202", member, "SIG-01", 11, "Cancelled"),
            booked_row("B203", member, "SIG-01", 11),
        ]
    )
