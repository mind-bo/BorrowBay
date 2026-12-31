"""The hosted model, behind the chat completions interface of OpenRouter."""

import datetime as dt
import json
from collections.abc import Callable, Coroutine, Sequence
from pathlib import Path
from typing import Any

from borrowbay.domain import Instrument, Passage
from borrowbay.hosted_service import Call, HostedService, pinned
from borrowbay.llm.port import (
    ComposedAnswer,
    ComposeRequest,
    LlmFailure,
    LlmFailureKind,
    Proposal,
    ProposeRequest,
    Statement,
)
from borrowbay.llm.schema import (
    COMPOSE_SCHEMA,
    PLAN_SCHEMA,
    PROPOSE_SCHEMA,
    VERIFY_SCHEMA,
    parse_compose,
    parse_plan,
    parse_propose,
    parse_verify,
)
from borrowbay.settings import Settings

PROMPTS = Path(__file__).with_name("prompts")


class HostedLlmClient:
    """The four calls are plain functions that end before the request starts.

    So no frame of a failure has a question, a passage or an answer.
    """

    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._service = HostedService(settings)

    def propose(self, request: ProposeRequest) -> Coroutine[Any, Any, Proposal]:
        message = _propose_message(request)
        return self._ask(self._call("propose", PROPOSE_SCHEMA, message, parse_propose))

    def plan(
        self, question: str, instruments: Sequence[Instrument]
    ) -> Coroutine[Any, Any, tuple[str, ...]]:
        message = {"question": question, "instruments": _instruments(instruments)}
        return self._ask(self._call("plan", PLAN_SCHEMA, message, parse_plan))

    def compose(self, request: ComposeRequest) -> Coroutine[Any, Any, ComposedAnswer]:
        message = _compose_message(request)
        sent = [passage.passage_id for passage in request.passages]
        return self._ask(
            self._call(
                "compose", COMPOSE_SCHEMA, message, lambda raw: parse_compose(raw, sent)
            )
        )

    def verify(
        self, statements: Sequence[Statement], passages: Sequence[Passage]
    ) -> Coroutine[Any, Any, tuple[bool, ...]]:
        message = _verify_message(statements, passages)
        count = len(statements)
        return self._ask(
            self._call(
                "verify", VERIFY_SCHEMA, message, lambda raw: parse_verify(raw, count)
            )
        )

    async def _ask[Result](self, call: Call[Result]) -> Result:
        answered = await self._service.ask(call)
        if isinstance(answered, LlmFailureKind):
            raise LlmFailure(answered)
        return answered

    def _call[Result](
        self,
        name: str,
        schema: dict[str, Any],
        user_message: dict[str, Any],
        parse: Callable[[str], Result],
    ) -> Call[Result]:
        settings = self._settings
        reasoning: str = settings.llm_reasoning
        max_tokens = settings.llm_max_tokens
        if name != "propose" and settings.answer_steps == "full":
            reasoning = settings.answer_reasoning
            max_tokens = settings.answer_max_tokens
        prompt = (PROMPTS / f"{name}.md").read_text(encoding="utf-8")
        body: dict[str, Any] = {
            "model": settings.llm_model,
            "messages": [
                {"role": "system", "content": prompt},
                {
                    "role": "user",
                    "content": json.dumps(user_message, ensure_ascii=False),
                },
            ],
            "temperature": 0,
            "max_completion_tokens": max_tokens,
            "response_format": {
                "type": "json_schema",
                "json_schema": {"name": name, "strict": True, "schema": schema},
            },
        }
        # Only OpenRouter knows these fields. For its host, the settings demand
        # a provider.
        if settings.llm_provider:
            body["provider"] = pinned(settings.llm_provider) | {
                "require_parameters": True
            }
            if reasoning != "omit":
                body["reasoning"] = {"effort": reasoning}
        return Call(
            f"LLM {name}",
            "/chat/completions",
            settings.llm_timeout_seconds,
            body,
            lambda reply: _read(reply, parse),
        )


def _read[Result](
    reply: Any, parse: Callable[[str], Result]
) -> Result | LlmFailureKind:
    """The parsed text of the model, or the failure that the body of a 200 holds."""
    match reply:
        case {"choices": [{"error": error}, *_]} if error is not None:
            return LlmFailureKind.UNAVAILABLE
        case {
            "choices": [
                {"finish_reason": "stop", "message": {"content": str(content)}},
                *_,
            ]
        }:
            try:
                return parse(content)
            except LlmFailure as failure:
                return failure.kind
        case _:
            return LlmFailureKind.INVALID_REPLY


def _propose_message(request: ProposeRequest) -> dict[str, Any]:
    context, continuation = request.context, request.continuation
    return {
        "today": _day(request.today),
        "booking_day": _day(request.booking_day),
        "instruments": _instruments(request.instruments),
        "context": {
            "equipment_id": context.equipment_id,
            "date": context.date.isoformat() if context.date else None,
            "start_time": _time(context.start_time),
        },
        "continuation": continuation
        and {
            "type": continuation.type,
            "equipment_id": continuation.equipment_id,
            "start_time": _time(continuation.start_time),
            "missing": continuation.missing,
            "candidates": [
                {
                    "equipment_id": candidate.equipment_id,
                    "start_time": _time(candidate.start_time),
                }
                for candidate in continuation.candidates
            ],
        },
        "message": request.message,
    }


def _compose_message(request: ComposeRequest) -> dict[str, Any]:
    return {
        "message": request.message,
        "question": request.question,
        "passages": list(map(_passage, request.passages)),
    }


def _verify_message(
    statements: Sequence[Statement], passages: Sequence[Passage]
) -> dict[str, Any]:
    return {
        "statements": [
            {
                "index": index,
                "text": statement.text,
                "passages": [
                    _passage(passage)
                    for passage in passages
                    if passage.passage_id in statement.source_ids
                ],
            }
            for index, statement in enumerate(statements)
        ]
    }


def _instruments(instruments: Sequence[Instrument]) -> list[dict[str, str]]:
    return [{"id": item.equipment_id, "name": item.name} for item in instruments]


def _passage(passage: Passage) -> dict[str, Any]:
    return {
        "id": passage.passage_id,
        "source_type": passage.source_type,
        "title": passage.title,
        "section": passage.section,
        "scope": passage.scope,
        "effective_date": passage.effective_date.isoformat(),
        "text": passage.text,
    }


def _day(date: dt.date) -> dict[str, str]:
    return {"date": date.isoformat(), "weekday": f"{date:%A}"}


def _time(time_of_day: dt.time | None) -> str | None:
    return None if time_of_day is None else f"{time_of_day:%H:%M}"
