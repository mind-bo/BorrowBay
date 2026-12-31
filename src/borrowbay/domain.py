"""Values of the lab: IDs, instruments, slots, bookings and passages."""

import datetime as dt
from dataclasses import dataclass
from enum import StrEnum
from typing import NewType

MemberId = NewType("MemberId", str)
EquipmentId = NewType("EquipmentId", str)
BookingId = NewType("BookingId", str)
SessionId = NewType("SessionId", str)
TurnId = NewType("TurnId", str)
PendingActionId = NewType("PendingActionId", str)

SLOT_MINUTES = 60
SLOT_LENGTH = dt.timedelta(minutes=SLOT_MINUTES)


class OperationType(StrEnum):
    SEARCH_DOCUMENTS = "SEARCH_DOCUMENTS"
    CHECK_AVAILABILITY = "CHECK_AVAILABILITY"
    LIST_BOOKINGS = "LIST_BOOKINGS"
    RESERVE = "RESERVE"
    CANCEL = "CANCEL"


class BookingStatus(StrEnum):
    ACTIVE = "Active"
    CANCELLED = "Cancelled"


class Field(StrEnum):
    EQUIPMENT = "equipment"
    START_TIME = "start_time"


@dataclass(frozen=True, slots=True)
class Instrument:
    equipment_id: EquipmentId
    name: str


@dataclass(frozen=True, slots=True)
class Slot:
    equipment_id: EquipmentId
    start_at: dt.datetime  # lab time, without a zone

    @property
    def end_at(self) -> dt.datetime:
        return self.start_at + SLOT_LENGTH


@dataclass(frozen=True, slots=True)
class Booking:
    booking_id: BookingId
    member_id: MemberId
    slot: Slot
    status: BookingStatus


@dataclass(frozen=True, slots=True)
class Passage:
    passage_id: str
    document_id: str
    source_type: str
    title: str
    section: str  # empty for a short document
    version: str
    scope: tuple[str, ...]  # ("lab",) or instrument IDs
    effective_date: dt.date
    text: str
