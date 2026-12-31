import datetime as dt
import json
import sqlite3
import threading
from concurrent.futures import ThreadPoolExecutor
from contextlib import suppress
from dataclasses import replace
from typing import Any

import pytest

from borrowbay.app import create_app, real_parts
from borrowbay.domain import Instrument
from borrowbay.llm.port import (
    ComposedAnswer,
    LlmFailureKind,
    NoOperation,
    Proposal,
    ProposeRequest,
    Statement,
)
from borrowbay.session import Context
from borrowbay.settings import Settings
from tests.support import views
from tests.support.app import Chat, client, open_chat
from tests.support.clock import SettableClock
from tests.support.faults import read_fails
from tests.support.llm import Held, ScriptedLlm
from tests.support.proposals import availability, reservation, rule_question
from tests.support.schedule import all_rows, insert_booking
from tests.support.views import NO_REPLY, NOT_USABLE

SIGNAL_GENERATOR_AT_11 = views.availability("free", "Free.", "SIG-01", 11)


@pytest.mark.task("ENB-06")
def test_new_session_starts_with_maya(chat: Chat) -> None:
    response = chat.http.post("/api/sessions")

    body = response.json()
    session_id = body["session"].pop("session_id")
    assert body == {
        "session": {"epoch": 1, "member_id": "maya"},
        "start": views.START,
    }
    assert session_id != chat.session_id


@pytest.mark.task("ENB-02")
@pytest.mark.ac("AC-019-01")
def test_message_without_a_key_gives_the_error_with_retry(settings: Settings) -> None:
    parts = real_parts(settings)
    with client(create_app(settings, parts)) as http:
        chat = open_chat(http, settings, parts)
        before = all_rows(chat.database)

        first = chat.send("Is the LCR meter free at 9?")
        second = chat.send("And at 10?")

    assert first["reply"] == NO_REPLY
    assert first["session"] == {
        "session_id": chat.session_id,
        "epoch": 1,
        "member_id": "maya",
    }
    assert second["reply"] == NO_REPLY
    assert first["turn_id"] != second["turn_id"]
    assert all_rows(chat.database) == before


@pytest.mark.ac("AC-019-01", "AC-019-02", "AC-019-03", "AC-019-05")
@pytest.mark.parametrize(
    ("result", "reply"),
    [
        (LlmFailureKind.NOT_CONFIGURED, NO_REPLY),
        (LlmFailureKind.TIMEOUT, NO_REPLY),
        (LlmFailureKind.UNAVAILABLE, NO_REPLY),
        (LlmFailureKind.INVALID_REPLY, NOT_USABLE),
        ("Sure, it is free!", NOT_USABLE),
    ],
)
def test_model_failure_gives_its_error(
    chat: Chat, llm: ScriptedLlm, result: LlmFailureKind | str, reply: dict[str, Any]
) -> None:
    before = all_rows(chat.database)
    llm.will_give(result)

    assert chat.send("Is the LCR meter free at 9?")["reply"] == reply
    assert all_rows(chat.database) == before


@pytest.mark.ac("AC-019-06")
def test_retry_handles_the_stored_message_again(chat: Chat, llm: ScriptedLlm) -> None:
    llm.will_give(LlmFailureKind.TIMEOUT, LlmFailureKind.TIMEOUT, availability())
    message = "  Is the signal generator free at 11?\nThanks "

    failed = chat.send(message)
    failed_again = chat.retry()
    answered = chat.retry()

    assert failed_again["reply"] == NO_REPLY
    assert answered["reply"] == SIGNAL_GENERATOR_AT_11
    assert [request.message for request in llm.requests] == [message] * 3
    turns = {failed["turn_id"], failed_again["turn_id"], answered["turn_id"]}
    assert len(turns) == 3


@pytest.mark.task("ENB-06")
def test_supported_question_gives_the_answer(chat: Chat, llm: ScriptedLlm) -> None:
    before = all_rows(chat.database)
    llm.will_give(availability())

    result = chat.send("Is the signal generator free at 11?")

    assert result["reply"] == SIGNAL_GENERATOR_AT_11
    assert result["session"] == {
        "session_id": chat.session_id,
        "epoch": 1,
        "member_id": "maya",
    }
    assert result["turn_id"]
    assert all_rows(chat.database) == before


@pytest.mark.task("ENB-06")
def test_model_receives_the_message_the_dates_and_the_instruments(
    chat: Chat, llm: ScriptedLlm
) -> None:
    llm.will_give(availability())

    chat.send("Is the signal generator free at 11?")

    request = llm.requests[0]
    assert request == ProposeRequest(
        message="Is the signal generator free at 11?",
        today=dt.date(2027, 1, 14),
        booking_day=dt.date(2027, 1, 15),
        instruments=request.instruments,
        context=Context(),
        continuation=None,
    )
    assert [instrument.equipment_id for instrument in request.instruments] == [
        *("OSC-01", "CAM-01", "LOG-01", "SPA-01", "VNA-01", "SIG-01"),
        *("PSU-01", "DMM-01", "LCR-01", "SMU-01", "ELD-01", "ENV-01"),
    ]
    assert Instrument(request.instruments[8].equipment_id, "LCR meter") in (
        request.instruments
    )


@pytest.mark.task("ENB-06")
@pytest.mark.parametrize(
    ("proposal", "start", "end"),
    [
        (availability(equipment="sIgNaL generator"), "11:00", "12:00"),
        (availability(equipment="sig-01"), "11:00", "12:00"),
        (availability(start_time=dt.time(8)), "08:00", "09:00"),
        (availability(start_time=dt.time(17)), "17:00", "18:00"),
        (
            availability(date=dt.date(2027, 1, 15), duration_minutes=60),
            "11:00",
            "12:00",
        ),
    ],
)
def test_supported_forms_of_a_question(
    chat: Chat, llm: ScriptedLlm, proposal: Proposal, start: str, end: str
) -> None:
    llm.will_give(proposal)

    reply = chat.send("Is it free?")["reply"]

    assert reply["text"] == (
        f"Free. Signal generator (SIG-01), January 15, from {start} to {end} "
        "Eastern time."
    )
    assert reply["slot"]["start_at"] == f"2027-01-15T{start}"
    assert reply["slot"]["end_at"] == f"2027-01-15T{end}"


@pytest.mark.task("ENB-06")
def test_raw_text_of_the_model_goes_through_the_parser(
    chat: Chat, llm: ScriptedLlm
) -> None:
    operation: dict[str, Any] = {
        "type": "CHECK_AVAILABILITY",
        "question": None,
        "equipment": "Signal generator",
        "date": "2027-01-15",
        "start_time": "11:00",
        "duration_minutes": 60,
        "booking_id": None,
        "missing": [],
    }
    llm.will_give(json.dumps({"outcome": "operation", "operations": [operation]}))

    assert chat.send("Free at 11?")["reply"] == SIGNAL_GENERATOR_AT_11


@pytest.mark.task("ENB-06")
def test_slot_of_a_cancelled_booking_is_free(chat: Chat, llm: ScriptedLlm) -> None:
    insert_booking(
        chat.database,
        ("B7", "leo", "SIG-01", "2027-01-15T11:00", "2027-01-15T12:00", "Cancelled"),
    )
    llm.will_give(availability())

    assert chat.send("Free at 11?")["reply"] == SIGNAL_GENERATOR_AT_11


@pytest.mark.task("ENB-06")
def test_answer_follows_the_clock(settings: Settings, llm: ScriptedLlm) -> None:
    parts = replace(
        real_parts(settings), llm=llm, clock=SettableClock(dt.date(2028, 2, 29))
    )
    llm.will_give(availability())
    with client(create_app(settings, parts)) as http:
        reply = open_chat(http, settings, parts).send("Free at 11?")["reply"]

    assert reply["text"] == (
        "Free. Signal generator (SIG-01), March 1, from 11:00 to 12:00 Eastern time."
    )


@pytest.mark.task("BR-34", "ENB-07")
def test_only_a_request_that_needs_the_schedule_fails_without_it(
    settings: Settings, llm: ScriptedLlm
) -> None:
    settings.database_path.mkdir()
    parts = replace(real_parts(settings), llm=llm)
    llm.will_give(
        availability(),
        rule_question(),
        NoOperation(),
        reservation(equipment="oven"),
    )
    llm.will_compose(ComposedAnswer("answered", (Statement("No.", ("P1",)),)))
    with client(create_app(settings, parts)) as http:
        chat = open_chat(http, settings, parts)
        replies = [chat.send("Is there a penalty?")["reply"] for _ in range(4)]

    assert replies[0] == views.NOT_READ
    assert (replies[1]["kind"], replies[1]["text"]) == ("answer", "No.")
    assert replies[2]["purpose"] == "capabilities"
    assert replies[3]["instruments"] == views.INSTRUMENTS
    decisions = [entry["decision"].partition(":")[0] for entry in chat.entries]
    assert decisions == ["failed_read", "answered", "not_run", "not_run"]
    assert chat.entries[0]["proposed_operation"]["type"] == "CHECK_AVAILABILITY"


@pytest.mark.task("BR-34", "ENB-07")
def test_failed_read_after_the_proposal_changes_nothing_and_can_be_repeated(
    settings: Settings, llm: ScriptedLlm
) -> None:
    parts = replace(real_parts(settings), llm=llm)
    llm.will_give(reservation(start_time=None), reservation(), reservation())
    reads = iter([read_fails])
    broken = replace(parts, connect_read=lambda: next(reads, parts.connect_read)())
    with client(create_app(settings, broken)) as http:
        chat = open_chat(http, settings, broken)
        chat.send("Reserve the signal generator")
        context, continuation = chat.state().context, chat.state().continuation

        assert chat.send("At 11")["reply"] == views.NOT_READ
        assert chat.state().context == context
        assert chat.state().continuation == continuation is not None
        assert chat.state().pending_action is None
        entry = chat.entries[1]
        assert entry["decision"].startswith("failed_read: ")
        assert entry["proposed_operation"]["type"] == "RESERVE"

        assert chat.retry()["reply"]["kind"] == "review"
        assert llm.requests[2] == llm.requests[1]


@pytest.mark.task("ENB-07")
def test_unexpected_error_of_a_read_ends_the_turn_only(
    settings: Settings, llm: ScriptedLlm, caplog: pytest.LogCaptureFixture
) -> None:
    def breaks() -> sqlite3.Connection:
        raise RuntimeError("planted")

    parts = replace(real_parts(settings), llm=llm)
    llm.will_give(availability(), availability())
    reads = iter([breaks])
    broken = replace(parts, connect_read=lambda: next(reads, parts.connect_read)())
    with client(create_app(settings, broken)) as http:
        chat = open_chat(http, settings, broken)

        assert chat.send("Please help")["reply"] == NOT_USABLE
        assert chat.send("Free at 11?")["reply"] == SIGNAL_GENERATOR_AT_11

    assert "Traceback (most recent call last)" in caplog.text
    assert "Please help" not in caplog.text
    assert [entry["decision"].partition(":")[0] for entry in chat.entries] == [
        *("failed_internal", "answered"),
    ]


@pytest.mark.task("ENB-06")
def test_lock_is_free_while_the_model_works(chat: Chat, llm: ScriptedLlm) -> None:
    held = Held(availability())
    llm.will_give(held)
    with ThreadPoolExecutor() as pool:
        first = pool.submit(chat.send, "Free at 11?")
        held.wait_for_call()
        try:
            other = pool.submit(chat.http.post, "/api/sessions").result(timeout=5)
        finally:
            held.release()

        assert other.status_code == 200
        assert first.result()["reply"] == SIGNAL_GENERATOR_AT_11


@pytest.mark.task("ENB-06")
def test_two_turns_never_use_the_schedule_at_the_same_time(
    settings: Settings, llm: ScriptedLlm
) -> None:
    parts = replace(real_parts(settings), llm=llm)
    both_read = threading.Barrier(2)
    met = threading.Event()

    def connect() -> sqlite3.Connection:
        with suppress(threading.BrokenBarrierError):
            both_read.wait(timeout=0.5)
            met.set()
        return parts.connect_read()

    llm.will_give(availability(), availability())
    app = create_app(settings, replace(parts, connect_read=connect))
    with client(app) as http, ThreadPoolExecutor() as pool:
        chats = [open_chat(http, settings, parts) for _ in range(2)]
        turns = [pool.submit(chat.send, "Free at 11?") for chat in chats]

        assert [turn.result()["reply"] for turn in turns] == [
            SIGNAL_GENERATOR_AT_11
        ] * 2

    assert not met.is_set()


@pytest.mark.task("ENB-06")
def test_second_message_is_refused_while_one_waits(
    chat: Chat, llm: ScriptedLlm
) -> None:
    held = Held(availability())
    llm.will_give(LlmFailureKind.TIMEOUT, held)
    chat.send("An earlier message that failed")
    with ThreadPoolExecutor() as pool:
        first = pool.submit(chat.send, "Free at 11?")
        held.wait_for_call()
        try:
            refused = [chat.send("Free at 12?"), chat.retry()]
        finally:
            held.release()

        assert first.result()["reply"] == SIGNAL_GENERATOR_AT_11

    session = {"session_id": chat.session_id, "epoch": 1, "member_id": "maya"}
    assert (
        refused
        == [
            {
                "session": session,
                "turn_id": None,
                "reply": {"kind": "turn_active", "text": None},
            }
        ]
        * 2
    )
    assert [request.message for request in llm.requests] == [
        "An earlier message that failed",
        "Free at 11?",
    ]


@pytest.mark.task("ENB-06")
@pytest.mark.parametrize("action", ["messages", "retry"])
@pytest.mark.parametrize(
    ("session_id", "epoch"),
    [("a-session-before-the-restart", 1), (None, 0), (None, 2)],
)
def test_unknown_session_or_epoch_ends_the_chat(
    chat: Chat, action: str, session_id: str | None, epoch: int
) -> None:
    asked = replace(chat, session_id=session_id or chat.session_id, epoch=epoch)
    body = {"text": "Free at 11?"} if action == "messages" else {}

    assert asked.post(action, **body) == {
        "session": {
            "session_id": asked.session_id,
            "epoch": epoch,
            "member_id": None,
        },
        "turn_id": None,
        "reply": {
            "kind": "session_ended",
            "text": "This chat ended, because BorrowBay restarted or the demo was "
            "reset.",
        },
    }


@pytest.mark.task("ENB-06")
def test_retry_without_a_failure_does_nothing(chat: Chat, llm: ScriptedLlm) -> None:
    llm.will_give(LlmFailureKind.TIMEOUT, availability())
    discarded = {
        "session": {"session_id": chat.session_id, "epoch": 1, "member_id": "maya"},
        "turn_id": None,
        "reply": {"kind": "discarded", "text": None},
    }

    assert chat.retry() == discarded
    chat.send("A message that fails")
    chat.send("Free at 11?")
    assert chat.retry() == discarded
