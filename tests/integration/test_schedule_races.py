"""Two connections that confirm at the same time."""

import datetime as dt
import sqlite3
import threading
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import islice, product
from pathlib import Path

import pytest

from borrowbay.schedule.writer import (
    BookingService,
    NoLongerActive,
    Outcome,
    Saved,
    SlotTaken,
    connect_writable,
)
from borrowbay.session import PendingAction
from tests.support.clock import SettableClock
from tests.support.schedule import LEO, MAYA, all_rows, at, cancel, reserve

FREE_INSTRUMENTS = ("SPA-01", "VNA-01", "SIG-01", "PSU-01", "DMM-01", "ENV-01")
SLOTS = list(islice(product(FREE_INSTRUMENTS, range(8, 18)), 50))


def commit_together(database: Path, *actions: PendingAction) -> list[Outcome]:
    both_open = threading.Barrier(len(actions))

    def connect() -> sqlite3.Connection:
        connection = connect_writable(database)
        both_open.wait(timeout=10)
        return connection

    service = BookingService(connect, SettableClock(dt.date(2027, 1, 14)))
    with ThreadPoolExecutor(len(actions)) as pool:
        return list(pool.map(service.commit, actions))


@pytest.mark.task("NFR-01", "BR-05")
def test_one_of_two_reservations_gets_the_slot(database: Path) -> None:
    before = all_rows(database)["booking"]

    for equipment, hour in SLOTS:
        outcomes = commit_together(
            database,
            reserve(MAYA, equipment, at(hour)),
            reserve(LEO, equipment, at(hour)),
        )

        assert Counter(map(type, outcomes)) == {Saved: 1, SlotTaken: 1}

    new = [row for row in all_rows(database)["booking"] if row not in before]
    assert sorted((row[2], row[3], row[5]) for row in new) == sorted(
        (equipment, f"2027-01-15T{hour:02}:00", "Active") for equipment, hour in SLOTS
    )


@pytest.mark.task("NFR-01", "BR-13")
def test_two_reservations_of_different_slots_are_both_saved(database: Path) -> None:
    for (equipment, hour), (other, other_hour) in zip(
        SLOTS[::2], SLOTS[1::2], strict=True
    ):
        outcomes = commit_together(
            database,
            reserve(MAYA, equipment, at(hour)),
            reserve(LEO, other, at(other_hour)),
        )

        assert Counter(map(type, outcomes)) == {Saved: 2}


@pytest.mark.task("NFR-01", "BR-14")
def test_one_of_two_cancellations_cancels(database: Path) -> None:
    service = BookingService(
        lambda: connect_writable(database), SettableClock(dt.date(2027, 1, 14))
    )
    for equipment, hour in SLOTS:
        saved = service.commit(reserve(MAYA, equipment, at(hour)))
        assert isinstance(saved, Saved)
        action = cancel(MAYA, saved.booking.booking_id)

        outcomes = commit_together(database, action, action)

        assert Counter(map(type, outcomes)) == {Saved: 1, NoLongerActive: 1}
