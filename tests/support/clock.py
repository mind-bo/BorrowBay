import datetime as dt


class SettableClock:
    def __init__(self, today: dt.date) -> None:
        self.date = today

    def today(self) -> dt.date:
        return self.date

    def booking_day(self) -> dt.date:
        return self.date + dt.timedelta(days=1)


class Stopwatch:
    """The seconds of a turn, which only the test changes."""

    def __init__(self) -> None:
        self.seconds = 1000.0

    def __call__(self) -> float:
        return self.seconds
