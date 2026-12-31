"""How an answer was found (C-16)."""

from collections.abc import Sequence
from dataclasses import dataclass

from borrowbay.documents.retrieval import PassageCandidate, Retrieval
from borrowbay.domain import Passage
from borrowbay.llm.port import Statement
from borrowbay.replies import (
    CandidateView,
    EvidenceView,
    Milliseconds,
    StatementView,
)

MAX_CANDIDATES = 12


@dataclass(frozen=True, slots=True)
class LibraryResult:
    """What a turn searched and found."""

    searches: tuple[str, ...]
    retrieval: Retrieval
    fallbacks: tuple[str, ...]
    milliseconds: dict[str, int]  # for each step that ran; the turn adds to it

    def sent(self) -> tuple[Passage, ...]:
        return tuple(item.passage for item in self.retrieval.candidates if item.sent)

    def evidence(
        self, shown: Sequence[Statement] = (), removed: int = 0
    ) -> EvidenceView:
        candidates = self.retrieval.candidates[:MAX_CANDIDATES]
        return EvidenceView(
            mode=self.retrieval.mode,
            fallbacks=self.fallbacks,
            searches=self.searches,
            candidates=tuple(map(_candidate_view, candidates)),
            statements=tuple(map(_statement_view, shown)),
            removed_statements=removed,
            milliseconds=Milliseconds(**self.milliseconds),
        )


def _candidate_view(candidate: PassageCandidate) -> CandidateView:
    return CandidateView(
        passage_id=candidate.passage.passage_id,
        title=candidate.passage.title,
        section=candidate.passage.section,
        fulltext_rank=candidate.fulltext_rank,
        vector_rank=candidate.vector_rank,
        rerank_score=candidate.rerank_score,
        sent=candidate.sent,
    )


def _statement_view(statement: Statement) -> StatementView:
    return StatementView(statement.text, tuple(dict.fromkeys(statement.source_ids)))
