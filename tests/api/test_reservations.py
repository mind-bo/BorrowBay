"""Reservations by the HTTP interface, as Maya and as Leo (US-007 to US-011)."""

import datetime as dt
from collections.abc import Callable
from typing import Any

import pytest

from borrowbay.domain import Field
from borrowbay.llm.port import NoOperation, Proposal
from tests.support import views
from tests.support.app import Chat, ask, bookings_of, review_of
from tests.support.client import TwoSessions
from tests.support.faults import Faults, read_fails, write_fails_at
from tests.support.llm import ScriptedLlm
from tests.support.proposals import availability, booking_list, reservation
from tests.support.schedule import all_rows, booked_row, change_rows, insert_booking

HOURS = "Slots start on the hour, from 08:00 to 17:00 Eastern time."
EARLY = "The first slot starts at 08:00 Eastern time."
LATE = "The last slot starts at 17:00 Eastern time."
ONE_HOUR = "Only one-hour slots for tomorrow, January 15, are available."
CLOSED = "This review is closed. This action changed nothing."
TODAY = dt.date(2027, 1, 14)
OTHER_DAY = dt.date(2027, 1, 16)


@pytest.fixture
def chat(two: TwoSessions, member: str) -> Chat:
    return two.maya if member == "maya" else two.leo


def reserve(equipment: str, hour: int | None, minute: int = 0, **more: Any) -> Proposal:
    start = None if hour is None else dt.time(hour, minute)
    return reservation(equipment=equipment, start_time=start, **more)


def open_review(chat: Chat, llm: ScriptedLlm, equipment: str, hour: int) -> str:
    return review_of(chat, llm, reserve(equipment, hour))


# The review


@pytest.mark.ac("AC-007-02", "AC-007-03", "AC-007-04", "AC-007-07")
@pytest.mark.parametrize("equipment", views.NAMES)
def test_review_shows_the_change_and_saves_nothing(
    chat: Chat, llm: ScriptedLlm, member: str, equipment: str
) -> None:
    before = all_rows(chat.database)

    reply = ask(chat, llm, reserve(equipment, 10))

    assert reply.pop("pending_action_id")
    assert reply == {
        "kind": "review",
        "action_type": "Reserve",
        "member_name": member.capitalize(),
        "slot": views.slot(equipment, 10),
        "booking_id": None,
        "closed_by_message_text": "You sent a new message. Nothing was booked.",
    }
    assert all_rows(chat.database) == before


@pytest.mark.ac("AC-007-05", "AC-008-04")
@pytest.mark.parametrize("hour", [8, 13, 15, 17])
def test_only_the_requested_instrument_and_hour_count(
    chat: Chat, llm: ScriptedLlm, hour: int
) -> None:
    reply = ask(chat, llm, reserve("OSC-01", hour))

    assert (reply["kind"], reply["slot"]) == ("review", views.slot("OSC-01", hour))


@pytest.mark.ac("AC-007-08", "AC-007-09")
@pytest.mark.task("BR-08")
def test_review_does_not_hold_the_slot(two: TwoSessions, llm: ScriptedLlm) -> None:
    before = bookings_of(two.maya)
    open_review(two.maya, llm, "ENV-01", 12)
    of_leo = open_review(two.leo, llm, "ENV-01", 12)
    assert two.leo.back(of_leo)["reply"]["reason"] == "back"

    free = ask(two.leo, llm, availability(equipment="ENV-01", start_time=dt.time(12)))

    assert free == views.availability("free", "Free.", "ENV-01", 12)
    two.leo.confirm(open_review(two.leo, llm, "ENV-01", 12))
    assert bookings_of(two.maya) == [*before, booked_row("B202", "leo", "ENV-01", 12)]


# Refusals

NO_TIME = frozenset({Field.START_TIME})
NO_EQUIPMENT = frozenset({Field.EQUIPMENT})


@pytest.mark.ac(
    *("AC-008-02", "AC-008-03", "AC-008-05", "AC-008-06", "AC-008-10"),
    *("AC-008-11", "AC-008-13", "AC-008-14"),
)
@pytest.mark.task("BR-37", "BR-46")
@pytest.mark.parametrize(
    ("asked", "reasons"),
    [
        (reserve("OSC-01", 10, 30), [HOURS]),
        (reserve("OSC-01", 7), [EARLY]),
        (reserve("OSC-01", 18), [LATE]),
        (reserve("OSC-01", 9, date=TODAY), [ONE_HOUR]),
        (reserve("OSC-01", 9, date=OTHER_DAY), [ONE_HOUR]),
        (reserve("OSC-01", 10, duration_minutes=120), [ONE_HOUR]),
        # Two reasons
        (reserve("OSC-01", 7, 30), [HOURS]),
        (reserve("OSC-01", 18, 30), [HOURS]),
        (reserve("OSC-01", 10, 30, date=OTHER_DAY), [HOURS, ONE_HOUR]),
        (reserve("OSC-01", 10, 30, duration_minutes=120), [HOURS, ONE_HOUR]),
        (reserve("OSC-01", 7, date=OTHER_DAY), [EARLY, ONE_HOUR]),
        (reserve("OSC-01", 7, duration_minutes=30), [EARLY, ONE_HOUR]),
        (reserve("OSC-01", 18, date=TODAY), [LATE, ONE_HOUR]),
        (reserve("OSC-01", 18, duration_minutes=120), [LATE, ONE_HOUR]),
        (reserve("OSC-01", 10, date=OTHER_DAY, duration_minutes=120), [ONE_HOUR]),
        # Before a question for a missing detail
        (
            reserve("OSC-01", None, duration_minutes=120, missing=NO_TIME),
            [ONE_HOUR],
        ),
        (reserve("OSC-01", None, date=OTHER_DAY, missing=NO_TIME), [ONE_HOUR]),
        (
            reservation(
                equipment=None, start_time=dt.time(10, 30), missing=NO_EQUIPMENT
            ),
            [HOURS],
        ),
        (
            reservation(
                equipment=None,
                start_time=None,
                date=OTHER_DAY,
                missing=NO_TIME | NO_EQUIPMENT,
            ),
            [ONE_HOUR],
        ),
    ],
)
def test_request_outside_the_rules_gets_each_reason(
    chat: Chat, llm: ScriptedLlm, asked: Proposal, reasons: list[str]
) -> None:
    before = all_rows(chat.database)

    reply = ask(chat, llm, asked)

    assert reply == views.text("refusal", " ".join(["Not booked.", *reasons]))
    assert chat.state().pending_action is None
    assert all_rows(chat.database) == before


@pytest.mark.ac("AC-008-07", "AC-008-08", "AC-008-10")
@pytest.mark.task("BR-07", "NFR-03")
@pytest.mark.parametrize(
    ("equipment", "hour", "owner", "booking_id"),
    [
        ("OSC-01", 14, "maya", "B101"),
        ("CAM-01", 15, "maya", "B102"),
        ("LOG-01", 16, "leo", "B201"),
    ],
)
def test_occupied_slot_is_refused(
    chat: Chat,
    llm: ScriptedLlm,
    member: str,
    equipment: str,
    hour: int,
    owner: str,
    booking_id: str,
) -> None:
    before = all_rows(chat.database)

    reply = ask(chat, llm, reserve(equipment, hour))

    is_own = owner == member
    lead = f"Occupied by your booking {booking_id}." if is_own else "Occupied."
    assert reply == views.text(
        "refusal",
        f"{lead} {views.place(equipment, hour)} No review opened. Ask for another "
        "time.",
    )
    if not is_own:
        assert views.words_in(reply, owner) == []
    assert chat.state().pending_action is None
    assert all_rows(chat.database) == before


@pytest.mark.ac("AC-008-12")
@pytest.mark.task("BR-34")
def test_reservation_without_a_readable_schedule(
    chat: Chat, llm: ScriptedLlm, faults: Faults
) -> None:
    faults.read = read_fails

    assert ask(chat, llm, reserve("LOG-01", 10)) == views.NOT_READ
    assert chat.state().pending_action is None

    faults.end()
    llm.will_give(reserve("LOG-01", 10))
    assert chat.retry()["reply"]["slot"] == views.slot("LOG-01", 10)


# The schedule is read again for each request


@pytest.mark.ac("AC-004-07", "AC-008-09")
def test_slot_that_was_booked_since_the_last_answer(
    two: TwoSessions, llm: ScriptedLlm
) -> None:
    check = availability(equipment="LOG-01", start_time=dt.time(10))
    assert ask(two.maya, llm, check)["state"] == "free"
    two.leo.confirm(open_review(two.leo, llm, "LOG-01", 10))

    again = ask(two.maya, llm, check)
    refused = ask(two.maya, llm, reserve("LOG-01", 10))

    assert again == views.availability("occupied", "Occupied.", "LOG-01", 10)
    assert refused == views.text(
        "refusal",
        f"Occupied. {views.place('LOG-01', 10)} No review opened. Ask for another "
        "time.",
    )
    assert two.maya.state().pending_action is None


@pytest.mark.ac("AC-005-05", "AC-005-08", "AC-005-11", "AC-006-06")
@pytest.mark.parametrize(
    ("equipment", "hour", "order"),
    [
        ("CAM-01", 10, ["B202", "B101", "B102"]),
        ("LOG-01", 14, ["B202", "B101", "B102"]),
        ("SPA-01", 14, ["B101", "B202", "B102"]),
        ("ELD-01", 17, ["B101", "B102", "B202"]),
    ],
)
def test_list_and_lookup_have_the_new_booking(
    two: TwoSessions, llm: ScriptedLlm, equipment: str, hour: int, order: list[str]
) -> None:
    old = ask(two.maya, llm, booking_list())["bookings"]
    assert [item["booking_id"] for item in old] == ["B101", "B102"]
    assert ask(two.maya, llm, booking_list(booking_id="B202"))["kind"] == "text"

    two.maya.confirm(open_review(two.maya, llm, equipment, hour))

    listed = ask(two.maya, llm, booking_list())["bookings"]
    assert [item["booking_id"] for item in listed] == order
    new = views.booking("B202", "maya", equipment, hour)
    assert listed[order.index("B202")] == new
    assert ask(two.maya, llm, booking_list(booking_id="B202")) == views.bookings(
        "Booking B202", new
    )


# Confirm


@pytest.mark.ac(
    *("AC-009-01", "AC-009-02", "AC-009-03", "AC-009-04"),
    *("AC-009-06", "AC-009-07"),
)
def test_confirm_saves_exactly_the_change_of_the_review(
    chat: Chat, llm: ScriptedLlm, member: str
) -> None:
    before = all_rows(chat.database)
    review_id = open_review(chat, llm, "PSU-01", 17)
    assert all_rows(chat.database) == before

    saved = chat.confirm(review_id)["reply"]

    after = all_rows(chat.database)
    new = booked_row("B202", member, "PSU-01", 17)
    assert after == before | {"booking": [*before["booking"], new]}
    booking = views.booking("B202", member, "PSU-01", 17)
    text = f"Booked for {member.capitalize()} on January 15."
    assert (saved["text"], saved["booking"]) == (text, booking)

    repeated = chat.confirm(review_id)["reply"]

    assert repeated["booking"] == booking
    assert repeated["text"].startswith(f"{text} Already booked. ")
    assert all_rows(chat.database) == after


@pytest.mark.ac("AC-009-09", "AC-009-10")
@pytest.mark.task("BR-34")
@pytest.mark.parametrize("step", ["BEGIN", "INSERT", "COMMIT"])
def test_reservation_that_is_not_saved_can_be_confirmed_again(
    chat: Chat, llm: ScriptedLlm, faults: Faults, member: str, step: str
) -> None:
    before = bookings_of(chat)
    review_id = open_review(chat, llm, "CAM-01", 10)
    faults.write = write_fails_at(chat.database, step)

    for _ in range(2):
        assert chat.confirm(review_id)["reply"] == views.error(
            "Change not saved",
            "BorrowBay could not save the change. Nothing changed. The review is "
            "still open.",
            "confirm",
            review_open=True,
        )
        assert bookings_of(chat) == before

    faults.end()
    saved = chat.confirm(review_id)["reply"]
    assert saved["booking"] == views.booking("B202", member, "CAM-01", 10)
    assert bookings_of(chat) == [*before, booked_row("B202", member, "CAM-01", 10)]


@pytest.mark.ac("AC-009-11")
def test_earlier_confirmed_review_is_closed(
    chat: Chat, llm: ScriptedLlm, member: str
) -> None:
    before = bookings_of(chat)
    first = open_review(chat, llm, "CAM-01", 10)
    chat.confirm(first)
    chat.confirm(open_review(chat, llm, "LOG-01", 11))

    assert chat.confirm(first)["reply"]["text"] == CLOSED
    assert bookings_of(chat) == [
        *before,
        booked_row("B202", member, "CAM-01", 10),
        booked_row("B203", member, "LOG-01", 11),
    ]


# Conflicts, Back and closed reviews


@pytest.mark.ac("AC-010-01", "AC-010-02", "AC-010-03", "AC-010-06")
@pytest.mark.parametrize("first", ["maya", "leo"])
def test_slot_that_the_other_member_booked_during_the_review(
    two: TwoSessions, llm: ScriptedLlm, first: str
) -> None:
    before = bookings_of(two.maya)
    winner, loser = (two.maya, two.leo) if first == "maya" else (two.leo, two.maya)
    late = open_review(loser, llm, "DMM-01", 9)
    winner.confirm(open_review(winner, llm, "DMM-01", 9))

    result = loser.confirm(late)

    reply = result["reply"]
    assert (reply["kind"], reply["reason"]) == ("conflict", "slot_taken")
    assert reply["text"] == (
        "Not booked. This slot was taken before you confirmed: "
        f"{views.place('DMM-01', 9)} Nothing changed. Ask for another time."
    )
    assert views.words_in(result, first, "B202") == []
    assert bookings_of(two.maya) == [*before, booked_row("B202", first, "DMM-01", 9)]

    change_rows(two.maya.database, "DELETE FROM booking WHERE booking_id = 'B202'")
    assert loser.confirm(late)["reply"]["text"] == CLOSED
    assert bookings_of(two.maya) == before


@pytest.mark.ac("AC-011-01", "AC-011-02", "AC-011-03", "AC-011-04")
def test_back_saves_nothing(chat: Chat, llm: ScriptedLlm) -> None:
    before = all_rows(chat.database)
    review_id = open_review(chat, llm, "SMU-01", 8)

    assert chat.back(review_id)["reply"]["text"] == (
        "Review closed. You selected Back. Nothing was booked. "
        f"{views.place('SMU-01', 8)}"
    )
    assert chat.confirm(review_id)["reply"]["text"] == CLOSED
    assert chat.back(review_id)["reply"]["text"] == CLOSED
    assert all_rows(chat.database) == before


@pytest.mark.task("BR-08", "BR-36")
@pytest.mark.parametrize(
    "asked",
    [
        pytest.param(NoOperation(), id="typed confirm"),
        pytest.param(booking_list(), id="list"),
        pytest.param(reserve("VNA-01", 12), id="another review"),
    ],
)
def test_message_ends_the_review_and_confirms_nothing(
    chat: Chat, llm: ScriptedLlm, asked: Proposal
) -> None:
    before = bookings_of(chat)
    review_id = open_review(chat, llm, "SMU-01", 8)
    llm.will_give(asked)

    chat.send("Confirm")

    assert bookings_of(chat) == before
    assert chat.confirm(review_id)["reply"]["text"] == CLOSED
    assert bookings_of(chat) == before


@pytest.mark.task("BR-36")
@pytest.mark.parametrize("action", [Chat.confirm, Chat.back])
def test_review_of_the_other_member_cannot_be_decided(
    two: TwoSessions, llm: ScriptedLlm, action: Callable[[Chat, str], Any]
) -> None:
    before = bookings_of(two.maya)
    of_maya = open_review(two.maya, llm, "SMU-01", 8)

    assert action(two.leo, of_maya)["reply"]["text"] == CLOSED
    assert bookings_of(two.maya) == before

    two.maya.confirm(of_maya)
    assert bookings_of(two.maya) == [*before, booked_row("B202", "maya", "SMU-01", 8)]


@pytest.mark.ac("AC-010-01", "AC-010-02")
def test_own_booking_of_the_slot_is_a_conflict_too(
    chat: Chat, llm: ScriptedLlm, member: str
) -> None:
    review_id = open_review(chat, llm, "LCR-01", 13)
    insert_booking(chat.database, booked_row("B500", member, "LCR-01", 13))
    before = bookings_of(chat)

    assert chat.confirm(review_id)["reply"]["reason"] == "slot_taken"
    assert bookings_of(chat) == before
