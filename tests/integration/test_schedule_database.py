import datetime as dt
import sqlite3
import threading
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing, contextmanager, suppress
from pathlib import Path

import pytest

from borrowbay.app import create_app, real_parts
from borrowbay.clock import FixedClock
from borrowbay.schedule.reader import connect_read_only
from borrowbay.schedule.writer import BookingService, connect_writable
from borrowbay.settings import Settings
from tests.support.schedule import SCHEMA, all_rows, insert_booking

SQL_THAT_WRITES = [
    "INSERT INTO member VALUES ('ada', 'Ada')",
    "UPDATE booking SET status = 'Cancelled'",
    "DELETE FROM booking",
]


def start(settings: Settings) -> None:
    create_app(settings, real_parts(settings))


@pytest.mark.task("ENB-03")
def test_first_start_creates_the_starting_schedule(tmp_path: Path) -> None:
    database = tmp_path / "new.db"

    start(Settings(database_path=database, clock=dt.datetime(2028, 2, 28, 13, 30)))

    assert all_rows(database) == {
        "member": [("leo", "Leo"), ("maya", "Maya")],
        "instrument": [
            ("CAM-01", "Thermal camera"),
            ("DMM-01", "Bench multimeter"),
            ("ELD-01", "Electronic load"),
            ("ENV-01", "Environmental chamber"),
            ("LCR-01", "LCR meter"),
            ("LOG-01", "Logic analyzer"),
            ("OSC-01", "Oscilloscope"),
            ("PSU-01", "Programmable power supply"),
            ("SIG-01", "Signal generator"),
            ("SMU-01", "Source measure unit"),
            ("SPA-01", "Spectrum analyzer"),
            ("VNA-01", "Network analyzer"),
        ],
        "booking": [
            (
                "B101",
                "maya",
                "OSC-01",
                "2028-02-29T14:00",
                "2028-02-29T15:00",
                "Active",
            ),
            (
                "B102",
                "maya",
                "CAM-01",
                "2028-02-29T15:00",
                "2028-02-29T16:00",
                "Active",
            ),
            ("B201", "leo", "LOG-01", "2028-02-29T16:00", "2028-02-29T17:00", "Active"),
        ],
    }


@pytest.mark.task("ENB-03")
def test_later_start_changes_nothing(settings: Settings) -> None:
    database = settings.database_path
    with closing(sqlite3.connect(database, autocommit=True)) as connection:
        connection.executescript(SCHEMA)
        connection.execute("INSERT INTO member VALUES ('ada', 'Ada')")
        connection.execute("INSERT INTO instrument VALUES ('LAS-07', 'Laser')")
    insert_booking(
        database,
        ("B7", "ada", "LAS-07", "2026-05-04T08:00", "2026-05-04T09:00", "Cancelled"),
    )
    insert_booking(
        database,
        ("B8", "ada", "LAS-07", "2026-05-04T17:00", "2026-05-04T18:00", "Active"),
    )
    before = all_rows(database)

    start(settings)

    assert all_rows(database) == before


@pytest.mark.task("ENB-03")
@pytest.mark.parametrize(
    ("row", "error"),
    [
        pytest.param(
            (None, "leo", "SIG-01", "2027-01-15T09:00", "2027-01-15T10:00", "Active"),
            "SQLITE_CONSTRAINT_NOTNULL",
            id="no key",
        ),
        pytest.param(
            ("B9", "ada", "SIG-01", "2027-01-15T09:00", "2027-01-15T10:00", "Active"),
            "SQLITE_CONSTRAINT_FOREIGNKEY",
            id="unknown member",
        ),
        pytest.param(
            ("B9", "leo", "LAS-07", "2027-01-15T09:00", "2027-01-15T10:00", "Active"),
            "SQLITE_CONSTRAINT_FOREIGNKEY",
            id="unknown instrument",
        ),
        pytest.param(
            ("B9", "leo", "SIG-01", "2027-01-15T09:15", "2027-01-15T10:15", "Active"),
            "SQLITE_CONSTRAINT_CHECK",
            id="not on the hour",
        ),
        pytest.param(
            ("B9", "leo", "SIG-01", "2027-01-15T07:00", "2027-01-15T08:00", "Active"),
            "SQLITE_CONSTRAINT_CHECK",
            id="before 08:00",
        ),
        pytest.param(
            ("B9", "leo", "SIG-01", "2027-01-15T18:00", "2027-01-15T19:00", "Active"),
            "SQLITE_CONSTRAINT_CHECK",
            id="after 17:00",
        ),
        pytest.param(
            ("B9", "leo", "SIG-01", "2027-01-15 09:00", "2027-01-15T10:00", "Active"),
            "SQLITE_CONSTRAINT_CHECK",
            id="wrong form of the start",
        ),
        pytest.param(
            ("B9", "leo", "SIG-01", "2027-01-15T09:00", "2027-01-15T11:00", "Active"),
            "SQLITE_CONSTRAINT_CHECK",
            id="end after two hours",
        ),
        pytest.param(
            ("B9", "leo", "SIG-01", "2027-01-15T09:00", "2027-01-15T10:00", "Held"),
            "SQLITE_CONSTRAINT_CHECK",
            id="unknown status",
        ),
        pytest.param(
            ("B201", "leo", "SIG-01", "2027-01-15T09:00", "2027-01-15T10:00", "Active"),
            "SQLITE_CONSTRAINT_PRIMARYKEY",
            id="repeated ID",
        ),
        pytest.param(
            ("B9", "maya", "LOG-01", "2027-01-15T16:00", "2027-01-15T17:00", "Active"),
            "SQLITE_CONSTRAINT_UNIQUE",
            id="second active booking of a slot",
        ),
    ],
)
def test_database_refuses_an_invalid_booking(
    database: Path, row: tuple[str | None, ...], error: str
) -> None:
    before = all_rows(database)

    with pytest.raises(sqlite3.IntegrityError) as refused:
        insert_booking(database, row)

    assert refused.value.sqlite_errorname == error
    assert all_rows(database) == before


@pytest.mark.task("ENB-03")
def test_database_accepts_the_first_and_last_slot_and_a_cancelled_second_row(
    database: Path,
) -> None:
    before = all_rows(database)["booking"]
    rows = [
        ("B7", "leo", "SIG-01", "2027-01-15T08:00", "2027-01-15T09:00", "Active"),
        ("B8", "leo", "SIG-01", "2027-01-15T17:00", "2027-01-15T18:00", "Active"),
        ("B9", "maya", "LOG-01", "2027-01-15T16:00", "2027-01-15T17:00", "Cancelled"),
    ]

    for row in rows:
        insert_booking(database, row)

    assert all_rows(database)["booking"] == before + rows


@pytest.mark.task("ENB-03")
def test_writable_connection_checks_the_member(database: Path) -> None:
    with (
        closing(connect_writable(database)) as connection,
        pytest.raises(sqlite3.IntegrityError) as refused,
    ):
        connection.execute("UPDATE booking SET member_id = 'ada'")

    assert refused.value.sqlite_errorname == "SQLITE_CONSTRAINT_FOREIGNKEY"


@pytest.mark.task("ENB-03", "NFR-06")
@pytest.mark.parametrize("sql", SQL_THAT_WRITES)
def test_reader_connection_cannot_write(database: Path, sql: str) -> None:
    before = all_rows(database)

    with (
        closing(connect_read_only(database)) as connection,
        pytest.raises(sqlite3.OperationalError) as refused,
    ):
        connection.execute(sql)

    assert refused.value.sqlite_errorname == "SQLITE_READONLY"
    assert all_rows(database) == before


@pytest.mark.task("NFR-06")
@pytest.mark.parametrize("sql", SQL_THAT_WRITES)
def test_query_only_refuses_a_write_without_the_read_only_mode(
    database: Path, monkeypatch: pytest.MonkeyPatch, sql: str
) -> None:
    real_connect = sqlite3.connect
    monkeypatch.setattr(sqlite3, "connect", lambda *_, **__: real_connect(database))

    with (
        closing(connect_read_only(database)) as connection,
        pytest.raises(sqlite3.OperationalError) as refused,
    ):
        connection.execute(sql)

    assert refused.value.sqlite_errorname == "SQLITE_READONLY"


@pytest.mark.task("NFR-06")
@pytest.mark.parametrize("sql", SQL_THAT_WRITES)
def test_read_only_mode_refuses_a_write_without_query_only(
    database: Path, sql: str
) -> None:
    with closing(connect_read_only(database)) as connection:
        connection.execute("PRAGMA query_only = OFF")

        with pytest.raises(sqlite3.OperationalError) as refused:
            connection.execute(sql)

    assert refused.value.sqlite_errorname == "SQLITE_READONLY"


@contextmanager
def locked_for_a_moment(database: Path) -> Iterator[None]:
    """Another connection has the database, and gives it back after 0.3 seconds."""
    with closing(
        sqlite3.connect(database, autocommit=True, check_same_thread=False)
    ) as other:
        other.execute("BEGIN EXCLUSIVE")
        release = threading.Timer(0.3, other.execute, ["COMMIT"])
        release.start()
        try:
            yield
        finally:
            release.join()


@pytest.mark.task("ENB-03")
def test_reader_waits_for_a_lock_that_ends_in_time(database: Path) -> None:
    with (
        locked_for_a_moment(database),
        closing(connect_read_only(database)) as connection,
    ):
        count = connection.execute("SELECT count(*) FROM booking").fetchone()

    assert count == (3,)


@pytest.mark.task("ENB-03")
def test_first_start_waits_for_a_lock_that_ends_in_time(settings: Settings) -> None:
    with locked_for_a_moment(settings.database_path):
        start(settings)

    assert len(all_rows(settings.database_path)["booking"]) == 3


@pytest.mark.task("ENB-03")
def test_two_first_starts_at_once_create_one_schedule(settings: Settings) -> None:
    both_create = threading.Barrier(2)

    def meet_before_the_first_table(sql: str) -> None:
        if "CREATE TABLE member" in sql:
            with suppress(threading.BrokenBarrierError):
                both_create.wait(timeout=0.5)

    def connect() -> sqlite3.Connection:
        connection = connect_writable(settings.database_path)
        connection.set_trace_callback(meet_before_the_first_table)
        return connection

    service = BookingService(connect, FixedClock(settings.clock))
    with ThreadPoolExecutor() as pool:
        starts = [pool.submit(service.create_if_empty) for _ in range(2)]

    assert [first_start.exception() for first_start in starts] == [None, None]
    assert len(all_rows(settings.database_path)["booking"]) == 3


@pytest.mark.task("ENB-03")
def test_start_that_fails_in_the_middle_leaves_nothing(settings: Settings) -> None:
    def refuse_bookings(action: int, table: str | None, *_: str | None) -> int:
        refused = action == sqlite3.SQLITE_INSERT and table == "booking"
        return sqlite3.SQLITE_DENY if refused else sqlite3.SQLITE_OK

    def connect() -> sqlite3.Connection:
        connection = connect_writable(settings.database_path)
        connection.set_authorizer(refuse_bookings)
        return connection

    with pytest.raises(sqlite3.DatabaseError):
        BookingService(connect, FixedClock(settings.clock)).create_if_empty()
    start(settings)

    assert {
        table: len(rows) for table, rows in all_rows(settings.database_path).items()
    } == {"member": 2, "instrument": 12, "booking": 3}


@pytest.mark.task("ENB-03")
def test_start_without_a_usable_database_goes_on_and_says_so(
    settings: Settings, caplog: pytest.LogCaptureFixture
) -> None:
    settings.database_path.mkdir()

    app = create_app(settings, real_parts(settings))

    assert app is not None
    assert str(settings.database_path) in caplog.text
