"""The request log (C-07)."""

import json
import logging
from collections.abc import Mapping
from dataclasses import asdict, dataclass
from os import SEEK_END
from pathlib import Path
from typing import Any, BinaryIO, Protocol

from borrowbay.documents.files import complete_file
from borrowbay.domain import BookingId, Slot

logger = logging.getLogger(__name__)


@dataclass(frozen=True, slots=True)
class LogEntry:
    request_id: str
    source_ids: tuple[str, ...]
    proposed_operation: Mapping[str, str | int] | None
    decision: str
    affected_record_ids: tuple[BookingId, ...]


class RequestLog(Protocol):
    """`record` never raises: a write error goes to the console."""

    def record(self, entry: LogEntry) -> None: ...


class FileRequestLog:
    def __init__(self, path: Path) -> None:
        self._path = path

    def record(self, entry: LogEntry) -> None:
        line = json.dumps(asdict(entry)).encode() + b"\n"
        try:
            self._path.parent.mkdir(parents=True, exist_ok=True)
            with self._path.open("a+b") as file:
                file.write(line if _ends_a_line(file) else b"\n" + line)
        except OSError as error:
            logger.error("Cannot write the request log: %s", error)


def _ends_a_line(file: BinaryIO) -> bool:
    """False after a stop during a write: the next entry must not join that line."""
    size = file.seek(0, SEEK_END)
    file.seek(max(size - 1, 0))
    return file.read() in (b"", b"\n")


def export_log(log: Path, export: Path) -> int:
    """Write the entries as one JSON list and give their number (BR-33)."""
    entries = _entries(log)
    with complete_file(export) as unfinished:
        unfinished.write_text(json.dumps(entries, indent=2) + "\n", encoding="utf-8")
    return len(entries)


def _entries(log: Path) -> list[Any]:
    try:
        lines = log.read_bytes().splitlines()
    except FileNotFoundError:
        return []
    entries = []
    for number, line in enumerate(lines, start=1):
        try:
            entries.append(json.loads(line))
        except ValueError:
            problem = f"line {number} of {log} is not a complete entry"
            raise ValueError(problem) from None
    return entries


def logged_slot(slot: Slot) -> str:
    """A slot in the detail of a decision, for example CAM-01 2027-01-15T10:00."""
    return f"{slot.equipment_id} {slot.start_at.isoformat(timespec='minutes')}"
