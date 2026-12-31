"""All reads of the schedule, on a read-only connection."""

import datetime as dt
import sqlite3
from collections.abc import Callable
from contextlib import closing
from pathlib import Path
from typing import Any

from borrowbay.domain import (
    Booking,
    BookingId,
    BookingStatus,
    EquipmentId,
    Instrument,
    MemberId,
    Slot,
)


class ScheduleUnavailable(Exception):
    """SQLite could not answer a read (BR-34)."""


def connect_read_only(path: Path) -> sqlite3.Connection:
    uri = f"{path.resolve().as_uri()}?mode=ro"
    connection = sqlite3.connect(uri, uri=True, timeout=5, autocommit=True)
    connection.execute("PRAGMA query_only = ON")
    return connection


SELECT_BOOKINGS = (
    "SELECT booking_id, member_id, equipment_id, start_at, status FROM booking"
)


def booking_of(row: tuple[Any, ...]) -> Booking:
    booking_id, member_id, equipment_id, start_at, status = row
    slot = Slot(equipment_id, dt.datetime.fromisoformat(start_at))
    return Booking(booking_id, member_id, slot, BookingStatus(status))


class ScheduleReader:
    def __init__(self, connect: Callable[[], sqlite3.Connection]) -> None:
        self._connect = connect

    def instruments(self) -> tuple[Instrument, ...]:
        rows = self._read("SELECT equipment_id, name FROM instrument ORDER BY rowid")
        return tuple(Instrument(equipment_id, name) for equipment_id, name in rows)

    def active_at(self, slot: Slot) -> Booking | None:
        rows = self._read(
            f"{SELECT_BOOKINGS} WHERE equipment_id = ? AND start_at = ?"
            " AND status = 'Active'",
            (slot.equipment_id, slot.start_at.isoformat(timespec="minutes")),
        )
        return booking_of(rows[0]) if rows else None

    def list_active(self, member_id: MemberId) -> tuple[Booking, ...]:
        rows = self._read(
            f"{SELECT_BOOKINGS} WHERE member_id = ? AND status = 'Active'"
            " ORDER BY start_at, equipment_id",
            (member_id,),
        )
        return tuple(booking_of(row) for row in rows)

    def find_owned(self, member_id: MemberId, booking_id: BookingId) -> Booking | None:
        rows = self._read(
            f"{SELECT_BOOKINGS} WHERE member_id = ? AND booking_id = ?",
            (member_id, booking_id),
        )
        return booking_of(rows[0]) if rows else None

    def match_active(
        self,
        member_id: MemberId,
        equipment_id: EquipmentId | None = None,
        start: dt.datetime | None = None,
    ) -> tuple[Booking, ...]:
        return tuple(
            booking
            for booking in self.list_active(member_id)
            if equipment_id in (None, booking.slot.equipment_id)
            and start in (None, booking.slot.start_at)
        )

    def _read(self, sql: str, values: tuple[str, ...] = ()) -> list[tuple[Any, ...]]:
        try:
            with closing(self._connect()) as connection:
                return connection.execute(sql, values).fetchall()
        except sqlite3.Error as error:
            raise ScheduleUnavailable from error
