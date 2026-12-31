"""Session state (C-03) and the one lock of the process (C-04)."""

import asyncio
import datetime as dt
import threading
from collections.abc import Callable
from dataclasses import dataclass
from typing import Literal

from borrowbay.domain import (
    BookingId,
    EquipmentId,
    Field,
    MemberId,
    OperationType,
    PendingActionId,
    SessionId,
    Slot,
    TurnId,
)
from borrowbay.ids import IdSource

FIRST_MEMBER = MemberId("maya")


@dataclass(frozen=True, slots=True)
class Context:
    equipment_id: EquipmentId | None = None
    date: dt.date | None = None
    start_time: dt.time | None = None


@dataclass(frozen=True, slots=True)
class PendingReserve:
    pending_action_id: PendingActionId
    member_id: MemberId
    slot: Slot


@dataclass(frozen=True, slots=True)
class PendingCancel:
    pending_action_id: PendingActionId
    member_id: MemberId
    booking_id: BookingId


PendingAction = PendingReserve | PendingCancel


@dataclass(frozen=True, slots=True)
class LastConfirmed:
    pending_action_id: PendingActionId
    action_type: Literal["Reserve", "Cancel"]
    booking_id: BookingId


@dataclass(frozen=True, slots=True)
class Candidate:
    equipment_id: EquipmentId
    start_time: dt.time


@dataclass(frozen=True, slots=True)
class Continuation:
    type: OperationType
    equipment_id: EquipmentId | None = None
    start_time: dt.time | None = None
    missing: tuple[Field, ...] = ()
    candidates: tuple[Candidate, ...] = ()


@dataclass(frozen=True, slots=True)
class RetrySnapshot:
    message: str
    context: Context
    continuation: Continuation | None


@dataclass(slots=True)
class Session:
    session_id: SessionId
    epoch: int
    member_id: MemberId
    active_turn_id: TurnId | None = None
    context: Context = Context()
    pending_action: PendingAction | None = None
    last_confirmed: LastConfirmed | None = None
    continuation: Continuation | None = None
    retry: RetrySnapshot | None = None

    def restart(self, member_id: MemberId) -> None:
        """Clear everything. The new epoch makes earlier requests and replies old."""
        self.epoch += 1
        self.member_id = member_id
        self.active_turn_id = None
        self.context = Context()
        self.pending_action = None
        self.last_confirmed = None
        self.continuation = None
        self.retry = None


def another_time(slot: Slot) -> Continuation:
    """The next message can ask for the same instrument at another time."""
    return Continuation(
        OperationType.RESERVE, slot.equipment_id, missing=(Field.START_TIME,)
    )


class SessionStore:
    def __init__(self, ids: IdSource) -> None:
        self._ids = ids
        self._sessions: dict[SessionId, Session] = {}
        self._lock = threading.Lock()

    def start(self) -> Session:
        session = Session(SessionId(self._ids.new()), epoch=1, member_id=FIRST_MEMBER)
        self._sessions[session.session_id] = session
        return session

    def find(self, session_id: SessionId) -> Session | None:
        return self._sessions.get(session_id)

    def clear_all(self) -> None:
        for session in self._sessions.values():
            session.restart(FIRST_MEMBER)

    async def critical[T](self, step: Callable[[], T]) -> T:
        """Run a step that cannot await, alone in the process.

        The worker thread takes the lock, so a cancelled request cannot release it
        while its step still runs. A step that waits for the lock runs too.
        """

        def locked() -> T:
            with self._lock:
                return step()

        return await asyncio.shield(asyncio.to_thread(locked))
