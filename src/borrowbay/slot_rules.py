"""The rules of a slot (decisions, section 1)."""

import datetime as dt
from enum import StrEnum

from borrowbay.domain import SLOT_MINUTES

FIRST_START = dt.time(8)
LAST_START = dt.time(17)


class SlotRule(StrEnum):
    NOT_ON_HOUR = "not_on_hour"
    TOO_EARLY = "too_early"
    TOO_LATE = "too_late"
    OTHER_DAY = "other_day"
    OTHER_DURATION = "other_duration"


def broken_rules(
    day: dt.date, start: dt.time | None, minutes: int, booking_day: dt.date
) -> tuple[SlotRule, ...]:
    """All broken rules in the order of `SlotRule`. `start` can be unknown."""
    broken = []
    if start is not None:
        if start != dt.time(start.hour):
            broken.append(SlotRule.NOT_ON_HOUR)
        if start < FIRST_START:
            broken.append(SlotRule.TOO_EARLY)
        if start > LAST_START:
            broken.append(SlotRule.TOO_LATE)
    if day != booking_day:
        broken.append(SlotRule.OTHER_DAY)
    if minutes != SLOT_MINUTES:
        broken.append(SlotRule.OTHER_DURATION)
    return tuple(broken)
