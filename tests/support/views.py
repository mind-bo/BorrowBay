"""What the page receives, written as the contract gives it."""

import json
import re
from typing import Any

NAMES = {
    "OSC-01": "Oscilloscope",
    "CAM-01": "Thermal camera",
    "LOG-01": "Logic analyzer",
    "SPA-01": "Spectrum analyzer",
    "VNA-01": "Network analyzer",
    "SIG-01": "Signal generator",
    "PSU-01": "Programmable power supply",
    "DMM-01": "Bench multimeter",
    "LCR-01": "LCR meter",
    "SMU-01": "Source measure unit",
    "ELD-01": "Electronic load",
    "ENV-01": "Environmental chamber",
}
INSTRUMENTS = [
    {"equipment_id": equipment_id, "name": name} for equipment_id, name in NAMES.items()
]

# A whole value, as `RandomIds` writes it. An ID with anything beside it does not match.
RANDOM_ID = re.compile(r'"[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}"')


def words_in(result: Any, *words: str) -> list[str]:
    """The words that are in a result, in any letter case and in any field.

    A random ID can contain a booking ID by chance, so it does not count.
    """
    text = RANDOM_ID.sub('""', json.dumps(result)).lower()
    return [word for word in words if word.lower() in text]


def slot(equipment_id: str, hour: int) -> dict[str, Any]:
    return {
        "equipment_id": equipment_id,
        "name": NAMES[equipment_id],
        "start_at": f"2027-01-15T{hour:02}:00",
        "end_at": f"2027-01-15T{hour + 1:02}:00",
    }


def place(equipment_id: str, hour: int) -> str:
    return (
        f"{NAMES[equipment_id]} ({equipment_id}), January 15, from {hour:02}:00 to "
        f"{hour + 1:02}:00 Eastern time."
    )


def booking(
    booking_id: str,
    member_id: str,
    equipment_id: str,
    hour: int,
    status: str = "Active",
) -> dict[str, Any]:
    return {
        "booking_id": booking_id,
        "member_id": member_id,
        "slot": slot(equipment_id, hour),
        "status": status,
    }


def availability(
    state: str, text: str, equipment_id: str, hour: int, booking_id: str | None = None
) -> dict[str, Any]:
    return {
        "kind": "availability",
        "state": state,
        "text": f"{text} {place(equipment_id, hour)}",
        "slot": slot(equipment_id, hour),
        "booking_id": booking_id,
    }


def text(purpose: str, words: str, *, with_instruments: bool = False) -> dict[str, Any]:
    return {
        "kind": "text",
        "purpose": purpose,
        "text": words,
        "instruments": INSTRUMENTS if with_instruments else None,
    }


def bookings(title: str, *rows: dict[str, Any]) -> dict[str, Any]:
    return {
        "kind": "bookings",
        "title": f"{title}, Eastern time",
        "bookings": list(rows),
    }


def error(
    title: str, words: str, retry: str = "message", *, review_open: bool = False
) -> dict[str, Any]:
    return {
        "kind": "error",
        "title": title,
        "text": words,
        "retry": retry,
        "review_open": review_open,
    }


NO_REPLY = error(
    "No reply",
    "BorrowBay could not reach the assistant. Your bookings did not change.",
)
NOT_USABLE = error(
    "Reply not usable",
    "BorrowBay could not read the assistant\N{RIGHT SINGLE QUOTATION MARK}s reply. "
    "Your bookings did not change.",
)
NOT_READ = error(
    "Schedule not available",
    "BorrowBay could not read the schedule. Your bookings did not change.",
)
START = {
    "today": "2027-01-14",
    "booking_day": "2027-01-15",
    "slot_rule": "Each slot is one hour and starts on the hour, from 08:00 to 17:00 "
    "Eastern time.",
    "instruments": INSTRUMENTS,
    "members": [
        {"member_id": "maya", "display_name": "Maya"},
        {"member_id": "leo", "display_name": "Leo"},
    ],
    "examples": [
        "Where do I collect the thermal camera?",
        "Is the oscilloscope free tomorrow at 9?",
        "What have I booked?",
    ],
}


class SomeEvidence:
    """Equal to any evidence. Other tests look at its values."""

    def __eq__(self, other: object) -> bool:
        return isinstance(other, dict) and "removed_statements" in other

    __hash__ = None  # type: ignore[assignment]


DISCARDED = {"kind": "discarded", "text": None}
NOT_FOUND: dict[str, Any] = {
    "kind": "answer",
    "text": "I couldn\N{RIGHT SINGLE QUOTATION MARK}t find that in the lab documents.",
    "citations": [],
    "evidence": SomeEvidence(),
}


def citation(source_type: str, document_id: str, title: str, passage: str) -> Any:
    """A citation of a short document."""
    return {
        "source_type": source_type,
        "id": document_id,
        "title": title,
        "section": "",
        "version": "1",
        "passage": passage,
    }


P1 = citation(
    "policy",
    "P1",
    "Cancellation policy",
    "A member can cancel a booking at any time before the slot starts. There is no "
    "penalty. The slot becomes available immediately. Only the member who made the "
    "booking can cancel it.",
)
P2 = citation(
    "policy",
    "P2",
    "Booking policy",
    "An oscilloscope booking can last up to two hours. The booking interface offers "
    "one-hour reservations only.",
)
P3 = citation(
    "policy",
    "P3",
    "Camera collection",
    "Collect the thermal camera at the front desk. Bring your lab badge.",
)
M1 = citation(
    "manual",
    "M1",
    "Equipment manual",
    "The thermal camera CAM-01 supports three accessories: a tripod mount, a USB-C "
    "cable and a close-up lens.",
)
