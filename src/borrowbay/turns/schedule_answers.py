"""Step 6 of C-01: read the schedule and act. Nothing here writes."""

import datetime as dt
from collections.abc import Sequence
from dataclasses import dataclass, replace

from borrowbay import texts
from borrowbay.domain import (
    Booking,
    BookingStatus,
    Field,
    Instrument,
    MemberId,
    OperationType,
    PendingActionId,
)
from borrowbay.ids import IdSource
from borrowbay.lab import MEMBER_NAMES
from borrowbay.llm.port import NoOperation, SeveralOperations
from borrowbay.replies import (
    AvailabilityReply,
    BookingsReply,
    Reply,
    ReviewReply,
    TextReply,
    booking_view,
    slot_view,
)
from borrowbay.request_log import logged_slot
from borrowbay.schedule.reader import ScheduleReader
from borrowbay.session import (
    Candidate,
    Context,
    Continuation,
    PendingCancel,
    PendingReserve,
    another_time,
)
from borrowbay.turns.proposal_check import (
    BookingLookup,
    Cancellation,
    MissingDetails,
    OutsideRules,
    SlotRequest,
    UnknownInstrument,
    context_after,
    continuation_after,
)
from borrowbay.turns.results import Ending

ScheduleRequest = (
    NoOperation
    | SeveralOperations
    | UnknownInstrument
    | OutsideRules
    | MissingDetails
    | BookingLookup
    | SlotRequest
    | Cancellation
)


@dataclass(frozen=True, slots=True)
class ScheduleAnswers:
    """The answers for one turn of one member."""

    reader: ScheduleReader
    instruments: tuple[Instrument, ...]
    booking_day: dt.date
    member_id: MemberId
    context: Context
    ids: IdSource

    def answer(self, request: ScheduleRequest) -> Ending:
        match request:
            case NoOperation():
                reply = TextReply("capabilities", texts.CAPABILITIES)
                return self._end(request, reply, "not_run: no matching operation")
            case SeveralOperations():
                reply = TextReply("one_request", texts.ONE_REQUEST)
                return self._end(request, reply, "not_run: several operations")
            case UnknownInstrument():
                words = texts.number_of_instruments(len(self.instruments))
                reply = TextReply("instruments", words, self.instruments)
                return self._end(request, reply, "not_run: unknown instrument")
            case OutsideRules():
                return self._slot_rules(request)
            case MissingDetails():
                return self._question(request)
            case BookingLookup():
                return self._bookings(request)
            case SlotRequest():
                return self._slot(request)
            case Cancellation():
                return self._cancel(request)

    def _end(self, request: ScheduleRequest, reply: Reply, decision: str) -> Ending:
        """End with the usual effect of the request on the session (C-03)."""
        context = context_after(self.context, request)
        return Ending(reply, decision, context, continuation_after(request))

    def _slot_rules(self, request: OutsideRules) -> Ending:
        if request.type is OperationType.RESERVE:
            words = texts.not_booked(request.rules, self.booking_day)
            reply = TextReply("refusal", words)
        else:
            reply = TextReply("slot_rule", texts.slot_rules(self.booking_day))
        return self._end(request, reply, f"refused: {', '.join(request.rules)}")

    def _question(self, request: MissingDetails) -> Ending:
        needs_list = Field.EQUIPMENT in request.missing
        reply = TextReply(
            "question",
            texts.question_for(request.missing),
            self.instruments if needs_list else None,
        )
        return self._end(request, reply, f"asked: {', '.join(request.missing)} missing")

    def _bookings(self, request: BookingLookup) -> Ending:
        booking_id = request.booking_id
        if booking_id is None:
            bookings = self.reader.list_active(self.member_id)
            if not bookings:
                reply = TextReply("no_match", texts.NO_BOOKINGS)
                return self._end(request, reply, "answered: no active bookings")
            decision = f"answered: {len(bookings)} active bookings"
            table = self._table(texts.LIST_TITLE, bookings)
            return self._end(request, table, decision)
        booking = self.reader.find_owned(self.member_id, booking_id)
        if booking is None:
            reply = TextReply("no_match", texts.no_booking(booking_id))
            return self._end(request, reply, "answered: no booking with this ID")
        if booking.status is BookingStatus.CANCELLED:
            reply = TextReply("no_match", texts.no_active_booking(booking_id))
            decision = f"answered: booking {booking_id} is not active"
            return self._end(request, reply, decision)
        table = self._table(texts.lookup_title(booking_id), [booking])
        return self._end(request, table, f"answered: booking {booking_id}")

    def _table(self, title: str, bookings: Sequence[Booking]) -> BookingsReply:
        rows = (booking_view(self._instrument(item), item) for item in bookings)
        return BookingsReply(title, tuple(rows))

    def _slot(self, request: SlotRequest) -> Ending:
        slot = request.slot
        booking = self.reader.active_at(slot)
        if request.type is OperationType.RESERVE:
            if booking is None:
                return self._review_reservation(request)
            return self._refuse_occupied(request, booking)
        view = slot_view(request.instrument, slot)
        if booking is None:
            words = texts.free_slot(request.instrument, slot)
            reply = AvailabilityReply(words, "free", view)
            return self._end(request, reply, f"answered: {logged_slot(slot)} free")
        words, detail = self._occupied(request.instrument, booking)
        if self._is_own(booking):
            reply = AvailabilityReply(words, "own", view, booking.booking_id)
        else:
            reply = AvailabilityReply(words, "occupied", view)
        return self._end(request, reply, f"answered: {detail}")

    def _refuse_occupied(self, request: SlotRequest, booking: Booking) -> Ending:
        words, detail = self._occupied(request.instrument, booking)
        reply = TextReply("refusal", f"{words} {texts.NO_REVIEW}")
        ending = self._end(request, reply, f"refused: {detail}")
        return replace(ending, continuation=another_time(request.slot))

    def _is_own(self, booking: Booking) -> bool:
        return booking.member_id == self.member_id

    def _occupied(self, instrument: Instrument, booking: Booking) -> tuple[str, str]:
        """The words for the member and the detail for the log."""
        detail = f"{logged_slot(booking.slot)} occupied"
        if self._is_own(booking):
            words = texts.own_slot(instrument, booking)
            return words, f"{detail} by own booking {booking.booking_id}"
        return texts.occupied_slot(instrument, booking.slot), detail

    def _review_reservation(self, request: SlotRequest) -> Ending:
        review_id = PendingActionId(self.ids.new())
        reply = ReviewReply(
            review_id,
            "Reserve",
            MEMBER_NAMES[self.member_id],
            slot_view(request.instrument, request.slot),
            texts.RESERVATION_CLOSED_BY_MESSAGE,
        )
        decision = f"review_opened: reserve {logged_slot(request.slot)}"
        ending = self._end(request, reply, decision)
        action = PendingReserve(review_id, self.member_id, request.slot)
        return replace(ending, pending_action=action)

    def _cancel(self, request: Cancellation) -> Ending:
        booking_id = request.booking_id
        if booking_id is not None:
            booking = self.reader.find_owned(self.member_id, booking_id)
            if booking is None:
                reply = TextReply("no_match", texts.nothing_to_cancel(booking_id))
                decision = "refused: no active booking with this ID"
                return self._end(request, reply, decision)
            if booking.status is BookingStatus.CANCELLED:
                reply = TextReply("refusal", texts.already_cancelled(booking_id))
                decision = f"refused: booking {booking_id} already cancelled"
                return self._end(request, reply, decision)
        matches = self._matches(request)
        if not matches:
            reply = TextReply("no_match", texts.NO_MATCH)
            return self._end(request, reply, "refused: no active booking matches")
        if len(matches) > 1:
            return self._which_one(request, matches)
        return self._review_cancellation(matches[0])

    def _matches(self, request: Cancellation) -> list[Booking]:
        if not request.can_match:
            return []
        instrument = request.instrument
        active = self.reader.match_active(
            self.member_id,
            instrument.equipment_id if instrument else None,
            request.start_at,
        )
        return [
            item for item in active if request.booking_id in (None, item.booking_id)
        ]

    def _which_one(self, request: Cancellation, matches: Sequence[Booking]) -> Ending:
        choices = [
            (self._instrument(item), item.slot.start_at.time()) for item in matches
        ]
        reply = TextReply("question", texts.which_one(choices))
        decision = f"asked: which of {len(matches)} bookings"
        candidates = tuple(
            Candidate(instrument.equipment_id, start) for instrument, start in choices
        )
        return replace(
            self._end(request, reply, decision),
            continuation=Continuation(OperationType.CANCEL, candidates=candidates),
        )

    def _review_cancellation(self, booking: Booking) -> Ending:
        review_id = PendingActionId(self.ids.new())
        booking_id, slot = booking.booking_id, booking.slot
        reply = ReviewReply(
            review_id,
            "Cancel",
            MEMBER_NAMES[self.member_id],
            slot_view(self._instrument(booking), slot),
            texts.cancellation_closed_by_message(booking_id),
            booking_id,
        )
        return Ending(
            reply,
            f"review_opened: cancel {booking_id}",
            Context(slot.equipment_id, slot.start_at.date(), slot.start_at.time()),
            pending_action=PendingCancel(review_id, self.member_id, booking_id),
        )

    def _instrument(self, booking: Booking) -> Instrument:
        wanted = booking.slot.equipment_id
        return next(item for item in self.instruments if item.equipment_id == wanted)
