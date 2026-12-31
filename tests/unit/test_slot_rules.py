import datetime as dt

import pytest

from borrowbay.slot_rules import broken_rules

BOOKING_DAY = dt.date(2028, 3, 1)


@pytest.mark.task("BR-04", "BR-37")
@pytest.mark.parametrize(
    ("start", "broken"),
    [
        ("00:00", ("too_early",)),
        ("07:00", ("too_early",)),
        ("07:59", ("not_on_hour", "too_early")),
        ("08:00", ()),
        ("08:01", ("not_on_hour",)),
        ("16:59", ("not_on_hour",)),
        ("17:00", ()),
        ("17:01", ("not_on_hour", "too_late")),
        ("17:30", ("not_on_hour", "too_late")),
        ("18:00", ("too_late",)),
        ("23:59", ("not_on_hour", "too_late")),
        ("11:00:01", ("not_on_hour",)),
    ],
)
def test_start_is_on_the_hour_from_0800_to_1700(
    start: str, broken: tuple[str, ...]
) -> None:
    time = dt.time.fromisoformat(start)

    assert broken_rules(BOOKING_DAY, time, 60, BOOKING_DAY) == broken


@pytest.mark.task("BR-04")
def test_ten_full_hours_are_permitted() -> None:
    permitted = [
        hour
        for hour in range(24)
        if broken_rules(BOOKING_DAY, dt.time(hour), 60, BOOKING_DAY) == ()
    ]

    assert permitted == [8, 9, 10, 11, 12, 13, 14, 15, 16, 17]


@pytest.mark.task("BR-03")
@pytest.mark.parametrize(
    ("day", "broken"),
    [
        ("2028-02-29", ("other_day",)),
        ("2028-03-01", ()),
        ("2028-03-02", ("other_day",)),
        ("2027-03-01", ("other_day",)),
        ("2029-03-01", ("other_day",)),
    ],
)
def test_only_the_booking_day_is_permitted(day: str, broken: tuple[str, ...]) -> None:
    date = dt.date.fromisoformat(day)

    assert broken_rules(date, dt.time(12), 60, BOOKING_DAY) == broken


@pytest.mark.task("BR-37")
@pytest.mark.parametrize(
    ("minutes", "broken"),
    [
        (1, ("other_duration",)),
        (59, ("other_duration",)),
        (60, ()),
        (61, ("other_duration",)),
        (120, ("other_duration",)),
        (10**18, ("other_duration",)),
    ],
)
def test_only_one_hour_is_permitted(minutes: int, broken: tuple[str, ...]) -> None:
    assert broken_rules(BOOKING_DAY, dt.time(12), minutes, BOOKING_DAY) == broken


@pytest.mark.task("BR-37")
@pytest.mark.parametrize(
    ("day", "start", "minutes", "broken"),
    [
        ("2028-03-01", None, 60, ()),
        ("2028-03-04", None, 60, ("other_day",)),
        ("2028-03-01", None, 30, ("other_duration",)),
        ("2028-03-04", None, 30, ("other_day", "other_duration")),
        (
            "2028-03-04",
            "06:45",
            90,
            ("not_on_hour", "too_early", "other_day", "other_duration"),
        ),
        (
            "2028-03-04",
            "19:15",
            90,
            ("not_on_hour", "too_late", "other_day", "other_duration"),
        ),
    ],
)
def test_every_broken_rule_is_given_in_order(
    day: str, start: str | None, minutes: int, broken: tuple[str, ...]
) -> None:
    time = dt.time.fromisoformat(start) if start else None

    result = broken_rules(dt.date.fromisoformat(day), time, minutes, BOOKING_DAY)

    assert result == broken
