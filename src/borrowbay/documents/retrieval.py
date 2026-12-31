"""The search in the library and its modes (C-14)."""

import asyncio
import logging
import math
from collections.abc import Sequence
from dataclasses import dataclass
from fractions import Fraction
from itertools import islice, zip_longest
from pathlib import Path
from typing import Literal, Protocol

from borrowbay.documents.index import LibraryIndex
from borrowbay.documents.library import (
    TARGET_WORDS,
    IndexedPassage,
    LibraryError,
    library_passages,
    whole_documents,
    with_heading,
)
from borrowbay.documents.search import DocumentSearch
from borrowbay.documents.vectors import FILE_NAME, VectorIndex, read_vectors
from borrowbay.domain import Passage

RetrievalMode = Literal["keyword", "fulltext", "vector", "hybrid", "hybrid_rerank"]
MAX_SENT = 8
PLACES_FOR_THE_FULL_TEXT = 2  # the last of those that are sent
MAX_CANDIDATES = 30
RANK_OFFSET = 60

logger = logging.getLogger(__name__)


@dataclass(frozen=True, slots=True)
class PassageCandidate:
    passage: Passage
    fulltext_rank: int | None
    vector_rank: int | None
    rerank_score: float | None
    sent: bool


@dataclass(frozen=True, slots=True)
class Retrieval:
    mode: RetrievalMode
    candidates: tuple[PassageCandidate, ...]  # at most 30, best first
    fallbacks: tuple[str, ...]


class RetrievalServiceFailure(Exception):
    """A hosted search call failed or took too long."""


class Embedder(Protocol):
    async def embed(self, texts: Sequence[str]) -> tuple[tuple[float, ...], ...]: ...


class Reranker(Protocol):
    async def rerank(
        self, question: str, texts: Sequence[str]
    ) -> tuple[float, ...]: ...


class LibrarySearch:
    """Raises `LibraryError` if the library breaks a rule of C-13."""

    def __init__(  # noqa: PLR0913 - the plan has these names
        self,
        documents: Sequence[Passage],
        library: Path,
        index: Path,
        mode: RetrievalMode,
        embedder: Embedder | None = None,
        reranker: Reranker | None = None,
        embedding_model: str | None = None,
        target_words: int = TARGET_WORDS,
    ) -> None:
        self._mode = mode
        self._embedder = embedder
        self._reranker = reranker
        if mode == "keyword":
            self._passages = _by_id(documents, whole_documents(library))
            self._keyword = DocumentSearch(self.passages())
            return
        indexed = indexed_passages(documents, library, target_words)
        self._passages = {item.passage.passage_id: item.passage for item in indexed}
        self._texts = {item.passage.passage_id: item.indexed_text for item in indexed}
        self._index = LibraryIndex(index, indexed)
        if mode != "fulltext":
            stored = read_vectors(library / FILE_NAME)
            self._vectors = VectorIndex(indexed, stored, embedding_model)
            is_complete = self._vectors.usable == len(indexed)
            logger.log(
                logging.WARNING
                if self._vectors.unused or not is_complete
                else logging.INFO,
                "Vectors: %d of %d passages have one, %d stored vectors are not used",
                self._vectors.usable,
                len(indexed),
                self._vectors.unused,
            )

    def passages(self) -> tuple[Passage, ...]:
        return tuple(self._passages.values())

    async def search(self, searches: Sequence[str], question: str) -> Retrieval:
        if self._mode == "keyword":
            return self._by_keyword(searches)
        fallbacks: list[str] = []
        by_meaning: list[list[str]] | None = None
        if self._mode != "fulltext":
            by_meaning = await self._nearest(searches)
            if by_meaning is None:
                _fall_back("no_vectors", fallbacks)
        by_words: list[list[str]] = []
        if self._mode != "vector" or by_meaning is None:
            by_words = [self._index.search(text) for text in searches]
        lists = [found for found in (by_words, by_meaning) if found]
        orders = [combined(own) for own in zip(*lists, strict=True)]
        scores: list[dict[str, float]] = [{} for _ in orders]
        if self._mode == "hybrid_rerank":
            asked = searches if len(searches) > 1 else [question]
            reranked = await self._rerank(asked, orders)
            if None in reranked:
                _fall_back("no_reranking", fallbacks)
            scores = [found or {} for found in reranked]
            orders = list(map(_by_score, orders, scores))
            if len(orders) == 1 and scores[0]:
                orders = [_with_full_text(orders[0], by_words)]
        candidates = tuple(
            PassageCandidate(
                self._passages[passage_id],
                _best_rank(by_words, passage_id),
                _best_rank(by_meaning or [], passage_id),
                scores[search].get(passage_id),
                sent=place < MAX_SENT,
            )
            for place, (passage_id, search) in enumerate(_in_turn(orders).items())
        )
        return Retrieval(self._mode, candidates, tuple(fallbacks))

    def _by_keyword(self, searches: Sequence[str]) -> Retrieval:
        # C-08 takes one text, so several searches are one text here.
        found = self._keyword.search(" ".join(searches), None).passages
        candidates = (PassageCandidate(item, None, None, None, True) for item in found)
        return Retrieval(self._mode, tuple(candidates), fallbacks=())

    async def _nearest(self, searches: Sequence[str]) -> list[list[str]] | None:
        """The nearest passages of each search, or `None` after a failure."""
        if self._embedder is None or not self._vectors.usable:
            return None
        try:
            vectors = await self._embedder.embed(searches)
            if len(vectors) != len(searches):
                return None
            return [self._vectors.search(vector) for vector in vectors]
        except (RetrievalServiceFailure, ValueError):
            return None

    async def _rerank(
        self, asked: Sequence[str], orders: Sequence[Sequence[str]]
    ) -> list[dict[str, float] | None]:
        """The scores for each order, all asked at the same time."""
        async with asyncio.TaskGroup() as group:
            tasks = [
                group.create_task(self._scores(text, order))
                for text, order in zip(asked, orders, strict=True)
            ]
        return [task.result() for task in tasks]

    async def _scores(
        self, asked: str, order: Sequence[str]
    ) -> dict[str, float] | None:
        """The score of each passage, or `None` after a failure."""
        if not order:
            return {}
        if self._reranker is None:
            return None
        texts = [self._texts[passage_id] for passage_id in order]
        try:
            scores = await self._reranker.rerank(asked, texts)
        except RetrievalServiceFailure:
            return None
        if len(scores) != len(texts) or not all(map(math.isfinite, scores)):
            return None
        return dict(zip(order, scores, strict=True))


def _fall_back(name: str, fallbacks: list[str]) -> None:
    logger.warning("Search fallback: %s", name)
    fallbacks.append(name)


def indexed_passages(
    documents: Sequence[Passage], library: Path, target_words: int = TARGET_WORDS
) -> list[IndexedPassage]:
    parts = library_passages(library, target_words=target_words)
    _by_id(documents, [item.passage for item in parts])
    return [*map(with_heading, documents), *parts]


def combined(lists: Sequence[Sequence[str]]) -> list[str]:
    """Reciprocal rank fusion. The sums are exact, so equal ones stay equal."""
    scores: dict[str, Fraction] = {}
    for found in lists:
        for rank, passage_id in enumerate(found, start=1):
            score = Fraction(1, RANK_OFFSET + rank)
            scores[passage_id] = scores.get(passage_id, Fraction()) + score
    order = sorted(scores, key=lambda passage_id: (-scores[passage_id], passage_id))
    return order[:MAX_CANDIDATES]


def _by_score(order: list[str], scores: dict[str, float]) -> list[str]:
    """The order of the reranking. Without scores, the order stays."""
    if not scores:
        return order
    return sorted(order, key=lambda passage_id: (-scores[passage_id], passage_id))


def _in_turn(orders: Sequence[Sequence[str]]) -> dict[str, int]:
    """The first passage of each search, then the second of each, and so on.

    Each passage has the number of the search that gave it first.
    """
    taken: dict[str, int] = {}
    for places in zip_longest(*orders):
        for search, passage_id in enumerate(places):
            if passage_id is not None:
                taken.setdefault(passage_id, search)
    return dict(islice(taken.items(), MAX_CANDIDATES))


def _with_full_text(order: list[str], by_words: Sequence[Sequence[str]]) -> list[str]:
    """The best passages of the full text come directly after the first six."""
    first = MAX_SENT - PLACES_FOR_THE_FULL_TEXT
    rest = order[first:]
    ranked = [
        (rank, passage_id)
        for passage_id in rest
        if (rank := _best_rank(by_words, passage_id)) is not None
    ]
    kept = [passage_id for _, passage_id in sorted(ranked)[:PLACES_FOR_THE_FULL_TEXT]]
    others = [passage_id for passage_id in rest if passage_id not in kept]
    return [*order[:first], *kept, *others]


def _best_rank(lists: Sequence[Sequence[str]], passage_id: str) -> int | None:
    ranks = (found.index(passage_id) + 1 for found in lists if passage_id in found)
    return min(ranks, default=None)


def _by_id(
    documents: Sequence[Passage], library: Sequence[Passage]
) -> dict[str, Passage]:
    names = {passage.document_id for passage in documents}
    if twice := names & {passage.document_id for passage in library}:
        raise LibraryError(f"{min(twice)}: a short document has this ID")
    return {passage.passage_id: passage for passage in (*documents, *library)}
