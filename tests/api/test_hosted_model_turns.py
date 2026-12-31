"""Whole turns with the real client and a provider on 127.0.0.1."""

import datetime as dt
import json
import logging
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pytest

from borrowbay.app import Parts, create_app, real_parts
from borrowbay.domain import (
    BookingId,
    EquipmentId,
    MemberId,
    OperationType,
    PendingActionId,
    SessionId,
)
from borrowbay.session import Candidate, Context, Continuation, PendingCancel
from borrowbay.settings import Settings
from tests.support.app import Chat, client, open_chat
from tests.support.provider import (
    Answer,
    FakeProvider,
    breaks_the_connection,
    fake_provider,
    gives,
    never_answers,
    replies,
)
from tests.support.views import NO_REPLY, NOT_USABLE

PROVIDER_ERRORS = Path(__file__).parents[1] / "data" / "provider_errors"
STATUS_OF_ERROR = {"400-unknown-model.json": 400, "404-wrong-provider.json": 404}
KEY = "invented-key-for-turns-987654"
OPERATION: dict[str, Any] = {
    "type": "CHECK_AVAILABILITY",
    "question": None,
    "equipment": "Programmable power supply",
    "date": None,
    "start_time": "08:00",
    "duration_minutes": None,
    "booking_id": None,
    "missing": [],
}
PROPOSAL = json.dumps({"outcome": "operation", "operations": [OPERATION]})
FREE = (
    "Free. Programmable power supply (PSU-01), January 15, from 08:00 to 09:00 "
    "Eastern time."
)


@pytest.fixture
def provider() -> Iterator[FakeProvider]:
    with fake_provider(replies(PROPOSAL)) as running:
        yield running


@pytest.fixture
def parts(settings: Settings, provider: FakeProvider) -> Parts:
    return real_parts(
        Settings(
            llm_api_key=KEY,
            llm_base_url=provider.url,
            llm_model="invented/model",
            llm_timeout_seconds=0.5,
            database_path=settings.database_path,
            log_path=settings.log_path,
        )
    )


@pytest.fixture
def hosted_chat(settings: Settings, parts: Parts) -> Iterator[Chat]:
    with client(create_app(settings, parts)) as http:
        yield open_chat(http, settings, parts)


@pytest.mark.task("ENB-05", "ENB-02")
@pytest.mark.ac("AC-019-01", "AC-019-02", "AC-019-03", "AC-019-05", "AC-019-06")
@pytest.mark.parametrize(
    ("answer", "reply"),
    [
        pytest.param(gives(401, KEY.encode()), NO_REPLY, id="status 401"),
        pytest.param(gives(503, KEY.encode()), NO_REPLY, id="status 503"),
        pytest.param(breaks_the_connection, NO_REPLY, id="broken connection"),
        pytest.param(
            replies(PROPOSAL, error={"message": KEY}), NO_REPLY, id="error in a 200"
        ),
        pytest.param(never_answers, NO_REPLY, id="no answer"),
        pytest.param(replies(f"Free, {KEY}"), NOT_USABLE, id="no JSON"),
    ],
)
def test_failure_gives_its_error_and_retry_asks_again(
    hosted_chat: Chat,
    provider: FakeProvider,
    caplog: pytest.LogCaptureFixture,
    answer: Answer,
    reply: dict[str, Any],
) -> None:
    caplog.set_level(logging.DEBUG)
    provider.answer = answer

    failed = hosted_chat.send("Is the power supply free at 8?")
    provider.answer = replies(PROPOSAL, id=KEY, model=KEY)
    answered = hosted_chat.retry()

    assert failed["reply"] == reply
    assert answered["reply"]["text"] == FREE
    first, second = (request.user_message for request in provider.requests)
    assert first["message"] == "Is the power supply free at 8?"
    assert second == first
    assert KEY not in json.dumps([failed, answered]) + caplog.text


@pytest.mark.task("ENB-12")
def test_each_saved_provider_error_has_a_test() -> None:
    assert {path.name for path in PROVIDER_ERRORS.iterdir()} == set(STATUS_OF_ERROR)


@pytest.mark.task("ENB-12", "ENB-02", "ENB-05")
@pytest.mark.parametrize(("name", "status"), STATUS_OF_ERROR.items())
def test_real_provider_error_is_unavailable_and_not_repeated_in_any_output(
    hosted_chat: Chat,
    provider: FakeProvider,
    caplog: pytest.LogCaptureFixture,
    capfd: pytest.CaptureFixture[str],
    name: str,
    status: int,
) -> None:
    caplog.set_level(logging.DEBUG)
    body = (PROVIDER_ERRORS / name).read_bytes()
    provider.answer = gives(status, body, {"Content-Type": "application/json"})

    result = hosted_chat.send("Is the power supply free at 8?")

    assert result["reply"] == NO_REPLY
    assert len(provider.requests) == 1
    assert f"LLM propose: unavailable, status {status}, " in caplog.text
    printed = capfd.readouterr()
    log = hosted_chat.settings.log_path.read_text(encoding="utf-8")
    message = json.loads(body)["error"]["message"]
    for output in (caplog.text, printed.out, printed.err, log, json.dumps(result)):
        for secret in (KEY, message, message[:30], "user_id"):
            assert secret not in output


@pytest.mark.task("ENB-05")
def test_nothing_private_of_the_session_is_sent(
    hosted_chat: Chat, provider: FakeProvider, parts: Parts
) -> None:
    session = parts.sessions.find(SessionId(hosted_chat.session_id))
    assert session is not None
    session.context = Context(EquipmentId("OSC-01"), dt.date(2027, 1, 15), dt.time(14))
    session.pending_action = PendingCancel(
        PendingActionId("review-5511"), MemberId("maya"), BookingId("B101")
    )
    session.continuation = Continuation(
        OperationType.CANCEL,
        candidates=(
            Candidate(EquipmentId("OSC-01"), dt.time(14)),
            Candidate(EquipmentId("CAM-01"), dt.time(15)),
        ),
    )

    hosted_chat.send("The first one")

    (request,) = provider.requests
    message = request.user_message
    assert set(message) == {
        *("today", "booking_day", "instruments"),
        *("context", "continuation", "message"),
    }
    assert message["context"] == {
        "equipment_id": "OSC-01",
        "date": "2027-01-15",
        "start_time": "14:00",
    }
    assert message["continuation"] == {
        "type": "CANCEL",
        "equipment_id": None,
        "start_time": None,
        "missing": [],
        "candidates": [
            {"equipment_id": "OSC-01", "start_time": "14:00"},
            {"equipment_id": "CAM-01", "start_time": "15:00"},
        ],
    }
    sent = (request.body.decode() + str(request.headers)).casefold()
    private = ("maya", "leo", "review-5511", "b101", "b102", "b201")
    for value in (*private, hosted_chat.session_id):
        assert value not in sent


def proposes(kind: str, **values: Any) -> Answer:
    empty: dict[str, Any] = dict.fromkeys(OPERATION) | {"missing": []}
    operation = empty | {"type": kind} | values
    return replies(json.dumps({"outcome": "operation", "operations": [operation]}))


def in_order(*answers: Answer) -> Answer:
    """Each request gets the next answer."""
    left = iter(answers)
    return lambda handler, stopped: next(left)(handler, stopped)


@pytest.mark.task("NFR-03", "NFR-04", "ENB-02")
def test_turns_of_leo_send_only_the_permitted_fields(
    hosted_chat: Chat, provider: FakeProvider
) -> None:
    statement = {"text": "There is no penalty.", "source_ids": ["P1"]}
    result = {"index": 0, "supported": True}
    provider.answer = in_order(
        proposes("RESERVE", equipment="LCR-01", start_time="09:00"),
        proposes("LIST_BOOKINGS"),
        proposes("CANCEL"),
        proposes("SEARCH_DOCUMENTS", question="Is there a penalty?"),
        replies(json.dumps({"searches": ["penalty of a cancellation"]})),
        replies(json.dumps({"status": "answered", "statements": [statement]})),
        replies(json.dumps({"results": [result]})),
    )
    hosted_chat.switch("leo")
    said = [
        *("The meter at 9, thanks", "My bookings", "Cancel one", "Any penalty then?"),
    ]
    results = [hosted_chat.send(text) for text in said]

    kinds = [result["reply"]["kind"] for result in results]
    assert kinds == ["review", "bookings", "review", "answer"]
    *proposed, planned, composed, verified = (
        request.user_message for request in provider.requests
    )
    for message, text in zip(proposed, said, strict=True):
        assert set(message) == {
            *("today", "booking_day", "instruments"),
            *("context", "continuation", "message"),
        }
        assert message["message"] == text
    assert set(composed) == {"message", "question", "passages"}
    assert composed["message"] == "Any penalty then?"
    assert [set(passage) for passage in composed["passages"]] == [
        {
            *("id", "source_type", "title", "section"),
            *("scope", "effective_date", "text"),
        }
    ]
    assert set(planned) == {"question", "instruments"}
    assert planned["question"] == "Is there a penalty?"
    assert verified == {
        "statements": [
            {
                "index": 0,
                "text": "There is no penalty.",
                "passages": composed["passages"],
            }
        ]
    }
    sent = "".join(request.body.decode() for request in provider.requests).casefold()
    private = ("maya", "leo", "b101", "b102", "b201", "overnight")
    reviews = [results[number]["reply"]["pending_action_id"] for number in (0, 2)]
    for value in (*private, *reviews, hosted_chat.session_id):
        assert value not in sent


@pytest.mark.ac("AC-027-01", "AC-027-09")
def test_plan_that_times_out_leaves_time_for_the_answer(
    hosted_chat: Chat, provider: FakeProvider, caplog: pytest.LogCaptureFixture
) -> None:
    statement = {"text": "There is no penalty.", "source_ids": ["P1"]}
    provider.answer = in_order(
        proposes("SEARCH_DOCUMENTS", question="Is there a penalty?"),
        never_answers,
        replies(json.dumps({"status": "answered", "statements": [statement]})),
        replies(json.dumps({"results": [{"index": 0, "supported": True}]})),
    )

    reply = hosted_chat.send("Any penalty then?")["reply"]

    assert reply["text"] == "There is no penalty."
    assert len(provider.requests) == 4
    assert "Search fallback: no_plan" in caplog.messages


@pytest.mark.task("ENB-02", "BR-25")
def test_log_has_no_key_and_no_message(
    hosted_chat: Chat, provider: FakeProvider
) -> None:
    provider.answer = in_order(
        gives(401, KEY.encode()),
        replies(f"No JSON, {KEY}"),
        proposes("SEARCH_DOCUMENTS", question="Is the zeppelin allowed?"),
        replies(json.dumps({"searches": ["zeppelin"]})),
        proposes("RESERVE", equipment="LCR-01", start_time="09:00"),
    )
    for _ in range(4):
        reply = hosted_chat.send("Is the zeppelin allowed?")["reply"]
    hosted_chat.confirm(reply["pending_action_id"])

    log = hosted_chat.settings.log_path.read_text(encoding="utf-8")
    assert len(hosted_chat.entries) == 5
    assert KEY not in log
    assert "zeppelin" not in log
