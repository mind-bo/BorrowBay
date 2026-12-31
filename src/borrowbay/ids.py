"""Random IDs for sessions, turns, reviews and requests."""

import uuid
from typing import Protocol


class IdSource(Protocol):
    def new(self) -> str: ...


class RandomIds:
    def new(self) -> str:
        return str(uuid.uuid4())
