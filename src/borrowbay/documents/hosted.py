"""The hosted embedding and reranking calls (C-14). A turn repeats no call."""

import math
from collections.abc import Callable, Sequence
from typing import Any

from borrowbay.documents.retrieval import RetrievalServiceFailure
from borrowbay.documents.vectors import DIMENSION
from borrowbay.hosted_service import Call, FailureKind, HostedService, pinned
from borrowbay.settings import Settings


class HostedEmbedder:
    """`waits` is for the command `build-vectors` only: see `Call`."""

    def __init__(self, settings: Settings, waits: tuple[float, ...] = ()) -> None:
        self._waits = waits
        self._settings = settings
        self._service = HostedService(settings)

    async def embed(self, texts: Sequence[str]) -> tuple[tuple[float, ...], ...]:
        return _result("embedding", await self._service.ask(self._call(texts)))

    def _call(self, texts: Sequence[str]) -> Call[tuple[tuple[float, ...], ...]]:
        body = {
            "model": self._settings.embedding_model,
            "input": list(texts),
            "dimensions": DIMENSION,
            "encoding_format": "float",
        }
        return Call(
            "Search embed",
            "/embeddings",
            self._settings.retrieval_timeout_seconds,
            _routed(body, self._settings.embedding_provider),
            lambda reply: _by_index(reply, "data", "embedding", len(texts), _vector),
            self._waits,
        )


class HostedReranker:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._service = HostedService(settings)

    async def rerank(self, question: str, texts: Sequence[str]) -> tuple[float, ...]:
        answered = await self._service.ask(self._call(question, texts))
        return _result("reranking", answered)

    def _call(self, question: str, texts: Sequence[str]) -> Call[tuple[float, ...]]:
        body = {
            "model": self._settings.rerank_model,
            "query": question,
            "documents": list(texts),
        }
        return Call(
            "Search rerank",
            "/rerank",
            self._settings.retrieval_timeout_seconds,
            _routed(body, self._settings.rerank_provider),
            lambda reply: _by_index(
                reply, "results", "relevance_score", len(texts), _number
            ),
        )


def _routed(body: dict[str, Any], provider: str | None) -> dict[str, Any]:
    return body | {"provider": pinned(provider)} if provider else body


def _result[Result](service: str, answered: Result | FailureKind) -> Result:
    if isinstance(answered, FailureKind):
        raise RetrievalServiceFailure(f"the {service} service: {answered.value}")
    return answered


def _by_index[Value](
    reply: Any, entries: str, name: str, number: int, read: Callable[[Any], Value]
) -> tuple[Value, ...] | FailureKind:
    """One value for each text that was sent, in the order of the texts."""
    try:
        found = [(entry["index"], read(entry[name])) for entry in reply[entries]]
    except (TypeError, KeyError, ValueError, OverflowError):
        return FailureKind.INVALID_REPLY
    by_index = {index: value for index, value in found if type(index) is int}
    if len(found) != number or by_index.keys() != set(range(number)):
        return FailureKind.INVALID_REPLY
    return tuple(by_index[index] for index in range(number))


def _number(value: Any) -> float:
    if type(value) not in {int, float} or not math.isfinite(value):
        raise ValueError
    return float(value)


def _vector(values: Any) -> tuple[float, ...]:
    if not isinstance(values, list) or len(values) != DIMENSION or not any(values):
        raise ValueError
    return tuple(map(_number, values))
