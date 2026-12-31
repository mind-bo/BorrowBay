"""A change that fails at any step changes nothing, and the next try works."""

import datetime as dt
import sqlite3
from collections.abc import Callable, Iterator
from contextlib import closing
from dataclasses import replace
from pathlib import Path

import pytest

from borrowbay.app import Parts, real_parts
from borrowbay.schedule import writer
from borrowbay.schedule.reader import (
    ScheduleReader,
    ScheduleUnavailable,
    connect_read_only,
)
from borrowbay.schedule.writer import (
    BookingService,
    NotSaved,
    Saved,
    SlotTaken,
    connect_writable,
)
from borrowbay.settings import Settings
from tests.support.clock import SettableClock
from tests.support.faults import (
    WatchedConnections,
    read_fails,
    write_fails_at,
    write_fails_at_number,
)
from tests.support.schedule import (
    LEO,
    MAYA,
    all_rows,
    at,
    cancel,
    change_rows,
    insert_booking,
    reserve,
)

Change = Callable[[BookingService], object]

RESERVATION = pytest.param(
    lambda service: service.commit(reserve(LEO, "SIG-01", at(9))), id="reservation"
)
CANCELLATION = pytest.param(
    lambda service: service.commit(cancel(MAYA, "B101")), id="cancellation"
)
RESET = pytest.param(lambda service: service.reset(), id="reset")
each_change = pytest.mark.parametrize("change", [RESERVATION, CANCELLATION, RESET])


@pytest.fixture
def database(database: Path) -> Path:
    """The starting schedule and one more booking, which a Reset removes."""
    times = ("2027-01-15T11:00", "2027-01-15T12:00")
    insert_booking(database, ("B150", "leo", "DMM-01", *times, "Active"))
    return database


def service_with(connect: Callable[[], sqlite3.Connection]) -> BookingService:
    return BookingService(connect, SettableClock(dt.date(2027, 1, 14)))


def assert_next_try_works(database: Path, change: Change) -> None:
    before = all_rows(database)
    change(service_with(lambda: connect_writable(database)))
    assert all_rows(database) != before


@pytest.mark.task("ENB-07", "BR-34", "NFR-01")
@pytest.mark.parametrize(
    ("change", "steps"),
    [
        pytest.param(
            *RESERVATION.values,
            ["BEGIN", "SELECT", "SELECT", "SELECT", "INSERT", "COMMIT"],
            id="reservation",
        ),
        pytest.param(
            *CANCELLATION.values,
            ["BEGIN", "UPDATE", "SELECT", "COMMIT"],
            id="cancellation",
        ),
        pytest.param(
            *RESET.values,
            ["BEGIN", *["DELETE"] * 3, *["INSERT"] * 5, "COMMIT"],
            id="reset",
        ),
    ],
)
def test_failure_at_each_statement_changes_nothing(
    database: Path, change: Change, steps: list[str]
) -> None:
    before = all_rows(database)
    failed = []
    for number in range(1, len(steps) + 1):
        connections = write_fails_at_number(database, number)

        with pytest.raises(NotSaved) as refused:
            change(service_with(connections))

        failed.append(str(refused.value.__cause__).removeprefix("planted at "))
        assert all_rows(database) == before
        assert [each.in_transaction_at_close for each in connections.opened] == [False]

    assert failed == steps
    assert_next_try_works(database, change)


@pytest.mark.task("ENB-07", "BR-34")
@pytest.mark.parametrize(
    ("table", "last_row"),
    [
        ("member", "NEW.member_id = 'leo'"),
        ("instrument", "NEW.equipment_id = 'ENV-01'"),
        ("booking", "NEW.booking_id = 'B201'"),
    ],
)
def test_reset_that_fails_in_a_table_changes_nothing(
    database: Path, table: str, last_row: str
) -> None:
    before = all_rows(database)
    change_rows(
        database,
        f"CREATE TRIGGER planted BEFORE INSERT ON {table} WHEN {last_row}"
        " BEGIN SELECT RAISE(ABORT, 'planted'); END",
    )
    service = service_with(lambda: connect_writable(database))

    with pytest.raises(NotSaved):
        service.reset()

    assert all_rows(database) == before
    change_rows(database, "DROP TRIGGER planted")
    assert_next_try_works(database, lambda service: service.reset())


@pytest.mark.task("BR-34")
@pytest.mark.parametrize(
    "content",
    [
        pytest.param(None, id="missing"),
        pytest.param(b"{", id="not JSON"),
        pytest.param(b"\xff", id="not UTF-8"),
        pytest.param(b"[]", id="another form"),
        pytest.param(b'{"members": []}', id="without instruments"),
        pytest.param(
            b'{"members": [], "instruments": [], "bookings": [{"start_time": "8 am"}]}',
            id="wrong time",
        ),
    ],
)
def test_reset_with_unusable_starting_data_changes_nothing(
    database: Path,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    content: bytes | None,
) -> None:
    before = all_rows(database)
    starting_data = tmp_path / "starting.json"
    if content is not None:
        starting_data.write_bytes(content)
    connections = WatchedConnections(database, lambda sql: sql)

    with monkeypatch.context() as patch:
        patch.setattr(writer, "_STARTING_SCHEDULE", starting_data)
        with pytest.raises(NotSaved):
            service_with(connections).reset()

    assert all_rows(database) == before
    assert [each.in_transaction_at_close for each in connections.opened] == [False]
    assert_next_try_works(database, lambda service: service.reset())


@pytest.mark.task("ENB-07", "BR-34")
@each_change
def test_database_that_does_not_open_is_not_saved(
    database: Path, change: Change
) -> None:
    before = all_rows(database)

    with pytest.raises(NotSaved):
        change(service_with(lambda: connect_writable(database.parent)))

    assert all_rows(database) == before
    assert_next_try_works(database, change)


@pytest.fixture(params=["BEGIN IMMEDIATE", "BEGIN; SELECT * FROM booking"])
def other_connection(
    database: Path, request: pytest.FixtureRequest
) -> Iterator[sqlite3.Connection]:
    """Another writer, which stops BEGIN, or another reader, which stops COMMIT."""
    with closing(sqlite3.connect(database, autocommit=True)) as other:
        for statement in request.param.split("; "):
            other.execute(statement)
        yield other


@pytest.mark.task("ENB-07", "BR-34")
@each_change
def test_locked_database_is_not_saved(
    database: Path, other_connection: sqlite3.Connection, change: Change
) -> None:
    before = all_rows(database)

    def connect() -> sqlite3.Connection:
        connection = connect_writable(database)
        connection.execute("PRAGMA busy_timeout = 50")
        return connection

    with pytest.raises(NotSaved) as refused:
        change(service_with(connect))

    assert "locked" in str(refused.value.__cause__)
    assert all_rows(database) == before
    other_connection.execute("ROLLBACK")
    assert_next_try_works(database, change)


@pytest.mark.task("ENB-03")
@pytest.mark.parametrize("connect", [connect_writable, connect_read_only])
def test_connection_waits_five_seconds_for_a_lock(
    database: Path, connect: Callable[[Path], sqlite3.Connection]
) -> None:
    with closing(connect(database)) as connection:
        assert connection.execute("PRAGMA busy_timeout").fetchone() == (5000,)


@pytest.mark.task("ENB-07", "BR-34")
@pytest.mark.parametrize(
    ("change", "step"),
    [
        pytest.param(*RESERVATION.values, "INSERT", id="reservation"),
        pytest.param(*CANCELLATION.values, "COMMIT", id="cancellation"),
        pytest.param(*RESET.values, "DELETE FROM member", id="reset"),
    ],
)
def test_failed_rollback_does_not_hide_the_failure(
    database: Path, change: Change, step: str
) -> None:
    before = all_rows(database)
    connections = write_fails_at(database, step, "ROLLBACK")

    with pytest.raises(NotSaved):
        change(service_with(connections))

    assert all_rows(database) == before
    assert_next_try_works(database, change)


@pytest.mark.task("ENB-07", "BR-34")
def test_failed_rollback_does_not_hide_a_taken_slot(database: Path) -> None:
    before = all_rows(database)
    service = service_with(write_fails_at(database, "ROLLBACK", "COMMIT"))

    assert service.commit(reserve(LEO, "OSC-01", at(14))) == SlotTaken()
    assert all_rows(database) == before


@pytest.fixture
def parts(settings: Settings) -> Parts:
    return real_parts(settings)


@pytest.mark.task("ENB-07")
def test_write_works_while_reads_fail(database: Path, parts: Parts) -> None:
    faulty = replace(parts, connect_read=read_fails)

    with pytest.raises(ScheduleUnavailable):
        ScheduleReader(faulty.connect_read).list_active(LEO)
    outcome = BookingService(faulty.connect_write, faulty.clock).commit(
        cancel(LEO, "B201")
    )

    assert isinstance(outcome, Saved)
    assert ("B201", "Cancelled") in [
        (row[0], row[5]) for row in all_rows(database)["booking"]
    ]


@pytest.mark.task("ENB-07")
def test_reads_work_while_writes_fail(database: Path, parts: Parts) -> None:
    faulty = replace(parts, connect_write=write_fails_at(database, "UPDATE"))

    with pytest.raises(NotSaved):
        BookingService(faulty.connect_write, faulty.clock).commit(cancel(LEO, "B201"))
    bookings = ScheduleReader(faulty.connect_read).list_active(LEO)

    assert [booking.booking_id for booking in bookings] == ["B150", "B201"]
