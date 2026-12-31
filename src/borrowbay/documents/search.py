"""Keyword search over the approved documents (C-08)."""

import math
import re
from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass

from borrowbay.domain import Instrument, Passage
from borrowbay.lab import INSTRUMENTS

MAX_PASSAGES = 4
INSTRUMENT_WEIGHT = 0.5
SHORTEST_REST = 3
ENDINGS = (
    *("ations", "ation", "ions", "ion", "ings", "ing"),
    *("ies", "ed", "es", "s", "y", "e"),
)
_STOP_WORDS = (
    "a an and any are as at be been before but by can could did do does for from get "
    "had has have how i if in into is it its last made many may me much must my need "
    "no nobody not of on one only or our please should so than that the their them "
    "then there these they this three to two up us use was we were what when where "
    "which who why will with would you your"
)
STOP_WORDS = frozenset(_STOP_WORDS.split())
SAME_MEANING = {
    "pickup": "collect",
    "pick": "collect",
    "reserve": "book",
    "long": "hour",
    "limit": "hour",
    "duration": "hour",
}
# An ID such as cam-01 stays whole.
_WORD = re.compile(r"[^\W\d_]+-\d+\b|[^\W_]+")


@dataclass(frozen=True, slots=True)
class SearchResult:
    passages: tuple[Passage, ...]  # 0 to 4, best first


class DocumentSearch:
    def __init__(self, documents: Sequence[Passage]) -> None:
        self._documents = [(document, _terms(document.text)) for document in documents]
        self._frequency = Counter(
            term for _, terms in self._documents for term in terms
        )

    def search(self, message: str, equipment: Instrument | None) -> SearchResult:
        searched = _terms(search_text(message, equipment))
        scored = [
            (-self._score(terms & searched), document.passage_id, document)
            for document, terms in self._documents
            if terms & searched
        ]
        best = sorted(scored, key=lambda item: item[:2])[:MAX_PASSAGES]
        return SearchResult(tuple(document for *_, document in best))

    def _score(self, shared: set[str]) -> float:
        # The sum of fsum does not depend on the order, so equal scores stay equal.
        return math.fsum(
            math.log(1 + len(self._documents) / self._frequency[term])
            * (INSTRUMENT_WEIGHT if term in _INSTRUMENT_TERMS else 1)
            for term in shared
        )


def search_text(message: str, equipment: Instrument | None) -> str:
    """The message, with the names that point 2 of C-08 adds."""
    words = _words(message)
    one_line = " ".join(message.lower().split())
    by_id = [item for item in INSTRUMENTS if item.equipment_id.lower() in words]
    by_name = [item for item in INSTRUMENTS if item.name.lower() in one_line]
    added = by_id
    if equipment is not None and not by_id and not by_name:
        added = [equipment]
    return " ".join([message, *(item.name for item in added)])


def _words(text: str) -> list[str]:
    return _WORD.findall(text.lower())


def _terms(text: str) -> set[str]:
    reduced = {_reduce(word) for word in _words(text) if word not in STOP_WORDS}
    return {_SAME_TERM.get(term, term) for term in reduced}


def _reduce(word: str) -> str:
    if any(character.isdigit() for character in word):
        return word
    for ending in ENDINGS:
        if word.endswith(ending) and len(word) - len(ending) >= SHORTEST_REST:
            word = word.removesuffix(ending)
            break
    if len(word) > SHORTEST_REST and word[-1] == word[-2]:
        word = word[:-1]
    return word


_SAME_TERM = {_reduce(word): _reduce(same) for word, same in SAME_MEANING.items()}
_INSTRUMENT_TERMS = _terms(
    " ".join(f"{item.equipment_id} {item.name}" for item in INSTRUMENTS)
)
