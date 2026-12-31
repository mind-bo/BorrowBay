import datetime as dt
from collections.abc import Callable
from pathlib import Path

import pytest

from borrowbay.app import real_parts
from borrowbay.domain import (
    Booking,
    BookingId,
    BookingStatus,
    EquipmentId,
    MemberId,
    Slot,
)
from borrowbay.schedule.reader import ScheduleReader, ScheduleUnavailable
from borrowbay.settings import Settings
from tests.support.faults import read_fails
from tests.support.schedule import LEO, MAYA, at, change_rows, insert_booking

PSU = EquipmentId("PSU-01")
DMM = EquipmentId("DMM-01")
SMU = EquipmentId("SMU-01")
ELD = EquipmentId("ELD-01")


def booking(
    number: int,
    member: MemberId,
    equipment: EquipmentId,
    hour: int,
    status: BookingStatus = BookingStatus.ACTIVE,
) -> Booking:
    return Booking(BookingId(f"B{number}"), member, Slot(equipment, at(hour)), status)


SMU_AT_9 = booking(301, MAYA, SMU, 9)
DMM_AT_12 = booking(306, MAYA, DMM, 12)
PSU_AT_12 = booking(303, MAYA, PSU, 12)
SMU_AT_12 = booking(302, MAYA, SMU, 12)
DMM_AT_17 = booking(300, MAYA, DMM, 17)
CANCELLED = booking(304, MAYA, SMU, 10, BookingStatus.CANCELLED)
OF_LEO = booking(305, LEO, ELD, 12)
CANCELLED_OF_LEO = booking(307, LEO, ELD, 13, BookingStatus.CANCELLED)

ACTIVE_OF_MAYA = (SMU_AT_9, DMM_AT_12, PSU_AT_12, SMU_AT_12, DMM_AT_17)


@pytest.fixture
def reader(settings: Settings, database: Path) -> ScheduleReader:
    change_rows(database, "DELETE FROM booking")
    for row in (
        ("B300", "maya", "DMM-01", "2027-01-15T17:00", "2027-01-15T18:00", "Active"),
        ("B301", "maya", "SMU-01", "2027-01-15T09:00", "2027-01-15T10:00", "Active"),
        ("B302", "maya", "SMU-01", "2027-01-15T12:00", "2027-01-15T13:00", "Active"),
        ("B303", "maya", "PSU-01", "2027-01-15T12:00", "2027-01-15T13:00", "Active"),
        ("B304", "maya", "SMU-01", "2027-01-15T10:00", "2027-01-15T11:00", "Cancelled"),
        ("B305", "leo", "ELD-01", "2027-01-15T12:00", "2027-01-15T13:00", "Active"),
        ("B306", "maya", "DMM-01", "2027-01-15T12:00", "2027-01-15T13:00", "Active"),
        ("B307", "leo", "ELD-01", "2027-01-15T13:00", "2027-01-15T14:00", "Cancelled"),
    ):
        insert_booking(database, row)
    return ScheduleReader(real_parts(settings).connect_read)


@pytest.mark.task("BR-06", "BR-35")
def test_list_has_the_active_bookings_by_time_then_instrument(
    reader: ScheduleReader,
) -> None:
    assert reader.list_active(MAYA) == ACTIVE_OF_MAYA
    assert reader.list_active(LEO) == (OF_LEO,)


@pytest.mark.task("BR-35")
def test_list_has_its_order_without_the_index(
    reader: ScheduleReader, database: Path
) -> None:
    # SQLite can read the rows through the index, which has the instruments in order.
    change_rows(database, "DROP INDEX one_active_booking_per_slot")

    assert reader.list_active(MAYA) == ACTIVE_OF_MAYA


@pytest.mark.task("BR-35")
def test_member_without_an_active_booking_has_an_empty_list(
    reader: ScheduleReader, database: Path
) -> None:
    change_rows(
        database,
        "UPDATE booking SET status = 'Cancelled' WHERE member_id = 'leo'",
    )

    assert reader.list_active(LEO) == ()


@pytest.mark.task("BR-06")
@pytest.mark.parametrize(
    ("member", "booking_id", "found"),
    [
        pytest.param(MAYA, "B302", SMU_AT_12, id="own"),
        pytest.param(MAYA, "B304", CANCELLED, id="own, cancelled"),
        pytest.param(LEO, "B305", OF_LEO, id="own, Leo"),
        pytest.param(MAYA, "B305", None, id="of the other member"),
        pytest.param(MAYA, "B307", None, id="of the other member, cancelled"),
        pytest.param(LEO, "B302", None, id="of the other member, Leo"),
        pytest.param(MAYA, "B999", None, id="unknown"),
        pytest.param(MAYA, "b302", None, id="other letter case"),
        pytest.param(MAYA, " B302", None, id="with a space"),
    ],
)
def test_lookup_finds_only_an_own_booking_in_any_status(
    reader: ScheduleReader, member: MemberId, booking_id: str, found: Booking | None
) -> None:
    assert reader.find_owned(member, BookingId(booking_id)) == found


@pytest.mark.task("BR-06")
@pytest.mark.parametrize(
    ("member", "equipment", "start", "matches"),
    [
        pytest.param(MAYA, None, None, ACTIVE_OF_MAYA, id="no detail"),
        pytest.param(MAYA, SMU, None, (SMU_AT_9, SMU_AT_12), id="instrument"),
        pytest.param(MAYA, None, at(12), (DMM_AT_12, PSU_AT_12, SMU_AT_12), id="start"),
        pytest.param(MAYA, SMU, at(12), (SMU_AT_12,), id="instrument and start"),
        pytest.param(MAYA, PSU, at(9), (), id="each detail fits another booking"),
        pytest.param(MAYA, SMU, at(10), (), id="cancelled"),
        pytest.param(MAYA, None, at(12, 30), (), id="not on the hour"),
        pytest.param(MAYA, None, dt.datetime(2027, 1, 16, 12), (), id="the day after"),
        pytest.param(MAYA, ELD, None, (), id="instrument of the other member"),
        pytest.param(LEO, None, at(12), (OF_LEO,), id="start, Leo"),
        pytest.param(LEO, SMU, at(12), (), id="booking of the other member, Leo"),
    ],
)
def test_match_gives_the_own_active_bookings_with_every_detail(
    reader: ScheduleReader,
    member: MemberId,
    equipment: EquipmentId | None,
    start: dt.datetime | None,
    matches: tuple[Booking, ...],
) -> None:
    assert reader.match_active(member, equipment, start) == matches


READS = [
    pytest.param(lambda reader: reader.instruments(), id="instruments"),
    pytest.param(lambda reader: reader.active_at(Slot(SMU, at(9))), id="active_at"),
    pytest.param(lambda reader: reader.list_active(MAYA), id="list_active"),
    pytest.param(
        lambda reader: reader.find_owned(MAYA, BookingId("B302")), id="find_owned"
    ),
    pytest.param(lambda reader: reader.match_active(MAYA, SMU), id="match_active"),
]


@pytest.mark.task("ENB-07", "BR-34")
@pytest.mark.parametrize("read", READS)
def test_read_fails_if_the_database_does_not_open(
    read: Callable[[ScheduleReader], object],
) -> None:
    with pytest.raises(ScheduleUnavailable):
        read(ScheduleReader(read_fails))


@pytest.mark.task("ENB-07", "BR-34")
@pytest.mark.parametrize("read", READS)
def test_read_fails_if_the_tables_are_missing(
    settings: Settings, read: Callable[[ScheduleReader], object]
) -> None:
    settings.database_path.touch()

    with pytest.raises(ScheduleUnavailable):
        read(ScheduleReader(real_parts(settings).connect_read))
