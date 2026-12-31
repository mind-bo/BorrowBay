"""The manifest and the splitting rule of C-13, with small invented documents."""

import datetime as dt
import json
from pathlib import Path
from typing import Any

import pytest

from borrowbay.documents.library import (
    LibraryError,
    count_words,
    library_passages,
)
from borrowbay.domain import Passage
from tests.support.library import entry, write_library

WARNING = "> **Warning:** Do not touch the drum."
HEADER = "| Drum | Speed |\n|---|---|"


def words(number: int, first: str = "w") -> str:
    """A sentence with this number of different words."""
    return " ".join([first.capitalize(), *(f"{first}{i}" for i in range(number - 1))])


def split(folder: Path, text: str, target_words: int = 220) -> list[Passage]:
    library = write_library(folder, (entry("D-1"), text))
    return [
        item.passage for item in library_passages(library, target_words=target_words)
    ]


def texts(folder: Path, text: str, target_words: int = 220) -> list[str]:
    return [passage.text for passage in split(folder, text, target_words)]


# The manifest


@pytest.mark.ac("AC-026-01", "AC-026-02")
def test_passage_has_the_data_of_its_document(tmp_path: Path) -> None:
    item = entry(
        "MAN-X",
        title="Drum manual",
        source_type="manual",
        version=3,
        effective_date="2027-01-02",
        scope=["ENV-01", "OSC-01"],
    )
    library = write_library(
        tmp_path, (item, "Intro.\n\n## 1 Use\n\n### 1.1 Start\n\nPress it.")
    )

    first, second = library_passages(library)

    assert second.passage == Passage(
        passage_id="MAN-X#002",
        document_id="MAN-X",
        source_type="manual",
        title="Drum manual",
        section="1.1 Start",
        version="3",
        scope=("ENV-01", "OSC-01"),
        effective_date=dt.date(2027, 1, 2),
        text="Press it.",
    )
    assert second.indexed_text == (
        "Drum manual\n1 Use > 1.1 Start\n"
        "ENV-01 Environmental chamber, OSC-01 Oscilloscope\nPress it."
    )
    assert (first.passage.passage_id, first.passage.section) == ("MAN-X#001", "")
    assert first.indexed_text.endswith("Oscilloscope\nIntro.")


@pytest.mark.ac("AC-026-02")
def test_document_for_the_lab_names_no_instrument(tmp_path: Path) -> None:
    library = write_library(tmp_path, (entry("D-1"), "## 1 Use\n\nPress it."))

    (item,) = library_passages(library)

    assert item.passage.scope == ("lab",)
    assert item.indexed_text == "Rules of D-1\n1 Use\nPress it."


@pytest.mark.ac("AC-026-01")
@pytest.mark.task("BR-16", "BR-47")
def test_only_approved_and_current_documents_are_split(tmp_path: Path) -> None:
    library = write_library(
        tmp_path,
        (entry("D-1"), "Current."),
        (entry("D-2", approved=False), "Not approved. <b>Broken form</b>"),
        (entry("D-3", status="superseded"), "Old."),
        (entry("D-4", replaces="D-3"), "New."),
        (entry("N-5", approved=False, source_type="member_note"), "A note."),
    )

    found = [(p.passage.document_id, p.passage.text) for p in library_passages(library)]

    assert found == [("D-1", "Current."), ("D-4", "New.")]


@pytest.mark.ac("AC-026-01")
def test_draft_of_a_new_version_does_not_replace_the_current_one(
    tmp_path: Path,
) -> None:
    draft = entry("D-2", approved=False, replaces="D-1")
    library = write_library(tmp_path, (entry("D-1"), "Current."), (draft, "Draft."))

    assert [p.passage.text for p in library_passages(library)] == ["Current."]


@pytest.mark.task("BR-47")
@pytest.mark.parametrize(
    "changes",
    [
        {"source_type": "leaflet"},
        {"status": "draft"},
        {"approved": "yes"},
        {"approved": 1},
        {"version": None},
        {"version": 0},
        {"version": True},
        {"version": ""},
        {"effective_date": "soon"},
        {"effective_date": 7},
        {"scope": "shop"},
        {"scope": []},
        {"scope": ["ANV-01"]},
        {"scope": ["OSC-01", "lab"]},
        {"scope": [[]]},
        {"scope": [{}]},
        {"scope": {"OSC-01": 1}},
        {"title": "\ud800"},
        {"replaces": []},
        {"title": ""},
        {"title": "Two\nlines"},
        {"document_id": "D 1"},
        {"document_id": "D#1"},
        {"file": "../D-1.md"},
        {"file": "absent.md"},
        {"replaces": "D-9"},
        {"replaces": "D-0"},
        {"colour": "red"},
    ],
)
def test_wrong_entry_is_refused_with_its_name(
    tmp_path: Path, changes: dict[str, Any]
) -> None:
    library = write_library(tmp_path, (entry("D-0"), "Fine."), (entry("D-1"), "Text."))
    wrong = entry("D-1") | changes
    content = {"documents": [entry("D-0"), wrong]}
    (library / "manifest.json").write_text(json.dumps(content))

    with pytest.raises(LibraryError, match=str(wrong["document_id"])):
        library_passages(library)


@pytest.mark.task("BR-47")
@pytest.mark.parametrize("field", list(entry("D-1")))
def test_entry_without_a_field_is_refused(tmp_path: Path, field: str) -> None:
    library = write_library(tmp_path, (entry("D-1"), "Text."))
    item = {name: value for name, value in entry("D-1").items() if name != field}
    (library / "manifest.json").write_text(json.dumps({"documents": [item]}))

    with pytest.raises(LibraryError, match=field if field == "document_id" else "D-1"):
        library_passages(library)


@pytest.mark.task("BR-47")
@pytest.mark.parametrize(
    "versions",
    [
        # Current, superseded, current: each one replaces the one before it.
        [
            ("D-1", "current", None),
            ("D-2", "superseded", "D-1"),
            ("D-3", "current", "D-2"),
        ],
        # Two current documents replace the same one.
        [
            ("D-1", "superseded", None),
            ("D-2", "current", "D-1"),
            ("D-3", "current", "D-1"),
        ],
        # The versions replace each other.
        [("D-3", "current", "D-2"), ("D-2", "superseded", "D-3")],
        [("D-3", "current", "D-3")],
    ],
)
def test_second_current_version_is_refused(
    tmp_path: Path, versions: list[tuple[str, str, str | None]]
) -> None:
    documents = [
        (entry(name, status=status, replaces=replaces), "Text.")
        for name, status, replaces in versions
    ]

    with pytest.raises(LibraryError, match="D-3"):
        library_passages(write_library(tmp_path, *documents))


@pytest.mark.task("BR-47")
def test_last_of_three_versions_is_used(tmp_path: Path) -> None:
    library = write_library(
        tmp_path,
        (entry("D-1", status="superseded"), "One."),
        (entry("D-2", status="superseded", replaces="D-1"), "Two."),
        (entry("D-3", replaces="D-2"), "Three."),
        (entry("D-4", approved=False, replaces="D-3"), "Draft."),
    )

    assert [item.passage.text for item in library_passages(library)] == ["Three."]


@pytest.mark.task("BR-47")
def test_id_that_is_used_twice_is_refused(tmp_path: Path) -> None:
    old = entry("D-1", status="superseded")
    library = write_library(tmp_path, (entry("D-1"), "One."), (old, "Two."))

    with pytest.raises(LibraryError, match=r"D-1.*twice"):
        library_passages(library)


@pytest.mark.task("BR-47")
@pytest.mark.parametrize(
    "content",
    [None, "", "{", "[]", "{}", '{"documents": 1}', "[" * 200_000, "9" * 5_000],
    ids=range(8),
)
def test_library_without_a_readable_manifest_is_refused(
    tmp_path: Path, content: str | None
) -> None:
    if content is not None:
        (tmp_path / "manifest.json").write_text(content)

    with pytest.raises(LibraryError, match=r"manifest\.json"):
        library_passages(tmp_path)


@pytest.mark.task("BR-47")
def test_library_without_documents_is_empty(tmp_path: Path) -> None:
    assert library_passages(write_library(tmp_path)) == ()


# The form and the sizes of a document


@pytest.mark.task("BR-47")
@pytest.mark.parametrize(
    "text",
    [
        "# Title\n\n# Second title\n\nText.",
        "# Title\n\n#### 1.1.1 Too deep\n\nText.",
        "# Title\n\nOne.\n## 1 Use\n\nTwo.",
        "# Title\n\nOne.\n## 1 Use\nTwo.",
        "# Title\n\n1. One.\n   ### 1.1 Use\n\nTwo.",
        "# Title\n\n  ## 1 Use\n\nTwo.",
        "# Title\n\n> **Warning:** One.\n## 1 Use\n\nTwo.",
        "# Title\n\n## 1 Use\nTwo.",
        "# Title\n## 1 Use\n\nTwo.",
        "# Title\n\nPress <b>it</b>.",
        "# Title\n\n<!-- hidden -->",
        "# Title\n\n![Drum](drum.png)",
        "# Title\n\n> A quote.",
        "# Title\n\n| Drum | Speed |\n| 1 | 2 |",
        "# Title\n\n| Drum | Speed |\n|---|---|",
        "# Title\n\n| Drum | Speed |\n|---|---|\nText.",
        "# Title\n\n```\ncode\n```",
        "# \n\nText.",
        f"# Title\n\n> **Warning:** {words(60)}",
        "\n\n".join(
            ["# Title", *[f"> **Warning:** {words(58)}"] * 3, f"1. {words(199)}"]
        ),
        f"# Title\n\n{words(61)}.",
        f"# Title\n\n1. {words(200)}",
        f"# Title\n\n{HEADER}\n| {words(41)} | {words(40)} |",
        f"# Title\n\n| {words(21)} | {words(20)} |\n|---|---|\n| 1 | 2 |",
    ],
)
def test_document_with_another_form_or_size_is_refused(
    tmp_path: Path, text: str
) -> None:
    library = write_library(tmp_path, (entry("D-0"), "Fine."), (entry("D-1"), text))

    with pytest.raises(LibraryError, match="D-1"):
        library_passages(library)


@pytest.mark.task("BR-47")
@pytest.mark.parametrize(
    "content", [b"Text without a title.", b"", b"# Title\n\ncaf\xe9"]
)
def test_file_that_is_no_document_is_refused(tmp_path: Path, content: bytes) -> None:
    library = write_library(tmp_path, (entry("D-1"), "Text."))
    (library / "D-1.md").write_bytes(content)

    with pytest.raises(LibraryError, match="D-1"):
        library_passages(library)


@pytest.mark.ac("AC-026-02")
def test_largest_permitted_parts_fit_together(tmp_path: Path) -> None:
    warning = f"> **Warning:** {words(58)}"
    header = f"| {words(20)} | {words(20)} |\n|---|---|"
    row = f"| {words(40)} | {words(40)} |"
    text = "\n\n".join(
        [warning, f"1. {words(199)}", warning, f"{header}\n{row}\n{row}\n{row}"]
    )

    parts = texts(tmp_path, text)

    assert max(count_words(part) for part in parts) <= 320
    assert parts[0] == f"{warning}\n\n1. {words(199)}"


# Words


@pytest.mark.ac("AC-026-02")
@pytest.mark.parametrize(
    ("text", "number"),
    [
        ("Set 3.5 V, then\nwait - now.", 7),
        ("| Drum | Speed |\n|---|:--:|\n|A|2 mm|", 5),
        ("> **Warning:** Stop.", 3),
        ("1. Press **it**.", 3),
        ("", 0),
    ],
)
def test_words_are_counted_without_the_lines_of_a_table(text: str, number: int) -> None:
    assert count_words(text) == number


# Splitting


@pytest.mark.ac("AC-026-02")
def test_passage_never_crosses_a_heading(tmp_path: Path) -> None:
    text = "Intro.\n\n## 1 A\n\nOne.\n\n### 1.1 B\n\nTwo.\n\nThree.\n\n## 2 C\n\nFour."

    found = [(p.section, p.text) for p in split(tmp_path, text)]

    assert found == [
        ("", "Intro."),
        ("1 A", "One."),
        ("1.1 B", "Two.\n\nThree."),
        ("2 C", "Four."),
    ]


@pytest.mark.ac("AC-026-02")
def test_path_forgets_the_section_that_ended(tmp_path: Path) -> None:
    library = write_library(
        tmp_path, (entry("D-1"), "## 1 A\n\n### 1.1 B\n\nOne.\n\n## 2 C\n\nTwo.")
    )

    paths = [item.indexed_text.split("\n")[1] for item in library_passages(library)]

    assert paths == ["1 A > 1.1 B", "2 C"]


@pytest.mark.ac("AC-026-02")
def test_paragraphs_are_joined_up_to_the_target(tmp_path: Path) -> None:
    one, two, three = (words(4, name) + "." for name in "abc")

    assert texts(tmp_path, f"{one}\n\n{two}\n\n{three}", 8) == [
        f"{one}\n\n{two}",
        three,
    ]
    assert texts(tmp_path, f"{one}\n\n{two}\n\n{three}", 7) == [one, two, three]


@pytest.mark.ac("AC-026-02")
def test_long_paragraph_is_split_at_sentences(tmp_path: Path) -> None:
    one, two, three = (words(4, name) for name in "abc")

    assert texts(tmp_path, f"{one}. {two}? {three}!", 8) == [
        f"{one}. {two}?",
        f"{three}!",
    ]


@pytest.mark.ac("AC-026-02")
def test_full_stop_inside_a_sentence_does_not_split_it(tmp_path: Path) -> None:
    text = "Set 3.5 V at no. 4 now. Then wait."

    assert texts(tmp_path, text, 7) == ["Set 3.5 V at no. 4 now.", "Then wait."]


@pytest.mark.ac("AC-026-02")
def test_list_is_split_between_items_and_keeps_its_numbers(tmp_path: Path) -> None:
    text = "Do this:\n\n1. Open it.\n2. Close it.\n3. Lock it.\n\n- Red\n- Blue"

    assert texts(tmp_path, text, 8) == [
        "Do this:\n\n1. Open it.\n2. Close it.",
        "3. Lock it.\n\n- Red\n- Blue",
    ]


@pytest.mark.ac("AC-026-02")
def test_line_that_continues_an_item_stays_with_it(tmp_path: Path) -> None:
    text = "1. Open it\n   slowly.\n2. Close it."

    assert texts(tmp_path, text, 4) == ["1. Open it\n   slowly.", "2. Close it."]


@pytest.mark.ac("AC-026-02")
def test_each_part_of_a_table_has_the_header_row(tmp_path: Path) -> None:
    text = f"Speeds:\n\n{HEADER}\n| A | 1 |\n| B | 2 |\n| C | 3 |"

    assert texts(tmp_path, text, 7) == [
        f"Speeds:\n\n{HEADER}\n| A | 1 |\n| B | 2 |",
        f"{HEADER}\n| C | 3 |",
    ]


@pytest.mark.ac("AC-026-02")
def test_large_part_is_a_passage_above_the_target(tmp_path: Path) -> None:
    item = f"1. {words(99)}"

    assert texts(tmp_path, f"Do this:\n\n{item}\n2. Stop.", 20) == [
        "Do this:",
        item,
        "2. Stop.",
    ]


# A warning and its step


@pytest.mark.ac("AC-026-02")
@pytest.mark.parametrize(
    "step",
    [
        f"{words(8)}. {words(8)}.",
        "1. Open the drum.\n2. Clean the drum.\n3. Close the drum.",
        f"{HEADER}\n| A | 1 |\n| B | 2 |\n| C | 3 |",
    ],
)
def test_warning_stays_with_the_whole_step_above_the_target(
    tmp_path: Path, step: str
) -> None:
    assert texts(tmp_path, f"Before.\n\n{WARNING}\n\n{step}\n\nAfter.", 12) == [
        "Before.",
        f"{WARNING}\n\n{step}",
        "After.",
    ]


@pytest.mark.ac("AC-026-02")
def test_warning_is_repeated_with_each_part_of_a_long_step(tmp_path: Path) -> None:
    sentences = [f"{words(50, name)}." for name in "abcdefg"]

    parts = texts(tmp_path, f"{WARNING}\n\n{' '.join(sentences)}")

    assert parts == [
        f"{WARNING}\n\n{' '.join(sentences[:4])}",
        f"{WARNING}\n\n{' '.join(sentences[4:])}",
    ]


@pytest.mark.ac("AC-026-02")
def test_warning_and_header_are_repeated_with_each_part_of_a_table(
    tmp_path: Path,
) -> None:
    rows = [f"| {words(36, name)} | {words(36, name)} |" for name in "abcde"]

    parts = texts(tmp_path, "\n".join([f"{WARNING}\n\n{HEADER}", *rows]))

    assert parts == [
        "\n".join([f"{WARNING}\n\n{HEADER}", *rows[start : start + 2]])
        for start in (0, 2, 4)
    ]


@pytest.mark.ac("AC-026-02")
def test_two_warnings_stay_with_the_step(tmp_path: Path) -> None:
    text = f"Before.\n\n{WARNING}\n\n{WARNING}\n\nOpen the drum."

    assert texts(tmp_path, text, 16) == [
        "Before.",
        f"{WARNING}\n\n{WARNING}\n\nOpen the drum.",
    ]


@pytest.mark.ac("AC-026-02")
@pytest.mark.parametrize("target_words", [120, 220, 320])
@pytest.mark.parametrize("number", [1, 2, 3, 4])
@pytest.mark.parametrize("size", [60, 120, 180, 240, 300, 360])
@pytest.mark.parametrize("first", ["", "1. "])
def test_long_warnings_leave_room_for_the_step(
    tmp_path: Path, target_words: int, number: int, size: int, first: str
) -> None:
    warnings = "\n\n".join(
        f"> **Warning:** {words(58, f'z{i}')}" for i in range(number)
    )
    size = min(size, 180) if first else size  # an item has at most 200 words
    sentences = [f"{words(30, f's{i}')}." for i in range(size // 30)]
    step = first + " ".join(sentences)

    parts = texts(tmp_path, f"{warnings}\n\n{step}", target_words)

    assert max(count_words(part) for part in parts) <= 320
    assert all(part.startswith(f"{warnings}\n\n") for part in parts)
    assert " ".join(part.removeprefix(f"{warnings}\n\n") for part in parts) == step
    if count_words(f"{warnings} {step}") <= 320:
        assert len(parts) == 1


@pytest.mark.ac("AC-026-02")
def test_long_item_after_warnings_leaves_the_other_items_whole(tmp_path: Path) -> None:
    warnings = "\n\n".join([f"> **Warning:** {words(58)}"] * 3)
    one, two, three, four = (f"{words(34, name)}." for name in "abcd")
    three += f" {words(33, 'e')}."

    parts = texts(
        tmp_path, f"{warnings}\n\n1. {one} {two} {three} {four}\n2. Stop. Wait."
    )

    assert parts == [
        f"{warnings}\n\n1. {one} {two} {three}",
        f"{warnings}\n\n{four}\n2. Stop. Wait.",
    ]


@pytest.mark.ac("AC-026-02")
def test_warning_at_the_end_of_a_section_is_kept(tmp_path: Path) -> None:
    text = f"## 1 A\n\nBefore.\n\n{WARNING}\n\n## 2 B\n\nAfter."

    assert texts(tmp_path, text) == [f"Before.\n\n{WARNING}", "After."]


# Same library, same passages


@pytest.mark.ac("AC-026-03")
def test_change_in_one_document_changes_only_its_passages(tmp_path: Path) -> None:
    def build(text: str) -> dict[str, Passage]:
        library = write_library(
            tmp_path, (entry("D-1"), "One."), (entry("D-2"), text), (entry("D-3"), "3.")
        )
        items = library_passages(library)
        return {item.passage.passage_id: item.passage for item in items}

    before = build("Two.")
    again = build("Two.")
    after = build("## 1 New\n\nTwo.\n\n## 2 More\n\nOf it.")

    assert again == before
    changed = {name for name in before | after if before.get(name) != after.get(name)}
    assert changed == {"D-2#001", "D-2#002"}


@pytest.mark.ac("AC-026-03")
def test_line_ends_of_windows_change_nothing(tmp_path: Path) -> None:
    library = write_library(tmp_path, (entry("D-1"), f"{HEADER}\n| A | 1 |\n\nEnd."))
    before = library_passages(library)
    file = library / "D-1.md"
    file.write_bytes(file.read_bytes().replace(b"\n", b"\r\n"))

    assert library_passages(library) == before


@pytest.mark.task("BR-47")
@pytest.mark.parametrize("target_words", [0, 321])
def test_target_size_has_limits(tmp_path: Path, target_words: int) -> None:
    with pytest.raises(ValueError, match="target_words"):
        library_passages(write_library(tmp_path), target_words=target_words)
