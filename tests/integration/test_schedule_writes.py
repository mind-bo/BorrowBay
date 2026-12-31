import datetime as dt
import sqlite3
from collections.abc import Callable
from contextlib import closing
from pathlib import Path

import pytest

from borrowbay.clock import FixedClock
from borrowbay.domain import (
    Booking,
    BookingId,
    BookingStatus,
    EquipmentId,
    MemberId,
    Slot,
)
from borrowbay.schedule.reader import ScheduleReader, connect_read_only
from borrowbay.schedule.writer import (
    BookingService,
    NoLongerActive,
    NotSaved,
    Saved,
    SlotTaken,
    connect_writable,
)
from tests.support.clock import SettableClock
from tests.support.faults import WatchedConnections, first_slot_check_sees_nothing
from tests.support.schedule import (
    LEO,
    MAYA,
    Row,
    all_rows,
    at,
    cancel,
    change_rows,
    insert_booking,
    reserve,
)


def service_with(connect: Callable[[], sqlite3.Connection]) -> BookingService:
    return BookingService(connect, FixedClock(dt.datetime(2027, 1, 14, 9)))


@pytest.fixture
def service(database: Path) -> BookingService:
    return service_with(lambda: connect_writable(database))


def without(database: Path, *pragmas: str) -> BookingService:
    """The database itself does not check, so only the application can refuse."""

    def connect() -> sqlite3.Connection:
        connection = connect_writable(database)
        for pragma in pragmas:
            connection.execute(f"PRAGMA {pragma}")
        return connection

    return service_with(connect)


@pytest.mark.task("DEC-8.2", "BR-08")
@pytest.mark.parametrize(
    ("member", "equipment", "hour", "row"),
    [
        (
            MAYA,
            "ELD-01",
            8,
            ("B202", "maya", "ELD-01", "2027-01-15T08:00", "2027-01-15T09:00"),
        ),
        (
            LEO,
            "OSC-01",
            17,
            ("B202", "leo", "OSC-01", "2027-01-15T17:00", "2027-01-15T18:00"),
        ),
    ],
)
def test_reservation_adds_one_row(
    database: Path,
    service: BookingService,
    member: MemberId,
    equipment: str,
    hour: int,
    row: Row,
) -> None:
    before = all_rows(database)

    outcome = service.commit(reserve(member, equipment, at(hour)))

    assert outcome == Saved(
        Booking(
            BookingId("B202"),
            member,
            Slot(EquipmentId(equipment), at(hour)),
            BookingStatus.ACTIVE,
        )
    )
    assert all_rows(database) == before | {
        "booking": [*before["booking"], (*row, "Active")]
    }


@pytest.mark.task("BR-05")
@pytest.mark.parametrize("member", [MAYA, LEO])
def test_occupied_slot_is_taken(
    database: Path, service: BookingService, member: MemberId
) -> None:
    before = all_rows(database)

    assert service.commit(reserve(member, "LOG-01", at(16))) == SlotTaken()
    assert all_rows(database) == before


@pytest.mark.task("BR-05")
def test_check_refuses_a_taken_slot_without_the_index(
    database: Path, service: BookingService
) -> None:
    change_rows(database, "DROP INDEX one_active_booking_per_slot")
    before = all_rows(database)

    assert service.commit(reserve(LEO, "CAM-01", at(15))) == SlotTaken()
    assert all_rows(database) == before


@pytest.mark.task("BR-05")
def test_index_refuses_a_taken_slot_that_the_check_does_not_see(database: Path) -> None:
    before = all_rows(database)
    connections = first_slot_check_sees_nothing(database)

    outcome = service_with(connections).commit(reserve(LEO, "CAM-01", at(15)))

    assert outcome == SlotTaken()
    assert all_rows(database) == before
    assert [each.in_transaction_at_close for each in connections.opened] == [False]


@pytest.mark.task("BR-34")
def test_other_unique_rule_does_not_mean_taken(
    database: Path, service: BookingService
) -> None:
    change_rows(
        database,
        "CREATE UNIQUE INDEX planted ON booking (member_id) WHERE member_id = 'leo'",
    )
    before = all_rows(database)

    with pytest.raises(NotSaved):
        service.commit(reserve(LEO, "SIG-01", at(9)))

    assert all_rows(database) == before


@pytest.mark.task("BR-34")
def test_other_constraint_on_a_taken_slot_does_not_mean_taken(database: Path) -> None:
    change_rows(
        database,
        "CREATE TRIGGER planted BEFORE INSERT ON booking"
        " BEGIN SELECT RAISE(ABORT, 'UNIQUE constraint failed'); END",
    )
    before = all_rows(database)
    service = service_with(first_slot_check_sees_nothing(database))

    with pytest.raises(NotSaved):
        service.commit(reserve(MAYA, "LOG-01", at(16)))

    assert all_rows(database) == before


@pytest.mark.task("BR-34")
@pytest.mark.parametrize(
    "trigger",
    [
        "CREATE TRIGGER planted BEFORE INSERT ON booking BEGIN"
        " INSERT INTO booking VALUES (NEW.booking_id, 'leo', 'SIG-01',"
        " '2027-01-15T13:00', '2027-01-15T14:00', 'Active'); END",
        "CREATE TRIGGER planted BEFORE INSERT ON booking BEGIN"
        " INSERT INTO booking VALUES ('B900', 'leo', 'SIG-01',"
        " '2027-01-15T13:30', '2027-01-15T14:30', 'Active'); END",
    ],
    ids=["repeated ID", "CHECK"],
)
def test_constraint_error_on_a_free_slot_is_not_saved(
    database: Path, service: BookingService, trigger: str
) -> None:
    change_rows(database, trigger)
    before = all_rows(database)

    with pytest.raises(NotSaved):
        service.commit(reserve(MAYA, "LOG-01", at(9)))

    assert all_rows(database) == before


@pytest.mark.task("BR-03", "BR-04")
@pytest.mark.parametrize(
    "start",
    [
        pytest.param(at(7), id="too early"),
        pytest.param(at(18), id="too late"),
        pytest.param(at(10, 30), id="not on the hour"),
        pytest.param(dt.datetime(2027, 1, 15, 10, 0, 30), id="seconds"),
        pytest.param(dt.datetime(2027, 1, 14, 10), id="the day before"),
        pytest.param(dt.datetime(2027, 1, 16, 10), id="the day after"),
        pytest.param(dt.datetime(2028, 1, 15, 10), id="another year"),
    ],
)
def test_slot_outside_the_rules_is_not_saved(
    database: Path, start: dt.datetime
) -> None:
    before = all_rows(database)

    with pytest.raises(NotSaved):
        without(database, "ignore_check_constraints = ON").commit(
            reserve(MAYA, "SIG-01", start)
        )

    assert all_rows(database) == before


@pytest.mark.task("BR-08")
def test_unknown_member_is_not_saved(database: Path) -> None:
    before = all_rows(database)

    with pytest.raises(NotSaved):
        without(database, "foreign_keys = OFF").commit(
            reserve(MemberId("ada"), "SIG-01", at(9))
        )

    assert all_rows(database) == before


@pytest.mark.task("BR-08")
def test_unknown_member_does_not_learn_that_a_slot_is_taken(
    database: Path, service: BookingService
) -> None:
    before = all_rows(database)

    with pytest.raises(NotSaved):
        service.commit(reserve(MemberId("ada"), "OSC-01", at(14)))

    assert all_rows(database) == before


@pytest.mark.task("BR-08")
@pytest.mark.parametrize("equipment", ["LAS-07", "sig-01"])
def test_unknown_instrument_is_not_saved(
    database: Path, service: BookingService, equipment: str
) -> None:
    before = all_rows(database)

    with pytest.raises(NotSaved):
        service.commit(reserve(MAYA, equipment, at(9)))

    assert all_rows(database) == before


def new_id(service: BookingService, start: dt.datetime) -> str:
    outcome = service.commit(reserve(MAYA, "VNA-01", start))
    assert isinstance(outcome, Saved)
    return outcome.booking.booking_id


@pytest.mark.task("BR-13")
@pytest.mark.parametrize(
    ("existing", "expected"),
    [
        pytest.param([], ["B202", "B203"], id="starting data"),
        pytest.param(["B999"], ["B1000", "B1001"], id="more digits"),
        pytest.param(["B1000", "B999", "B250"], ["B1001", "B1002"], id="any order"),
    ],
)
def test_new_id_follows_the_highest_number(
    database: Path, service: BookingService, existing: list[str], expected: list[str]
) -> None:
    for hour, booking_id in enumerate(existing, start=10):
        times = (f"2027-01-15T{hour}:00", f"2027-01-15T{hour + 1}:00")
        insert_booking(database, (booking_id, "leo", "DMM-01", *times, "Cancelled"))

    assert [new_id(service, at(hour)) for hour in (8, 9)] == expected


@pytest.mark.task("BR-13")
def test_schedule_without_bookings_starts_with_the_first_number(
    database: Path, service: BookingService
) -> None:
    change_rows(database, "DELETE FROM booking")

    assert new_id(service, at(8)) == "B1"


@pytest.mark.task("ENB-03")
def test_checks_run_with_the_write_lock(database: Path) -> None:
    refused: list[str] = []

    def before(sql: str) -> str:
        if sql.startswith("SELECT"):
            with (
                closing(sqlite3.connect(database, timeout=0, autocommit=True)) as other,
                pytest.raises(sqlite3.OperationalError, match="locked"),
            ):
                other.execute("BEGIN IMMEDIATE")
            refused.append(sql)
        return sql

    service_with(WatchedConnections(database, before)).commit(
        reserve(MAYA, "VNA-01", at(8))
    )

    assert refused


@pytest.mark.task("DEC-8.2", "BR-14")
@pytest.mark.parametrize(
    ("member", "booking_id", "equipment", "hour"),
    [(MAYA, "B102", "CAM-01", 15), (LEO, "B201", "LOG-01", 16)],
)
def test_cancellation_changes_one_status(
    database: Path,
    service: BookingService,
    member: MemberId,
    booking_id: str,
    equipment: str,
    hour: int,
) -> None:
    before = all_rows(database)

    outcome = service.commit(cancel(member, booking_id))

    assert outcome == Saved(
        Booking(
            BookingId(booking_id),
            member,
            Slot(EquipmentId(equipment), at(hour)),
            BookingStatus.CANCELLED,
        )
    )
    assert all_rows(database) == before | {
        "booking": [
            (*row[:5], "Cancelled") if row[0] == booking_id else row
            for row in before["booking"]
        ]
    }


@pytest.mark.task("BR-13", "BR-14")
def test_cancelled_slot_is_free_for_a_booking_with_a_new_id(
    database: Path, service: BookingService
) -> None:
    before = all_rows(database)["booking"]
    service.commit(cancel(LEO, "B201"))

    service.commit(reserve(MAYA, "LOG-01", at(16)))

    times = ("2027-01-15T16:00", "2027-01-15T17:00")
    assert all_rows(database)["booking"] == [
        *before[:2],
        ("B201", "leo", "LOG-01", *times, "Cancelled"),
        ("B202", "maya", "LOG-01", *times, "Active"),
    ]


@pytest.mark.task("BR-06", "BR-14")
@pytest.mark.parametrize(
    ("member", "booking_id"),
    [
        pytest.param(LEO, "B101", id="of the other member"),
        pytest.param(MAYA, "B201", id="of the other member, Maya"),
        pytest.param(MAYA, "B777", id="unknown"),
        pytest.param(MAYA, "B150", id="cancelled before"),
        pytest.param(MemberId("ada"), "B101", id="unknown member"),
    ],
)
def test_only_an_own_active_booking_can_be_cancelled(
    database: Path, service: BookingService, member: MemberId, booking_id: str
) -> None:
    times = ("2027-01-15T11:00", "2027-01-15T12:00")
    insert_booking(database, ("B150", "maya", "PSU-01", *times, "Cancelled"))
    before = all_rows(database)

    assert service.commit(cancel(member, booking_id)) == NoLongerActive()
    assert all_rows(database) == before


@pytest.mark.task("BR-14")
def test_second_cancellation_changes_nothing(
    database: Path, service: BookingService
) -> None:
    service.commit(cancel(MAYA, "B101"))
    before = all_rows(database)

    assert service.commit(cancel(MAYA, "B101")) == NoLongerActive()
    assert all_rows(database) == before


@pytest.mark.task("DEC-8.2", "BR-20")
def test_reset_restores_the_starting_schedule(
    database: Path, service: BookingService
) -> None:
    new = all_rows(database)
    instruments = ScheduleReader(lambda: connect_read_only(database)).instruments
    new_instruments = instruments()
    service.commit(reserve(LEO, "ENV-01", at(8)))
    service.commit(cancel(MAYA, "B101"))
    change_rows(
        database,
        """
        UPDATE booking SET member_id = 'leo' WHERE booking_id = 'B102';
        DELETE FROM booking WHERE booking_id = 'B201';
        UPDATE instrument SET name = 'Old scope' WHERE equipment_id = 'OSC-01';
        DELETE FROM instrument WHERE equipment_id = 'SPA-01';
        INSERT INTO instrument VALUES ('LAS-07', 'Laser');
        UPDATE member SET display_name = 'Leonard' WHERE member_id = 'leo';
        INSERT INTO member VALUES ('ada', 'Ada');
        """,
    )

    service.reset()

    assert all_rows(database) == new
    assert instruments() == new_instruments


@pytest.mark.task("BR-03", "BR-20")
def test_reset_uses_the_booking_day_of_the_clock(database: Path) -> None:
    clock = SettableClock(dt.date(2028, 2, 28))

    BookingService(lambda: connect_writable(database), clock).reset()

    assert [row[3] for row in all_rows(database)["booking"]] == [
        "2028-02-29T14:00",
        "2028-02-29T15:00",
        "2028-02-29T16:00",
    ]


@pytest.mark.task("BR-13", "BR-20")
def test_first_new_id_after_a_reset_is_b202_again(service: BookingService) -> None:
    assert [new_id(service, at(hour)) for hour in (8, 9)] == ["B202", "B203"]

    service.reset()

    assert new_id(service, at(8)) == "B202"
