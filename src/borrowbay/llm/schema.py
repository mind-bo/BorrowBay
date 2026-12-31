"""The schemas for the provider and the strict parsing of its replies."""

import datetime as dt
import re
from collections.abc import Sequence
from contextlib import suppress
from typing import Annotated, Any, Literal, Self

from pydantic import BaseModel, BeforeValidator, Field, model_validator

from borrowbay import texts
from borrowbay.domain import Field as Detail
from borrowbay.domain import OperationType
from borrowbay.llm.port import (
    ComposedAnswer,
    LlmFailure,
    LlmFailureKind,
    NoOperation,
    Proposal,
    ProposedOperation,
    SeveralOperations,
    SeveralSearches,
    Statement,
)

MAX_STATEMENTS = 8
MAX_SOURCES = 4
MAX_SEARCHES = 3
MAX_SEARCH_CHARACTERS = 200


def _object(properties: dict[str, Any]) -> dict[str, Any]:
    return {
        "type": "object",
        "properties": properties,
        "required": list(properties),
        "additionalProperties": False,
    }


def _list_of(items: dict[str, Any]) -> dict[str, Any]:
    return {"type": "array", "items": items}


def _one_of(*values: str) -> dict[str, Any]:
    return {"type": "string", "enum": list(values)}


PROPOSE_SCHEMA = _object(
    {
        "outcome": _one_of("operation", "none"),
        "operations": _list_of(
            _object(
                {
                    "type": _one_of(*OperationType),
                    "question": {"type": ["string", "null"]},
                    "equipment": {"type": ["string", "null"]},
                    "date": {"type": ["string", "null"]},
                    "start_time": {"type": ["string", "null"]},
                    "duration_minutes": {"type": ["integer", "null"]},
                    "booking_id": {"type": ["string", "null"]},
                    "missing": _list_of(_one_of(*Detail)),
                }
            )
        ),
    }
)
COMPOSE_SCHEMA = _object(
    {
        "status": _one_of("answered", "partial", "not_found"),
        "statements": _list_of(
            _object(
                {
                    "text": {"type": "string"},
                    "source_ids": _list_of({"type": "string"}),
                }
            )
        ),
    }
)
PLAN_SCHEMA = _object({"searches": _list_of({"type": "string"})})
VERIFY_SCHEMA = _object(
    {
        "results": _list_of(
            _object({"index": {"type": "integer"}, "supported": {"type": "boolean"}})
        ),
    }
)


def _date(value: Any) -> dt.date | None:
    if value is None:
        return None
    if isinstance(value, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        return dt.date.fromisoformat(value)
    raise ValueError("a date is YYYY-MM-DD")


def _time(value: Any) -> dt.time | None:
    if value is None:
        return None
    if isinstance(value, str) and re.fullmatch(r"([01][0-9]|2[0-3]):[0-5][0-9]", value):
        return dt.time.fromisoformat(value)
    raise ValueError("a time is HH:MM")


class _Operation(BaseModel):
    type: OperationType
    question: str | None
    equipment: str | None
    date: Annotated[dt.date | None, BeforeValidator(_date)]
    start_time: Annotated[dt.time | None, BeforeValidator(_time)]
    duration_minutes: Annotated[int, Field(ge=1)] | None
    booking_id: str | None
    missing: frozenset[Detail]

    @model_validator(mode="after")
    def _search_has_a_question(self) -> Self:
        if self.type is OperationType.SEARCH_DOCUMENTS and not (
            self.question and self.question.strip()
        ):
            raise ValueError("a search needs a question")
        return self


class _ProposeReply(BaseModel):
    outcome: Literal["operation", "none"]
    operations: tuple[_Operation, ...]

    @model_validator(mode="after")
    def _outcome_fits_the_list(self) -> Self:
        if (self.outcome == "operation") != bool(self.operations):
            raise ValueError("only the outcome `operation` has operations")
        return self


class _Statement(BaseModel):
    text: str
    source_ids: tuple[str, ...]


class _ComposeReply(BaseModel):
    status: Literal["answered", "partial", "not_found"]
    statements: tuple[_Statement, ...]


class _PlanReply(BaseModel):
    searches: tuple[str, ...]


class _Result(BaseModel):
    index: int
    supported: bool


class _VerifyReply(BaseModel):
    results: tuple[_Result, ...]


def _read[Model: BaseModel](model: type[Model], raw: str) -> Model:
    with suppress(ValueError):
        return model.model_validate_json(raw, strict=True)
    # Outside the block, because the error of pydantic repeats the reply.
    raise LlmFailure(LlmFailureKind.INVALID_REPLY)


def parse_propose(raw: str) -> Proposal:
    operations = _read(_ProposeReply, raw).operations
    if not operations:
        return NoOperation()
    proposed = tuple(ProposedOperation(**dict(item)) for item in operations)
    if len(proposed) == 1:
        return proposed[0]
    if all(item.type is OperationType.SEARCH_DOCUMENTS for item in proposed):
        return SeveralSearches(proposed)
    return SeveralOperations()


def parse_compose(raw: str, sent: Sequence[str]) -> ComposedAnswer:
    """Parse an answer from the passages with the IDs `sent`."""
    reply = _read(_ComposeReply, raw)
    joined = " ".join(statement.text for statement in reply.statements)
    if reply.status == "not_found" or texts.is_not_found(joined):
        return ComposedAnswer("not_found", ())
    sources = {source for item in reply.statements for source in item.source_ids}
    if (
        not 1 <= len(reply.statements) <= MAX_STATEMENTS
        or not all(item.text.strip() and item.source_ids for item in reply.statements)
        or not sources.issubset(sent)
        or len(sources) > MAX_SOURCES
    ):
        raise LlmFailure(LlmFailureKind.INVALID_REPLY)
    return ComposedAnswer(
        reply.status,
        tuple(Statement(item.text, item.source_ids) for item in reply.statements),
    )


def parse_plan(raw: str) -> tuple[str, ...]:
    searches = tuple(text.strip() for text in _read(_PlanReply, raw).searches)
    if not 1 <= len(searches) <= MAX_SEARCHES or not all(
        1 <= len(text) <= MAX_SEARCH_CHARACTERS for text in searches
    ):
        raise LlmFailure(LlmFailureKind.INVALID_REPLY)
    return searches


def parse_verify(raw: str, count: int) -> tuple[bool, ...]:
    """The results in the order of the statements, exactly one for each."""
    results = sorted(_read(_VerifyReply, raw).results, key=lambda item: item.index)
    if [item.index for item in results] != list(range(count)):
        raise LlmFailure(LlmFailureKind.INVALID_REPLY)
    return tuple(item.supported for item in results)
