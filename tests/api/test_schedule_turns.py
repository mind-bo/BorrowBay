"""Each result of an operation: its reply, its log entry and the open review."""

import datetime as dt
from typing import Any

import pytest

from borrowbay.domain import BookingId, EquipmentId, Slot
from borrowbay.llm.port import NoOperation, Proposal, SeveralOperations
from borrowbay.session import PendingCancel, PendingReserve
from tests.support import views
from tests.support.app import Chat
from tests.support.llm import ScriptedLlm
from tests.support.proposals import (
    availability,
    booking_list,
    cancellation,
    reservation,
)
from tests.support.schedule import LEO, MAYA, all_rows, at, change_rows, insert_booking

HOURS = "Slots start on the hour, from 08:00 to 17:00 Eastern time."
ONE_HOUR = "Only one-hour slots for tomorrow, January 15, are available."
OTHER_DAY = dt.date(2027, 1, 16)


def row(
    booking_id: str, member: str, equipment: str, hour: int, status: str = "Active"
) -> tuple[str, ...]:
    start, end = f"2027-01-15T{hour:02}:00", f"2027-01-15T{hour + 1:02}:00"
    return booking_id, member, equipment, start, end, status


@pytest.fixture
def bookings(chat: Chat) -> None:
    """More bookings beside B101, B102 (Maya) and B201 (Leo)."""
    insert_booking(chat.database, row("B150", "maya", "CAM-01", 9))
    insert_booking(chat.database, row("B151", "maya", "ELD-01", 12, "Cancelled"))
    insert_booking(chat.database, row("B250", "leo", "ELD-01", 13, "Cancelled"))


CASES = [
    pytest.param(
        availability(equipment="ELD-01", start_time=dt.time(12)),
        views.availability("free", "Free.", "ELD-01", 12),
        "answered: ELD-01 2027-01-15T12:00 free",
        id="free",
    ),
    pytest.param(
        availability(equipment="LOG-01", start_time=dt.time(16)),
        views.availability("occupied", "Occupied.", "LOG-01", 16),
        "answered: LOG-01 2027-01-15T16:00 occupied",
        id="occupied",
    ),
    pytest.param(
        availability(equipment="CAM-01", start_time=dt.time(9)),
        views.availability(
            "own", "Occupied by your booking B150.", "CAM-01", 9, "B150"
        ),
        "answered: CAM-01 2027-01-15T09:00 occupied by own booking B150",
        id="own",
    ),
    pytest.param(
        availability(start_time=dt.time(11, 15)),
        views.text(
            "slot_rule",
            "Slots are one hour long and start on the hour, from 08:00 to 17:00 "
            "Eastern time, for tomorrow, January 15, only.",
        ),
        "refused: not_on_hour",
        id="availability outside the rules",
    ),
    pytest.param(
        reservation(start_time=dt.time(6), duration_minutes=180),
        views.text(
            "refusal",
            f"Not booked. The first slot starts at 08:00 Eastern time. {ONE_HOUR}",
        ),
        "refused: too_early, other_duration",
        id="reservation outside the rules",
    ),
    pytest.param(
        reservation(equipment="LOG-01", start_time=dt.time(16)),
        views.text(
            "refusal",
            f"Occupied. {views.place('LOG-01', 16)} No review opened. Ask for another "
            "time.",
        ),
        "refused: LOG-01 2027-01-15T16:00 occupied",
        id="reservation of an occupied slot",
    ),
    pytest.param(
        reservation(equipment="CAM-01", start_time=dt.time(15)),
        views.text(
            "refusal",
            f"Occupied by your booking B102. {views.place('CAM-01', 15)} No review "
            "opened. Ask for another time.",
        ),
        "refused: CAM-01 2027-01-15T15:00 occupied by own booking B102",
        id="reservation of an own slot",
    ),
    pytest.param(
        availability(start_time=None),
        views.text("question", f"What time? {HOURS}"),
        "asked: start_time missing",
        id="no time",
    ),
    pytest.param(
        reservation(equipment=None),
        views.text("question", "Which instrument?", with_instruments=True),
        "asked: equipment missing",
        id="no instrument",
    ),
    pytest.param(
        reservation(equipment=None, start_time=None),
        views.text(
            "question",
            f"Which instrument and what time? {HOURS}",
            with_instruments=True,
        ),
        "asked: equipment, start_time missing",
        id="no instrument and no time",
    ),
    pytest.param(
        NoOperation(),
        views.text(
            "capabilities",
            "BorrowBay can answer rule questions, check a slot, list your bookings, "
            "reserve a slot and cancel a booking.",
        ),
        "not_run: no matching operation",
        id="no operation",
    ),
    pytest.param(
        SeveralOperations(),
        views.text("one_request", "Nothing was done. Send one request at a time."),
        "not_run: several operations",
        id="several operations",
    ),
    *(
        pytest.param(
            asked,
            views.text(
                "instruments", "BorrowBay has 12 instruments.", with_instruments=True
            ),
            "not_run: unknown instrument",
            id=f"unknown instrument, {asked.type}",
        )
        for asked in (
            availability(equipment="oven"),
            reservation(equipment="oven", start_time=dt.time(7, 30)),
            cancellation(equipment="oven", booking_id="B102"),
        )
    ),
    pytest.param(
        booking_list(equipment="ELD-01"),
        views.bookings(
            "Your active bookings",
            views.booking("B150", "maya", "CAM-01", 9),
            views.booking("B101", "maya", "OSC-01", 14),
            views.booking("B102", "maya", "CAM-01", 15),
        ),
        "answered: 3 active bookings",
        id="list",
    ),
    pytest.param(
        booking_list(booking_id=" b150"),
        views.bookings("Booking B150", views.booking("B150", "maya", "CAM-01", 9)),
        "answered: booking B150",
        id="lookup",
    ),
    *(
        pytest.param(
            booking_list(booking_id=booking_id),
            views.text("no_match", f"You have no booking with ID {booking_id}."),
            "answered: no booking with this ID",
            id=f"lookup of {booking_id}",
        )
        for booking_id in ("B777", "B201", "B250")
    ),
    pytest.param(
        booking_list(booking_id="B151"),
        views.text("no_match", "You have no active booking with ID B151."),
        "answered: booking B151 is not active",
        id="lookup of an own cancelled booking",
    ),
    *(
        pytest.param(
            cancellation(booking_id=booking_id),
            views.text(
                "no_match",
                f"You have no active booking with ID {booking_id}. Give another "
                "booking ID.",
            ),
            "refused: no active booking with this ID",
            id=f"cancel {booking_id}",
        )
        for booking_id in ("B777", "B201", "B250")
    ),
    pytest.param(
        cancellation(booking_id="B151", equipment="OSC-01"),
        views.text(
            "refusal",
            "Already cancelled. Booking B151 is not active. Nothing changed.",
        ),
        "refused: booking B151 already cancelled",
        id="cancel a cancelled booking",
    ),
    *(
        pytest.param(
            asked,
            views.text("no_match", "You have no active booking that matches."),
            "refused: no active booking matches",
            id=f"no match, {name}",
        )
        for name, asked in {
            "own cancelled": cancellation(equipment="ELD-01"),
            "other member": cancellation(equipment="LOG-01", start_time=dt.time(16)),
            "10:30": cancellation(start_time=dt.time(10, 30)),
            "another day": cancellation(equipment="CAM-01", date=OTHER_DAY),
            "ID and another instrument": cancellation(
                booking_id="B102", equipment="OSC-01"
            ),
            "ID and another time": cancellation(
                booking_id="B102", start_time=dt.time(9)
            ),
            "ID and another day": cancellation(booking_id="B102", date=OTHER_DAY),
            "ID and two hours": cancellation(booking_id="B102", duration_minutes=120),
        }.items()
    ),
    pytest.param(
        cancellation(equipment="Thermal camera"),
        views.text("question", "Which one, 09:00 or 15:00?"),
        "asked: which of 2 bookings",
        id="two bookings of one instrument",
    ),
    pytest.param(
        cancellation(),
        views.text(
            "question",
            "Which one: Thermal camera (CAM-01) at 09:00, Oscilloscope (OSC-01) at "
            "14:00 or Thermal camera (CAM-01) at 15:00?",
        ),
        "asked: which of 3 bookings",
        id="three bookings",
    ),
]


@pytest.mark.usefixtures("bookings")
@pytest.mark.ac(
    *("AC-024-01", "AC-024-07", "AC-024-09", "AC-024-13", "AC-024-14"),
)
@pytest.mark.parametrize(("asked", "reply", "decision"), CASES)
def test_operation_without_a_review(
    chat: Chat, llm: ScriptedLlm, asked: Proposal, reply: dict[str, Any], decision: str
) -> None:
    before = all_rows(chat.database)
    llm.will_give(asked)

    result = chat.send("Please help")

    assert result["reply"] == reply
    assert result["turn_id"]
    assert result["session"] == {
        "session_id": chat.session_id,
        "epoch": 1,
        "member_id": "maya",
    }
    (entry,) = chat.entries
    assert entry["decision"] == decision
    assert entry["source_ids"] == entry["affected_record_ids"] == []
    assert chat.state().pending_action is None
    assert chat.state().active_turn_id is None
    assert all_rows(chat.database) == before


def test_empty_list(chat: Chat, llm: ScriptedLlm) -> None:
    change_rows(chat.database, "DELETE FROM booking WHERE member_id = 'maya'")
    llm.will_give(booking_list(), cancellation())

    assert chat.send("What have I booked?")["reply"] == views.text(
        "no_match", "You have no active bookings."
    )
    assert chat.send("Cancel it")["reply"] == views.text(
        "no_match", "You have no active booking that matches."
    )
    assert [entry["decision"] for entry in chat.entries] == [
        "answered: no active bookings",
        "refused: no active booking matches",
    ]


@pytest.mark.task("BR-08")
@pytest.mark.parametrize("extra", [{}, {"date": at(8).date(), "duration_minutes": 60}])
def test_reservation_opens_a_review(
    chat: Chat, llm: ScriptedLlm, extra: dict[str, Any]
) -> None:
    before = all_rows(chat.database)
    llm.will_give(reservation(equipment="eld-01", start_time=dt.time(8), **extra))

    reply = chat.send("Reserve the load at 8")["reply"]

    pending = chat.state().pending_action
    assert pending is not None
    assert reply == {
        "kind": "review",
        "pending_action_id": pending.pending_action_id,
        "action_type": "Reserve",
        "member_name": "Maya",
        "slot": views.slot("ELD-01", 8),
        "booking_id": None,
        "closed_by_message_text": "You sent a new message. Nothing was booked.",
    }
    assert pending == PendingReserve(
        pending.pending_action_id, MAYA, Slot(EquipmentId("ELD-01"), at(8))
    )
    assert [entry["decision"] for entry in chat.entries] == [
        "review_opened: reserve ELD-01 2027-01-15T08:00"
    ]
    assert all_rows(chat.database) == before


@pytest.mark.usefixtures("bookings")
@pytest.mark.task("BR-08", "BR-30")
@pytest.mark.parametrize(
    ("asked", "booking_id", "equipment", "hour"),
    [
        (cancellation(booking_id="b101 "), "B101", "OSC-01", 14),
        (
            cancellation(
                booking_id="B150",
                equipment="CAM-01",
                start_time=dt.time(9),
                date=at(9).date(),
                duration_minutes=60,
            ),
            *("B150", "CAM-01", 9),
        ),
        (cancellation(equipment="oscilloscope"), "B101", "OSC-01", 14),
        (cancellation(start_time=dt.time(15)), "B102", "CAM-01", 15),
        (
            cancellation(equipment="CAM-01", start_time=dt.time(9)),
            *("B150", "CAM-01", 9),
        ),
    ],
)
def test_cancellation_opens_a_review(
    chat: Chat,
    llm: ScriptedLlm,
    asked: Proposal,
    booking_id: str,
    equipment: str,
    hour: int,
) -> None:
    before = all_rows(chat.database)
    llm.will_give(asked)

    reply = chat.send("Cancel it")["reply"]

    pending = chat.state().pending_action
    assert pending is not None
    assert reply == {
        "kind": "review",
        "pending_action_id": pending.pending_action_id,
        "action_type": "Cancel",
        "member_name": "Maya",
        "slot": views.slot(equipment, hour),
        "booking_id": booking_id,
        "closed_by_message_text": f"You sent a new message. Booking {booking_id} is "
        "still active.",
    }
    assert pending == PendingCancel(
        pending.pending_action_id, MAYA, BookingId(booking_id)
    )
    assert [entry["decision"] for entry in chat.entries] == [
        f"review_opened: cancel {booking_id}"
    ]
    assert all_rows(chat.database) == before


@pytest.mark.task("BR-06", "BR-07")
def test_leo_sees_his_own_bookings_only(chat: Chat, llm: ScriptedLlm) -> None:
    chat.state().member_id = LEO
    llm.will_give(
        booking_list(),
        availability(equipment="OSC-01", start_time=dt.time(14)),
        availability(equipment="LOG-01", start_time=dt.time(16)),
        cancellation(booking_id="B101"),
        cancellation(),
    )

    replies = [chat.send("Please help")["reply"] for _ in range(5)]

    assert replies[0] == views.bookings(
        "Your active bookings", views.booking("B201", "leo", "LOG-01", 16)
    )
    assert replies[1] == views.availability("occupied", "Occupied.", "OSC-01", 14)
    assert replies[2]["booking_id"] == "B201"
    assert replies[3]["purpose"] == "no_match"
    assert (replies[4]["member_name"], replies[4]["booking_id"]) == ("Leo", "B201")
    for entry in chat.entries:
        assert "Maya" not in str(entry)
        assert "B101" not in entry["decision"]
