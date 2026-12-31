"""A request that ends early, as at the end of the server (03, section 3.1)."""

import asyncio
import json
import threading
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

import pytest

from borrowbay.domain import TurnId
from borrowbay.ids import IdSource
from borrowbay.llm.port import NoOperation, Proposal
from borrowbay.schedule.reader import ScheduleReader
from borrowbay.session import Session, SessionStore
from borrowbay.settings import Settings
from borrowbay.turns.messages import MessageTurns
from tests.support.app import build
from tests.support.llm import PATIENCE_SECONDS, Held, ScriptedLlm


class CancellingSessions(SessionStore):
    """Cancels a request while its critical step with a given number waits."""

    def __init__(self, ids: IdSource) -> None:
        super().__init__(ids)
        self.request: asyncio.Task[Any] | None = None
        self.cancel_at = 0  # 0 = never
        self.times = 1
        self.step_ended = threading.Event()

    async def critical[T](self, step: Callable[[], T]) -> T:
        self.cancel_at -= 1
        if self.cancel_at != 0:
            return await super().critical(step)

        def watched_step() -> T:
            try:
                return step()
            finally:
                self.step_ended.set()

        self._lock.acquire()  # so the step waits until the request is cancelled
        asyncio.get_running_loop().call_soon(self._cancel)
        return await super().critical(watched_step)

    def _cancel(self) -> None:
        assert self.request is not None
        self.request.cancel()
        self.times -= 1
        # The request sees the end of its wait before the step can run.
        loop = asyncio.get_running_loop()
        after = self._cancel if self.times else self._lock.release
        loop.call_soon(loop.call_soon, after)


@dataclass
class Turns:
    sessions: CancellingSessions
    messages: MessageTurns
    session: Session

    async def send_and_cancel(self, *, at: int = 0, held: Any = None) -> None:
        """Cancel at a critical step, or while the model works on `held`."""
        self.sessions.cancel_at = at
        sent = self.messages.send(self.session.session_id, 1, "Hello")
        request = self.sessions.request = asyncio.create_task(sent)
        if held is not None:
            await asyncio.to_thread(held.wait_for_call)
            request.cancel()
        with pytest.raises(asyncio.CancelledError):
            await request
        if at:
            ended = self.sessions.step_ended.wait
            assert await asyncio.to_thread(ended, PATIENCE_SECONDS)
            await self.sessions.critical(lambda: None)  # after the step


@pytest.fixture
def turns(settings: Settings, llm: ScriptedLlm) -> Turns:
    _, parts = build(settings, llm)
    sessions = CancellingSessions(parts.ids)
    messages = MessageTurns(
        sessions=sessions,
        llm=llm,
        reader=ScheduleReader(parts.connect_read),
        search=None,
        log=parts.log,
        clock=parts.clock,
        ids=parts.ids,
    )
    return Turns(sessions, messages, sessions.start())


def codes(settings: Settings) -> list[str]:
    lines = settings.log_path.read_text(encoding="utf-8").splitlines()
    return [json.loads(line)["decision"].partition(":")[0] for line in lines]


@pytest.mark.task("ENB-06", "BR-25")
@pytest.mark.parametrize(
    ("step", "calls", "code"),
    [
        pytest.param(1, 0, "discarded", id="start of the turn"),
        pytest.param(2, 1, "discarded", id="after the model"),
        pytest.param(3, 1, "not_run", id="end of the turn"),
    ],
)
def test_request_cancelled_at_a_critical_step_frees_the_session(
    settings: Settings, llm: ScriptedLlm, turns: Turns, step: int, calls: int, code: str
) -> None:
    llm.will_give(*[NoOperation()] * (calls + 1))

    async def scenario() -> None:
        await turns.send_and_cancel(at=step)

        assert len(llm.requests) == calls
        assert turns.session.active_turn_id is None
        assert turns.session.retry is None
        assert codes(settings) == [code]
        again = await turns.messages.send(turns.session.session_id, 1, "Hello")
        assert again.reply.kind == "text"

    asyncio.run(scenario())
    assert codes(settings) == [code, "not_run"]


@pytest.mark.task("ENB-06", "BR-25")
def test_request_cancelled_while_the_model_works_frees_the_session(
    settings: Settings, llm: ScriptedLlm, turns: Turns
) -> None:
    held: Held[Proposal] = Held(NoOperation())
    llm.will_give(held)

    async def scenario() -> None:
        await turns.send_and_cancel(held=held)

        assert turns.session.active_turn_id is None
        assert turns.session.retry is None
        retried = await turns.messages.retry(turns.session.session_id, 1)
        assert (retried.turn_id, retried.reply.kind) == (None, "discarded")

    asyncio.run(scenario())
    assert codes(settings) == ["discarded"]


@pytest.mark.task("BR-25")
@pytest.mark.parametrize("times", [1, 2, 3])
def test_request_cancelled_several_times_at_its_start_frees_the_session(
    settings: Settings,
    turns: Turns,
    caplog: pytest.LogCaptureFixture,
    times: int,
) -> None:
    turns.sessions.times = times

    async def scenario() -> None:
        await turns.send_and_cancel(at=1)
        for _ in range(100):  # the end of the turn does not wait for the request
            await asyncio.sleep(0.01)
            if turns.session.active_turn_id is None:
                break
        assert turns.session.active_turn_id is None
        assert turns.session.retry is None

    asyncio.run(scenario())
    assert codes(settings) == ["discarded"]
    assert caplog.text == ""


@pytest.mark.task("ENB-06")
def test_cancelled_second_request_leaves_the_active_turn(
    settings: Settings, turns: Turns
) -> None:
    turns.session.active_turn_id = TurnId("the first request")

    asyncio.run(turns.send_and_cancel(at=1))

    assert turns.session.active_turn_id == "the first request"
    assert not settings.log_path.exists()
