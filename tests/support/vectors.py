"""Embedders and rerankers with invented rules, and vector files."""

import asyncio
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from borrowbay.documents.build_vectors import build_vectors
from borrowbay.documents.library import IndexedPassage
from borrowbay.documents.retrieval import RetrievalServiceFailure
from borrowbay.documents.vectors import DIMENSION

MODEL = "invented/embedder"
PROVIDER = "invented-host/bf16"


def direction(*values: float) -> tuple[float, ...]:
    """A vector with these first values and zeros after them."""
    return (*values, *[0.0] * (DIMENSION - len(values)))


def by_words(words: Mapping[str, Sequence[float]]) -> Callable[[str], Any]:
    """The direction of the first word that the text has."""

    def vector_of(text: str) -> tuple[float, ...]:
        found = (values for word, values in words.items() if word in text)
        return direction(*next(found, (0.0, 0.0, 0.0, 1.0)))

    return vector_of


@dataclass
class ScriptedEmbedder:
    """Fails from the given call on; the first call has the number 1."""

    vector_of: Callable[[str], Any]
    fails_at: int | None = None
    calls: list[list[str]] = field(default_factory=list)

    async def embed(self, texts: Sequence[str]) -> tuple[tuple[float, ...], ...]:
        self.calls.append(list(texts))
        if self.fails_at is not None and len(self.calls) >= self.fails_at:
            raise RetrievalServiceFailure
        return tuple(self.vector_of(text) for text in texts)


@dataclass
class ScriptedReranker:
    score_of: Callable[[str], float]
    fails: bool = False
    calls: list[tuple[str, list[str]]] = field(default_factory=list)

    async def rerank(self, question: str, texts: Sequence[str]) -> tuple[float, ...]:
        self.calls.append((question, list(texts)))
        if self.fails:
            raise RetrievalServiceFailure
        return tuple(self.score_of(text) for text in texts)


def build(
    file: Path,
    passages: Sequence[IndexedPassage],
    embedder: ScriptedEmbedder,
    model: str = MODEL,
    provider: str | None = PROVIDER,
) -> int:
    """Write the file. The result is the number of the new vectors."""
    return asyncio.run(build_vectors(passages, embedder, file, model, provider))
