"""Values of the tests, and own connections apart from the code under test."""

import datetime as dt
import sqlite3
from contextlib import closing
from pathlib import Path

from borrowbay.domain import BookingId, EquipmentId, MemberId, PendingActionId, Slot
from borrowbay.session import PendingCancel, PendingReserve

MAYA = MemberId("maya")
LEO = MemberId("leo")

SCHEMA = (Path(__file__).parents[2] / "src/borrowbay/schedule/schema.sql").read_text(
    encoding="utf-8"
)

Row = tuple[str, ...]


def at(hour: int, minute: int = 0) -> dt.datetime:
    return dt.datetime(2027, 1, 15, hour, minute)


def reserve(member: MemberId, equipment: str, start: dt.datetime) -> PendingReserve:
    slot = Slot(EquipmentId(equipment), start)
    return PendingReserve(PendingActionId("review-1"), member, slot)


def cancel(member: MemberId, booking_id: str) -> PendingCancel:
    return PendingCancel(PendingActionId("review-2"), member, BookingId(booking_id))


def all_rows(database: Path) -> dict[str, list[Row]]:
    with closing(sqlite3.connect(database)) as connection:
        return {
            "member": connection.execute("SELECT * FROM member ORDER BY 1").fetchall(),
            "instrument": connection.execute(
                "SELECT * FROM instrument ORDER BY 1"
            ).fetchall(),
            "booking": connection.execute(
                "SELECT * FROM booking ORDER BY 1"
            ).fetchall(),
        }


def insert_booking(database: Path, row: tuple[str | None, ...]) -> None:
    with closing(sqlite3.connect(database, autocommit=True)) as connection:
        connection.execute("PRAGMA foreign_keys = ON")
        connection.execute("INSERT INTO booking VALUES (?, ?, ?, ?, ?, ?)", row)


def change_rows(database: Path, sql: str) -> None:
    with closing(sqlite3.connect(database, autocommit=True)) as connection:
        connection.executescript(sql)


def booked_row(
    booking_id: str, member: str, equipment: str, hour: int, status: str = "Active"
) -> Row:
    times = f"2027-01-15T{hour:02}:00", f"2027-01-15T{hour + 1:02}:00"
    return (booking_id, member, equipment, *times, status)
