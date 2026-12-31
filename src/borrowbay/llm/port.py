"""The only types that go to or come from a model (C-01, C-02, C-15)."""

import datetime as dt
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Literal, Protocol

from borrowbay.domain import Field, Instrument, OperationType, Passage
from borrowbay.hosted_service import FailureKind
from borrowbay.session import Context, Continuation


@dataclass(frozen=True, slots=True)
class ProposeRequest:
    message: str
    today: dt.date
    booking_day: dt.date
    instruments: tuple[Instrument, ...]
    context: Context
    continuation: Continuation | None


@dataclass(frozen=True, slots=True)
class ProposedOperation:
    """What the model said, parsed but not checked."""

    type: OperationType
    question: str | None
    equipment: str | None
    date: dt.date | None
    start_time: dt.time | None
    duration_minutes: int | None
    booking_id: str | None
    missing: frozenset[Field]


@dataclass(frozen=True, slots=True)
class NoOperation: ...


@dataclass(frozen=True, slots=True)
class SeveralOperations: ...


@dataclass(frozen=True, slots=True)
class SeveralSearches:
    """Two or more operations that are all SEARCH_DOCUMENTS."""

    searches: tuple[ProposedOperation, ...]


SingleProposal = ProposedOperation | NoOperation | SeveralOperations
Proposal = SingleProposal | SeveralSearches


@dataclass(frozen=True, slots=True)
class ComposeRequest:
    message: str
    question: str
    passages: tuple[Passage, ...]


@dataclass(frozen=True, slots=True)
class Statement:
    text: str
    source_ids: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class ComposedAnswer:
    status: Literal["answered", "partial", "not_found"]
    statements: tuple[Statement, ...]


LlmFailureKind = FailureKind


class LlmFailure(Exception):
    def __init__(self, kind: LlmFailureKind) -> None:
        super().__init__(kind.value)
        self.kind = kind


class LanguageModel(Protocol):
    """Raises LlmFailure and nothing else."""

    async def propose(self, request: ProposeRequest) -> Proposal: ...
    async def plan(
        self, question: str, instruments: Sequence[Instrument]
    ) -> tuple[str, ...]:
        """One to three search texts."""
        ...

    async def compose(self, request: ComposeRequest) -> ComposedAnswer: ...
    async def verify(
        self, statements: Sequence[Statement], passages: Sequence[Passage]
    ) -> tuple[bool, ...]:
        """If the passages that a statement names support it, for each statement."""
        ...
