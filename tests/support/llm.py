"""A scripted language model."""

import asyncio
import threading
from collections import deque
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from typing import Any

from borrowbay.domain import Instrument, Passage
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
    parse_compose,
    parse_plan,
    parse_propose,
    parse_verify,
)

PATIENCE_SECONDS = 10


class Held[T]:
    """A result that waits until the test releases it."""

    def __init__(self, result: T | str | LlmFailureKind) -> None:
        self._result = result
        self._called = threading.Event()
        self._released = asyncio.Event()
        self._loop: asyncio.AbstractEventLoop | None = None

    @property
    def result(self) -> T | str | LlmFailureKind:
        return self._result

    def wait_for_call(self) -> None:
        assert self._called.wait(PATIENCE_SECONDS), "The model was not called"

    def release(self) -> None:
        assert self._loop is not None, "The model was not called"
        self._loop.call_soon_threadsafe(self._released.set)

    async def wait_for_release(self) -> None:
        self._loop = asyncio.get_running_loop()
        self._called.set()
        # The deadline of the application can end this wait, as it ends a real call.
        async with asyncio.timeout(PATIENCE_SECONDS):
            await self._released.wait()


@dataclass(frozen=True)
class PlanRequest:
    question: str
    instruments: tuple[Instrument, ...]


@dataclass(frozen=True)
class VerifyRequest:
    statements: tuple[Statement, ...]
    passages: tuple[Passage, ...]


type Result[T] = T | str | LlmFailureKind | Exception | Held[T]


@dataclass
class _Script[Request, Reply]:
    """The results for one kind of call, in order."""

    parse: Callable[[str, Request], Reply]
    requests: list[Request] = field(default_factory=list)
    results: deque[Result[Reply]] = field(default_factory=deque)
    unexpected: list[Request] = field(default_factory=list)

    async def play(self, request: Request) -> Reply:
        self.requests.append(request)
        if not self.results:
            self.unexpected.append(request)
            raise AssertionError("Unexpected call of the model")
        result = self.results.popleft()
        if isinstance(result, Held):
            await result.wait_for_release()
            result = result.result
        if isinstance(result, LlmFailureKind):
            raise LlmFailure(result)
        if isinstance(result, Exception):
            raise result
        if isinstance(result, str):
            return self.parse(result, request)
        return result


class ScriptedLlm:
    """Gives its results in order: a value, a raw text, a failure or a wait.

    Without a result for them, `plan` is not available and `verify` supports each
    statement. So a test of another part gets the answer that it composes.
    """

    def __init__(self) -> None:
        self._propose = _Script[ProposeRequest, Proposal](
            lambda raw, _: parse_propose(raw)
        )
        self._plan = _Script[PlanRequest, tuple[str, ...]](
            lambda raw, _: parse_plan(raw)
        )
        self._verify = _Script[VerifyRequest, tuple[bool, ...]](
            lambda raw, request: parse_verify(raw, len(request.statements))
        )
        self._compose = _Script[ComposeRequest, ComposedAnswer](
            lambda raw, request: parse_compose(
                raw, [passage.passage_id for passage in request.passages]
            )
        )

    @property
    def requests(self) -> list[ProposeRequest]:
        return self._propose.requests

    @property
    def compose_requests(self) -> list[ComposeRequest]:
        return self._compose.requests

    @property
    def plan_requests(self) -> list[PlanRequest]:
        return self._plan.requests

    @property
    def verify_requests(self) -> list[VerifyRequest]:
        return self._verify.requests

    @property
    def calls(self) -> int:
        return sum(len(script.requests) for script in self._scripts)

    @property
    def _scripts(self) -> list[_Script[Any, Any]]:
        return [self._propose, self._plan, self._compose, self._verify]

    def will_give(self, *results: Result[Proposal]) -> None:
        self._propose.results.extend(results)

    def will_compose(self, *results: Result[ComposedAnswer]) -> None:
        self._compose.results.extend(results)

    def will_plan(self, *results: Result[tuple[str, ...]]) -> None:
        self._plan.results.extend(results)

    def will_verify(self, *results: Result[tuple[bool, ...]]) -> None:
        self._verify.results.extend(results)

    async def propose(self, request: ProposeRequest) -> Proposal:
        return await self._propose.play(request)

    async def compose(self, request: ComposeRequest) -> ComposedAnswer:
        return await self._compose.play(request)

    async def plan(
        self, question: str, instruments: Sequence[Instrument]
    ) -> tuple[str, ...]:
        if not self._plan.results:
            self.will_plan(LlmFailureKind.UNAVAILABLE)
        return await self._plan.play(PlanRequest(question, tuple(instruments)))

    async def verify(
        self, statements: Sequence[Statement], passages: Sequence[Passage]
    ) -> tuple[bool, ...]:
        if not self._verify.results:
            self.will_verify((True,) * len(statements))
        request = VerifyRequest(tuple(statements), tuple(passages))
        return await self._verify.play(request)

    def expect_all_used(self) -> None:
        # The application turns an exception into a reply, so the test looks here too.
        for script in self._scripts:
            assert script.unexpected == [], "Unexpected call of the model"
            assert list(script.results) == [], "Unused result of the model"
