"""Confirm, Back, member switch and Reset. This module never asks the model."""

import logging
from collections.abc import Callable
from dataclasses import dataclass

from borrowbay import texts
from borrowbay.domain import (
    Booking,
    BookingId,
    BookingStatus,
    Instrument,
    MemberId,
    PendingActionId,
    SessionId,
    Slot,
    TurnId,
)
from borrowbay.ids import IdSource
from borrowbay.lab import INSTRUMENTS, MEMBER_NAMES
from borrowbay.replies import (
    BookingView,
    CancelledReply,
    ConflictReply,
    DemoResetReply,
    DiscardedReply,
    ErrorReply,
    MemberSwitchedReply,
    Reply,
    ReviewClosedReply,
    SavedReply,
    SessionEndedReply,
    TurnResult,
    booking_view,
    slot_view,
)
from borrowbay.request_log import LogEntry, RequestLog, logged_slot
from borrowbay.schedule.reader import ScheduleReader
from borrowbay.schedule.writer import BookingService, Saved
from borrowbay.session import (
    LastConfirmed,
    PendingAction,
    PendingCancel,
    PendingReserve,
    Session,
    SessionStore,
    another_time,
)
from borrowbay.turns.results import result_for, result_for_old

logger = logging.getLogger(__name__)

NOT_OPEN = ReviewClosedReply(texts.REVIEW_CLOSED, "not_open")
_INSTRUMENT_OF = {item.equipment_id: item for item in INSTRUMENTS}


@dataclass(frozen=True, slots=True)
class _Decided:
    reply: Reply
    decision: str
    changed: tuple[BookingId, ...] = ()


class DecisionTurns:
    def __init__(
        self,
        sessions: SessionStore,
        bookings: BookingService,
        reader: ScheduleReader,
        log: RequestLog,
        ids: IdSource,
    ) -> None:
        self._sessions = sessions
        self._bookings = bookings
        self._reader = reader
        self._log = log
        self._ids = ids

    async def confirm(
        self, session_id: SessionId, epoch: int, action: PendingActionId
    ) -> TurnResult:
        def confirm(session: Session) -> _Decided | None:
            return self._confirm(session, action)

        return await self._decide(session_id, epoch, "confirm", confirm)

    async def back(
        self, session_id: SessionId, epoch: int, action: PendingActionId
    ) -> TurnResult:
        def back(session: Session) -> _Decided | None:
            return _back(session, action)

        return await self._decide(session_id, epoch, "back", back)

    async def switch_member(
        self, session_id: SessionId, epoch: int, member: MemberId
    ) -> TurnResult:
        def step() -> TurnResult:
            session = self._current(session_id, epoch)
            if session is None:
                return _ended(session_id, epoch)
            if session.member_id == member:
                return result_for(session, None, DiscardedReply())
            session.restart(member)
            reply = MemberSwitchedReply(texts.now_member(MEMBER_NAMES[member]))
            return result_for(session, None, reply)

        return await self._sessions.critical(step)

    async def reset(self, session_id: SessionId, epoch: int) -> TurnResult:
        def step() -> TurnResult:
            session = self._current(session_id, epoch)
            if session is None:
                return _ended(session_id, epoch)
            try:
                self._bookings.reset()
            except Exception:
                logger.exception("The demo was not reset")
                has_review = session.pending_action is not None
                reply = ErrorReply(
                    texts.NOT_RESET_TITLE, texts.NOT_RESET, "reset", has_review
                )
                return result_for(session, None, reply)
            self._sessions.clear_all()
            return result_for(session, None, DemoResetReply(texts.DEMO_RESET))

        return await self._sessions.critical(step)

    def _current(self, session_id: SessionId, epoch: int) -> Session | None:
        session = self._sessions.find(session_id)
        return session if session is not None and session.epoch == epoch else None

    async def _decide(
        self,
        session_id: SessionId,
        epoch: int,
        name: str,
        act: Callable[[Session], _Decided | None],
    ) -> TurnResult:
        """Act on an open review, write the entry and give the reply."""

        def step() -> TurnResult:
            session = self._current(session_id, epoch)
            decided = act(session) if session else None
            if decided is None:
                decision = f"review_closed: {name} changed nothing"
                decided = _Decided(NOT_OPEN, decision)
            request_id = self._ids.new()
            self._log.record(
                LogEntry(request_id, (), None, decided.decision, decided.changed)
            )
            if session is None:
                return result_for_old(session_id, epoch, None, decided.reply)
            return result_for(session, TurnId(self._ids.new()), decided.reply)

        return await self._sessions.critical(step)

    def _confirm(self, session: Session, action: PendingActionId) -> _Decided | None:
        """The steps of C-05. None if the action is not open."""
        last = session.last_confirmed
        if last is not None and last.pending_action_id == action:
            return self._repeat(session, last)
        pending = session.pending_action
        if pending is None or pending.pending_action_id != action:
            return None
        return self._commit(session, pending)

    def _commit(self, session: Session, pending: PendingAction) -> _Decided:
        try:
            outcome = self._bookings.commit(pending)
        except Exception:
            logger.exception("The change was not saved")
            reply = ErrorReply(
                texts.NOT_SAVED_TITLE, texts.NOT_SAVED, "confirm", review_open=True
            )
            return _Decided(
                reply,
                f"not_saved_storage: {_logged(pending)} not saved, storage failure",
            )
        session.pending_action = None
        if isinstance(outcome, Saved):
            return _saved(session, pending, outcome.booking)
        if isinstance(pending, PendingReserve):
            session.continuation = another_time(pending.slot)
            return _slot_taken(pending)
        return self._no_longer_active(pending)

    def _no_longer_active(self, pending: PendingCancel) -> _Decided:
        booking = self._find(pending.member_id, pending.booking_id)
        reply = ConflictReply(
            "no_longer_active",
            texts.no_longer_active(pending.booking_id),
            slot_view(_instrument(booking.slot), booking.slot) if booking else None,
            pending.booking_id,
        )
        return _Decided(
            reply,
            f"not_saved_conflict: {_logged(pending)} not saved, booking not active",
        )

    def _repeat(self, session: Session, last: LastConfirmed) -> _Decided:
        """Show the saved result again, from the schedule. Nothing is written."""
        action = last.action_type.lower()
        decision = f"already_saved: {action} {last.booking_id}, nothing changed"
        booking = self._find(session.member_id, last.booking_id)
        if last.action_type == "Cancel":
            return _Decided(self._cancelled_again(session, last, booking), decision)
        if booking is None:
            has_review = session.pending_action is not None
            reply = ErrorReply(
                texts.NOT_READ_TITLE, texts.NOT_READ, "confirm", has_review
            )
            return _Decided(reply, decision)
        if booking.status is BookingStatus.CANCELLED:
            text = texts.saved_and_cancelled(booking.booking_id)
        else:
            text = f"{_booked(booking)} {texts.ALREADY_BOOKED}"
        view = booking_view(_instrument(booking.slot), booking)
        return _Decided(SavedReply(text, view, repeated=True), decision)

    def _cancelled_again(
        self, session: Session, last: LastConfirmed, booking: Booking | None
    ) -> CancelledReply:
        if booking is not None:
            is_free = self._is_free(booking.slot)
            return _cancelled(booking, repeated=True, slot_is_free=is_free)
        view = BookingView(
            last.booking_id, session.member_id, None, BookingStatus.CANCELLED
        )
        text = texts.cancelled_without_slot(last.booking_id)
        return CancelledReply(text, view, repeated=True, slot_free_again=False)

    def _find(self, member_id: MemberId, booking_id: BookingId) -> Booking | None:
        """None if the schedule does not give the booking."""
        try:
            return self._reader.find_owned(member_id, booking_id)
        except Exception:
            logger.exception("The booking was not read")
            return None

    def _is_free(self, slot: Slot) -> bool:
        try:
            return self._reader.active_at(slot) is None
        except Exception:
            logger.exception("The slot was not read")
            return False


def _saved(session: Session, pending: PendingAction, booking: Booking) -> _Decided:
    booking_id = booking.booking_id
    is_reservation = isinstance(pending, PendingReserve)
    session.last_confirmed = LastConfirmed(
        pending.pending_action_id,
        "Reserve" if is_reservation else "Cancel",
        booking_id,
    )
    if not is_reservation:
        reply = _cancelled(booking, repeated=False, slot_is_free=True)
        return _Decided(reply, f"saved: {_logged(pending)}", (booking_id,))
    view = booking_view(_instrument(booking.slot), booking)
    return _Decided(
        SavedReply(_booked(booking), view, repeated=False),
        f"saved: {_logged(pending)} as {booking_id}",
        (booking_id,),
    )


def _slot_taken(pending: PendingReserve) -> _Decided:
    instrument = _instrument(pending.slot)
    reply = ConflictReply(
        "slot_taken",
        texts.slot_taken(instrument, pending.slot),
        slot_view(instrument, pending.slot),
    )
    return _Decided(
        reply, f"not_saved_conflict: {_logged(pending)} not saved, slot taken"
    )


def _back(session: Session, action: PendingActionId) -> _Decided | None:
    """Close the review. None if the action is not open."""
    pending = session.pending_action
    if pending is None or pending.pending_action_id != action:
        return None
    session.pending_action = None
    if isinstance(pending, PendingReserve):
        text = texts.back_on_reservation(_instrument(pending.slot), pending.slot)
    else:
        text = texts.back_on_cancellation(pending.booking_id)
    return _Decided(ReviewClosedReply(text, "back"), f"back: {_logged(pending)} closed")


def _cancelled(
    booking: Booking, *, repeated: bool, slot_is_free: bool
) -> CancelledReply:
    instrument = _instrument(booking.slot)
    return CancelledReply(
        texts.cancelled(instrument, booking, slot_is_free=slot_is_free),
        booking_view(instrument, booking),
        repeated,
        slot_free_again=slot_is_free,
    )


def _booked(booking: Booking) -> str:
    return texts.booked(MEMBER_NAMES[booking.member_id], booking.slot)


def _instrument(slot: Slot) -> Instrument:
    return _INSTRUMENT_OF[slot.equipment_id]


def _logged(pending: PendingAction) -> str:
    if isinstance(pending, PendingReserve):
        return f"reserve {logged_slot(pending.slot)}"
    return f"cancel {pending.booking_id}"


def _ended(session_id: SessionId, epoch: int) -> TurnResult:
    return result_for_old(
        session_id, epoch, None, SessionEndedReply(texts.SESSION_ENDED)
    )
