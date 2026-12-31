"""The passages of the real library."""

import json
import re

import pytest

from borrowbay.documents.library import (
    MAX_WORDS,
    IndexedPassage,
    count_words,
    current_documents,
    with_heading,
)
from borrowbay.documents.store import approved_documents
from borrowbay.documents.vectors import FILE_NAME, VectorIndex, read_vectors
from borrowbay.settings import LIBRARY, Settings

OUTSIDE = {"P6-V1", "MAN-CAM-01-V1", "SOP-04-V1", "SOP-06-V1", "N1", "N2", "N3"}
# Sentences that only a note or an old version has.
FOREIGN = [
    "tricks for everybody who has only one session",
    "I compensate my probe once a month",
]


@pytest.mark.ac("AC-026-01", "AC-026-02")
def test_figures_of_the_library(real_passages: tuple[IndexedPassage, ...]) -> None:
    sizes = [count_words(item.passage.text) for item in real_passages]
    documents = {item.passage.document_id for item in real_passages}

    assert (len(documents), len(sizes), sum(sizes)) == (31, 1808, 186_898)
    assert documents == {entry.document_id for entry in current_documents(LIBRARY)}
    assert 0 < min(sizes) <= max(sizes) <= MAX_WORDS
    assert len({item.passage.passage_id for item in real_passages}) == len(sizes)


@pytest.mark.ac("AC-026-01")
def test_no_old_document_and_no_note(real_passages: tuple[IndexedPassage, ...]) -> None:
    manifest = json.loads((LIBRARY / "manifest.json").read_text(encoding="utf-8"))
    ids = {entry["document_id"] for entry in manifest["documents"]}

    assert OUTSIDE - ids == {"N1"}
    assert not OUTSIDE & {item.passage.document_id for item in real_passages}
    everything = "\n".join(item.indexed_text for item in real_passages)
    for sentence in FOREIGN:
        files = [path for path in LIBRARY.glob("*.md") if sentence in path.read_text()]
        assert len(files) == 1
        assert sentence not in everything


@pytest.mark.ac("AC-026-02")
def test_passages_have_each_word_of_the_documents_in_order(
    real_passages: tuple[IndexedPassage, ...],
) -> None:
    """Only a table header and a warning can come again."""
    for entry in current_documents(LIBRARY):
        lines = (LIBRARY / entry.file).read_text(encoding="utf-8").splitlines()
        text = [line for line in lines if line and not line.startswith("#")]
        parts = [
            item.passage.text
            for item in real_passages
            if item.passage.document_id == entry.document_id
        ]
        shown = [line for part in parts for line in part.splitlines() if line]
        rest = iter(shown)
        for line in text:
            assert line in rest, f"{entry.document_id}: {line}"  # moves on in `rest`
        assert set(shown) == set(text)
        headings = {re.sub("^#+ ", "", line) for line in lines if line[:2] == "##"}
        sections = {
            item.passage.section
            for item in real_passages
            if item.passage.document_id == entry.document_id
        }
        assert sections - {""} <= headings


@pytest.mark.task("ENB-15")
def test_each_passage_has_a_vector_of_the_default_model(
    real_passages: tuple[IndexedPassage, ...],
) -> None:
    passages = [*map(with_heading, approved_documents()), *real_passages]
    defaults = Settings()
    stored = read_vectors(LIBRARY / FILE_NAME)

    index = VectorIndex(passages, stored, defaults.embedding_model)

    assert (index.usable, index.unused, stored.provider) == (
        len(passages),
        0,
        defaults.embedding_provider,
    ), "The vectors are old. Run `uv run borrowbay build-vectors`"
