"""How a turn ends, and its result for the page."""

from dataclasses import dataclass

from borrowbay.domain import SessionId, TurnId
from borrowbay.replies import Reply, SessionView, TurnResult
from borrowbay.session import Context, Continuation, PendingAction, Session


@dataclass(frozen=True, slots=True)
class Ending:
    """A message turn that did not fail."""

    reply: Reply
    decision: str  # "code: detail" (C-07), without a word about another member
    context: Context
    continuation: Continuation | None = None
    pending_action: PendingAction | None = None
    source_ids: tuple[str, ...] = ()


def result_for(session: Session, turn_id: TurnId | None, reply: Reply) -> TurnResult:
    view = SessionView(session.session_id, session.epoch, session.member_id)
    return TurnResult(view, turn_id, reply)


def result_for_old(
    session_id: SessionId, epoch: int, turn_id: TurnId | None, reply: Reply
) -> TurnResult:
    """The result of a request whose session is unknown or went on without it."""
    return TurnResult(SessionView(session_id, epoch, member_id=None), turn_id, reply)
