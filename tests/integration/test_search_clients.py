"""The clients of the embedding and reranking services against 127.0.0.1 (C-14)."""

import asyncio
import json
import logging
import re
import time
import traceback
from collections.abc import Iterator
from typing import Any

import pytest

from borrowbay.app import real_parts
from borrowbay.documents.hosted import HostedEmbedder, HostedReranker
from borrowbay.documents.retrieval import RetrievalServiceFailure
from borrowbay.settings import Settings
from tests.support.provider import (
    Answer,
    FakeProvider,
    answers_byte_by_byte,
    breaks_the_connection,
    embeddings,
    fake_provider,
    gives,
    gives_json,
    never_answers,
    ranking,
)

KEY = "invented-key-for-tests-0123456789"
TEXTS = ["Größe of the lid", "Where is the plum?"]
QUESTION = "Which plum fits the lid?"
SIZE = 1024


def vector(first: float, second: float = 0.5) -> list[float]:
    return [first, second, *[0.0] * (SIZE - 2)]


VECTORS = [vector(1), vector(-2, 0.25)]
SCORES = [0.25, 7.5]


@pytest.fixture
def provider() -> Iterator[FakeProvider]:
    with fake_provider(gives_json(embeddings(VECTORS))) as running:
        yield running


def settings(url: str, **changes: Any) -> Settings:
    values: dict[str, Any] = {
        "llm_api_key": KEY,
        "llm_base_url": url,
        "llm_model": "invented/model",
        "embedding_model": "invented/embedder",
        "rerank_model": "invented/reranker",
    }
    return Settings(**(values | changes))


CALLS = ("embed", "rerank")


def ask(call: str, url: str, **changes: Any) -> Any:
    given = settings(url, **changes)
    if call == "embed":
        return asyncio.run(HostedEmbedder(given).embed(TEXTS))
    return asyncio.run(HostedReranker(given).rerank(QUESTION, TEXTS))


def failure_of(call: str, url: str, **changes: Any) -> RetrievalServiceFailure:
    with pytest.raises(RetrievalServiceFailure) as caught:
        ask(call, url, **changes)
    return caught.value


def good(call: str, **changes: Any) -> Any:
    body = embeddings(VECTORS) if call == "embed" else ranking(SCORES)
    return body | changes


# The request


@pytest.mark.ac("AC-026-10")
@pytest.mark.task("ENB-15")
@pytest.mark.parametrize("call", CALLS)
@pytest.mark.parametrize("slug", [None, "invented-host/bf16"])
def test_request_has_the_texts_and_nothing_else(
    provider: FakeProvider, call: str, slug: str | None
) -> None:
    provider.answer = gives_json(good(call))

    ask(call, provider.url, embedding_provider=slug, rerank_provider=slug)

    (request,) = provider.requests
    expected: dict[str, Any] = (
        {
            "model": "invented/embedder",
            "input": TEXTS,
            "dimensions": 1024,
            "encoding_format": "float",
        }
        if call == "embed"
        else {"model": "invented/reranker", "query": QUESTION, "documents": TEXTS}
    )
    if slug:
        expected["provider"] = {
            "order": [slug],
            "allow_fallbacks": False,
            "data_collection": "deny",
        }
    assert json.loads(request.body) == expected
    path = "/v1/embeddings" if call == "embed" else "/v1/rerank"
    assert (request.method, request.path) == ("POST", path)
    assert request.headers["authorization"] == f"Bearer {KEY}"
    assert KEY.encode() not in request.body


# The reply


@pytest.mark.task("ENB-15")
def test_vectors_and_scores_are_in_the_order_of_the_texts(
    provider: FakeProvider,
) -> None:
    body = embeddings(VECTORS)
    provider.answer = gives_json(body | {"data": body["data"][::-1], "error": None})
    vectors = ask("embed", provider.url)
    provider.answer = gives_json(ranking(SCORES))
    scores = ask("rerank", provider.url)

    assert vectors == tuple(tuple(item) for item in VECTORS)
    assert [entry["index"] for entry in ranking(SCORES)["results"]] == [1, 0]
    assert scores == (0.25, 7.5)


@pytest.mark.task("ENB-15")
def test_score_can_be_any_finite_number(provider: FakeProvider) -> None:
    provider.answer = gives_json(ranking([-3, 12.5]))

    assert ask("rerank", provider.url) == (-3, 12.5)


SECRET = f"{KEY} Größe plum lid"
ERROR = {"code": 429, "message": f"Slow down, {SECRET}"}
NUMBERS: dict[str, Any] = {
    "null": None,
    "a text": "1.0",
    "true": True,
    "NaN": float("nan"),
    "infinity": float("inf"),
    "a very large integer": 10**400,
    "a list": [1.0],
}


def entries(call: str) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = good(call)["data" if call == "embed" else "results"]
    return entries


def with_entries(call: str, changed: Any) -> Any:
    return good(call, **{"data" if call == "embed" else "results": changed})


def incomplete(call: str) -> dict[str, Any]:
    first, second = entries(call)
    return {
        "one is missing": with_entries(call, [first]),
        "one too many": with_entries(call, [first, second, second | {"index": 2}]),
        "one twice": with_entries(call, [first, first]),
        "one three times": with_entries(call, [first, second, second]),
        "index too high": with_entries(call, [first | {"index": 2}, second]),
        "negative index": with_entries(call, [first | {"index": -1}, second]),
        "index is true": with_entries(call, [first | {"index": True}, second]),
        "index is a float": with_entries(call, [first | {"index": 0.0}, second]),
        "index is a text": with_entries(call, [first | {"index": "0"}, second]),
        "index is a list": with_entries(call, [first | {"index": [0]}, second]),
        "no index": with_entries(call, [{**first, "index": None}, second]),
        "entry is no object": with_entries(call, ["x", second]),
        "entries are an object": with_entries(call, {"0": first, "1": second}),
        "entries are null": with_entries(call, None),
        "entries are empty": with_entries(call, []),
    }


INVALID = [
    pytest.param(call, gives_json(body), id=f"{call}: {name}")
    for call in CALLS
    for name, body in {
        **incomplete(call),
        "a list": [],
        "a text": SECRET,
    }.items()
]
INVALID += [
    pytest.param(call, answer, id=f"{call}: {name}")
    for call in CALLS
    for name, answer in {
        "no JSON": gives(200, f"<html>{SECRET}</html>".encode()),
        "empty": gives(200),
        "very deep": gives(200, b"[" * 100_000),
        "no UTF-8": gives(200, b'{"id": "\xff"}'),
    }.items()
]
INVALID += [
    pytest.param(
        "rerank",
        gives_json(
            ranking([1, 2])
            | {
                "results": [
                    {"index": 0, "relevance_score": 1.0},
                    {"index": 1, "relevance_score": value},
                ]
            }
        ),
        id=f"rerank: score is {name}",
    )
    for name, value in NUMBERS.items()
]
INVALID += [
    pytest.param(
        "embed", gives_json(embeddings([vector(1), wrong])), id=f"embed: {name}"
    )
    for name, wrong in {
        **{
            f"value is {name}": [value, *vector(1)[1:]]
            for name, value in NUMBERS.items()
        },
        "a value too few": vector(1)[1:],
        "a value too many": [*vector(1), 0.0],
        "no value": [],
        "all values are zero": [0.0] * SIZE,
        "null": None,
        "a text": "AAAA",
        "an object": {"0": 1.0},
    }.items()
]
UNAVAILABLE = [
    pytest.param(call, answer, id=f"{call}: {name}")
    for call in CALLS
    for name, answer in {
        **{
            f"status {status}": gives(
                status, json.dumps({"error": ERROR}).encode(), {"X-Echo": KEY}
            )
            for status in (400, 401, 402, 404, 429, 500, 503)
        },
        "status 201": gives(201, json.dumps(good(call)).encode()),
        "redirect": gives(307, headers={"Location": "http://127.0.0.1:9/"}),
        "broken connection": breaks_the_connection,
        "error in a 200": gives_json(good(call, error=ERROR)),
        "only an error in a 200": gives_json({"error": ERROR}),
    }.items()
]
SLOW = [
    pytest.param(call, answer, id=f"{call}: {name}")
    for call in CALLS
    for name, answer in {
        "no answer": never_answers,
        "one byte at a time": answers_byte_by_byte,
    }.items()
]


def expect_no_exchange(error: BaseException) -> None:
    """Nothing of the exchange is in the exception, and no body is in its frames."""
    text = "".join(traceback.format_exception(error)) + repr(error)
    for part in (KEY, "Bearer", "Slow down", "Größe", "plum"):
        assert part not in text
    for frame, _ in traceback.walk_tb(error.__traceback__):
        if frame.f_code.co_filename != __file__:
            values = repr(frame.f_locals)
            for part in (KEY, "Slow down", "encoding_format", "documents'", "<Re"):
                assert part not in values, frame.f_code.co_qualname


def expect_failure(
    provider: FakeProvider,
    call: str,
    answer: Answer,
    kind: str,
    output: tuple[pytest.LogCaptureFixture, pytest.CaptureFixture[str]],
) -> None:
    caplog, capfd = output
    caplog.set_level(logging.DEBUG)
    provider.answer = answer

    failure = failure_of(call, provider.url, retrieval_timeout_seconds=0.4)

    assert len(provider.requests) == 1
    assert failure.__cause__ is None
    assert failure.__context__ is None
    expect_no_exchange(failure)
    printed = capfd.readouterr()
    for part in (KEY, "Größe", "plum"):
        assert part not in caplog.text + printed.out + printed.err
    assert f"Search {call}: {kind}, " in caplog.text


type Output = tuple[pytest.LogCaptureFixture, pytest.CaptureFixture[str]]


@pytest.fixture
def output(
    caplog: pytest.LogCaptureFixture, capfd: pytest.CaptureFixture[str]
) -> Output:
    return caplog, capfd


@pytest.mark.ac("AC-026-06", "AC-026-07")
@pytest.mark.parametrize(("call", "answer"), INVALID)
def test_reply_that_is_not_complete_is_a_failure(
    provider: FakeProvider, output: Output, call: str, answer: Answer
) -> None:
    expect_failure(provider, call, answer, "invalid_reply", output)


@pytest.mark.ac("AC-026-06", "AC-026-07")
@pytest.mark.parametrize(("call", "answer"), UNAVAILABLE)
def test_error_of_the_service_is_a_failure(
    provider: FakeProvider, output: Output, call: str, answer: Answer
) -> None:
    expect_failure(provider, call, answer, "unavailable", output)


@pytest.mark.ac("AC-026-06", "AC-026-07")
@pytest.mark.parametrize(("call", "answer"), SLOW)
def test_slow_reply_is_a_failure_shortly_after_the_limit(
    provider: FakeProvider, output: Output, call: str, answer: Answer
) -> None:
    started = time.monotonic()

    expect_failure(provider, call, answer, "timeout", output)

    assert 0.4 <= time.monotonic() - started < 1.4


@pytest.mark.task("ENB-15")
@pytest.mark.parametrize("call", CALLS)
@pytest.mark.parametrize(
    "missing",
    [
        {"llm_api_key": None},
        {"llm_api_key": " "},
        {"embedding_model": None, "rerank_model": None},
    ],
)
def test_without_a_key_or_a_model_there_is_no_request(
    provider: FakeProvider,
    caplog: pytest.LogCaptureFixture,
    call: str,
    missing: dict[str, Any],
) -> None:
    caplog.set_level(logging.INFO)

    failure_of(call, provider.url, **missing)

    assert provider.requests == []
    assert f"Search {call}: not_configured, status -" in caplog.text


@pytest.mark.task("ENB-15")
@pytest.mark.parametrize("call", CALLS)
def test_cancelled_call_stays_cancelled(provider: FakeProvider, call: str) -> None:
    provider.answer = never_answers

    async def cancel() -> None:
        given = settings(provider.url)
        waiting = asyncio.create_task(
            HostedEmbedder(given).embed(TEXTS)
            if call == "embed"
            else HostedReranker(given).rerank(QUESTION, TEXTS)
        )
        assert await asyncio.to_thread(provider.called.wait, 10)
        waiting.cancel()
        with pytest.raises(asyncio.CancelledError) as cancelled:
            await waiting
        expect_no_exchange(cancelled.value)

    asyncio.run(cancel())


@pytest.mark.task("ENB-15")
@pytest.mark.parametrize("call", ["embed", "rerank"])
def test_turn_never_asks_again_after_too_many_requests(
    provider: FakeProvider, call: str
) -> None:
    provider.answer = gives(429, headers={"Retry-After": "0"})
    parts = real_parts(settings(provider.url))

    with pytest.raises(RetrievalServiceFailure):
        asyncio.run(
            parts.embedder.embed(TEXTS)
            if call == "embed"
            else parts.reranker.rerank(QUESTION, TEXTS)
        )

    assert len(provider.requests) == 1


@pytest.mark.task("ENB-15")
@pytest.mark.parametrize(
    ("header", "expected"),
    [
        (None, [5, 20]),
        ("7", [7, 7]),
        ("0", [0, 0]),
        ("86400", [60, 60]),
        ("-1", [5, 20]),
        ("nan", [5, 20]),
        ("Thu, 14 Jan 2027 09:00:00 GMT", [5, 20]),
    ],
)
def test_wait_follows_the_header_or_grows(
    provider: FakeProvider,
    monkeypatch: pytest.MonkeyPatch,
    header: str | None,
    expected: list[float],
) -> None:
    waited: list[float] = []

    async def no_sleep(seconds: float) -> None:
        waited.append(seconds)

    monkeypatch.setattr("borrowbay.hosted_service.asyncio.sleep", no_sleep)
    provider.answer = gives(429, headers={"Retry-After": header} if header else {})

    with pytest.raises(RetrievalServiceFailure, match="unavailable"):
        asyncio.run(HostedEmbedder(settings(provider.url), (5, 20)).embed(TEXTS))

    assert waited == expected
    assert len(provider.requests) == 3


@pytest.mark.task("ENB-15")
def test_other_failure_is_final_also_with_waits(provider: FakeProvider) -> None:
    provider.answer = gives(503, headers={"Retry-After": "0"})

    with pytest.raises(RetrievalServiceFailure):
        asyncio.run(HostedEmbedder(settings(provider.url), (0, 0)).embed(TEXTS))

    assert len(provider.requests) == 1


@pytest.mark.task("ENB-02", "ENB-15")
def test_cancelled_wait_stays_cancelled(provider: FakeProvider) -> None:
    provider.answer = gives(429)

    async def cancel() -> None:
        embedder = HostedEmbedder(settings(provider.url), (60,))
        waiting = asyncio.create_task(embedder.embed(TEXTS))
        assert await asyncio.to_thread(provider.called.wait, 10)
        await asyncio.sleep(0.3)
        waiting.cancel()
        with pytest.raises(asyncio.CancelledError) as cancelled:
            await waiting
        expect_no_exchange(cancelled.value)

    asyncio.run(cancel())
    assert len(provider.requests) == 1


@pytest.mark.task("ENB-02", "ENB-15")
def test_console_has_one_line_for_each_call(
    provider: FakeProvider, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO)

    ask("embed", provider.url)
    provider.answer = gives_json(ranking(SCORES, id=f"r-{KEY}"))
    ask("rerank", provider.url)

    lines = [re.sub(r"\d+\.\d\d s$", "<time>", line) for line in caplog.messages]
    assert lines == [
        "Search embed: ok, status 200, response emb-invented-1, "
        "model invented/embedder-0101, <time>",
        "Search rerank: ok, status 200, response r-[key], "
        "model invented/reranker-0101, <time>",
    ]
