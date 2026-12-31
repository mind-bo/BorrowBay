import datetime as dt
from collections.abc import Sequence
from pathlib import Path

import pytest

from borrowbay import texts
from borrowbay.domain import (
    Booking,
    BookingId,
    BookingStatus,
    EquipmentId,
    Field,
    Instrument,
    MemberId,
    Slot,
)
from borrowbay.slot_rules import SlotRule

DAY = dt.date(2028, 3, 1)
ANVIL = Instrument(EquipmentId("ANV-01"), "Steam anvil")
KILN = Instrument(EquipmentId("KLN-07"), "Glass kiln")

HOURS = "Slots start on the hour, from 08:00 to 17:00 Eastern time."
EARLY = "The first slot starts at 08:00 Eastern time."
LATE = "The last slot starts at 17:00 Eastern time."
ONE_HOUR = "Only one-hour slots for tomorrow, March 1, are available."
ON_KILN = "Glass kiln (KLN-07), March 1, from 09:00 to 10:00 Eastern time."


def booking(hour: int, instrument: Instrument = KILN) -> Booking:
    slot = Slot(instrument.equipment_id, dt.datetime(2028, 3, 1, hour))
    return Booking(BookingId("B31"), MemberId("leo"), slot, BookingStatus.ACTIVE)


@pytest.mark.ac("AC-008-02", "AC-008-03", "AC-008-05", "AC-008-06")
@pytest.mark.task("BR-37")
@pytest.mark.parametrize(
    ("rules", "reasons"),
    [
        (("not_on_hour",), [HOURS]),
        (("too_early",), [EARLY]),
        (("too_late",), [LATE]),
        (("other_day",), [ONE_HOUR]),
        (("other_duration",), [ONE_HOUR]),
        (("not_on_hour", "too_early"), [HOURS]),
        (("not_on_hour", "too_late"), [HOURS]),
        (("other_day", "other_duration"), [ONE_HOUR]),
        (("not_on_hour", "other_day"), [HOURS, ONE_HOUR]),
        (("not_on_hour", "other_duration"), [HOURS, ONE_HOUR]),
        (("too_early", "other_day"), [EARLY, ONE_HOUR]),
        (("too_early", "other_duration"), [EARLY, ONE_HOUR]),
        (("too_late", "other_day"), [LATE, ONE_HOUR]),
        (("too_late", "other_duration"), [LATE, ONE_HOUR]),
        (("not_on_hour", "too_early", "other_day"), [HOURS, ONE_HOUR]),
        (("not_on_hour", "too_early", "other_duration"), [HOURS, ONE_HOUR]),
        (("not_on_hour", "too_late", "other_day"), [HOURS, ONE_HOUR]),
        (("not_on_hour", "too_late", "other_duration"), [HOURS, ONE_HOUR]),
        (("not_on_hour", "other_day", "other_duration"), [HOURS, ONE_HOUR]),
        (("too_early", "other_day", "other_duration"), [EARLY, ONE_HOUR]),
        (("too_late", "other_day", "other_duration"), [LATE, ONE_HOUR]),
        (
            ("not_on_hour", "too_early", "other_day", "other_duration"),
            [HOURS, ONE_HOUR],
        ),
        (
            ("not_on_hour", "too_late", "other_day", "other_duration"),
            [HOURS, ONE_HOUR],
        ),
    ],
)
def test_each_reason_stands_one_time(rules: Sequence[str], reasons: list[str]) -> None:
    broken = tuple(SlotRule(rule) for rule in rules)

    assert texts.not_booked(broken, DAY) == " ".join(["Not booked.", *reasons])


@pytest.mark.ac("AC-004-09")
def test_availability_outside_the_rules() -> None:
    assert texts.slot_rules(DAY) == (
        "Slots are one hour long and start on the hour, from 08:00 to 17:00 Eastern "
        "time, for tomorrow, March 1, only."
    )


@pytest.mark.ac("AC-016-07", "AC-016-08", "AC-016-09")
@pytest.mark.parametrize(
    ("missing", "text"),
    [
        ((Field.START_TIME,), f"What time? {HOURS}"),
        ((Field.EQUIPMENT,), "Which instrument?"),
        (
            (Field.EQUIPMENT, Field.START_TIME),
            f"Which instrument and what time? {HOURS}",
        ),
    ],
)
def test_question_for_a_missing_detail(missing: tuple[Field, ...], text: str) -> None:
    assert texts.question_for(missing) == text


@pytest.mark.ac("AC-012-09")
@pytest.mark.parametrize(
    ("bookings", "text"),
    [
        ([booking(9), booking(13)], "Which one, 09:00 or 13:00?"),
        (
            [booking(9), booking(13), booking(17)],
            "Which one, 09:00, 13:00 or 17:00?",
        ),
        (
            [booking(9), booking(13, ANVIL)],
            "Which one: Glass kiln (KLN-07) at 09:00 or Steam anvil (ANV-01) at 13:00?",
        ),
        (
            [booking(9), booking(13, ANVIL), booking(14)],
            "Which one: Glass kiln (KLN-07) at 09:00, Steam anvil (ANV-01) at 13:00 "
            "or Glass kiln (KLN-07) at 14:00?",
        ),
    ],
)
def test_question_which_booking(bookings: list[Booking], text: str) -> None:
    names = {item.equipment_id: item for item in (ANVIL, KILN)}
    choices = [
        (names[item.slot.equipment_id], item.slot.start_at.time()) for item in bookings
    ]

    assert texts.which_one(choices) == text


@pytest.mark.parametrize(
    ("actual", "text"),
    [
        (texts.free_slot(KILN, booking(9).slot), f"Free. {ON_KILN}"),
        (texts.occupied_slot(KILN, booking(9).slot), f"Occupied. {ON_KILN}"),
        (
            texts.own_slot(KILN, booking(9)),
            f"Occupied by your booking B31. {ON_KILN}",
        ),
        (texts.number_of_instruments(12), "BorrowBay has 12 instruments."),
        (
            texts.CAPABILITIES,
            "BorrowBay can answer rule questions, check a slot, list your bookings, "
            "reserve a slot and cancel a booking.",
        ),
        (texts.ONE_REQUEST, "Nothing was done. Send one request at a time."),
        (texts.no_booking("B31"), "You have no booking with ID B31."),
        (texts.no_active_booking("B31"), "You have no active booking with ID B31."),
        (
            texts.nothing_to_cancel("B31"),
            "You have no active booking with ID B31. Give another booking ID.",
        ),
        (texts.NO_MATCH, "You have no active booking that matches."),
        (texts.NO_BOOKINGS, "You have no active bookings."),
        (
            texts.already_cancelled("B31"),
            "Already cancelled. Booking B31 is not active. Nothing changed.",
        ),
        (texts.NO_REVIEW, "No review opened. Ask for another time."),
        (
            texts.RESERVATION_CLOSED_BY_MESSAGE,
            "You sent a new message. Nothing was booked.",
        ),
        (
            texts.cancellation_closed_by_message("B31"),
            "You sent a new message. Booking B31 is still active.",
        ),
        (texts.REST_NOT_FOUND, "The rest is not in the lab documents."),
        (
            texts.booked("Leo", booking(9).slot),
            "Booked for Leo on March 1.",
        ),
        (
            texts.ALREADY_BOOKED,
            "Already booked. You confirmed this before. No second booking was made.",
        ),
        (
            texts.saved_and_cancelled("B31"),
            "Booking B31 was saved and is cancelled now.",
        ),
        (
            texts.cancelled(KILN, booking(9), slot_is_free=True),
            f"Booking B31 cancelled. {ON_KILN} The slot is free again. Your other "
            "bookings did not change.",
        ),
        (
            texts.cancelled(KILN, booking(9), slot_is_free=False),
            f"Booking B31 cancelled. {ON_KILN} Your other bookings did not change.",
        ),
        (
            texts.cancelled_without_slot("B31"),
            "Booking B31 cancelled. Your other bookings did not change.",
        ),
        (
            texts.slot_taken(KILN, booking(9).slot),
            f"Not booked. This slot was taken before you confirmed: {ON_KILN} "
            "Nothing changed. Ask for another time.",
        ),
        (
            texts.no_longer_active("B31"),
            "Booking B31 is not active. Booking B31 was no longer active when you "
            "confirmed. Nothing changed. Ask \N{LEFT DOUBLE QUOTATION MARK}What have "
            "I booked?\N{RIGHT DOUBLE QUOTATION MARK} to see your active bookings.",
        ),
        (
            texts.back_on_reservation(KILN, booking(9).slot),
            f"Review closed. You selected Back. Nothing was booked. {ON_KILN}",
        ),
        (
            texts.back_on_cancellation("B31"),
            "Review closed. You selected Back. Booking B31 is still active.",
        ),
        (texts.REVIEW_CLOSED, "This review is closed. This action changed nothing."),
        (
            texts.now_member("Leo"),
            "You are now Leo. The chat and any open review were cleared.",
        ),
        (
            texts.DEMO_RESET,
            "Demo reset. The three starting bookings are active again.",
        ),
        (texts.NOT_READ_TITLE, "Schedule not available"),
        (
            texts.NOT_READ,
            "BorrowBay could not read the schedule. Your bookings did not change.",
        ),
        (texts.NOT_SAVED_TITLE, "Change not saved"),
        (
            texts.NOT_SAVED,
            "BorrowBay could not save the change. Nothing changed. The review is "
            "still open.",
        ),
        (texts.NOT_RESET_TITLE, "Demo not reset"),
        (texts.NOT_RESET, "BorrowBay could not reset the demo. Nothing changed."),
    ],
)
def test_text(actual: str, text: str) -> None:
    assert actual == text


@pytest.mark.task("ENB-06")
def test_no_text_says_that_a_reply_is_not_available() -> None:
    source = Path(texts.__file__).parent
    files = [path for path in source.rglob("*") if path.suffix in {".py", ".js"}]

    assert source / "web" / "app.js" in files
    assert [
        path.name
        for path in files
        if "Not available in this version" in path.read_text("utf-8")
    ] == []
