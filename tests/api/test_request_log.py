"""The entry of each message turn (C-07). Confirm and Back are in the decisions."""

import datetime as dt
import io
import json
from dataclasses import replace
from pathlib import Path

import pytest

from borrowbay.app import create_app, real_parts
from borrowbay.llm.port import LlmFailureKind, NoOperation, Proposal, SeveralOperations
from borrowbay.request_log import export_log
from borrowbay.settings import Settings
from tests.support.app import Chat, client, open_chat
from tests.support.faults import log_fails
from tests.support.llm import Held, ScriptedLlm
from tests.support.proposals import (
    availability,
    booking_list,
    cancellation,
    reservation,
    rule_question,
)


@pytest.mark.ac("AC-024-09")
@pytest.mark.parametrize(
    ("asked", "logged"),
    [
        (
            reservation(date=dt.date(2027, 1, 20), duration_minutes=90),
            {
                "type": "RESERVE",
                "equipment": "SIG-01",
                "date": "2027-01-20",
                "start_time": "11:00",
                "duration_minutes": 90,
            },
        ),
        (
            cancellation(booking_id=" b102"),
            {"type": "CANCEL", "booking_id": " b102"},
        ),
        (booking_list(), {"type": "LIST_BOOKINGS"}),
        (
            availability(equipment="oven", start_time=dt.time(9, 5)),
            {"type": "CHECK_AVAILABILITY", "equipment": "oven", "start_time": "09:05"},
        ),
        (rule_question(question="Tea at noon?"), {"type": "SEARCH_DOCUMENTS"}),
    ],
)
def test_entry_has_the_values_of_the_proposal(
    chat: Chat, llm: ScriptedLlm, asked: Proposal, logged: dict[str, object]
) -> None:
    llm.will_give(asked)

    chat.send("Tea?")

    (entry,) = chat.entries
    assert entry["proposed_operation"] == logged
    assert list(entry) == [
        *("request_id", "source_ids", "proposed_operation"),
        *("decision", "affected_record_ids"),
    ]


@pytest.mark.ac("AC-024-04")
@pytest.mark.task("BR-25")
def test_entry_without_an_operation(chat: Chat, llm: ScriptedLlm) -> None:
    llm.will_give(NoOperation(), SeveralOperations(), LlmFailureKind.UNAVAILABLE)

    for _ in range(3):
        chat.send("Hello")

    assert [
        (entry["proposed_operation"], entry["decision"]) for entry in chat.entries
    ] == [
        (None, "not_run: no matching operation"),
        (None, "not_run: several operations"),
        (None, "failed_llm: the turn failed; the bookings did not change"),
    ]


@pytest.mark.ac("AC-024-07")
def test_message_that_is_not_handled_has_no_entry(chat: Chat, llm: ScriptedLlm) -> None:
    held = Held(availability())
    llm.will_give(held)

    with chat.pending("Free at 11?", held):
        chat.send("And at 12?")
        chat.retry()
        assert chat.entries == []
    chat.retry()
    replace(chat, epoch=9).send("Free?")
    replace(chat, session_id="unknown").send("Free?")

    assert len(chat.entries) == 1


@pytest.mark.ac("AC-024-07")
def test_each_entry_has_its_own_id(settings: Settings, llm: ScriptedLlm) -> None:
    parts = replace(real_parts(settings), llm=llm)
    llm.will_give(*[booking_list()] * 3)
    with client(create_app(settings, parts)) as http:
        chat = open_chat(http, settings, parts)
        turns = {chat.send("My bookings")["turn_id"] for _ in range(3)}

    ids = {entry["request_id"] for entry in chat.entries}
    assert len(ids) == 3
    assert ids.isdisjoint(turns)


@pytest.mark.ac("AC-024-21")
@pytest.mark.task("ENB-07", "BR-43")
def test_message_has_its_result_without_a_log(
    chat: Chat, llm: ScriptedLlm, caplog: pytest.LogCaptureFixture
) -> None:
    log_fails(chat.settings.log_path)
    llm.will_give(reservation(), booking_list())

    review = chat.send("Reserve the signal generator at 11")["reply"]

    assert review["kind"] == "review"
    assert chat.state().pending_action is not None
    assert "log" in caplog.text
    assert chat.send("My bookings")["reply"]["kind"] == "bookings"


def test_folder_of_the_log_is_created(settings: Settings, llm: ScriptedLlm) -> None:
    path = settings.log_path.parent / "new" / "folder" / "log.jsonl"
    settings = settings.model_copy(update={"log_path": path})
    parts = replace(real_parts(settings), llm=llm)
    llm.will_give(booking_list(), booking_list())
    with client(create_app(settings, parts)) as http:
        chat = open_chat(http, settings, parts)
        assert not path.parent.exists()
        chat.send("My bookings")
        chat.send("My bookings")

    assert len(chat.entries) == 2


@pytest.mark.task("BR-43", "NFR-07")
def test_entry_after_a_broken_line_has_its_own_line(
    chat: Chat, llm: ScriptedLlm
) -> None:
    llm.will_give(*[booking_list()] * 3)
    chat.send("My bookings")
    path = chat.settings.log_path
    whole = path.read_bytes()
    path.write_bytes(whole + b'{"request_id": "c", "sour')  # killed during a write

    chat.send("My bookings")
    chat.send("My bookings")

    first, broken, *later = path.read_text(encoding="utf-8").splitlines()
    assert (first + "\n").encode() == whole
    assert broken == '{"request_id": "c", "sour'
    assert [json.loads(line)["decision"] for line in later] == [
        *["answered: 2 active bookings"] * 2,
    ]
    with pytest.raises(ValueError, match="line 2 of"):
        export_log(path, path.with_name("export.json"))


@pytest.mark.task("BR-43")
def test_log_whose_end_cannot_be_read_changes_nothing_else(
    chat: Chat,
    llm: ScriptedLlm,
    monkeypatch: pytest.MonkeyPatch,
    caplog: pytest.LogCaptureFixture,
) -> None:
    class Unreadable(io.BytesIO):
        def read(self, _: int | None = -1) -> bytes:
            raise OSError("planted")

    llm.will_give(booking_list())
    with monkeypatch.context() as patch:
        patch.setattr(Path, "open", lambda *_, **__: Unreadable(b"{"))
        reply = chat.send("My bookings")["reply"]

    assert reply["kind"] == "bookings"
    assert "Cannot write the request log: planted" in caplog.messages
