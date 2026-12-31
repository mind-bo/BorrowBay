"""Steps 2 to 5 of the check of a proposal (C-01) and what it leaves (C-03)."""

import datetime as dt
from collections.abc import Sequence
from dataclasses import dataclass, replace

from borrowbay.domain import (
    SLOT_MINUTES,
    BookingId,
    EquipmentId,
    Field,
    Instrument,
    OperationType,
    Slot,
)
from borrowbay.llm.port import (
    NoOperation,
    Proposal,
    ProposedOperation,
    SeveralOperations,
    SeveralSearches,
    SingleProposal,
)
from borrowbay.session import Context, Continuation
from borrowbay.slot_rules import SlotRule, broken_rules


@dataclass(frozen=True, slots=True)
class RuleQuestion:
    question: str
    instrument: Instrument | None


@dataclass(frozen=True, slots=True)
class BookingLookup:
    booking_id: BookingId | None  # None = the full list


@dataclass(frozen=True, slots=True)
class UnknownInstrument:
    type: OperationType
    start_time: dt.time | None  # only a valid one


@dataclass(frozen=True, slots=True)
class OutsideRules:
    type: OperationType
    instrument: Instrument | None
    rules: tuple[SlotRule, ...]


@dataclass(frozen=True, slots=True)
class MissingDetails:
    type: OperationType
    instrument: Instrument | None
    start_at: dt.datetime | None
    missing: tuple[Field, ...]


@dataclass(frozen=True, slots=True)
class SlotRequest:
    type: OperationType
    instrument: Instrument
    slot: Slot


@dataclass(frozen=True, slots=True)
class Cancellation:
    booking_id: BookingId | None
    instrument: Instrument | None
    start_at: dt.datetime | None
    can_match: bool  # False if the details are outside the rules of a slot


Checked = (
    NoOperation
    | SeveralOperations
    | RuleQuestion
    | BookingLookup
    | UnknownInstrument
    | OutsideRules
    | MissingDetails
    | SlotRequest
    | Cancellation
)


def as_one(proposal: Proposal, instruments: Sequence[Instrument]) -> SingleProposal:
    """Two rule topics are one search (C-01, step 2)."""
    if not isinstance(proposal, SeveralSearches):
        return proposal
    named = {_find(item.equipment, instruments) for item in proposal.searches} - {None}
    return replace(
        proposal.searches[0],
        question=" ".join(item.question or "" for item in proposal.searches),
        equipment=_id(named.pop()) if len(named) == 1 else None,
    )


def check(
    proposal: SingleProposal, instruments: Sequence[Instrument], booking_day: dt.date
) -> Checked:
    if not isinstance(proposal, ProposedOperation):
        return proposal
    match proposal.type:
        case OperationType.SEARCH_DOCUMENTS:
            instrument = _find(proposal.equipment, instruments)
            return RuleQuestion(proposal.question or "", instrument)
        case OperationType.LIST_BOOKINGS:
            return BookingLookup(_booking_id(proposal))
        case OperationType.CANCEL:
            return _check_cancellation(proposal, instruments, booking_day)
        case _:  # CHECK_AVAILABILITY or RESERVE
            return _check_slot(proposal, instruments, booking_day)


def _check_cancellation(
    proposal: ProposedOperation, instruments: Sequence[Instrument], booking_day: dt.date
) -> UnknownInstrument | Cancellation:
    instrument = _find(proposal.equipment, instruments)
    if proposal.equipment is not None and instrument is None:
        return UnknownInstrument(proposal.type, None)
    start = proposal.start_time
    can_match = not _broken(proposal, start, booking_day)
    return Cancellation(
        _booking_id(proposal),
        instrument,
        _start_at(booking_day, start) if can_match else None,
        can_match,
    )


def _check_slot(
    proposal: ProposedOperation, instruments: Sequence[Instrument], booking_day: dt.date
) -> UnknownInstrument | OutsideRules | MissingDetails | SlotRequest:
    # A value that is also listed as missing is missing.
    listed = proposal.missing
    equipment = None if Field.EQUIPMENT in listed else proposal.equipment
    start = None if Field.START_TIME in listed else proposal.start_time
    instrument = _find(equipment, instruments)
    rules = _broken(proposal, start, booking_day)
    if equipment is not None and instrument is None:
        return UnknownInstrument(proposal.type, None if rules else start)
    if rules:
        return OutsideRules(proposal.type, instrument, rules)
    start_at = _start_at(booking_day, start)
    if instrument is None or start_at is None:
        missing = _missing(instrument, start)
        return MissingDetails(proposal.type, instrument, start_at, missing)
    return SlotRequest(
        proposal.type, instrument, Slot(instrument.equipment_id, start_at)
    )


def _find(
    equipment: str | None, instruments: Sequence[Instrument]
) -> Instrument | None:
    asked = (equipment or "").casefold()
    for instrument in instruments:
        if asked in (instrument.equipment_id.casefold(), instrument.name.casefold()):
            return instrument
    return None


def _booking_id(proposal: ProposedOperation) -> BookingId | None:
    booking_id = (proposal.booking_id or "").strip().upper()
    return BookingId(booking_id) if booking_id else None


def _broken(
    proposal: ProposedOperation, start: dt.time | None, booking_day: dt.date
) -> tuple[SlotRule, ...]:
    day = proposal.date or booking_day
    minutes = proposal.duration_minutes
    return broken_rules(
        day, start, SLOT_MINUTES if minutes is None else minutes, booking_day
    )


def _start_at(day: dt.date, start: dt.time | None) -> dt.datetime | None:
    return None if start is None else dt.datetime.combine(day, start)


def _missing(instrument: object | None, start: dt.time | None) -> tuple[Field, ...]:
    details = ((Field.EQUIPMENT, instrument), (Field.START_TIME, start))
    return tuple(field for field, value in details if value is None)


def context_after(context: Context, checked: Checked) -> Context:
    match checked:
        case OutsideRules():
            cleared = Context(context.equipment_id)
            return _with_named(cleared, checked.instrument, None)
        case RuleQuestion():
            return _with_named(context, checked.instrument, None)
        case MissingDetails() | Cancellation():
            return _with_named(context, checked.instrument, checked.start_at)
        case SlotRequest():
            return _with_named(context, checked.instrument, checked.slot.start_at)
        case _:
            return context


def _with_named(
    context: Context, instrument: Instrument | None, start_at: dt.datetime | None
) -> Context:
    if instrument is not None:
        context = replace(context, equipment_id=instrument.equipment_id)
    if start_at is not None:
        context = replace(context, date=start_at.date(), start_time=start_at.time())
    return context


def continuation_after(checked: Checked) -> Continuation | None:
    """What the next message can complete, if the schedule adds nothing."""
    match checked:
        case UnknownInstrument(type=OperationType.CANCEL) | Cancellation():
            return Continuation(OperationType.CANCEL)
        case UnknownInstrument():
            start = checked.start_time
            missing = _missing(None, start)
            return Continuation(checked.type, start_time=start, missing=missing)
        case OutsideRules(instrument=instrument):
            missing = _missing(instrument, None)
            return Continuation(checked.type, _id(instrument), missing=missing)
        case MissingDetails(instrument=instrument, start_at=start_at):
            start = start_at.time() if start_at else None
            return Continuation(checked.type, _id(instrument), start, checked.missing)
        case _:
            return None


def _id(instrument: Instrument | None) -> EquipmentId | None:
    return instrument.equipment_id if instrument else None
