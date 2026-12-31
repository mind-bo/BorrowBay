"""The client of the hosted model against a provider on 127.0.0.1."""

import asyncio
import datetime as dt
import json
import logging
import re
import time
import traceback
from collections.abc import Coroutine, Iterator
from importlib.resources import files
from typing import Any

import pytest

from borrowbay.domain import (
    EquipmentId,
    Field,
    Instrument,
    OperationType,
    Passage,
)
from borrowbay.llm.openrouter import HostedLlmClient
from borrowbay.llm.port import (
    ComposedAnswer,
    ComposeRequest,
    LlmFailure,
    LlmFailureKind,
    NoOperation,
    ProposedOperation,
    ProposeRequest,
    SeveralOperations,
    Statement,
)
from borrowbay.llm.schema import (
    COMPOSE_SCHEMA,
    PLAN_SCHEMA,
    PROPOSE_SCHEMA,
    VERIFY_SCHEMA,
)
from borrowbay.session import Candidate, Context, Continuation
from borrowbay.settings import Settings
from tests.support.command import free_port
from tests.support.provider import (
    Answer,
    FakeProvider,
    answers_byte_by_byte,
    breaks_the_connection,
    completion,
    fake_provider,
    gives,
    never_answers,
    replies,
)

KEY = "invented-key-for-tests-0123456789"
MESSAGE = "Is the Größenmessgerät free at 13?\n\u201cThanks\u201d"
OPERATION: dict[str, Any] = {
    "type": "CHECK_AVAILABILITY",
    "question": None,
    "equipment": "PSU-01",
    "date": None,
    "start_time": "13:00",
    "duration_minutes": None,
    "booking_id": None,
    "missing": [],
}
PROPOSAL = json.dumps({"outcome": "operation", "operations": [OPERATION]})
ANSWER = json.dumps(
    {
        "status": "partial",
        "statements": [{"text": "Wear goggles.", "source_ids": ["MAN-3#4"]}],
    }
)
PROPOSE = ProposeRequest(
    message=MESSAGE,
    today=dt.date(2028, 2, 28),
    booking_day=dt.date(2028, 2, 29),
    instruments=(
        Instrument(EquipmentId("PSU-01"), "Power supply"),
        Instrument(EquipmentId("GM-02"), "Größenmessgerät"),
    ),
    context=Context(),
    continuation=None,
)
COMPOSE = ComposeRequest(
    message=MESSAGE,
    question="Do I need goggles?",
    passages=(
        Passage(
            passage_id="MAN-3#4",
            document_id="MAN-3",
            source_type="manual",
            title="Laser cutter manual",
            section="4 Safety",
            version="2.1",
            scope=("GM-02", "PSU-01"),
            effective_date=dt.date(2026, 5, 4),
            text="Wear goggles\nnear the beam.",
        ),
        Passage(
            passage_id="N-7",
            document_id="N-7",
            source_type="member_note",
            title="Note",
            section="",
            version="1",
            scope=("lab",),
            effective_date=dt.date(2025, 12, 1),
            text="The lid sticks.",
        ),
    ),
)

QUESTION = "How far away do I stand, and do I need goggles?"
PLAN = json.dumps({"searches": ["distance", "goggles"]})
STATEMENTS = (
    Statement("Wear goggles.", ("N-7", "MAN-3#4", "N-7")),
    Statement("The lid sticks.", ("N-7",)),
)
CHECKS = json.dumps(
    {
        "results": [
            {"index": 1, "supported": False},
            {"index": 0, "supported": True},
        ]
    }
)
SCHEMAS = {
    "propose": PROPOSE_SCHEMA,
    "plan": PLAN_SCHEMA,
    "compose": COMPOSE_SCHEMA,
    "verify": VERIFY_SCHEMA,
}
REPLIES = {"propose": PROPOSAL, "plan": PLAN, "compose": ANSWER, "verify": CHECKS}


@pytest.fixture
def provider() -> Iterator[FakeProvider]:
    with fake_provider(replies(PROPOSAL)) as running:
        yield running


def client(url: str, **changes: Any) -> HostedLlmClient:
    values: dict[str, Any] = {
        "llm_api_key": KEY,
        "llm_base_url": url,
        "llm_model": "invented/model",
    }
    return HostedLlmClient(Settings(**(values | changes)))


def ask(provider: FakeProvider, hosted: HostedLlmClient, call: str) -> Any:
    provider.answer = replies(REPLIES[call])
    return asyncio.run(called(hosted, call))


def called(hosted: HostedLlmClient, call: str) -> Coroutine[Any, Any, Any]:
    match call:
        case "propose":
            return hosted.propose(PROPOSE)
        case "plan":
            return hosted.plan(QUESTION, PROPOSE.instruments)
        case "compose":
            return hosted.compose(COMPOSE)
        case _:
            return hosted.verify(STATEMENTS, COMPOSE.passages)


def failure_of(hosted: HostedLlmClient) -> LlmFailure:
    with pytest.raises(LlmFailure) as caught:
        asyncio.run(hosted.propose(PROPOSE))
    return caught.value


def prompt(call: str) -> str:
    return (files("borrowbay.llm") / "prompts" / f"{call}.md").read_text("utf-8")


def expected_body(call: str, schema: Any, user_message: Any) -> dict[str, Any]:
    return {
        "model": "invented/model",
        "messages": [
            {"role": "system", "content": prompt(call)},
            {"role": "user", "content": user_message},
        ],
        "temperature": 0,
        "max_completion_tokens": 1024 if call == "propose" else 4096,
        "response_format": {
            "type": "json_schema",
            "json_schema": {"name": call, "strict": True, "schema": schema},
        },
    }


def body_of(provider: FakeProvider) -> tuple[dict[str, Any], Any]:
    """The body of the only request and, apart from it, its user message."""
    (request,) = provider.requests
    body = json.loads(request.body)
    user_message = json.loads(body["messages"][1]["content"])
    body["messages"][1]["content"] = None
    return body, user_message


@pytest.mark.task("ENB-05")
def test_propose_sends_the_agreed_request(provider: FakeProvider) -> None:
    asyncio.run(client(provider.url).propose(PROPOSE))

    body, user_message = body_of(provider)
    assert body == expected_body("propose", PROPOSE_SCHEMA, None)
    assert user_message == {
        "today": {"date": "2028-02-28", "weekday": "Monday"},
        "booking_day": {"date": "2028-02-29", "weekday": "Tuesday"},
        "instruments": [
            {"id": "PSU-01", "name": "Power supply"},
            {"id": "GM-02", "name": "Größenmessgerät"},
        ],
        "context": {"equipment_id": None, "date": None, "start_time": None},
        "continuation": None,
        "message": MESSAGE,
    }
    assert "Größenmessgerät" in provider.requests[0].body.decode()


@pytest.mark.task("ENB-05")
def test_propose_sends_context_and_continuation(provider: FakeProvider) -> None:
    request = ProposeRequest(
        message="The second one",
        today=PROPOSE.today,
        booking_day=PROPOSE.booking_day,
        instruments=(),
        context=Context(EquipmentId("GM-02"), dt.date(2028, 2, 29), dt.time(8)),
        continuation=Continuation(
            OperationType.CANCEL,
            equipment_id=EquipmentId("PSU-01"),
            start_time=dt.time(17),
            missing=(Field.EQUIPMENT, Field.START_TIME),
            candidates=(
                Candidate(EquipmentId("GM-02"), dt.time(9)),
                Candidate(EquipmentId("PSU-01"), dt.time(16)),
            ),
        ),
    )

    asyncio.run(client(provider.url).propose(request))

    _, user_message = body_of(provider)
    assert user_message["context"] == {
        "equipment_id": "GM-02",
        "date": "2028-02-29",
        "start_time": "08:00",
    }
    assert user_message["continuation"] == {
        "type": "CANCEL",
        "equipment_id": "PSU-01",
        "start_time": "17:00",
        "missing": ["equipment", "start_time"],
        "candidates": [
            {"equipment_id": "GM-02", "start_time": "09:00"},
            {"equipment_id": "PSU-01", "start_time": "16:00"},
        ],
    }


@pytest.mark.task("ENB-05")
def test_compose_sends_the_agreed_request(provider: FakeProvider) -> None:
    provider.answer = replies(ANSWER)

    asyncio.run(client(provider.url).compose(COMPOSE))

    body, user_message = body_of(provider)
    assert body == expected_body("compose", COMPOSE_SCHEMA, None)
    assert user_message == {
        "message": MESSAGE,
        "question": "Do I need goggles?",
        "passages": [
            {
                "id": "MAN-3#4",
                "source_type": "manual",
                "title": "Laser cutter manual",
                "section": "4 Safety",
                "scope": ["GM-02", "PSU-01"],
                "effective_date": "2026-05-04",
                "text": "Wear goggles\nnear the beam.",
            },
            {
                "id": "N-7",
                "source_type": "member_note",
                "title": "Note",
                "section": "",
                "scope": ["lab"],
                "effective_date": "2025-12-01",
                "text": "The lid sticks.",
            },
        ],
    }


@pytest.mark.task("BR-51", "ENB-05")
def test_plan_sends_the_question_and_the_instruments_only(
    provider: FakeProvider,
) -> None:
    result = ask(provider, client(provider.url), "plan")

    body, user_message = body_of(provider)
    assert body == expected_body("plan", PLAN_SCHEMA, None)
    assert user_message == {
        "question": QUESTION,
        "instruments": [
            {"id": "PSU-01", "name": "Power supply"},
            {"id": "GM-02", "name": "Größenmessgerät"},
        ],
    }
    assert result == ("distance", "goggles")


@pytest.mark.task("BR-49", "ENB-05")
def test_verify_sends_each_statement_with_the_passages_that_it_names(
    provider: FakeProvider,
) -> None:
    hosted = client(provider.url)
    ask(provider, hosted, "compose")
    manual, note = body_of(provider)[1]["passages"]
    provider.requests.clear()

    result = ask(provider, hosted, "verify")

    body, user_message = body_of(provider)
    assert body == expected_body("verify", VERIFY_SCHEMA, None)
    assert user_message == {
        "statements": [
            {"index": 0, "text": "Wear goggles.", "passages": [manual, note]},
            {"index": 1, "text": "The lid sticks.", "passages": [note]},
        ]
    }
    assert result == (True, False)


@pytest.mark.task("ENB-05")
@pytest.mark.parametrize("call", SCHEMAS)
@pytest.mark.parametrize("end", ["", "/"])
def test_request_is_one_post_with_the_key_in_one_header(
    provider: FakeProvider, call: str, end: str
) -> None:
    ask(provider, client(provider.url + end), call)

    (request,) = provider.requests
    assert (request.method, request.path) == ("POST", "/v1/chat/completions")
    headers = dict(request.headers)
    assert re.fullmatch(r"python-httpx2/[0-9.]+", headers.pop("user-agent"))
    assert headers.pop("accept-encoding")
    assert headers == {
        "host": provider.url.removeprefix("http://").removesuffix("/v1"),
        "accept": "*/*",
        "connection": "keep-alive",
        "content-type": "application/json",
        "content-length": str(len(request.body)),
        "authorization": f"Bearer {KEY}",
    }
    assert KEY.encode() not in request.body


@pytest.mark.task("ENB-05")
def test_spaces_around_the_key_are_left_out(provider: FakeProvider) -> None:
    asyncio.run(client(provider.url, llm_api_key=f" {KEY}\n").propose(PROPOSE))

    assert provider.requests[0].headers["authorization"] == f"Bearer {KEY}"


@pytest.mark.task("ENB-05", "BR-51")
@pytest.mark.parametrize(
    ("call", "steps", "own"),
    [
        ("propose", "full", "llm"),
        ("plan", "full", "answer"),
        ("compose", "full", "answer"),
        ("verify", "full", "answer"),
        # The comparison sends what A3 sent.
        ("propose", "compose", "llm"),
        ("compose", "compose", "llm"),
    ],
)
@pytest.mark.parametrize(
    ("reasoning", "other", "fields"),
    [
        ("none", "low", {"reasoning": {"effort": "none"}}),
        ("low", "omit", {"reasoning": {"effort": "low"}}),
        ("omit", "none", {}),
    ],
)
def test_pinned_provider_and_reasoning_are_sent(
    provider: FakeProvider,
    call: str,
    steps: str,
    own: str,
    reasoning: str,
    other: str,
    fields: dict[str, Any],
) -> None:
    others = {"llm": "answer", "answer": "llm"}[own]
    hosted = client(
        provider.url,
        llm_provider="invented-host/turbo",
        answer_steps=steps,
        **{
            f"{own}_reasoning": reasoning,
            f"{own}_max_tokens": 300,
            f"{others}_reasoning": other,
            f"{others}_max_tokens": 400,
        },
    )

    ask(provider, hosted, call)

    body, _ = body_of(provider)
    assert body == expected_body(call, SCHEMAS[call], None) | fields | {
        "max_completion_tokens": 300,
        "provider": {
            "order": ["invented-host/turbo"],
            "allow_fallbacks": False,
            "require_parameters": True,
            "data_collection": "deny",
        },
    }


@pytest.mark.task("ENB-05")
def test_loopback_address_never_goes_through_a_proxy(
    provider: FakeProvider, monkeypatch: pytest.MonkeyPatch
) -> None:
    for name in ("NO_PROXY", "no_proxy"):
        monkeypatch.delenv(name, raising=False)
    with fake_provider(gives(502)) as proxy:
        for name in ("HTTP_PROXY", "http_proxy", "ALL_PROXY", "all_proxy"):
            monkeypatch.setenv(name, proxy.url.removesuffix("/v1"))

        asyncio.run(client(provider.url).propose(PROPOSE))

    assert proxy.requests == []
    assert len(provider.requests) == 1


@pytest.mark.task("ENB-05")
def test_good_reply_of_propose_gives_the_typed_value(provider: FakeProvider) -> None:
    hosted = client(provider.url)

    operation = asyncio.run(hosted.propose(PROPOSE))
    provider.answer = replies('{"outcome": "none", "operations": []}')
    nothing = asyncio.run(hosted.propose(PROPOSE))
    provider.answer = replies(
        json.dumps({"outcome": "operation", "operations": [OPERATION, OPERATION]})
    )
    several = asyncio.run(hosted.propose(PROPOSE))

    assert operation == ProposedOperation(
        type=OperationType.CHECK_AVAILABILITY,
        question=None,
        equipment="PSU-01",
        date=None,
        start_time=dt.time(13),
        duration_minutes=None,
        booking_id=None,
        missing=frozenset(),
    )
    assert nothing == NoOperation()
    assert several == SeveralOperations()


@pytest.mark.task("ENB-05")
def test_null_error_is_no_error(provider: FakeProvider) -> None:
    choice = completion(PROPOSAL)["choices"][0] | {"error": None}
    provider.answer = replies(PROPOSAL, error=None, choices=[choice])

    result = asyncio.run(client(provider.url).propose(PROPOSE))

    assert isinstance(result, ProposedOperation)


@pytest.mark.task("ENB-05")
def test_good_reply_of_compose_gives_the_typed_value(provider: FakeProvider) -> None:
    provider.answer = replies(ANSWER)

    answer = asyncio.run(client(provider.url).compose(COMPOSE))

    assert answer == ComposedAnswer(
        "partial", (Statement("Wear goggles.", ("MAN-3#4",)),)
    )


@pytest.mark.task("ENB-02", "BR-51")
@pytest.mark.parametrize("call", SCHEMAS)
def test_reasoning_text_of_the_model_is_ignored(
    provider: FakeProvider,
    caplog: pytest.LogCaptureFixture,
    capfd: pytest.CaptureFixture[str],
    call: str,
) -> None:
    caplog.set_level(logging.DEBUG)
    hosted = client(provider.url)
    without = ask(provider, hosted, call)
    choice = completion(REPLIES[call])["choices"][0]
    choice["message"] |= {
        "reasoning": "A planted-thought",
        "reasoning_details": [{"type": "reasoning.text", "text": "planted-thought"}],
    }
    provider.answer = replies(REPLIES[call], choices=[choice])

    result = asyncio.run(called(hosted, call))

    assert result == without
    printed = capfd.readouterr()
    assert "planted" not in f"{result}{caplog.text}{printed.out}{printed.err}"


@pytest.mark.task("ENB-05", "ENB-02")
@pytest.mark.parametrize("call", SCHEMAS)
@pytest.mark.parametrize(
    ("answer", "kind"),
    [
        (gives(503, KEY.encode()), LlmFailureKind.UNAVAILABLE),
        (never_answers, LlmFailureKind.TIMEOUT),
        (replies("{}"), LlmFailureKind.INVALID_REPLY),
    ],
)
def test_failure_of_each_call_has_its_kind_and_one_request(
    provider: FakeProvider, call: str, answer: Answer, kind: LlmFailureKind
) -> None:
    provider.answer = answer
    hosted = client(provider.url, llm_timeout_seconds=0.4)

    with pytest.raises(LlmFailure) as caught:
        asyncio.run(called(hosted, call))

    assert caught.value.kind is kind
    assert len(provider.requests) == 1
    assert_no_secret(caught.value)


@pytest.mark.task("ENB-05")
def test_source_that_was_not_sent_is_an_invalid_reply(provider: FakeProvider) -> None:
    provider.answer = replies(ANSWER.replace("MAN-3#4", "MAN-3#5"))

    with pytest.raises(LlmFailure) as caught:
        asyncio.run(client(provider.url).compose(COMPOSE))

    assert caught.value.kind is LlmFailureKind.INVALID_REPLY
    assert_no_secret(caught.value)
    assert len(provider.requests) == 1


ECHO = {"id": f"gen-{KEY}", "model": f"{KEY}/m", "note": f"Bearer {KEY}"}
ERROR = {"code": 429, "message": f"Slow down, {KEY}"}


def with_choice(**changes: Any) -> Answer:
    choice = completion(PROPOSAL)["choices"][0] | changes
    return replies(PROPOSAL, choices=[choice], **ECHO)


def http_error(status: int) -> Answer:
    body = json.dumps({"error": ERROR | {"code": status}} | ECHO).encode()
    return gives(status, body, {"X-Echo": KEY})


UNAVAILABLE: dict[str, Answer] = {
    **{
        f"status {status}": http_error(status)
        for status in (400, 401, 402, 403, 408, 429, 500, 502, 503)
    },
    "good body with status 201": gives(201, json.dumps(completion(PROPOSAL)).encode()),
    "broken connection": breaks_the_connection,
    "error at the top": replies(PROPOSAL, error=ERROR, **ECHO),
    "error at the top only": gives(200, json.dumps({"error": ERROR} | ECHO).encode()),
    "error in the choice": with_choice(error=ERROR, finish_reason="error"),
    "error in the choice, null at the top": replies(
        PROPOSAL,
        error=None,
        choices=[completion(PROPOSAL)["choices"][0] | {"error": ERROR}],
    ),
}
INVALID: dict[str, Answer] = {
    "cut reply": with_choice(finish_reason="length"),
    "filtered reply": with_choice(finish_reason="content_filter"),
    "no finish reason": with_choice(finish_reason=None),
    "no choice": replies(PROPOSAL, choices=[], **ECHO),
    "null choices": replies(PROPOSAL, choices=None, **ECHO),
    "no message": with_choice(message=None),
    "null content": replies(None, **ECHO),
    "empty content": replies("", **ECHO),
    "content is no text": replies([{"type": "text", "text": PROPOSAL}], **ECHO),
    "content is not JSON": replies(f"It is free, {KEY}", **ECHO),
    "content without the form": replies(json.dumps({"outcome": KEY}), **ECHO),
    "content with a lone surrogate": replies("\ud800", **ECHO),
    "body is not JSON": gives(200, f"<html>{KEY}</html>".encode()),
    "body is not UTF-8": gives(200, b'{"id": "\xff"}'),
    "body is a list": gives(200, b"[]"),
    "body is empty": gives(200),
    "body is very deep": gives(200, b"[" * 100_000),
}
SLOW: dict[str, Answer] = {
    "no answer": never_answers,
    "one byte at a time": answers_byte_by_byte,
}
FAILURES = [
    pytest.param(answer, kind, id=name)
    for answers, kind in (
        (UNAVAILABLE, LlmFailureKind.UNAVAILABLE),
        (INVALID, LlmFailureKind.INVALID_REPLY),
        (SLOW, LlmFailureKind.TIMEOUT),
    )
    for name, answer in answers.items()
]


def assert_frames_hold_no_exchange(error: BaseException) -> None:
    """No local variable of a frame outside this file has a request or a reply.

    Not even a value of the application that went into the request, such as an answer
    that is not checked.
    """
    for frame, _ in traceback.walk_tb(error.__traceback__):
        if frame.f_code.co_filename != __file__:
            values = repr(frame.f_locals)
            exchange = ("Slow down", "response_format", "Headers(", "<Re")
            sent = ("Größenmessgerät", "goggles", "The lid sticks", "Laser cutter")
            for part in (KEY, *exchange, *sent):
                assert part not in values, frame.f_code.co_qualname


def assert_no_secret(failure: LlmFailure) -> None:
    """No exception behind the failure, and no key or body in its texts."""
    assert failure.__cause__ is None
    assert failure.__context__ is None
    assert_frames_hold_no_exchange(failure)
    text = "".join(traceback.format_exception(failure)) + repr(failure)
    for secret in (KEY, "Bearer", "Slow down", "Größenmessgerät"):
        assert secret not in text


@pytest.mark.task("ENB-05", "ENB-02")
@pytest.mark.parametrize(("answer", "kind"), FAILURES)
def test_failed_call_has_its_kind_one_request_and_no_key(
    provider: FakeProvider,
    caplog: pytest.LogCaptureFixture,
    capfd: pytest.CaptureFixture[str],
    answer: Answer,
    kind: LlmFailureKind,
) -> None:
    caplog.set_level(logging.DEBUG)
    provider.answer = answer

    failure = failure_of(client(provider.url, llm_timeout_seconds=0.4))

    assert failure.kind is kind
    assert len(provider.requests) == 1
    assert_no_secret(failure)
    printed = capfd.readouterr()
    assert KEY not in caplog.text + printed.out + printed.err
    assert f"propose: {kind.value}, " in caplog.text


@pytest.mark.task("ENB-05")
@pytest.mark.parametrize("status", [301, 302, 303, 307, 308])
def test_redirect_is_not_followed(provider: FakeProvider, status: int) -> None:
    with fake_provider(replies(PROPOSAL)) as other:
        provider.answer = gives(status, headers={"Location": other.url})

        failure = failure_of(client(provider.url))

    assert failure.kind is LlmFailureKind.UNAVAILABLE
    assert_no_secret(failure)
    assert (len(provider.requests), len(other.requests)) == (1, 0)


@pytest.mark.task("ENB-05")
def test_refused_connection_is_unavailable() -> None:
    failure = failure_of(client(f"http://127.0.0.1:{free_port()}/v1"))

    assert failure.kind is LlmFailureKind.UNAVAILABLE
    assert_no_secret(failure)


@pytest.mark.task("ENB-05", "ENB-02")
@pytest.mark.parametrize("wrong", ["\n", "\u00e9"])
def test_key_that_no_header_can_hold_is_unavailable_and_not_shown(
    provider: FakeProvider, wrong: str
) -> None:
    failure = failure_of(client(provider.url, llm_api_key=KEY + wrong + "x"))

    assert failure.kind is LlmFailureKind.UNAVAILABLE
    assert_no_secret(failure)


@pytest.mark.task("ENB-05")
@pytest.mark.parametrize("key", [None, "", "  "])
def test_no_key_gives_no_request(provider: FakeProvider, key: str | None) -> None:
    hosted = client(provider.url, llm_api_key=key)

    assert failure_of(hosted).kind is LlmFailureKind.NOT_CONFIGURED
    assert provider.requests == []


@pytest.mark.task("ENB-05")
@pytest.mark.parametrize("answer", [never_answers, answers_byte_by_byte])
def test_slow_reply_ends_shortly_after_the_limit(
    provider: FakeProvider, answer: Answer
) -> None:
    provider.answer = answer
    hosted = client(provider.url, llm_timeout_seconds=0.5)
    started = time.monotonic()

    failure = failure_of(hosted)

    assert failure.kind is LlmFailureKind.TIMEOUT
    assert 0.5 <= time.monotonic() - started < 1.5


@pytest.mark.task("ENB-05")
@pytest.mark.parametrize("name", SCHEMAS)
def test_cancelled_call_stays_cancelled(provider: FakeProvider, name: str) -> None:
    provider.answer = never_answers

    async def cancel() -> None:
        call = asyncio.create_task(called(client(provider.url), name))
        assert await asyncio.to_thread(provider.called.wait, 10)
        call.cancel()
        with pytest.raises(asyncio.CancelledError) as cancelled:
            await call
        assert_frames_hold_no_exchange(cancelled.value)

    asyncio.run(cancel())


def console_lines(caplog: pytest.LogCaptureFixture) -> list[str]:
    return [re.sub(r"\d+\.\d\d s$", "<time>", line) for line in caplog.messages]


@pytest.mark.task("ENB-02", "ENB-05")
def test_console_has_one_line_for_each_call(
    provider: FakeProvider, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO)
    hosted = client(provider.url)

    asyncio.run(hosted.propose(PROPOSE))
    provider.answer = replies(ANSWER, id="gen-2")
    asyncio.run(hosted.compose(COMPOSE))
    provider.answer = gives(503)
    failure_of(hosted)
    failure_of(client(provider.url, llm_api_key=None))

    good = "status 200, response gen-invented-1, model invented/model-0101, <time>"
    assert console_lines(caplog) == [
        f"LLM propose: ok, {good}",
        f"LLM compose: ok, {good.replace('gen-invented-1', 'gen-2')}",
        "LLM propose: unavailable, status 503, response -, model -, <time>",
        "LLM propose: not_configured, status -, response -, model -, <time>",
    ]


@pytest.mark.task("ENB-02", "ENB-05")
@pytest.mark.parametrize(
    ("sent", "shown"),
    [
        ("x" * 80, "x" * 80),
        ("x" * 81, "x" * 80),
        ("a\r\nLLM\x1b[31m\u202eb", "aLLM[31mb"),
        (f"a{KEY}b{KEY}", "a[key]b[key]"),
        ("x" * 70 + KEY, "x" * 70 + "[key]"),
        (KEY[:9] + "\n" + KEY[9:], "[key]"),
        (17, "-"),
        ({"key": KEY}, "-"),
    ],
)
def test_values_of_the_provider_are_cut_and_have_no_key(
    provider: FakeProvider, caplog: pytest.LogCaptureFixture, sent: Any, shown: str
) -> None:
    caplog.set_level(logging.DEBUG)
    provider.answer = gives(
        200,
        json.dumps(completion(PROPOSAL, id=sent, model=sent)).encode(),
        {"X-Echo": KEY},
    )

    asyncio.run(client(provider.url).propose(PROPOSE))

    assert KEY not in caplog.text
    (line,) = (line for line in console_lines(caplog) if line.startswith("LLM "))
    assert line.endswith(f", response {shown}, model {shown}, <time>")
