"""The demo clock. No other module asks for the current date."""

import datetime as dt
from typing import Protocol


class Clock(Protocol):
    def today(self) -> dt.date: ...
    def booking_day(self) -> dt.date: ...


class FixedClock:
    def __init__(self, now: dt.datetime) -> None:
        self._today = now.date()

    def today(self) -> dt.date:
        return self._today

    def booking_day(self) -> dt.date:
        return self._today + dt.timedelta(days=1)
