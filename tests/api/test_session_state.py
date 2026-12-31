"""Context, unfinished request, closed review and Retry (C-03, C-04)."""

import datetime as dt
from collections.abc import Callable
from typing import Any

import pytest

from borrowbay.domain import EquipmentId, Field, OperationType
from borrowbay.llm.port import LlmFailureKind, NoOperation, Proposal, SeveralOperations
from borrowbay.session import Candidate, Context, Continuation, RetrySnapshot
from tests.support import views
from tests.support.app import Chat
from tests.support.llm import Held, ScriptedLlm
from tests.support.proposals import (
    availability,
    booking_list,
    cancellation,
    reservation,
    rule_question,
)
from tests.support.schedule import LEO, all_rows, change_rows

DAY = dt.date(2027, 1, 15)
OSC = EquipmentId("OSC-01")
CAM = EquipmentId("CAM-01")
SIG = EquipmentId("SIG-01")
LOG = EquipmentId("LOG-01")
CHECK = OperationType.CHECK_AVAILABILITY
RESERVE = OperationType.RESERVE
CANCEL = OperationType.CANCEL
TIME = (Field.START_TIME,)
BOTH = (Field.EQUIPMENT, Field.START_TIME)
EARLIER = Context(OSC, DAY, dt.time(9))
UNFINISHED = Continuation(CHECK, start_time=dt.time(9), missing=(Field.EQUIPMENT,))
MAYAS_CANDIDATES = (Candidate(OSC, dt.time(14)), Candidate(CAM, dt.time(15)))


@pytest.mark.ac(
    *("AC-015-07", "AC-015-08", "AC-015-12", "AC-015-13", "AC-015-14", "AC-015-16"),
)
@pytest.mark.parametrize(
    ("asked", "context", "continuation"),
    [
        pytest.param(NoOperation(), EARLIER, None, id="none"),
        pytest.param(SeveralOperations(), EARLIER, None, id="several"),
        pytest.param(booking_list(equipment="SIG-01"), EARLIER, None, id="list"),
        pytest.param(booking_list(booking_id="B102"), EARLIER, None, id="lookup"),
        pytest.param(
            availability(), Context(SIG, DAY, dt.time(11)), None, id="free slot"
        ),
        pytest.param(
            availability(equipment="LOG-01", start_time=dt.time(16)),
            Context(LOG, DAY, dt.time(16)),
            None,
            id="availability of an occupied slot",
        ),
        pytest.param(
            reservation(), Context(SIG, DAY, dt.time(11)), None, id="reservation review"
        ),
        pytest.param(
            reservation(equipment="LOG-01", start_time=dt.time(16)),
            Context(LOG, DAY, dt.time(16)),
            Continuation(RESERVE, LOG, missing=TIME),
            id="reservation of an occupied slot",
        ),
        pytest.param(
            reservation(equipment="CAM-01", start_time=dt.time(15)),
            Context(CAM, DAY, dt.time(15)),
            Continuation(RESERVE, CAM, missing=TIME),
            id="reservation of an own slot",
        ),
        pytest.param(
            availability(start_time=None),
            Context(SIG, DAY, dt.time(9)),
            Continuation(CHECK, SIG, missing=TIME),
            id="no time",
        ),
        pytest.param(
            reservation(equipment=None),
            Context(OSC, DAY, dt.time(11)),
            Continuation(RESERVE, None, dt.time(11), (Field.EQUIPMENT,)),
            id="no instrument",
        ),
        pytest.param(
            reservation(equipment=None, start_time=None),
            EARLIER,
            Continuation(RESERVE, missing=BOTH),
            id="no instrument and no time",
        ),
        pytest.param(
            availability(start_time=dt.time(19)),
            Context(SIG),
            Continuation(CHECK, SIG, missing=TIME),
            id="slot rule",
        ),
        pytest.param(
            reservation(equipment=None, start_time=dt.time(19)),
            Context(OSC),
            Continuation(RESERVE, missing=BOTH),
            id="slot rule without an instrument",
        ),
        pytest.param(
            reservation(equipment="oven"),
            EARLIER,
            Continuation(RESERVE, None, dt.time(11), (Field.EQUIPMENT,)),
            id="unknown instrument",
        ),
        pytest.param(
            availability(equipment="oven", start_time=dt.time(19)),
            EARLIER,
            Continuation(CHECK, missing=BOTH),
            id="unknown instrument and a time that is not valid",
        ),
        pytest.param(
            reservation(equipment="oven", date=dt.date(2027, 1, 20)),
            EARLIER,
            Continuation(RESERVE, missing=BOTH),
            id="unknown instrument and another day",
        ),
        pytest.param(
            cancellation(equipment="oven"),
            EARLIER,
            Continuation(CANCEL),
            id="cancel with an unknown instrument",
        ),
        pytest.param(
            cancellation(booking_id="B201"),
            EARLIER,
            Continuation(CANCEL),
            id="cancel with an unknown ID",
        ),
        pytest.param(
            cancellation(equipment="SIG-01", start_time=dt.time(12)),
            Context(SIG, DAY, dt.time(12)),
            Continuation(CANCEL),
            id="cancel without a match",
        ),
        pytest.param(
            cancellation(equipment="SIG-01", start_time=dt.time(12, 30)),
            Context(SIG, DAY, dt.time(9)),
            Continuation(CANCEL),
            id="cancel at a time that no slot has",
        ),
        pytest.param(
            cancellation(),
            EARLIER,
            Continuation(CANCEL, candidates=MAYAS_CANDIDATES),
            id="which one",
        ),
        pytest.param(
            cancellation(booking_id="B102"),
            Context(CAM, DAY, dt.time(15)),
            None,
            id="cancellation review",
        ),
        pytest.param(
            rule_question(question="Tea?", equipment="LCR-01"),
            Context(EquipmentId("LCR-01"), DAY, dt.time(9)),
            None,
            id="rule question with an instrument",
        ),
    ],
)
def test_state_after_a_message(
    chat: Chat,
    llm: ScriptedLlm,
    asked: Proposal,
    context: Context,
    continuation: Continuation | None,
) -> None:
    chat.state().context = EARLIER
    chat.state().continuation = UNFINISHED
    llm.will_give(asked)

    chat.send("Is tea free?")

    (request,) = llm.requests
    assert (request.context, request.continuation) == (EARLIER, UNFINISHED)
    assert chat.state().context == context
    assert chat.state().continuation == continuation
    assert chat.state().retry is None


def test_cancelled_booking_leaves_the_request_unfinished(
    chat: Chat, llm: ScriptedLlm
) -> None:
    change_rows(chat.database, "UPDATE booking SET status = 'Cancelled'")
    chat.state().context = EARLIER
    chat.state().continuation = UNFINISHED
    llm.will_give(cancellation(booking_id="B101"))

    chat.send("Cancel B101")

    assert chat.state().continuation == Continuation(CANCEL)
    assert chat.state().context == EARLIER


@pytest.mark.ac("AC-016-11")
def test_unfinished_request_is_for_the_next_message_only(
    chat: Chat, llm: ScriptedLlm
) -> None:
    llm.will_give(reservation(start_time=None), NoOperation(), NoOperation())

    for text in ("Reserve the signal generator", "Tell me a joke", "Another one"):
        chat.send(text)

    assert [request.continuation for request in llm.requests] == [
        None,
        Continuation(RESERVE, SIG, missing=TIME),
        None,
    ]


@pytest.mark.ac("AC-017-01", "AC-017-05")
def test_message_closes_a_reservation_review_before_the_model_is_called(
    chat: Chat, llm: ScriptedLlm
) -> None:
    held = Held(NoOperation())
    llm.will_give(reservation(), held)
    chat.send("Reserve the signal generator at 11")
    assert chat.state().pending_action is not None

    with chat.pending("yes", held):
        assert chat.state().pending_action is None
        after_close = Continuation(RESERVE, SIG, missing=TIME)
        assert chat.state().continuation == after_close
        assert chat.state().retry == RetrySnapshot(
            "yes", Context(SIG, DAY, dt.time(11)), after_close
        )

    assert llm.requests[1].continuation == after_close
    assert llm.requests[1].context == Context(SIG, DAY, dt.time(11))
    assert chat.state().pending_action is None
    assert chat.state().continuation is None


def test_message_closes_a_cancellation_review_and_keeps_no_request(
    chat: Chat, llm: ScriptedLlm
) -> None:
    llm.will_give(cancellation(booking_id="B101"), NoOperation())
    chat.send("Cancel B101")

    chat.send("confirm")

    assert chat.state().pending_action is None
    assert llm.requests[1].continuation is None
    assert llm.requests[1].context == Context(OSC, DAY, dt.time(14))


FAILURES = [
    (LlmFailureKind.TIMEOUT, views.NO_REPLY, "failed_llm"),
    (LlmFailureKind.UNAVAILABLE, views.NO_REPLY, "failed_llm"),
    ("no JSON", views.NOT_USABLE, "failed_llm"),
    (ValueError("planted"), views.NOT_USABLE, "failed_internal"),
]


@pytest.mark.ac("AC-024-04", "AC-024-12")
@pytest.mark.parametrize(("result", "reply", "code"), FAILURES)
def test_failure_keeps_the_state_and_retry_uses_it(
    chat: Chat,
    llm: ScriptedLlm,
    result: LlmFailureKind | str | Exception,
    reply: dict[str, Any],
    code: str,
) -> None:
    llm.will_give(reservation(), result, result, reservation(start_time=dt.time(12)))
    chat.send("Reserve the signal generator at 11")
    before = all_rows(chat.database)
    context = Context(SIG, DAY, dt.time(11))
    continuation = Continuation(RESERVE, SIG, missing=TIME)

    failed = [chat.send("Make it 12"), chat.retry()]

    assert [item["reply"] for item in failed] == [reply] * 2
    assert chat.state().context == context
    assert chat.state().continuation == continuation
    assert chat.state().retry == RetrySnapshot("Make it 12", context, continuation)
    assert chat.state().active_turn_id is None
    done = chat.retry()
    assert done["reply"]["slot"]["start_at"] == "2027-01-15T12:00"
    assert len({done["turn_id"], *(item["turn_id"] for item in failed)}) == 3
    for request in llm.requests[1:]:
        assert request.message == "Make it 12"
        assert (request.context, request.continuation) == (context, continuation)
    assert [entry["decision"].partition(":")[0] for entry in chat.entries] == [
        *("review_opened", code, code, "review_opened"),
    ]
    assert all_rows(chat.database) == before


@pytest.mark.task("BR-34")
def test_retry_restores_the_state_of_the_failed_message(
    chat: Chat, llm: ScriptedLlm
) -> None:
    chat.state().context = EARLIER
    chat.state().continuation = UNFINISHED
    llm.will_give(LlmFailureKind.TIMEOUT, LlmFailureKind.TIMEOUT)
    chat.send("The signal generator")
    chat.state().context = Context(LOG)
    chat.state().continuation = None

    chat.retry()

    request = llm.requests[1]
    assert (request.context, request.continuation) == (EARLIER, UNFINISHED)
    assert (chat.state().context, chat.state().continuation) == (EARLIER, UNFINISHED)


def test_new_message_after_a_failure_replaces_the_stored_one(
    chat: Chat, llm: ScriptedLlm
) -> None:
    llm.will_give(LlmFailureKind.TIMEOUT, LlmFailureKind.TIMEOUT, availability())

    chat.send("First")
    chat.send("Second")
    chat.retry()

    assert [request.message for request in llm.requests] == [
        *("First", "Second", "Second"),
    ]


@pytest.mark.task("BR-31")
@pytest.mark.parametrize("result", [reservation(), LlmFailureKind.TIMEOUT])
@pytest.mark.parametrize(
    "outdate",
    [
        pytest.param(lambda chat: setattr(chat.state(), "epoch", 7), id="epoch"),
        pytest.param(
            lambda chat: setattr(chat.state(), "active_turn_id", "later"), id="turn"
        ),
    ],
)
def test_late_reply_changes_nothing(
    chat: Chat,
    llm: ScriptedLlm,
    outdate: Callable[[Chat], None],
    result: Proposal | LlmFailureKind,
) -> None:
    held: Held[Proposal] = Held(result)
    llm.will_give(held)

    with chat.pending("Reserve the signal generator at 11", held) as turn:
        outdate(chat)
        chat.state().member_id = LEO
        chat.state().context = EARLIER
        chat.state().continuation = UNFINISHED
        chat.state().retry = later = RetrySnapshot("Later", EARLIER, UNFINISHED)
        turn_now = chat.state().active_turn_id

    result_of_turn = turn.result()
    assert result_of_turn["reply"] == views.DISCARDED
    assert result_of_turn["turn_id"]
    assert result_of_turn["session"] == {
        "session_id": chat.session_id,
        "epoch": 1,
        "member_id": None,
    }
    assert chat.state().pending_action is None
    assert chat.state().context == EARLIER
    assert chat.state().continuation == UNFINISHED
    assert chat.state().retry == later
    assert chat.state().active_turn_id == turn_now
    (entry,) = chat.entries
    assert entry["decision"].startswith("discarded: ")


@pytest.mark.task("BR-31")
def test_rule_question_of_a_late_turn_does_not_ask_the_model_again(
    chat: Chat, llm: ScriptedLlm
) -> None:
    held = Held(rule_question())
    llm.will_give(held)

    with chat.pending("Is there a penalty?", held) as turn:
        chat.state().epoch = 7

    assert turn.result()["reply"] == views.DISCARDED
    assert llm.compose_requests == []
