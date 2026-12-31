"""Confirm, Back, member switch and Reset (C-04, C-05)."""

import datetime as dt
import sqlite3
from collections.abc import Callable, Iterator
from contextlib import closing
from dataclasses import replace
from typing import Any

import pytest

from borrowbay.app import Parts, create_app, real_parts
from borrowbay.domain import EquipmentId, Field, OperationType
from borrowbay.llm.port import LlmFailureKind, NoOperation, Proposal
from borrowbay.request_log import LogEntry
from borrowbay.schedule.writer import BookingService
from borrowbay.session import Context, Continuation
from borrowbay.settings import Settings
from tests.support import views
from tests.support.app import Chat, client, open_chat
from tests.support.client import together
from tests.support.faults import Faults, log_fails, read_fails, write_fails_at
from tests.support.llm import Held, ScriptedLlm
from tests.support.proposals import (
    availability,
    booking_list,
    cancellation,
    reservation,
)
from tests.support.schedule import Row, all_rows, change_rows, insert_booking

LEOS_BOOKING = (
    *("B300", "leo", "SIG-01"),
    *("2027-01-15T11:00", "2027-01-15T12:00", "Active"),
)
CLOSED = {
    "kind": "review_closed",
    "text": "This review is closed. This action changed nothing.",
    "reason": "not_open",
}
NOT_SAVED = views.error(
    "Change not saved",
    "BorrowBay could not save the change. Nothing changed. The review is still open.",
    "confirm",
    review_open=True,
)
AT_11 = Context(EquipmentId("SIG-01"), dt.date(2027, 1, 15), dt.time(11))


def booked(*, repeated: bool = False) -> dict[str, Any]:
    again = " Already booked. You confirmed this before. No second booking was made."
    return {
        "kind": "saved",
        "text": f"Booked for Maya on January 15.{again if repeated else ''}",
        "booking": views.booking("B202", "maya", "SIG-01", 11),
        "repeated": repeated,
        "slot_free_again": None,
    }


def cancelled(*, repeated: bool = False, is_free: bool = True) -> dict[str, Any]:
    free = "The slot is free again. " if is_free else ""
    return {
        "kind": "cancelled",
        "text": f"Booking B101 cancelled. {views.place('OSC-01', 14)} {free}Your "
        "other bookings did not change.",
        "booking": views.booking("B101", "maya", "OSC-01", 14, "Cancelled"),
        "repeated": repeated,
        "slot_free_again": is_free,
    }


def review(chat: Chat, llm: ScriptedLlm, asked: Proposal | None = None) -> str:
    """Open a review, for the signal generator at 11:00 if nothing else is asked."""
    llm.will_give(asked or reservation())
    reply = chat.send("Please")["reply"]
    assert reply["kind"] == "review"
    pending_action_id: str = reply["pending_action_id"]
    return pending_action_id


def bookings_of(chat: Chat) -> list[Row]:
    return all_rows(chat.database)["booking"]


def last_entry(chat: Chat) -> dict[str, Any]:
    entry: dict[str, Any] = chat.entries[-1]
    assert entry.pop("request_id")
    return entry


def entry_of(decision: str, *changed: str) -> dict[str, Any]:
    return {
        "source_ids": [],
        "proposed_operation": None,
        "decision": decision,
        "affected_record_ids": list(changed),
    }


@pytest.fixture
def parts(settings: Settings, llm: ScriptedLlm, faults: Faults) -> Parts:
    return replace(
        real_parts(settings),
        llm=llm,
        connect_read=lambda: faults.read(),
        connect_write=lambda: faults.write(),
    )


@pytest.fixture
def chat(settings: Settings, parts: Parts) -> Iterator[Chat]:
    with client(create_app(settings, parts)) as http:
        yield open_chat(http, settings, parts)


# Confirm


@pytest.mark.ac(
    *("AC-024-02", "AC-024-05", "AC-024-07", "AC-024-10", "AC-009-06", "AC-009-07"),
)
@pytest.mark.task("BR-12")
def test_confirm_saves_the_reservation_one_time(chat: Chat, llm: ScriptedLlm) -> None:
    before = bookings_of(chat)
    review_id = review(chat, llm)

    first = chat.confirm(review_id)

    assert first["reply"] == booked()
    assert first["turn_id"]
    assert first["session"] == {
        "session_id": chat.session_id,
        "epoch": 1,
        "member_id": "maya",
    }
    row = ("B202", "maya", "SIG-01", "2027-01-15T11:00", "2027-01-15T12:00", "Active")
    after = bookings_of(chat)
    assert after == sorted([*before, row])
    saved = "saved: reserve SIG-01 2027-01-15T11:00 as B202"
    assert last_entry(chat) == entry_of(saved, "B202")
    assert chat.state().pending_action is None
    assert chat.state().context == AT_11

    second = chat.confirm(review_id)

    assert second["reply"] == booked(repeated=True)
    assert second["turn_id"] != first["turn_id"]
    assert bookings_of(chat) == after
    assert last_entry(chat) == entry_of("already_saved: reserve B202, nothing changed")
    assert len({entry["request_id"] for entry in chat.entries}) == 3


@pytest.mark.ac("AC-013-01", "AC-013-04", "AC-013-06", "AC-013-09")
def test_confirm_cancels_the_booking_one_time(chat: Chat, llm: ScriptedLlm) -> None:
    before = bookings_of(chat)
    review_id = review(chat, llm, cancellation(booking_id="B101"))

    assert chat.confirm(review_id)["reply"] == cancelled()

    after = bookings_of(chat)
    assert after == [
        (*row[:-1], "Cancelled") if row[0] == "B101" else row for row in before
    ]
    assert last_entry(chat) == entry_of("saved: cancel B101", "B101")
    assert chat.confirm(review_id)["reply"] == cancelled(repeated=True)
    assert bookings_of(chat) == after
    assert last_entry(chat) == entry_of("already_saved: cancel B101, nothing changed")


@pytest.mark.ac("AC-013-10")
@pytest.mark.parametrize("member", ["maya", "leo"])
def test_repeated_cancellation_after_the_slot_was_booked_again(
    chat: Chat, llm: ScriptedLlm, member: str
) -> None:
    review_id = review(chat, llm, cancellation(booking_id="B101"))
    chat.confirm(review_id)
    slot = ("OSC-01", "2027-01-15T14:00", "2027-01-15T15:00")
    insert_booking(chat.database, ("B400", member, *slot, "Active"))
    before = bookings_of(chat)

    reply = chat.confirm(review_id)["reply"]

    assert reply == cancelled(repeated=True, is_free=False)
    assert bookings_of(chat) == before


@pytest.mark.task("BR-12", "ENB-07")
def test_repeated_cancellation_without_a_readable_schedule(
    chat: Chat, llm: ScriptedLlm, faults: Faults
) -> None:
    review_id = review(chat, llm, cancellation(booking_id="B101"))
    chat.confirm(review_id)
    faults.read = read_fails

    assert chat.confirm(review_id)["reply"] == {
        "kind": "cancelled",
        "text": "Booking B101 cancelled. Your other bookings did not change.",
        "booking": {
            "booking_id": "B101",
            "member_id": "maya",
            "slot": None,
            "status": "Cancelled",
        },
        "repeated": True,
        "slot_free_again": False,
    }

    reads = iter([real_parts(chat.settings).connect_read, read_fails])
    faults.read = lambda: next(reads)()
    assert chat.confirm(review_id)["reply"] == cancelled(repeated=True, is_free=False)


@pytest.mark.task("BR-12", "BR-34", "ENB-07")
@pytest.mark.parametrize("error", [sqlite3.OperationalError, RuntimeError])
def test_repeated_reservation_without_a_readable_schedule(
    chat: Chat, llm: ScriptedLlm, faults: Faults, error: type[Exception]
) -> None:
    def fails() -> sqlite3.Connection:
        raise error("planted")

    review_id = review(chat, llm)
    chat.confirm(review_id)
    before = bookings_of(chat)
    faults.read = fails

    reply = chat.confirm(review_id)["reply"]

    assert reply == views.NOT_READ | {"retry": "confirm"}
    assert last_entry(chat)["decision"].startswith("already_saved: ")
    faults.end()
    assert chat.confirm(review_id)["reply"] == booked(repeated=True)
    assert bookings_of(chat) == before


@pytest.mark.task("BR-12")
def test_repeated_reservation_that_was_cancelled_since_then(
    chat: Chat, llm: ScriptedLlm, parts: Parts
) -> None:
    review_id = review(chat, llm)
    chat.confirm(review_id)
    other = open_chat(chat.http, chat.settings, parts)
    other.confirm(review(other, llm, cancellation(booking_id="B202")))
    before = bookings_of(chat)

    assert chat.confirm(review_id)["reply"] == {
        "kind": "saved",
        "text": "Booking B202 was saved and is cancelled now.",
        "booking": views.booking("B202", "maya", "SIG-01", 11, "Cancelled"),
        "repeated": True,
        "slot_free_again": None,
    }
    assert bookings_of(chat) == before
    assert last_entry(chat) == entry_of("already_saved: reserve B202, nothing changed")


@pytest.mark.ac(
    *("AC-010-01", "AC-010-02", "AC-010-03", "AC-010-05", "AC-010-06", "AC-024-11"),
)
def test_slot_that_was_taken_before_confirm(chat: Chat, llm: ScriptedLlm) -> None:
    review_id = review(chat, llm)
    insert_booking(chat.database, LEOS_BOOKING)
    before = bookings_of(chat)

    reply = chat.confirm(review_id)["reply"]

    assert reply == {
        "kind": "conflict",
        "reason": "slot_taken",
        "text": "Not booked. This slot was taken before you confirmed: "
        f"{views.place('SIG-01', 11)} Nothing changed. Ask for another time.",
        "slot": views.slot("SIG-01", 11),
        "booking_id": None,
    }
    assert last_entry(chat) == entry_of(
        "not_saved_conflict: reserve SIG-01 2027-01-15T11:00 not saved, slot taken"
    )
    assert chat.state().pending_action is None
    assert chat.state().context == AT_11
    assert chat.state().continuation == Continuation(
        OperationType.RESERVE, AT_11.equipment_id, missing=(Field.START_TIME,)
    )
    assert chat.confirm(review_id)["reply"] == CLOSED
    assert bookings_of(chat) == before


@pytest.mark.ac("AC-014-05")
@pytest.mark.parametrize("can_read", [True, False])
def test_booking_that_ended_before_confirm(
    chat: Chat, llm: ScriptedLlm, faults: Faults, can_read: bool
) -> None:
    review_id = review(chat, llm, cancellation(booking_id="B101"))
    change_rows(chat.database, "UPDATE booking SET status = 'Cancelled'")
    before = bookings_of(chat)
    if not can_read:
        faults.read = read_fails

    reply = chat.confirm(review_id)["reply"]

    assert reply == {
        "kind": "conflict",
        "reason": "no_longer_active",
        "text": "Booking B101 is not active. Booking B101 was no longer active when "
        "you confirmed. Nothing changed. Ask \N{LEFT DOUBLE QUOTATION MARK}What have "
        "I booked?\N{RIGHT DOUBLE QUOTATION MARK} to see your active bookings.",
        "slot": views.slot("OSC-01", 14) if can_read else None,
        "booking_id": "B101",
    }
    assert last_entry(chat) == entry_of(
        "not_saved_conflict: cancel B101 not saved, booking not active"
    )
    assert chat.state().pending_action is None
    assert chat.state().continuation is None
    assert chat.confirm(review_id)["reply"] == CLOSED
    assert bookings_of(chat) == before


@pytest.mark.ac("AC-013-11", "AC-013-12", "AC-024-11", "AC-024-18", "AC-024-20")
@pytest.mark.task("BR-34", "ENB-07")
@pytest.mark.parametrize(
    ("asked", "step", "detail"),
    [
        (reservation(), "INSERT", "reserve SIG-01 2027-01-15T11:00"),
        (reservation(), "COMMIT", "reserve SIG-01 2027-01-15T11:00"),
        (cancellation(booking_id="B101"), "UPDATE", "cancel B101"),
    ],
)
def test_change_that_cannot_be_saved_keeps_the_review(
    chat: Chat,
    llm: ScriptedLlm,
    faults: Faults,
    asked: Proposal,
    step: str,
    detail: str,
) -> None:
    review_id = review(chat, llm, asked)
    pending = chat.state().pending_action
    before = bookings_of(chat)
    faults.write = write_fails_at(chat.database, step)

    assert chat.confirm(review_id)["reply"] == NOT_SAVED

    assert bookings_of(chat) == before
    assert chat.state().pending_action == pending is not None
    assert last_entry(chat) == entry_of(
        f"not_saved_storage: {detail} not saved, storage failure"
    )
    faults.end()
    assert chat.confirm(review_id)["reply"]["kind"] in ("saved", "cancelled")
    assert len(chat.entries) == 3


@pytest.mark.task("BR-34")
def test_unexpected_error_at_confirm_keeps_the_review(
    chat: Chat,
    llm: ScriptedLlm,
    monkeypatch: pytest.MonkeyPatch,
    caplog: pytest.LogCaptureFixture,
) -> None:
    def fails(*_: object) -> None:
        raise RuntimeError("planted")

    review_id = review(chat, llm)
    before = bookings_of(chat)
    with monkeypatch.context() as patch:
        patch.setattr(BookingService, "commit", fails)
        assert chat.confirm(review_id)["reply"] == NOT_SAVED

    assert "Traceback (most recent call last)" in caplog.text
    assert bookings_of(chat) == before
    assert chat.confirm(review_id)["reply"] == booked()


@pytest.mark.task("ENB-07")
def test_confirm_works_while_reads_fail(
    chat: Chat, llm: ScriptedLlm, faults: Faults
) -> None:
    review_id = review(chat, llm)
    faults.read = read_fails

    assert chat.confirm(review_id)["reply"] == booked()


@pytest.mark.task("BR-12")
def test_two_confirms_at_the_same_time_save_one_booking(
    chat: Chat, llm: ScriptedLlm
) -> None:
    before = bookings_of(chat)
    for round_number in range(20):
        review_id = review(chat, llm)

        results = together(*[lambda: chat.confirm(review_id)] * 2)  # noqa: B023

        replies = sorted(
            (item["reply"] for item in results), key=lambda r: r["repeated"]
        )
        assert replies == [booked(), booked(repeated=True)], round_number
        assert len(bookings_of(chat)) == len(before) + 1
        change_rows(chat.database, "DELETE FROM booking WHERE booking_id = 'B202'")


@pytest.mark.task("BR-25")
def test_entry_is_written_after_the_change(
    settings: Settings, parts: Parts, llm: ScriptedLlm
) -> None:
    seen: list[tuple[str, bool]] = []

    class WatchingLog:
        def record(self, entry: LogEntry) -> None:
            with closing(sqlite3.connect(settings.database_path)) as connection:
                sql = "SELECT 1 FROM booking WHERE booking_id = 'B202'"
                is_saved = connection.execute(sql).fetchone() is not None
            seen.append((entry.decision.partition(":")[0], is_saved))

    app = create_app(settings, replace(parts, log=WatchingLog()))
    with client(app) as http:
        chat = open_chat(http, settings, parts)
        chat.confirm(review(chat, llm))

    assert seen == [("review_opened", False), ("saved", True)]


# Back


@pytest.mark.ac("AC-011-01", "AC-011-02", "AC-011-03", "AC-011-04", "AC-024-03")
@pytest.mark.parametrize(
    ("asked", "text", "decision"),
    [
        (
            reservation(),
            f"Review closed. You selected Back. Nothing was booked. "
            f"{views.place('SIG-01', 11)}",
            "back: reserve SIG-01 2027-01-15T11:00 closed",
        ),
        (
            cancellation(booking_id="B101"),
            "Review closed. You selected Back. Booking B101 is still active.",
            "back: cancel B101 closed",
        ),
    ],
)
def test_back_closes_the_review(
    chat: Chat, llm: ScriptedLlm, asked: Proposal, text: str, decision: str
) -> None:
    before = bookings_of(chat)
    review_id = review(chat, llm, asked)
    context = chat.state().context

    result = chat.back(review_id)

    assert result["reply"] == {
        "kind": "review_closed",
        "text": text,
        "reason": "back",
    }
    assert result["turn_id"]
    assert last_entry(chat) == entry_of(decision)
    assert chat.state().context == context
    assert chat.state().continuation is None
    assert chat.confirm(review_id)["reply"] == CLOSED
    assert last_entry(chat) == entry_of("review_closed: confirm changed nothing")
    assert chat.back(review_id)["reply"] == CLOSED
    assert last_entry(chat) == entry_of("review_closed: back changed nothing")
    assert bookings_of(chat) == before


# Reviews that are not open


@pytest.mark.ac("AC-013-13")
@pytest.mark.task("BR-36")
@pytest.mark.parametrize("action", [Chat.confirm, Chat.back])
def test_other_open_review_stays_open(
    chat: Chat, llm: ScriptedLlm, action: Callable[[Chat, str], Any]
) -> None:
    first = review(chat, llm)
    second = review(chat, llm, reservation(start_time=dt.time(13)))
    before = bookings_of(chat)

    for old in (first, "never-opened"):
        assert action(chat, old)["reply"] == CLOSED

    assert bookings_of(chat) == before
    pending = chat.state().pending_action
    assert pending is not None
    assert pending.pending_action_id == second
    assert chat.confirm(second)["reply"]["booking"]["slot"]["start_at"] == (
        "2027-01-15T13:00"
    )


@pytest.mark.task("BR-12")
def test_repeated_confirm_leaves_a_new_review_open(
    chat: Chat, llm: ScriptedLlm, faults: Faults
) -> None:
    first = review(chat, llm)
    chat.confirm(first)
    second = review(chat, llm, reservation(start_time=dt.time(13)))

    assert chat.confirm(first)["reply"] == booked(repeated=True)
    faults.read = read_fails
    assert chat.confirm(first)["reply"]["review_open"] is True
    assert chat.back(first)["reply"] == CLOSED

    assert chat.confirm(second)["reply"]["kind"] == "saved"


@pytest.mark.task("BR-36", "BR-31")
@pytest.mark.parametrize("action", [Chat.confirm, Chat.back])
@pytest.mark.parametrize("changes", [{"epoch": 0}, {"session_id": "unknown"}])
def test_old_epoch_and_unknown_session_get_closed(
    chat: Chat,
    llm: ScriptedLlm,
    action: Callable[[Chat, str], Any],
    changes: dict[str, Any],
) -> None:
    review_id = review(chat, llm)
    before = bookings_of(chat)
    old = replace(chat, **changes)

    result = action(old, review_id)

    assert result == {
        "session": {
            "session_id": old.session_id,
            "epoch": old.epoch,
            "member_id": None,
        },
        "turn_id": None,
        "reply": CLOSED,
    }
    assert last_entry(chat)["decision"].startswith("review_closed: ")
    assert bookings_of(chat) == before
    assert chat.confirm(review_id)["reply"] == booked()


@pytest.mark.ac("AC-017-01")
@pytest.mark.parametrize("action", [Chat.confirm, Chat.back])
def test_decision_during_a_message_gets_closed(
    chat: Chat, llm: ScriptedLlm, action: Callable[[Chat, str], Any]
) -> None:
    review_id = review(chat, llm)
    before = bookings_of(chat)
    held = Held(NoOperation())
    llm.will_give(held)

    with chat.pending("What can you do?", held):
        assert action(chat, review_id)["reply"] == CLOSED

    assert bookings_of(chat) == before


@pytest.mark.task("BR-22")
def test_confirm_does_not_need_the_model(chat: Chat, llm: ScriptedLlm) -> None:
    review_id = review(chat, llm)

    chat.confirm(review_id)

    assert len(llm.requests) == 1


def test_decision_keeps_the_retry_of_a_failed_message(
    chat: Chat, llm: ScriptedLlm
) -> None:
    review_id = review(chat, llm)
    llm.will_give(LlmFailureKind.TIMEOUT, availability())
    chat.send("Is it free at 11?")

    chat.confirm(review_id)

    assert chat.retry()["reply"]["kind"] == "availability"


# What a switch and a Reset clear


def leave_unfinished(chat: Chat, llm: ScriptedLlm) -> None:
    """A question for the time, and then an answer whose turn fails."""
    llm.will_give(reservation(start_time=None), LlmFailureKind.TIMEOUT)
    chat.send("Reserve the signal generator")
    chat.send("At 11")


SWITCH_AND_RESET = pytest.mark.parametrize(
    "act",
    [
        pytest.param(lambda chat: chat.switch("leo"), id="switch"),
        pytest.param(Chat.reset, id="reset"),
    ],
)


@pytest.mark.ac("AC-021-05")
@pytest.mark.task("BR-20", "BR-23")
@SWITCH_AND_RESET
@pytest.mark.parametrize(
    ("field", "empty"),
    [("context", Context()), ("continuation", None), ("retry", None)],
)
def test_switch_and_reset_clear_each_field(
    chat: Chat,
    llm: ScriptedLlm,
    act: Callable[[Chat], Any],
    field: str,
    empty: Context | None,
) -> None:
    leave_unfinished(chat, llm)
    assert getattr(chat.state(), field) != empty

    act(chat)

    assert getattr(chat.state(), field) == empty


@pytest.mark.task("BR-31", "NFR-03")
@SWITCH_AND_RESET
def test_retry_after_a_switch_or_a_reset_does_nothing(
    chat: Chat, llm: ScriptedLlm, act: Callable[[Chat], Any]
) -> None:
    leave_unfinished(chat, llm)
    act(chat)
    state = replace(chat.state())
    entries = chat.entries

    result = chat.retry()

    assert (result["turn_id"], result["reply"]) == (None, views.DISCARDED)
    assert len(llm.requests) == 2
    assert chat.state() == state
    assert chat.entries == entries


# Member switch


@pytest.mark.ac(
    *("AC-021-05", "AC-021-06", "AC-021-07", "AC-021-08", "AC-021-11", "AC-024-06"),
)
def test_switch_clears_the_session(chat: Chat, llm: ScriptedLlm) -> None:
    confirmed = review(chat, llm)
    chat.confirm(confirmed)
    review_id = review(chat, llm, reservation(start_time=dt.time(13)))
    before = bookings_of(chat)
    number_of_entries = len(chat.entries)

    result = chat.switch("leo")

    assert result == {
        "session": {"session_id": chat.session_id, "epoch": 2, "member_id": "leo"},
        "turn_id": None,
        "reply": {
            "kind": "member_switched",
            "text": "You are now Leo. The chat and any open review were cleared.",
        },
    }
    assert len(chat.entries) == number_of_entries
    for old_id in (review_id, confirmed):
        for old in (chat, replace(chat, epoch=1)):
            assert old.confirm(old_id)["reply"] == CLOSED
    chat.switch("maya")
    assert chat.confirm(review_id)["reply"] == CLOSED
    assert chat.epoch == 3
    assert bookings_of(chat) == before


@pytest.mark.ac("AC-021-12")
def test_selecting_the_current_member_changes_nothing(
    chat: Chat, llm: ScriptedLlm
) -> None:
    leave_unfinished(chat, llm)
    unfinished = replace(chat.state())
    chat.switch("maya")
    assert chat.state() == unfinished
    review_id = review(chat, llm)

    assert chat.switch("maya") == {
        "session": {"session_id": chat.session_id, "epoch": 1, "member_id": "maya"},
        "turn_id": None,
        "reply": views.DISCARDED,
    }
    assert chat.confirm(review_id)["reply"] == booked()


# Reset


@pytest.mark.ac("AC-024-06", "AC-024-15", "AC-024-17", "AC-022-07")
@pytest.mark.task("BR-20")
def test_reset_restores_the_schedule_and_clears_the_session(
    chat: Chat, llm: ScriptedLlm
) -> None:
    before = all_rows(chat.database)
    chat.switch("leo")
    confirmed = review(chat, llm)
    chat.confirm(confirmed)
    review_id = review(chat, llm, cancellation(booking_id="B201"))
    entries = chat.entries

    result = chat.reset()

    assert result == {
        "session": {"session_id": chat.session_id, "epoch": 3, "member_id": "maya"},
        "turn_id": None,
        "reply": {
            "kind": "demo_reset",
            "text": "Demo reset. The three starting bookings are active again.",
        },
    }
    assert all_rows(chat.database) == before
    assert chat.entries == entries
    for old_id in (review_id, confirmed):
        for old in (chat, replace(chat, epoch=2)):
            assert old.confirm(old_id)["reply"] == CLOSED
    assert all_rows(chat.database) == before


@pytest.mark.task("BR-34", "ENB-07")
@pytest.mark.parametrize("has_review", [True, False])
def test_reset_that_cannot_save_changes_nothing(
    chat: Chat, llm: ScriptedLlm, faults: Faults, has_review: bool
) -> None:
    chat.confirm(review(chat, llm))
    if has_review:
        review(chat, llm, cancellation(booking_id="B101"))
    else:
        leave_unfinished(chat, llm)
    before = all_rows(chat.database)
    state = replace(chat.state())
    faults.write = write_fails_at(chat.database, "INSERT INTO booking")

    result = chat.reset()

    assert result == {
        "session": {"session_id": chat.session_id, "epoch": 1, "member_id": "maya"},
        "turn_id": None,
        "reply": views.error(
            "Demo not reset",
            "BorrowBay could not reset the demo. Nothing changed.",
            "reset",
            review_open=has_review,
        ),
    }
    assert all_rows(chat.database) == before
    assert chat.state() == state
    faults.end()
    assert chat.reset()["reply"]["kind"] == "demo_reset"


@pytest.mark.task("BR-31")
@SWITCH_AND_RESET
@pytest.mark.parametrize(
    "changes", [{"epoch": 0}, {"epoch": 2}, {"session_id": "unknown"}]
)
def test_switch_and_reset_with_old_values_end_the_chat(
    chat: Chat, llm: ScriptedLlm, act: Callable[[Chat], Any], changes: dict[str, Any]
) -> None:
    chat.confirm(review(chat, llm))
    leave_unfinished(chat, llm)
    before = all_rows(chat.database)
    state = replace(chat.state())
    old = replace(chat, **changes)
    asked = {"session_id": old.session_id, "epoch": old.epoch, "member_id": None}

    assert act(old) == {
        "session": asked,
        "turn_id": None,
        "reply": {
            "kind": "session_ended",
            "text": "This chat ended, because BorrowBay restarted or the demo was "
            "reset.",
        },
    }
    assert all_rows(chat.database) == before
    assert chat.state() == state


# Late replies


@pytest.mark.ac("AC-021-09", "AC-021-10", "AC-021-13")
@pytest.mark.task("BR-31")
@pytest.mark.parametrize(
    ("act", "member"),
    [
        pytest.param(lambda chat: chat.switch("leo"), "leo", id="switch"),
        pytest.param(Chat.reset, "maya", id="reset"),
    ],
)
@pytest.mark.parametrize("result", [reservation(), LlmFailureKind.UNAVAILABLE])
def test_reply_after_a_switch_or_a_reset_is_discarded(
    chat: Chat,
    llm: ScriptedLlm,
    act: Callable[[Chat], Any],
    member: str,
    result: Proposal | LlmFailureKind,
) -> None:
    before = all_rows(chat.database)
    held: Held[Proposal] = Held(result)
    llm.will_give(held, booking_list())

    with chat.pending("Reserve the signal generator at 11", held) as turn:
        act(chat)
        assert chat.state().active_turn_id is None
        listed = chat.send("What have I booked?")["reply"]["bookings"]
        assert {item["member_id"] for item in listed} == {member}
        state = replace(chat.state())
        assert len(chat.entries) == 1

    late = turn.result()
    assert late["reply"] == views.DISCARDED
    assert late["turn_id"]
    assert late["session"] == {
        "session_id": chat.session_id,
        "epoch": 1,
        "member_id": None,
    }
    assert chat.state() == state
    assert all_rows(chat.database) == before
    assert [entry["decision"].partition(":")[0] for entry in chat.entries] == [
        *("answered", "discarded"),
    ]


@pytest.mark.task("BR-31", "BR-25")
def test_switched_turn_without_a_reply_has_its_entry_at_the_deadline(
    settings: Settings, parts: Parts, llm: ScriptedLlm
) -> None:
    held = Held(reservation())
    llm.will_give(held)
    short = settings.model_copy(update={"turn_limit_seconds": 0.5})
    with client(create_app(short, parts)) as http:
        chat = open_chat(http, short, parts)
        with chat.pending("Reserve it", held) as turn:
            chat.switch("leo")
            assert turn.result(timeout=5)["reply"] == views.DISCARDED

    (entry,) = chat.entries
    assert entry["decision"].startswith("discarded: ")
    assert entry["proposed_operation"] is None


@pytest.mark.ac("AC-024-16", "AC-024-22")
@pytest.mark.task("BR-43", "ENB-07")
def test_decisions_have_their_result_without_a_log(
    chat: Chat, llm: ScriptedLlm
) -> None:
    log_fails(chat.settings.log_path)

    assert chat.confirm(review(chat, llm))["reply"] == booked()
    second = review(chat, llm, cancellation(booking_id="B101"))
    assert chat.back(second)["reply"]["reason"] == "back"

    assert chat.state().pending_action is None
    assert len(bookings_of(chat)) == 4
