"""What the page receives. The field names are fixed; what does not apply is null."""

from dataclasses import dataclass
from typing import Literal

from borrowbay.domain import (
    Booking,
    BookingId,
    BookingStatus,
    EquipmentId,
    Instrument,
    MemberId,
    Passage,
    PendingActionId,
    SessionId,
    Slot,
    TurnId,
)


@dataclass(frozen=True, slots=True)
class SlotView:
    equipment_id: EquipmentId
    name: str
    start_at: str  # for example 2027-01-15T10:00
    end_at: str


@dataclass(frozen=True, slots=True)
class BookingView:
    booking_id: BookingId
    member_id: MemberId
    slot: SlotView | None  # null if the schedule could not be read
    status: BookingStatus


@dataclass(frozen=True, slots=True)
class CitationView:
    source_type: str
    id: str
    title: str
    section: str
    version: str
    passage: str


@dataclass(frozen=True, slots=True)
class CandidateView:
    passage_id: str
    title: str
    section: str
    fulltext_rank: int | None
    vector_rank: int | None
    rerank_score: float | None
    sent: bool


@dataclass(frozen=True, slots=True)
class StatementView:
    text: str
    source_ids: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class Milliseconds:
    """The time of each step. A step that did not run has none."""

    plan: int | None = None
    search: int | None = None
    compose: int | None = None
    verify: int | None = None


@dataclass(frozen=True, slots=True)
class EvidenceView:
    mode: str
    fallbacks: tuple[str, ...]
    searches: tuple[str, ...]
    candidates: tuple[CandidateView, ...]
    statements: tuple[StatementView, ...]
    removed_statements: int
    milliseconds: Milliseconds


@dataclass(frozen=True, slots=True)
class AnswerReply:
    text: str
    evidence: EvidenceView
    citations: tuple[CitationView, ...] = ()
    kind: Literal["answer"] = "answer"


@dataclass(frozen=True, slots=True)
class AvailabilityReply:
    text: str
    state: Literal["free", "occupied", "own"]
    slot: SlotView
    booking_id: BookingId | None = None
    kind: Literal["availability"] = "availability"


@dataclass(frozen=True, slots=True)
class BookingsReply:
    title: str
    bookings: tuple[BookingView, ...]
    kind: Literal["bookings"] = "bookings"


Purpose = Literal[
    "question",
    "refusal",
    "slot_rule",
    "capabilities",
    "instruments",
    "one_request",
    "no_match",
]


@dataclass(frozen=True, slots=True)
class TextReply:
    purpose: Purpose
    text: str
    instruments: tuple[Instrument, ...] | None = None
    kind: Literal["text"] = "text"


@dataclass(frozen=True, slots=True)
class ReviewReply:
    pending_action_id: PendingActionId
    action_type: Literal["Reserve", "Cancel"]
    member_name: str
    slot: SlotView
    closed_by_message_text: str
    booking_id: BookingId | None = None
    kind: Literal["review"] = "review"


@dataclass(frozen=True, slots=True)
class SavedReply:
    text: str
    booking: BookingView
    repeated: bool
    slot_free_again: None = None
    kind: Literal["saved"] = "saved"


@dataclass(frozen=True, slots=True)
class CancelledReply:
    text: str
    booking: BookingView
    repeated: bool
    slot_free_again: bool
    kind: Literal["cancelled"] = "cancelled"


@dataclass(frozen=True, slots=True)
class ConflictReply:
    reason: Literal["slot_taken", "no_longer_active"]
    text: str
    slot: SlotView | None  # null if the schedule could not be read
    booking_id: BookingId | None = None
    kind: Literal["conflict"] = "conflict"


@dataclass(frozen=True, slots=True)
class ReviewClosedReply:
    text: str
    reason: Literal["back", "not_open"]
    kind: Literal["review_closed"] = "review_closed"


@dataclass(frozen=True, slots=True)
class MemberSwitchedReply:
    text: str
    kind: Literal["member_switched"] = "member_switched"


@dataclass(frozen=True, slots=True)
class DemoResetReply:
    text: str
    kind: Literal["demo_reset"] = "demo_reset"


@dataclass(frozen=True, slots=True)
class ErrorReply:
    title: str
    text: str
    retry: Literal["message", "confirm", "reset"]
    review_open: bool
    kind: Literal["error"] = "error"


@dataclass(frozen=True, slots=True)
class SessionEndedReply:
    text: str
    kind: Literal["session_ended"] = "session_ended"


@dataclass(frozen=True, slots=True)
class TurnActiveReply:
    text: None = None
    kind: Literal["turn_active"] = "turn_active"


@dataclass(frozen=True, slots=True)
class DiscardedReply:
    text: None = None
    kind: Literal["discarded"] = "discarded"


Reply = (
    AnswerReply
    | AvailabilityReply
    | BookingsReply
    | TextReply
    | ReviewReply
    | SavedReply
    | CancelledReply
    | ConflictReply
    | ReviewClosedReply
    | MemberSwitchedReply
    | DemoResetReply
    | ErrorReply
    | SessionEndedReply
    | TurnActiveReply
    | DiscardedReply
)


@dataclass(frozen=True, slots=True)
class SessionView:
    session_id: SessionId
    epoch: int
    member_id: MemberId | None


@dataclass(frozen=True, slots=True)
class MemberView:
    member_id: MemberId
    display_name: str


@dataclass(frozen=True, slots=True)
class StartView:
    today: str  # for example 2027-01-14
    booking_day: str
    slot_rule: str
    instruments: tuple[Instrument, ...]
    members: tuple[MemberView, ...]
    examples: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class StartResult:
    session: SessionView
    start: StartView


@dataclass(frozen=True, slots=True)
class TurnResult:
    session: SessionView
    turn_id: TurnId | None
    reply: Reply


def slot_view(instrument: Instrument, slot: Slot) -> SlotView:
    return SlotView(
        equipment_id=instrument.equipment_id,
        name=instrument.name,
        start_at=slot.start_at.isoformat(timespec="minutes"),
        end_at=slot.end_at.isoformat(timespec="minutes"),
    )


def booking_view(instrument: Instrument, booking: Booking) -> BookingView:
    slot = slot_view(instrument, booking.slot)
    return BookingView(booking.booking_id, booking.member_id, slot, booking.status)


def citation_view(passage: Passage) -> CitationView:
    return CitationView(
        source_type=passage.source_type,
        id=passage.passage_id,
        title=passage.title,
        section=passage.section,
        version=passage.version,
        passage=passage.text,
    )
