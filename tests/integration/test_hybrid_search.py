"""Full text and vectors together, reranking, and the search without them (C-14)."""

import asyncio
import logging
from collections.abc import Sequence
from fractions import Fraction
from pathlib import Path
from typing import Any

import pytest

from borrowbay.documents.library import library_passages, with_heading
from borrowbay.documents.retrieval import (
    LibrarySearch,
    Retrieval,
    RetrievalMode,
    RetrievalServiceFailure,
    combined,
)
from borrowbay.domain import Passage
from tests.support.library import entry, passage, write_library
from tests.support.vectors import (
    MODEL,
    ScriptedEmbedder,
    ScriptedReranker,
    build,
    by_words,
    direction,
)

# Two passages have the word, and two others say something near it.
SHORT = [
    passage("P1", "Wear gloves near the drum."),
    passage("P2", "Protect your hands."),
    passage("P3", "Gloves and gloves in the drawer."),
    passage("P4", "The door is red."),
]
NEAR = {
    "gloves near": (0.8, 0.6),
    "hands": (1, 0),
    "drawer": (0.6, 0.8),
    "door": (-1, 0),
    "glove": (1, 0),
    "red": (-1, 0),
}
VECTOR_OF = by_words(NEAR)
MODES: list[RetrievalMode] = ["vector", "hybrid", "hybrid_rerank"]


class Lab:
    """A small library with its vectors, and searches in it."""

    def __init__(self, folder: Path, documents: Sequence[Passage] = SHORT) -> None:
        self.folder = folder
        self.documents = list(documents)
        self.library = write_library(folder / "library")
        self.embedder = ScriptedEmbedder(VECTOR_OF)
        self.reranker = ScriptedReranker(len)

    @property
    def file(self) -> Path:
        return self.library / "vectors.npz"

    def build(self, **changes: Any) -> None:
        passages = [*map(with_heading, self.documents), *library_passages(self.library)]
        build(self.file, passages, self.embedder, **changes)
        self.embedder.calls.clear()

    def open(self, mode: RetrievalMode, **changes: Any) -> LibrarySearch:
        parts: dict[str, Any] = {
            "embedder": self.embedder,
            "reranker": self.reranker,
            "embedding_model": MODEL,
        }
        index = self.folder / "index.db"
        return LibrarySearch(
            self.documents, self.library, index, mode, **(parts | changes)
        )

    def ask(self, mode: RetrievalMode, *searches: str, **changes: Any) -> Retrieval:
        search = self.open(mode, **changes)
        return asyncio.run(search.search(searches or ["Which glove?"], "My question?"))


@pytest.fixture
def lab(tmp_path: Path) -> Lab:
    lab = Lab(tmp_path)
    lab.build()
    return lab


def ids(found: Retrieval) -> list[str]:
    return [item.passage.passage_id for item in found.candidates]


def places(found: Retrieval) -> dict[str, tuple[int | None, int | None]]:
    return {
        item.passage.passage_id: (item.fulltext_rank, item.vector_rank)
        for item in found.candidates
    }


# Combining


@pytest.mark.ac("AC-026-05")
@pytest.mark.parametrize(
    ("lists", "order"),
    [
        ([["a", "b"], ["b", "c"]], ["b", "a", "c"]),
        ([["b", "a"], ["a", "b"]], ["a", "b"]),
        ([["z"], ["a"]], ["a", "z"]),
        ([["a", "b", "c", "d"], ["d", "c", "b", "a"]], ["a", "d", "b", "c"]),
        ([["a", "x"], ["b", "x"], ["c", "x"]], ["x", "a", "b", "c"]),
        ([["a", "x", "b"], ["c", "y", "b"]], ["b", "a", "c", "x", "y"]),
        ([["b", "a"]], ["b", "a"]),
        ([[], ["b", "a"]], ["b", "a"]),
        ([[], []], []),
        ([], []),
    ],
)
def test_score_is_the_sum_over_the_lists(
    lists: list[list[str]], order: list[str]
) -> None:
    assert combined(lists) == order


def lists_with(**ranks: Sequence[int]) -> list[list[str]]:
    """One list for each rank of a name. Other names fill the free places."""
    number = len(next(iter(ranks.values())))
    lists = [[f"x{part}-{place:02}" for place in range(30)] for part in range(number)]
    for name, places in ranks.items():
        for part, rank in zip(lists, places, strict=True):
            assert part[rank - 1].startswith("x"), "The place has a name"
            part[rank - 1] = name
    return lists


@pytest.mark.ac("AC-026-05")
@pytest.mark.parametrize(
    ("first", "second"),
    [
        ((1, 13), (5, 8)),  # the other way round with 61 in place of 60
        ((5, 14), (1, 20)),  # the other way round with 59
    ],
)
def test_constant_of_the_sum_is_60(
    first: tuple[int, int], second: tuple[int, int]
) -> None:
    order = combined(lists_with(z=first, a=second))

    assert order[:2] == ["z", "a"]


@pytest.mark.ac("AC-026-05")
def test_equal_sums_are_equal_in_each_order_of_the_lists() -> None:
    """Added as floats, the sum of `b` is larger in the last place."""
    first, second, seventh = (1 / (60 + rank) for rank in (1, 2, 7))
    assert first + second + seventh > seventh + first + second

    order = combined(lists_with(b=(1, 2, 7), a=(7, 1, 2)))

    assert order[:2] == ["a", "b"]


@pytest.mark.ac("AC-026-05")
def test_combined_list_has_at_most_thirty() -> None:
    first = [f"a{number:02}" for number in range(30)]
    second = [f"b{number:02}" for number in range(30)]

    order = combined([first, second])

    pairs = zip(first, second, strict=True)
    assert order == [name for pair in pairs for name in pair][:30]


@pytest.mark.ac("AC-026-05")
def test_two_lists_are_combined(lab: Lab) -> None:
    found = lab.ask("hybrid")

    assert places(found) == {
        "P1": (2, 2),
        "P2": (None, 1),
        "P3": (1, 3),
        "P4": (None, 4),
    }

    def score(passage_id: str) -> Fraction:
        ranks = [rank for rank in places(found)[passage_id] if rank]
        return sum((Fraction(1, 60 + rank) for rank in ranks), Fraction())

    assert ids(found) == sorted(places(found), key=lambda name: (-score(name), name))
    assert ids(found) == ["P3", "P1", "P2", "P4"]
    assert found.fallbacks == ()
    assert {item.rerank_score for item in found.candidates} == {None}
    assert lab.reranker.calls == []


@pytest.mark.ac("AC-026-05")
def test_passage_in_other_words_is_found_by_its_vector(lab: Lab) -> None:
    assert "P2" not in ids(lab.ask("fulltext"))
    assert ids(lab.ask("vector")) == ["P2", "P1", "P3", "P4"]
    assert set(places(lab.ask("vector")).values()) == {
        (None, rank) for rank in range(1, 5)
    }


@pytest.mark.ac("AC-026-05")
@pytest.mark.parametrize("mode", MODES)
def test_several_searches_use_one_request_and_all_lists(
    lab: Lab, mode: RetrievalMode
) -> None:
    found = lab.ask(mode, "Which glove?", "Is it red?")

    assert lab.embedder.calls == [["Which glove?", "Is it red?"]]
    by_words = mode != "vector"
    # The place is the best one of the two searches.
    assert places(found) == {
        "P1": (2 if by_words else None, 2),
        "P2": (None, 1),
        "P3": (1 if by_words else None, 2),
        "P4": (1 if by_words else None, 1),
    }


@pytest.mark.ac("AC-026-05")
def test_passages_of_several_searches_are_taken_in_turn(lab: Lab) -> None:
    found = lab.ask("fulltext", "Which glove?", "Is it red?", "The door and gloves")

    # The lists are P3 P1, then P4, then P4 P3 P1.
    assert ids(found) == ["P3", "P4", "P1"]
    assert places(found) == {"P1": (2, None), "P3": (1, None), "P4": (1, None)}
    assert all(item.sent for item in found.candidates)
    assert lab.embedder.calls == []


@pytest.mark.ac("AC-026-05")
def test_several_searches_have_at_most_thirty_candidates(tmp_path: Path) -> None:
    documents = [
        passage(f"P{number:02}", f"{'glove' if number < 40 else 'red'} {number}")
        for number in range(80)
    ]

    found = Lab(tmp_path, documents).ask("fulltext", "glove", "red")

    assert ids(found) == [
        f"P{number:02}" for first in range(15) for number in (first, first + 40)
    ]
    assert [item.sent for item in found.candidates] == [True] * 8 + [False] * 22


# Reranking


@pytest.mark.ac("AC-026-10")
@pytest.mark.task("BR-45")
def test_reranking_sets_the_order(lab: Lab) -> None:
    scores = {"hands": -2.5, "gloves near": 0.1, "drawer": 0.1, "door": 7.0}
    lab.reranker.score_of = lambda text: next(
        score for word, score in scores.items() if word in text
    )

    found = lab.ask("hybrid_rerank")

    assert [
        (item.passage.passage_id, item.rerank_score) for item in found.candidates
    ] == [("P4", 7.0), ("P1", 0.1), ("P3", 0.1), ("P2", -2.5)]
    in_combined_order = [SHORT[2], SHORT[0], SHORT[1], SHORT[3]]
    assert lab.reranker.calls == [
        (
            "My question?",
            [with_heading(item).indexed_text for item in in_combined_order],
        )
    ]
    assert places(found) == places(lab.ask("hybrid"))


def many(folder: Path) -> Lab:
    documents = [passage(f"P{number:02}", f"glove {number}") for number in range(40)]
    lab = Lab(folder, documents)
    lab.embedder.vector_of = lambda text: direction(
        1, int(text.split()[-1].strip("?")) if "Rules" in text else 0
    )
    lab.build()
    return lab


@pytest.mark.ac("AC-026-10", "AC-001-14")
@pytest.mark.parametrize("mode", MODES)
def test_thirty_candidates_and_eight_sent(tmp_path: Path, mode: RetrievalMode) -> None:
    lab = many(tmp_path)
    lab.reranker.score_of = lambda text: int(text.split()[-1])

    found = lab.ask(mode)

    names = [f"P{number:02}" for number in range(30)]
    reranked = [*names[:23:-1], "P00", "P01", *names[23:1:-1]]
    assert ids(found) == (reranked if mode == "hybrid_rerank" else names)
    assert [item.sent for item in found.candidates] == [True] * 8 + [False] * 22
    assert [len(texts) for _, texts in lab.reranker.calls] == (
        [30] if mode == "hybrid_rerank" else []
    )


DOORS = [f"D{number}" for number in range(8)]
WITH_A_WORD = {
    "A1": "glove here",
    "A2": "red here",
    "B1": "glove red",  # second in both lists, so first in a sum over them
}


def doors(folder: Path) -> Lab:
    texts = {name: f"door {name}" for name in DOORS} | WITH_A_WORD
    lab = Lab(folder, [passage(name, text) for name, text in texts.items()])
    lab.build()
    return lab


@pytest.mark.ac("AC-026-10")
@pytest.mark.parametrize(
    ("searches", "best", "order"),
    [
        (["glove"], [*DOORS, "B1", "A1", "A2"], "D0 D1 D2 D3 D4 D5 A1 B1 D6 D7 A2"),
        (["red"], [*DOORS, "A1", "B1", "A2"], "D0 D1 D2 D3 D4 D5 A2 B1 D6 D7 A1"),
        # The first six have one of the two already.
        (["glove"], ["A1", *DOORS, "A2", "B1"], "A1 D0 D1 D2 D3 D4 B1 D5 D6 D7 A2"),
        (["glove"], ["A1", "B1", *DOORS, "A2"], "A1 B1 D0 D1 D2 D3 D4 D5 D6 D7 A2"),
        (["here"], ["A1", *DOORS, "B1", "A2"], "A1 D0 D1 D2 D3 D4 A2 D5 D6 D7 B1"),
        (["window"], [*DOORS, "B1", "A2", "A1"], "D0 D1 D2 D3 D4 D5 D6 D7 B1 A2 A1"),
    ],
)
def test_places_7_and_8_are_for_the_full_text(
    tmp_path: Path, searches: list[str], best: list[str], order: str
) -> None:
    lab = doors(tmp_path)
    score = {
        with_heading(item).indexed_text: -float(best.index(item.passage_id))
        for item in lab.documents
    }
    lab.reranker.score_of = score.__getitem__

    found = lab.ask("hybrid_rerank", *searches)

    assert ids(found) == order.split()
    assert [item.sent for item in found.candidates] == [True] * 8 + [False] * 3
    for item in found.candidates:
        assert item.rerank_score == -best.index(item.passage.passage_id)


class RerankerForSearches:
    """Has the names in their order for each search, or `None` for a failure.

    It answers when all searches have asked, so they must ask at the same time.
    """

    def __init__(self, best: dict[str, str | None]) -> None:
        self.best = best
        self.calls: list[tuple[str, int]] = []
        self.all_asked = asyncio.Barrier(len(best))

    async def rerank(self, question: str, texts: Sequence[str]) -> tuple[float, ...]:
        self.calls.append((question, len(texts)))
        async with asyncio.timeout(5):
            await self.all_asked.wait()
        best = self.best[question]
        if best is None:
            raise RetrievalServiceFailure
        names = [text.partition("\n")[0].removeprefix("Rules of ") for text in texts]
        return tuple(-float(best.split().index(name)) for name in names)


GLOVE_FIRST = "A1 B1 D0 D1 D2 D3 D4 D5 D6 D7 A2"
RED_FIRST = "B1 A2 D7 D6 D5 D4 D3 D2 D1 D0 A1"
DOORS_UP = "D0 D1 D2 D3 D4 D5 D6 D7 A1 A2 B1"
DOORS_DOWN = "D7 D6 D5 D4 D3 D2 D1 D0 B1 A2 A1"


@pytest.mark.ac("AC-026-10", "AC-027-01")
@pytest.mark.parametrize(
    ("best", "order"),
    [
        (
            {"glove": GLOVE_FIRST, "red": RED_FIRST},
            "A1 B1 A2 D0 D7 D1 D6 D2 D5 D3 D4",
        ),
        (
            {"red": RED_FIRST, "glove": GLOVE_FIRST},
            "B1 A1 A2 D7 D0 D6 D1 D5 D2 D4 D3",
        ),
        # No place is for the full text.
        ({"glove": DOORS_UP, "red": DOORS_DOWN}, "D0 D7 D1 D6 D2 D5 D3 D4 A1 B1 A2"),
        (
            {"glove": GLOVE_FIRST, "red": RED_FIRST, "door": DOORS_UP},
            "A1 B1 D0 A2 D1 D7 D2 D6 D3 D5 D4",
        ),
    ],
)
def test_each_search_has_its_own_reranking(
    tmp_path: Path, best: dict[str, str | None], order: str
) -> None:
    lab = doors(tmp_path)
    reranker = RerankerForSearches(best)

    found = lab.ask("hybrid_rerank", *best, reranker=reranker)

    assert ids(found) == order.split()
    assert [item.sent for item in found.candidates] == [True] * 8 + [False] * 3
    assert sorted(reranker.calls) == sorted((text, 11) for text in best)
    assert len(lab.embedder.calls) == 1
    assert places(found) == places(lab.ask("hybrid", *best))
    assert found.fallbacks == ()


@pytest.mark.ac("AC-026-10")
def test_score_is_that_of_the_search_that_gave_the_passage(tmp_path: Path) -> None:
    reranker = RerankerForSearches({"glove": GLOVE_FIRST, "red": RED_FIRST})

    found = doors(tmp_path).ask("hybrid_rerank", "glove", "red", reranker=reranker)

    scores = {item.passage.passage_id: item.rerank_score for item in found.candidates}
    assert (scores["A1"], scores["B1"], scores["A2"]) == (0, 0, -1)
    assert (scores["D0"], scores["D7"]) == (-2, -2)


@pytest.mark.ac("AC-026-07")
@pytest.mark.parametrize("failed", [["red"], ["glove"], ["glove", "red"]])
def test_only_a_search_without_reranking_keeps_its_combined_order(
    tmp_path: Path, caplog: pytest.LogCaptureFixture, failed: list[str]
) -> None:
    lab = doors(tmp_path)
    best: dict[str, str | None] = {"glove": GLOVE_FIRST, "red": RED_FIRST}
    lists = [
        ids(lab.ask("hybrid", text)) if text in failed else str(best[text]).split()
        for text in best
    ]
    reranker = RerankerForSearches(best | dict.fromkeys(failed))
    caplog.clear()

    found = lab.ask("hybrid_rerank", *best, reranker=reranker)

    in_turn = [name for pair in zip(*lists, strict=True) for name in pair]
    assert ids(found) == list(dict.fromkeys(in_turn))
    assert found.fallbacks == ("no_reranking",)
    lines = [line for line in caplog.messages if "fallback" in line]
    assert lines == ["Search fallback: no_reranking"]
    without = {item.rerank_score is None for item in found.candidates}
    assert without == ({True} if len(failed) == 2 else {True, False})


@pytest.mark.ac("AC-026-06", "AC-027-01")
def test_search_without_a_passage_has_no_reranking(lab: Lab) -> None:
    lab.embedder.fails_at = 1

    found = lab.ask("hybrid_rerank", "What is it?", "glove")

    assert set(ids(found)) == {"P1", "P3"}
    assert [question for question, _ in lab.reranker.calls] == ["glove"]
    assert found.fallbacks == ("no_vectors",)


@pytest.mark.ac("AC-026-06", "AC-026-10")
def test_places_for_the_full_text_stay_without_vectors(tmp_path: Path) -> None:
    lab = many(tmp_path)
    lab.embedder.fails_at = 1
    lab.reranker.score_of = lambda text: int(text.split()[-1])

    found = lab.ask("hybrid_rerank")

    assert ids(found)[5:9] == ["P24", "P00", "P01", "P23"]
    assert found.fallbacks == ("no_vectors",)


@pytest.mark.ac("AC-026-05", "AC-026-07")
@pytest.mark.parametrize(
    ("mode", "fallbacks"), [("hybrid", ()), ("hybrid_rerank", ("no_reranking",))]
)
def test_no_place_is_for_the_full_text_without_reranking(
    tmp_path: Path, mode: RetrievalMode, fallbacks: tuple[str, ...]
) -> None:
    """The vectors give the opposite order, so P6 comes before P4 in the sum."""
    lab = Lab(tmp_path, [passage(f"P{n}", f"glove {n}") for n in range(10)])
    lab.embedder.vector_of = lambda text: direction(
        1, 9 - int(text.split()[-1]) if "Rules" in text else 0
    )
    lab.build()
    lab.reranker.fails = True

    found = lab.ask(mode)

    assert places(found) == {f"P{n}": (n + 1, 10 - n) for n in range(10)}
    assert ids(found) == ["P0", "P9", "P1", "P8", "P2", "P7", "P3", "P6", "P4", "P5"]
    assert found.fallbacks == fallbacks


# Without a service


@pytest.mark.ac("AC-026-06")
@pytest.mark.parametrize("mode", MODES)
def test_without_embedding_the_full_text_is_used(
    lab: Lab, caplog: pytest.LogCaptureFixture, mode: RetrievalMode
) -> None:
    lab.embedder.fails_at = 1

    found = lab.ask(mode)

    assert places(found) == {"P3": (1, None), "P1": (2, None)}
    assert found.fallbacks == ("no_vectors",)
    assert len(lab.reranker.calls) == (mode == "hybrid_rerank")
    lines = [line for line in caplog.messages if "no_vectors" in line]
    assert lines == ["Search fallback: no_vectors"]


def three_values(_: str) -> Any:
    return (1.0, 0.0, 0.0)


WRONG: dict[str, Any] = {
    "another dimension": three_values,
    "NaN": lambda _: direction(float("nan")),
    "zero": lambda _: direction(),
}


@pytest.mark.ac("AC-026-06")
@pytest.mark.parametrize("wrong", WRONG)
def test_vector_that_cannot_be_compared_is_a_failure(lab: Lab, wrong: str) -> None:
    lab.embedder.vector_of = WRONG[wrong]

    found = lab.ask("hybrid")

    assert ids(found) == ["P3", "P1"]
    assert found.fallbacks == ("no_vectors",)


@pytest.mark.ac("AC-026-06")
def test_too_few_vectors_are_a_failure(lab: Lab) -> None:
    class Short(ScriptedEmbedder):
        async def embed(self, texts: Any) -> Any:
            return (await super().embed(texts))[1:]

    found = lab.ask("hybrid", "glove", "red", embedder=Short(VECTOR_OF))

    assert found.fallbacks == ("no_vectors",)


@pytest.mark.ac("AC-026-06", "AC-026-08")
@pytest.mark.parametrize("mode", MODES)
@pytest.mark.parametrize("problem", ["no file", "no model", "no embedder"])
def test_without_a_usable_vector_there_is_no_request(
    lab: Lab, mode: RetrievalMode, problem: str
) -> None:
    changes: dict[str, Any] = {}
    if problem == "no file":
        lab.file.unlink()
    elif problem == "no model":
        changes["embedding_model"] = None
    else:
        changes["embedder"] = None

    found = lab.ask(mode, **changes)

    assert lab.embedder.calls == []
    assert set(ids(found)) == {"P1", "P3"}
    assert found.fallbacks == ("no_vectors",)


@pytest.mark.ac("AC-026-07")
@pytest.mark.parametrize("problem", ["failure", "no reranker", "NaN", "too few"])
def test_without_reranking_the_combined_order_stays(
    lab: Lab, caplog: pytest.LogCaptureFixture, problem: str
) -> None:
    class Short(ScriptedReranker):
        async def rerank(self, question: str, texts: Any) -> Any:
            return (await super().rerank(question, texts))[1:]

    reranker: Any = {
        "failure": ScriptedReranker(len, fails=True),
        "no reranker": None,
        "NaN": ScriptedReranker(lambda _: float("nan")),
        "too few": Short(len),
    }[problem]

    found = lab.ask("hybrid_rerank", reranker=reranker)

    assert ids(found) == ids(lab.ask("hybrid"))
    assert {item.rerank_score for item in found.candidates} == {None}
    assert found.fallbacks == ("no_reranking",)
    lines = [line for line in caplog.messages if "fallback" in line]
    assert lines == ["Search fallback: no_reranking"]


@pytest.mark.ac("AC-026-06", "AC-026-07")
def test_without_both_the_full_text_order_stays(
    lab: Lab, caplog: pytest.LogCaptureFixture
) -> None:
    lab.embedder.fails_at = 1
    lab.reranker.fails = True

    found = lab.ask("hybrid_rerank")

    assert ids(found) == ids(lab.ask("fulltext")) == ["P3", "P1"]
    assert found.fallbacks == ("no_vectors", "no_reranking")
    assert len([line for line in caplog.messages if "fallback" in line]) == 2


@pytest.mark.task("BR-51")
def test_without_a_candidate_there_is_no_reranking(lab: Lab) -> None:
    lab.file.unlink()

    found = lab.ask("hybrid_rerank", "What is it?")

    assert found == Retrieval("hybrid_rerank", (), ("no_vectors",))
    assert lab.reranker.calls == []


@pytest.mark.task("BR-51")
def test_with_vectors_a_search_always_finds_something(lab: Lab) -> None:
    found = lab.ask("hybrid", "What is it?")

    assert set(ids(found)) == {"P1", "P2", "P3", "P4"}
    assert found.fallbacks == ()


@pytest.mark.task("BR-45")
@pytest.mark.parametrize("mode", ["keyword", "fulltext"])
def test_modes_without_a_service_make_no_request(
    lab: Lab, caplog: pytest.LogCaptureFixture, mode: RetrievalMode
) -> None:
    caplog.set_level(logging.INFO)

    found = lab.ask(mode)

    assert found.fallbacks == ()
    assert (lab.embedder.calls, lab.reranker.calls) == ([], [])
    assert caplog.messages == []


# The start


@pytest.mark.ac("AC-026-08")
def test_console_gives_the_vectors_that_are_not_used(
    lab: Lab, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO)
    lab.documents[1:3] = [passage("P2", "Protect both hands."), passage("P5", "Gloves")]

    found = lab.ask("hybrid")

    assert caplog.record_tuples[0][1:] == (
        logging.WARNING,
        "Vectors: 2 of 4 passages have one, 2 stored vectors are not used",
    )
    assert places(found)["P5"][1] is None
    assert places(found)["P5"][0] is not None


@pytest.mark.ac("AC-026-08")
@pytest.mark.parametrize(
    ("problem", "unused"), [("other model", 4), ("no file", 0), ("nothing", 0)]
)
def test_console_line_of_the_start(
    lab: Lab, caplog: pytest.LogCaptureFixture, problem: str, unused: int
) -> None:
    caplog.set_level(logging.INFO)
    if problem == "no file":
        lab.file.unlink()
    model = "invented/other" if problem == "other model" else MODEL

    lab.open("hybrid", embedding_model=model)

    is_good = problem == "nothing"
    ((_, level, line),) = caplog.record_tuples
    assert level == (logging.INFO if is_good else logging.WARNING)
    assert line == (
        f"Vectors: {4 if is_good else 0} of 4 passages have one, "
        f"{unused} stored vectors are not used"
    )


@pytest.mark.ac("AC-026-08")
def test_unused_vectors_alone_give_a_warning(
    lab: Lab, caplog: pytest.LogCaptureFixture
) -> None:
    lab.documents.pop()

    lab.open("hybrid")

    assert [record[1:] for record in caplog.record_tuples] == [
        (
            logging.WARNING,
            "Vectors: 3 of 3 passages have one, 1 stored vectors are not used",
        )
    ]


@pytest.mark.task("BR-47")
def test_long_documents_have_vectors_too(tmp_path: Path) -> None:
    lab = Lab(tmp_path)
    write_library(lab.library, (entry("D-1"), "Text.\n\n## 1 Care\n\nYour hands."))
    lab.build()

    assert ids(lab.ask("vector", "glove"))[:2] == ["D-1#002", "P2"]


@pytest.mark.task("BR-45")
@pytest.mark.parametrize("mode", MODES)
def test_same_search_gives_the_same_result(
    lab: Lab, mode: RetrievalMode, tmp_path: Path
) -> None:
    other = Lab(tmp_path / "other", list(reversed(SHORT)))
    other.build()

    first, second = lab.ask(mode), other.ask(mode)

    assert first == lab.ask(mode) == second
