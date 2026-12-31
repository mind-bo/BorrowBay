"""The search in the library with its modes (C-14), without a turn."""

import asyncio
import time
from collections.abc import Callable
from pathlib import Path

import pytest

from borrowbay.documents.library import LibraryError
from borrowbay.documents.retrieval import (
    MAX_SENT,
    LibrarySearch,
    Retrieval,
    RetrievalMode,
)
from borrowbay.documents.store import approved_documents
from borrowbay.settings import LIBRARY
from tests.support.library import entry, passage, write_library

MANUAL = (
    entry("MAN-X", title="Drum manual", source_type="manual", scope=["ENV-01"]),
    "Oil.\n\n## 1 Use\n\nThe drum turns.\n\n## 2 Care\n\nOil the drum with K-7.",
)


def ask(search: LibrarySearch, text: str) -> Retrieval:
    return asyncio.run(search.search([text], text))


def ids(found: Retrieval, *, sent_only: bool = False) -> list[str]:
    return [
        item.passage.passage_id
        for item in found.candidates
        if item.sent or not sent_only
    ]


@pytest.fixture
def small(tmp_path: Path) -> Callable[..., LibrarySearch]:
    def build(mode: RetrievalMode = "fulltext") -> LibrarySearch:
        return LibrarySearch(
            [passage("P1", "Wear gloves.")],
            write_library(tmp_path / "library", MANUAL),
            tmp_path / "index.db",
            mode,
        )

    return build


@pytest.fixture(scope="module")
def real(real_index: Path) -> LibrarySearch:
    return LibrarySearch(approved_documents(), LIBRARY, real_index, "fulltext")


# Full text


@pytest.mark.ac("AC-026-02")
def test_passages_are_the_short_documents_and_the_library(
    small: Callable[..., LibrarySearch],
) -> None:
    found = [(item.passage_id, item.text) for item in small().passages()]

    assert found == [
        ("P1", "Wear gloves."),
        ("MAN-X#001", "Oil."),
        ("MAN-X#002", "The drum turns."),
        ("MAN-X#003", "Oil the drum with K-7."),
    ]


@pytest.mark.ac("AC-026-04")
def test_candidates_have_their_rank(small: Callable[..., LibrarySearch]) -> None:
    found = ask(small(), "How do I oil the drum with K-7?")

    assert ids(found)[0] == "MAN-X#003"
    assert set(ids(found)) == {"MAN-X#001", "MAN-X#002", "MAN-X#003"}
    assert [item.fulltext_rank for item in found.candidates] == [1, 2, 3]
    assert {
        (item.vector_rank, item.rerank_score, item.sent) for item in found.candidates
    } == {(None, None, True)}
    assert found.fallbacks == ()


@pytest.mark.ac("AC-026-04")
@pytest.mark.parametrize("text", ["K-7", "a chamber", "env-01", "care", "gloves"])
def test_heading_and_instrument_are_found_too(
    small: Callable[..., LibrarySearch], text: str
) -> None:
    assert ids(ask(small(), text))


@pytest.mark.task("BR-24")
def test_question_without_a_term_finds_nothing(
    small: Callable[..., LibrarySearch],
) -> None:
    assert ask(small(), "What is it?") == Retrieval("fulltext", (), ())


@pytest.mark.ac("AC-001-14")
@pytest.mark.task("BR-45")
def test_only_the_first_eight_are_sent(tmp_path: Path) -> None:
    documents = [passage(f"P{number}", "gloves") for number in range(10, 50)]
    search = LibrarySearch(
        documents, write_library(tmp_path / "library"), tmp_path / "i.db", "fulltext"
    )

    found = ask(search, "gloves")

    assert ids(found) == [f"P{number}" for number in range(10, 40)]
    assert ids(found, sent_only=True) == [f"P{number}" for number in range(10, 18)]
    assert MAX_SENT == 8


@pytest.mark.task("BR-47")
def test_target_size_changes_the_passages(tmp_path: Path) -> None:
    document = (entry("D-1"), "One two three.\n\nFour five six.")
    library = write_library(tmp_path / "library", document)

    def number(target_words: int) -> int:
        index = tmp_path / "index.db"
        search = LibrarySearch(
            [], library, index, "fulltext", target_words=target_words
        )
        return len(search.passages())

    assert (number(6), number(5)) == (1, 2)


# Keyword search, for the comparison


@pytest.mark.task("BR-45")
def test_keyword_mode_searches_whole_documents(
    small: Callable[..., LibrarySearch], tmp_path: Path
) -> None:
    search = small("keyword")

    whole = search.passages()[1]
    found = ask(search, "How do I oil the drum?")

    assert (whole.passage_id, whole.section, whole.version) == ("MAN-X", "", "1")
    assert whole.text == f"# Drum manual\n\n{MANUAL[1]}"
    assert ids(found, sent_only=True) == ["MAN-X"]
    assert found.candidates[0].fulltext_rank is None
    assert not (tmp_path / "index.db").exists()


@pytest.mark.task("BR-45")
def test_keyword_mode_gives_four_documents(tmp_path: Path) -> None:
    documents = [passage(f"P{number}", "gloves") for number in range(1, 7)]
    search = LibrarySearch(
        documents, write_library(tmp_path / "library"), tmp_path / "i.db", "keyword"
    )

    assert ids(ask(search, "gloves")) == ["P1", "P2", "P3", "P4"]


# What is wrong


@pytest.mark.task("BR-47")
@pytest.mark.parametrize("mode", ["fulltext", "keyword"])
def test_wrong_library_makes_no_search_and_no_file(
    tmp_path: Path, mode: RetrievalMode
) -> None:
    library = write_library(
        tmp_path / "library", (entry("D-1", scope=["ANV-01"]), "Text.")
    )

    with pytest.raises(LibraryError, match="D-1"):
        LibrarySearch([], library, tmp_path / "index.db", mode)

    assert not (tmp_path / "index.db").exists()


@pytest.mark.task("BR-47")
def test_id_of_a_short_document_cannot_come_again(tmp_path: Path) -> None:
    library = write_library(tmp_path / "library", (entry("P1"), "Other rules."))

    with pytest.raises(LibraryError, match="P1"):
        LibrarySearch([passage("P1", "Rule.")], library, tmp_path / "i.db", "fulltext")


# The product library


@pytest.mark.ac("AC-026-04")
@pytest.mark.parametrize(
    ("question", "exact"),
    [
        ("What is the output limit of PSU-01?", "PSU-01"),
        ("Which fuse is F-07?", "F-07"),
        ("Is 0.95 the right emissivity?", "0.95"),
        ("How long do I wait after -20 °C?", "20"),
        ("How do I set 868.3MHZ?", "868.3MHZ"),
    ],
)
def test_exact_text_is_in_a_passage_that_is_sent(
    real: LibrarySearch, question: str, exact: str
) -> None:
    found = ask(real, question)

    sent = [item.passage.text for item in found.candidates if item.sent]
    assert len(sent) == MAX_SENT
    assert any(exact in text for text in sent)


@pytest.mark.ac("AC-026-01")
@pytest.mark.parametrize(
    "question",
    [
        "Is 3 cm to the chamber wall enough, and how long do I wait after a cold run?",
        "Is once a month enough for the probe compensation?",
        "I kept the thermal camera overnight and nobody minded. May I?",
        "What is the warm-up time of the thermal camera?",
        "How often must I clean the RF connectors?",
    ],
)
def test_no_note_and_no_old_version_is_found(
    real: LibrarySearch, question: str
) -> None:
    found = ask(real, question)

    documents = {item.passage.document_id for item in found.candidates}
    assert documents
    assert not {name for name in documents if name.endswith("-V1") or name[0] == "N"}


@pytest.mark.task("BR-45")
def test_same_question_gives_the_same_list(real: LibrarySearch, tmp_path: Path) -> None:
    question = "How do I connect a probe to a live circuit?"
    other = LibrarySearch(
        approved_documents(), LIBRARY, tmp_path / "index.db", "fulltext"
    )

    assert ask(real, question) == ask(real, question) == ask(other, question)


@pytest.mark.task("BR-45")
def test_search_is_fast(real: LibrarySearch) -> None:
    question = "Which limit of voltage, current and temperature applies? " * 30
    ask(real, question)

    start = time.perf_counter()
    for _ in range(5):
        ask(real, question)

    assert (time.perf_counter() - start) / 5 < 0.05
