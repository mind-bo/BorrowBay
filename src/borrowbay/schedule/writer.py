"""The only module that writes the schedule."""

import datetime as dt
import json
import sqlite3
from collections.abc import Callable, Iterator
from contextlib import closing, contextmanager, suppress
from dataclasses import dataclass
from pathlib import Path

from borrowbay.clock import Clock
from borrowbay.domain import (
    SLOT_MINUTES,
    Booking,
    BookingId,
    BookingStatus,
    MemberId,
    Slot,
)
from borrowbay.lab import STARTING_SCHEDULE as _STARTING_SCHEDULE
from borrowbay.schedule.reader import SELECT_BOOKINGS, booking_of
from borrowbay.session import PendingAction, PendingCancel, PendingReserve
from borrowbay.slot_rules import broken_rules


@dataclass(frozen=True, slots=True)
class Saved:
    booking: Booking


@dataclass(frozen=True, slots=True)
class SlotTaken: ...


@dataclass(frozen=True, slots=True)
class NoLongerActive: ...


Outcome = Saved | SlotTaken | NoLongerActive


class NotSaved(Exception):
    """The transaction was rolled back (BR-34)."""


_SCHEMA = Path(__file__).with_name("schema.sql")
_UNUSABLE_DATA = (OSError, ValueError, KeyError, TypeError)


def connect_writable(path: Path) -> sqlite3.Connection:
    connection = sqlite3.connect(path, timeout=5, autocommit=True)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


class BookingService:
    def __init__(self, connect: Callable[[], sqlite3.Connection], clock: Clock) -> None:
        self._connect = connect
        self._clock = clock

    def create_if_empty(self) -> None:
        """Create the tables and the starting schedule if the database has no tables."""
        with self._transaction() as connection:
            if not _has_tables(connection):
                connection.executescript(_SCHEMA.read_text(encoding="utf-8"))
                _load_starting_schedule(connection, self._clock.booking_day())
            connection.execute("COMMIT")

    def commit(self, action: PendingAction) -> Outcome:
        """Check the action again and save it. A refused action is rolled back."""
        try:
            with self._transaction() as connection:
                outcome: Outcome
                if isinstance(action, PendingReserve):
                    outcome = self._reserve(connection, action)
                else:
                    outcome = _cancel(connection, action)
                if isinstance(outcome, Saved):
                    connection.execute("COMMIT")
                return outcome
        except sqlite3.Error as error:
            raise NotSaved from error

    def reset(self) -> None:
        """Restore the starting schedule, or change nothing."""
        try:
            with self._transaction() as connection:
                for table in ("booking", "instrument", "member"):
                    connection.execute(f"DELETE FROM {table}")  # noqa: S608
                _load_starting_schedule(connection, self._clock.booking_day())
                connection.execute("COMMIT")
        except (sqlite3.Error, *_UNUSABLE_DATA) as error:
            raise NotSaved from error

    @contextmanager
    def _transaction(self) -> Iterator[sqlite3.Connection]:
        """A write transaction. What the caller does not commit is rolled back."""
        with closing(self._connect()) as connection:
            connection.execute("BEGIN IMMEDIATE")
            try:
                yield connection
            finally:
                if connection.in_transaction:
                    with suppress(sqlite3.Error):
                        connection.execute("ROLLBACK")

    def _reserve(
        self, connection: sqlite3.Connection, action: PendingReserve
    ) -> Saved | SlotTaken:
        if not _is_member(connection, action.member_id):
            raise NotSaved("The member is unknown")
        slot = action.slot
        day, start = slot.start_at.date(), slot.start_at.time()
        if broken_rules(day, start, SLOT_MINUTES, self._clock.booking_day()):
            raise NotSaved("The slot breaks a rule")
        if _is_occupied(connection, slot):
            return SlotTaken()
        booking = Booking(
            _next_id(connection), action.member_id, slot, BookingStatus.ACTIVE
        )
        try:
            _insert(connection, booking)
        except sqlite3.IntegrityError as error:
            refused_by_unique = error.sqlite_errorname == "SQLITE_CONSTRAINT_UNIQUE"
            if refused_by_unique and _is_occupied(connection, slot):
                return SlotTaken()
            raise
        return Saved(booking)


def _cancel(
    connection: sqlite3.Connection, action: PendingCancel
) -> Saved | NoLongerActive:
    cancelled = connection.execute(
        "UPDATE booking SET status = 'Cancelled'"
        " WHERE booking_id = ? AND member_id = ? AND status = 'Active'",
        (action.booking_id, action.member_id),
    )
    if cancelled.rowcount == 0:
        return NoLongerActive()
    own = f"{SELECT_BOOKINGS} WHERE booking_id = ?"
    return Saved(booking_of(connection.execute(own, (action.booking_id,)).fetchone()))


def _has_tables(connection: sqlite3.Connection) -> bool:
    tables = "SELECT 1 FROM sqlite_master WHERE type = 'table'"
    return connection.execute(tables).fetchone() is not None


def _load_starting_schedule(connection: sqlite3.Connection, day: dt.date) -> None:
    schedule = json.loads(_STARTING_SCHEDULE.read_text(encoding="utf-8"))
    connection.executemany(
        "INSERT INTO member VALUES (:member_id, :display_name)", schedule["members"]
    )
    connection.executemany(
        "INSERT INTO instrument VALUES (:equipment_id, :name)", schedule["instruments"]
    )
    for booking in schedule["bookings"]:
        start = dt.time.fromisoformat(booking["start_time"])
        slot = Slot(booking["equipment_id"], dt.datetime.combine(day, start))
        _insert(
            connection,
            Booking(
                booking["booking_id"], booking["member_id"], slot, BookingStatus.ACTIVE
            ),
        )


def _is_member(connection: sqlite3.Connection, member_id: MemberId) -> bool:
    members = "SELECT 1 FROM member WHERE member_id = ?"
    return connection.execute(members, (member_id,)).fetchone() is not None


def _is_occupied(connection: sqlite3.Connection, slot: Slot) -> bool:
    active = (
        "SELECT 1 FROM booking"
        " WHERE equipment_id = ? AND start_at = ? AND status = 'Active'"
    )
    values = (slot.equipment_id, slot.start_at.isoformat(timespec="minutes"))
    return connection.execute(active, values).fetchone() is not None


def _next_id(connection: sqlite3.Connection) -> BookingId:
    # As text, B999 is higher than B1000.
    highest = "SELECT max(CAST(substr(booking_id, 2) AS INTEGER)) FROM booking"
    (number,) = connection.execute(highest).fetchone()
    return BookingId(f"B{(number or 0) + 1}")


def _insert(connection: sqlite3.Connection, booking: Booking) -> None:
    slot = booking.slot
    connection.execute(
        "INSERT INTO booking VALUES (?, ?, ?, ?, ?, ?)",
        (
            booking.booking_id,
            booking.member_id,
            slot.equipment_id,
            slot.start_at.isoformat(timespec="minutes"),
            slot.end_at.isoformat(timespec="minutes"),
            booking.status,
        ),
    )
