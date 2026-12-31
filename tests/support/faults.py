"""Connection factories with a fault, and a log that cannot be written."""

import sqlite3
from collections.abc import Callable
from pathlib import Path
from typing import Any

from borrowbay.app import Parts

BeforeStatement = Callable[[str], str]


def read_fails() -> sqlite3.Connection:
    raise sqlite3.OperationalError("unable to open database file")


def _failure(sql: str) -> sqlite3.Error:
    return sqlite3.OperationalError(f"planted at {sql.split()[0]}")


class WatchedConnection(sqlite3.Connection):
    """A real connection. `before` gets each statement and gives the one to run."""

    before: BeforeStatement = staticmethod(lambda sql: sql)
    in_transaction_at_close: bool | None = None  # None while it is open

    def execute(self, sql: str, parameters: Any = (), /) -> sqlite3.Cursor:
        return super().execute(self.before(sql), parameters)

    def executemany(self, sql: str, parameters: Any, /) -> sqlite3.Cursor:
        return super().executemany(self.before(sql), parameters)

    def close(self) -> None:
        self.in_transaction_at_close = self.in_transaction
        super().close()


class WatchedConnections:
    """A factory of write connections that remembers what it opened."""

    def __init__(self, database: Path, before: BeforeStatement) -> None:
        self.opened: list[WatchedConnection] = []
        self._database = database
        self._before = before

    def __call__(self) -> sqlite3.Connection:
        connection = sqlite3.connect(
            self._database, autocommit=True, factory=WatchedConnection
        )
        connection.execute("PRAGMA foreign_keys = ON")
        connection.before = self._before
        self.opened.append(connection)
        return connection


def write_fails_at(database: Path, *steps: str) -> WatchedConnections:
    """Each statement that starts with one of the steps fails, for example INSERT."""

    def before(sql: str) -> str:
        if sql.startswith(steps):
            raise _failure(sql)
        return sql

    return WatchedConnections(database, before)


def write_fails_at_number(database: Path, number: int) -> WatchedConnections:
    """Only the statement with this number fails. The first one has number 1."""
    seen: list[str] = []

    def before(sql: str) -> str:
        seen.append(sql)
        if len(seen) == number:
            raise _failure(sql)
        return sql

    return WatchedConnections(database, before)


def first_slot_check_sees_nothing(database: Path) -> WatchedConnections:
    """The first query for a slot finds no booking. Later ones see the real rows."""
    blinded: list[str] = []

    def before(sql: str) -> str:
        if sql.startswith("SELECT") and "start_at = ?" in sql and not blinded:
            blinded.append(sql)
            return f"{sql} LIMIT 0"
        return sql

    return WatchedConnections(database, before)


def log_fails(log_path: Path) -> None:
    """The path of the log is a folder, so each write is a real `OSError`."""
    log_path.mkdir()


class Faults:
    """The connections of an application, with a fault that a test switches on."""

    def __init__(self, parts: Parts) -> None:
        self.read = self._real_read = parts.connect_read
        self.write = self._real_write = parts.connect_write

    def end(self) -> None:
        self.read, self.write = self._real_read, self._real_write
