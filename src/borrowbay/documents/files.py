"""A file that gets its name only when it is complete."""

import re
import uuid
from collections.abc import Iterator
from contextlib import contextmanager, suppress
from pathlib import Path

_UNFINISHED = re.compile(r"\.[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}(-journal)?")


@contextmanager
def complete_file(path: Path) -> Iterator[Path]:
    """Gives another file to write. After an error, `path` is as it was."""
    unfinished = path.with_name(f"{path.name}.{uuid.uuid4()}")
    try:
        yield unfinished
        unfinished.replace(path)
        _remove_unfinished(path)
    finally:
        unfinished.unlink(missing_ok=True)


def _remove_unfinished(path: Path) -> None:
    """Remove the files of builds that were killed."""
    for file in path.parent.iterdir():
        end = file.name.removeprefix(path.name)
        if end != file.name and _UNFINISHED.fullmatch(end):
            with suppress(OSError):  # another process has it open, on Windows
                file.unlink()
