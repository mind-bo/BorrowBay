"""All texts of the application (C-12)."""

import datetime as dt
import re
from collections.abc import Sequence

from borrowbay.domain import Booking, Field, Instrument, Slot
from borrowbay.slot_rules import SlotRule

NO_REPLY_TITLE = "No reply"
NO_REPLY = "BorrowBay could not reach the assistant. Your bookings did not change."
NOT_USABLE_TITLE = "Reply not usable"
NOT_USABLE = (
    "BorrowBay could not read the assistant\N{RIGHT SINGLE QUOTATION MARK}s reply. "
    "Your bookings did not change."
)
NOT_READ_TITLE = "Schedule not available"
NOT_READ = "BorrowBay could not read the schedule. Your bookings did not change."
NOT_SAVED_TITLE = "Change not saved"
NOT_SAVED = (
    "BorrowBay could not save the change. Nothing changed. The review is still open."
)
NOT_RESET_TITLE = "Demo not reset"
NOT_RESET = "BorrowBay could not reset the demo. Nothing changed."

NOT_FOUND = "I couldn\N{RIGHT SINGLE QUOTATION MARK}t find that in the lab documents."
REST_NOT_FOUND = "The rest is not in the lab documents."
REST_NOT_CONFIRMED = (
    "I couldn\N{RIGHT SINGLE QUOTATION MARK}t confirm the rest in the lab documents."
)

CAPABILITIES = (
    "BorrowBay can answer rule questions, check a slot, list your bookings, "
    "reserve a slot and cancel a booking."
)
ONE_REQUEST = "Nothing was done. Send one request at a time."
NO_REVIEW = "No review opened. Ask for another time."
NO_BOOKINGS = "You have no active bookings."
NO_MATCH = "You have no active booking that matches."
RESERVATION_CLOSED_BY_MESSAGE = "You sent a new message. Nothing was booked."
REVIEW_CLOSED = "This review is closed. This action changed nothing."
ALREADY_BOOKED = (
    "Already booked. You confirmed this before. No second booking was made."
)
SESSION_ENDED = "This chat ended, because BorrowBay restarted or the demo was reset."
DEMO_RESET = "Demo reset. The three starting bookings are active again."

EACH_SLOT = (
    "Each slot is one hour and starts on the hour, from 08:00 to 17:00 Eastern time."
)
EXAMPLES = (
    "Where do I collect the thermal camera?",
    "Is the oscilloscope free tomorrow at 9?",
    "What have I booked?",
)

_HOURS = "Slots start on the hour, from 08:00 to 17:00 Eastern time."


def is_not_found(text: str) -> bool:
    """If the text is the fixed sentence, apart from what C-02 ignores."""
    return _normalised(text) == _normalised(NOT_FOUND)


def _normalised(text: str) -> str:
    one_apostrophe = re.sub("[\u2018\u2019\u02bc`\u00b4]", "'", text)
    return " ".join(one_apostrophe.casefold().split()).rstrip(" .")


def _date(day: dt.date) -> str:
    return f"{day:%B} {day.day}"


def _named(instrument: Instrument) -> str:
    return f"{instrument.name} ({instrument.equipment_id})"


def _place(instrument: Instrument, slot: Slot) -> str:
    return (
        f"{_named(instrument)}, {_date(slot.start_at)}, "
        f"from {slot.start_at:%H:%M} to {slot.end_at:%H:%M} Eastern time."
    )


# Slots


def free_slot(instrument: Instrument, slot: Slot) -> str:
    return f"Free. {_place(instrument, slot)}"


def occupied_slot(instrument: Instrument, slot: Slot) -> str:
    return f"Occupied. {_place(instrument, slot)}"


def own_slot(instrument: Instrument, booking: Booking) -> str:
    place = _place(instrument, booking.slot)
    return f"Occupied by your booking {booking.booking_id}. {place}"


def slot_rules(booking_day: dt.date) -> str:
    return (
        "Slots are one hour long and start on the hour, from 08:00 to 17:00 Eastern "
        f"time, for tomorrow, {_date(booking_day)}, only."
    )


def not_booked(rules: Sequence[SlotRule], booking_day: dt.date) -> str:
    one_hour = f"Only one-hour slots for tomorrow, {_date(booking_day)}, are available."
    reasons = {
        SlotRule.NOT_ON_HOUR: _HOURS,
        SlotRule.TOO_EARLY: "The first slot starts at 08:00 Eastern time.",
        SlotRule.TOO_LATE: "The last slot starts at 17:00 Eastern time.",
        SlotRule.OTHER_DAY: one_hour,
        SlotRule.OTHER_DURATION: one_hour,
    }
    if SlotRule.NOT_ON_HOUR in rules:  # its text already gives the hours
        reasons[SlotRule.TOO_EARLY] = reasons[SlotRule.TOO_LATE] = _HOURS
    each_once = dict.fromkeys(reasons[rule] for rule in rules)
    return " ".join(["Not booked.", *each_once])


# Questions


def question_for(missing: Sequence[Field]) -> str:
    if Field.EQUIPMENT not in missing:
        return f"What time? {_HOURS}"
    if Field.START_TIME not in missing:
        return "Which instrument?"
    return f"Which instrument and what time? {_HOURS}"


def number_of_instruments(number: int) -> str:
    return f"BorrowBay has {number} instruments."


def which_one(choices: Sequence[tuple[Instrument, dt.time]]) -> str:
    """Ask for one of two or more bookings."""
    if len({instrument for instrument, _ in choices}) == 1:
        return f"Which one, {_either([f'{start:%H:%M}' for _, start in choices])}?"
    named = [f"{_named(instrument)} at {start:%H:%M}" for instrument, start in choices]
    return f"Which one: {_either(named)}?"


def _either(options: Sequence[str]) -> str:
    return f"{', '.join(options[:-1])} or {options[-1]}"


# Bookings

LIST_TITLE = "Your active bookings, Eastern time"


def lookup_title(booking_id: str) -> str:
    return f"Booking {booking_id}, Eastern time"


def no_booking(booking_id: str) -> str:
    return f"You have no booking with ID {booking_id}."


def no_active_booking(booking_id: str) -> str:
    return f"You have no active booking with ID {booking_id}."


def nothing_to_cancel(booking_id: str) -> str:
    return f"{no_active_booking(booking_id)} Give another booking ID."


def already_cancelled(booking_id: str) -> str:
    return f"Already cancelled. Booking {booking_id} is not active. Nothing changed."


def booked(member_name: str, slot: Slot) -> str:
    return f"Booked for {member_name} on {_date(slot.start_at)}."


def saved_and_cancelled(booking_id: str) -> str:
    return f"Booking {booking_id} was saved and is cancelled now."


def cancelled(instrument: Instrument, booking: Booking, *, slot_is_free: bool) -> str:
    free = "The slot is free again. " if slot_is_free else ""
    return (
        f"Booking {booking.booking_id} cancelled. {_place(instrument, booking.slot)} "
        f"{free}Your other bookings did not change."
    )


def cancelled_without_slot(booking_id: str) -> str:
    return f"Booking {booking_id} cancelled. Your other bookings did not change."


# Reviews


def cancellation_closed_by_message(booking_id: str) -> str:
    return f"You sent a new message. Booking {booking_id} is still active."


def slot_taken(instrument: Instrument, slot: Slot) -> str:
    return (
        "Not booked. This slot was taken before you confirmed: "
        f"{_place(instrument, slot)} Nothing changed. Ask for another time."
    )


def no_longer_active(booking_id: str) -> str:
    return (
        f"Booking {booking_id} is not active. Booking {booking_id} was no longer "
        "active when you confirmed. Nothing changed. Ask "
        "\N{LEFT DOUBLE QUOTATION MARK}What have I booked?"
        "\N{RIGHT DOUBLE QUOTATION MARK} to see your active bookings."
    )


def back_on_reservation(instrument: Instrument, slot: Slot) -> str:
    place = _place(instrument, slot)
    return f"Review closed. You selected Back. Nothing was booked. {place}"


def back_on_cancellation(booking_id: str) -> str:
    return f"Review closed. You selected Back. Booking {booking_id} is still active."


# Members


def now_member(member_name: str) -> str:
    return f"You are now {member_name}. The chat and any open review were cleared."
