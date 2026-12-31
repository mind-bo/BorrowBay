"""Send and Retry. This module asks the model, so it must not reach a write function."""

import asyncio
import datetime as dt
import logging
from collections.abc import Callable, Coroutine, Iterator, Sequence
from contextlib import contextmanager, suppress
from dataclasses import dataclass
from time import monotonic
from typing import Any, Literal

from borrowbay import texts
from borrowbay.clock import Clock
from borrowbay.documents.retrieval import LibrarySearch, Retrieval
from borrowbay.documents.search import search_text
from borrowbay.domain import SessionId, TurnId
from borrowbay.ids import IdSource
from borrowbay.lab import INSTRUMENTS
from borrowbay.llm.port import (
    ComposeRequest,
    LanguageModel,
    LlmFailure,
    LlmFailureKind,
    ProposedOperation,
    ProposeRequest,
    SingleProposal,
)
from borrowbay.replies import (
    DiscardedReply,
    ErrorReply,
    SessionEndedReply,
    TurnActiveReply,
    TurnResult,
)
from borrowbay.request_log import LogEntry, RequestLog
from borrowbay.schedule.reader import ScheduleReader, ScheduleUnavailable
from borrowbay.session import (
    PendingReserve,
    RetrySnapshot,
    Session,
    SessionStore,
    another_time,
)
from borrowbay.turns.evidence import LibraryResult
from borrowbay.turns.proposal_check import RuleQuestion, as_one, check, context_after
from borrowbay.turns.results import Ending, result_for, result_for_old
from borrowbay.turns.rule_answers import no_passage, rule_answer
from borrowbay.turns.schedule_answers import ScheduleAnswers, ScheduleRequest

logger = logging.getLogger(__name__)

NO_REPLY = ErrorReply(
    texts.NO_REPLY_TITLE, texts.NO_REPLY, retry="message", review_open=False
)
NOT_USABLE = ErrorReply(
    texts.NOT_USABLE_TITLE, texts.NOT_USABLE, retry="message", review_open=False
)
NOT_READ = ErrorReply(
    texts.NOT_READ_TITLE, texts.NOT_READ, retry="message", review_open=False
)


class _Late(Exception):
    """The session went on without this turn (BR-31)."""


@dataclass(slots=True)
class _Turn:
    session: Session
    epoch: int
    turn_id: TurnId
    snapshot: RetrySnapshot
    deadline: float
    proposal: SingleProposal | None = None

    def is_current(self) -> bool:
        session = self.session
        return session.epoch == self.epoch and session.active_turn_id == self.turn_id


class MessageTurns:
    def __init__(  # noqa: PLR0913
        self,
        sessions: SessionStore,
        llm: LanguageModel,
        reader: ScheduleReader,
        search: LibrarySearch | None,
        log: RequestLog,
        clock: Clock,
        ids: IdSource,
        turn_limit_seconds: float = 90,
        answer_steps: Literal["compose", "full"] = "full",
    ) -> None:
        self._sessions = sessions
        self._llm = llm
        self._reader = reader
        self._search = search
        self._log = log
        self._clock = clock
        self._ids = ids
        self._turn_limit_seconds = turn_limit_seconds
        self._answer_steps = answer_steps

    async def send(self, session_id: SessionId, epoch: int, text: str) -> TurnResult:
        def new_message(session: Session) -> RetrySnapshot:
            _close_review(session)
            return RetrySnapshot(text, session.context, session.continuation)

        return await self._handle(session_id, epoch, new_message)

    async def retry(self, session_id: SessionId, epoch: int) -> TurnResult:
        return await self._handle(session_id, epoch, _restore)

    async def _handle(
        self,
        session_id: SessionId,
        epoch: int,
        message_of: Callable[[Session], RetrySnapshot | None],
    ) -> TurnResult:
        beginning = asyncio.create_task(
            self._sessions.critical(lambda: self._begin(session_id, epoch, message_of))
        )
        try:
            turn = await asyncio.shield(beginning)
            if isinstance(turn, TurnResult):
                return turn
            last_step = await self._find_last_step(turn)
        except asyncio.CancelledError as error:
            # Another cancel ends this wait only.
            with suppress(asyncio.CancelledError):
                await asyncio.shield(self._discard_begun(beginning))
            # The frames below have the answer that is not checked.
            raise error.with_traceback(None) from None
        return await self._sessions.critical(lambda: self._end(turn, last_step))

    async def _discard_begun(self, beginning: asyncio.Task[_Turn | TurnResult]) -> None:
        begun = await beginning  # it can still wait for the lock
        if isinstance(begun, _Turn):
            await self._sessions.critical(lambda: self._discard(begun))

    def _begin(
        self,
        session_id: SessionId,
        epoch: int,
        message_of: Callable[[Session], RetrySnapshot | None],
    ) -> _Turn | TurnResult:
        session = self._sessions.find(session_id)
        if session is None or session.epoch != epoch:
            reply = SessionEndedReply(texts.SESSION_ENDED)
            return result_for_old(session_id, epoch, None, reply)
        if session.active_turn_id is not None:
            return result_for(session, None, TurnActiveReply())
        snapshot = message_of(session)
        if snapshot is None:
            return result_for(session, None, DiscardedReply())
        turn_id = TurnId(self._ids.new())
        session.retry = snapshot
        session.active_turn_id = turn_id
        deadline = monotonic() + self._turn_limit_seconds
        return _Turn(session, epoch, turn_id, snapshot, deadline)

    async def _find_last_step(self, turn: _Turn) -> Callable[[], Ending]:
        try:
            return await self._ask(turn)
        except Exception as error:  # noqa: BLE001 - `_end` makes the reply
            failure = error

            def fail() -> Ending:
                raise failure

            return fail

    async def _ask(self, turn: _Turn) -> Callable[[], Ending]:
        """Call the model. The result is the last step, which needs the lock."""
        request = self._request(turn.snapshot)
        proposed = await _in_time(turn, self._llm.propose(request))
        proposal = as_one(proposed, request.instruments)
        turn.proposal = proposal
        checked = await self._step(
            turn, lambda: check(proposal, request.instruments, request.booking_day)
        )
        if not isinstance(checked, RuleQuestion):
            return lambda: self._act(turn, checked, request)
        return await self._answer(turn, checked)

    async def _answer(self, turn: _Turn, asked: RuleQuestion) -> Callable[[], Ending]:
        """`plan`, the search, `compose` and `verify` (C-15)."""
        context = context_after(turn.snapshot.context, asked)
        found = await self._find_passages(turn, asked)
        passages = found.sent()
        if not passages:
            return lambda: no_passage(found, context)
        request = ComposeRequest(turn.snapshot.message, asked.question, passages)
        with _measured(found.milliseconds, "compose"):
            answer = await self._wait(turn, self._llm.compose(request))
        supported = (True,) * len(answer.statements)
        if self._answer_steps == "full" and answer.statements:
            with _measured(found.milliseconds, "verify"):
                supported = await self._wait(
                    turn, self._llm.verify(answer.statements, passages)
                )
        return lambda: rule_answer(answer, supported, found, context)

    async def _find_passages(self, turn: _Turn, asked: RuleQuestion) -> LibraryResult:
        """Search each planned text one time, or one text without a plan."""
        milliseconds: dict[str, int] = {}
        planned: Sequence[str] = ()
        if self._answer_steps == "full":
            with _measured(milliseconds, "plan"), suppress(LlmFailure):
                planned = await _in_time(
                    turn, self._llm.plan(asked.question, INSTRUMENTS)
                )
            await self._require_time(turn)
        plan_failed = self._answer_steps == "full" and not planned
        if plan_failed:
            logger.warning("Search fallback: no_plan")
        searches = tuple(dict.fromkeys(planned)) or (
            search_text(turn.snapshot.message, asked.instrument),
        )
        with _measured(milliseconds, "search"):
            retrieval = await self._wait(
                turn, self._search_library(searches, asked.question)
            )
        fallbacks = (*retrieval.fallbacks, *(["no_plan"] if plan_failed else []))
        return LibraryResult(searches, retrieval, fallbacks, milliseconds)

    async def _wait[T](self, turn: _Turn, call: Coroutine[Any, Any, T]) -> T:
        """The result of a service, if the turn can go on with it."""
        result = await _in_time(turn, call)
        await self._require_time(turn)
        return result

    async def _require_time(self, turn: _Turn) -> None:
        """A turn that is late or has no time left asks nothing more."""
        await self._step(turn, lambda: None)
        if monotonic() >= turn.deadline:
            raise LlmFailure(LlmFailureKind.TIMEOUT)

    async def _step[T](self, turn: _Turn, step: Callable[[], T]) -> T:
        def step_of_current_turn() -> T:
            if not turn.is_current():
                raise _Late
            return step()

        return await self._sessions.critical(step_of_current_turn)

    def _request(self, snapshot: RetrySnapshot) -> ProposeRequest:
        return ProposeRequest(
            message=snapshot.message,
            today=self._clock.today(),
            booking_day=self._clock.booking_day(),
            instruments=INSTRUMENTS,
            context=snapshot.context,
            continuation=snapshot.continuation,
        )

    async def _search_library(
        self, searches: Sequence[str], question: str
    ) -> Retrieval:
        if self._search is None:
            raise RuntimeError("The library cannot be used")
        return await self._search.search(searches, question)

    def _act(
        self, turn: _Turn, checked: ScheduleRequest, request: ProposeRequest
    ) -> Ending:
        return ScheduleAnswers(
            reader=self._reader,
            instruments=request.instruments,
            booking_day=request.booking_day,
            member_id=turn.session.member_id,
            context=request.context,
            ids=self._ids,
        ).answer(checked)

    def _end(self, turn: _Turn, last_step: Callable[[], Ending]) -> TurnResult:
        """Change the session, write the entry and give the reply, all or nothing."""
        if not turn.is_current():
            return self._discard(turn)
        try:
            ending = last_step()
            if monotonic() >= turn.deadline:
                raise LlmFailure(LlmFailureKind.TIMEOUT)
        except LlmFailure as failure:
            is_invalid = failure.kind is LlmFailureKind.INVALID_REPLY
            reply = NOT_USABLE if is_invalid else NO_REPLY
            return self._fail(turn, reply, "failed_llm: the turn failed")
        except ScheduleUnavailable:
            return self._fail(turn, NOT_READ, "failed_read: no answer of the schedule")
        except Exception:
            logger.exception("The turn failed")
            return self._fail(turn, NOT_USABLE, "failed_internal: unexpected error")
        session = turn.session
        session.context = ending.context
        session.continuation = ending.continuation
        session.pending_action = ending.pending_action
        session.retry = None
        session.active_turn_id = None
        self._record(turn, ending.decision, ending.source_ids)
        return result_for(session, turn.turn_id, ending.reply)

    def _fail(self, turn: _Turn, reply: ErrorReply, decision: str) -> TurnResult:
        """Leave the session as it was, so that Retry can handle the message again."""
        turn.session.active_turn_id = None
        self._record(turn, f"{decision}; the bookings did not change")
        return result_for(turn.session, turn.turn_id, reply)

    def _discard(self, turn: _Turn) -> TurnResult:
        if turn.is_current():  # the request was cancelled
            turn.session.active_turn_id = None
            turn.session.retry = None
        self._record(turn, "discarded: the session went on without this turn")
        return result_for_old(
            turn.session.session_id, turn.epoch, turn.turn_id, DiscardedReply()
        )

    def _record(
        self, turn: _Turn, decision: str, source_ids: tuple[str, ...] = ()
    ) -> None:
        proposed = _logged(turn.proposal)
        request_id = self._ids.new()
        self._log.record(LogEntry(request_id, source_ids, proposed, decision, ()))


@contextmanager
def _measured(milliseconds: dict[str, int], step: str) -> Iterator[None]:
    started = monotonic()
    yield
    milliseconds[step] = round((monotonic() - started) * 1000)


async def _in_time[T](turn: _Turn, call: Coroutine[Any, Any, T]) -> T:
    """Wait for a service, but not longer than the limit of the turn."""
    try:
        async with asyncio.timeout(turn.deadline - monotonic()):
            return await call
    except TimeoutError as error:
        raise LlmFailure(LlmFailureKind.TIMEOUT) from error


def _close_review(session: Session) -> None:
    if isinstance(session.pending_action, PendingReserve):
        session.continuation = another_time(session.pending_action.slot)
    session.pending_action = None


def _restore(session: Session) -> RetrySnapshot | None:
    if session.retry is not None:
        session.context = session.retry.context
        session.continuation = session.retry.continuation
    return session.retry


def _logged(proposal: SingleProposal | None) -> dict[str, str | int] | None:
    """The values of the proposal without `question`, which has words of the message."""
    if not isinstance(proposal, ProposedOperation):
        return None
    values: dict[str, str | int | None] = {
        "type": proposal.type,
        "equipment": proposal.equipment,
        "date": proposal.date.isoformat() if proposal.date else None,
        "start_time": _hours_and_minutes(proposal.start_time),
        "duration_minutes": proposal.duration_minutes,
        "booking_id": proposal.booking_id,
    }
    return {name: value for name, value in values.items() if value is not None}


def _hours_and_minutes(time: dt.time | None) -> str | None:
    return None if time is None else time.isoformat(timespec="minutes")
