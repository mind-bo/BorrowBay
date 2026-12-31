"""The full-text index in its file (C-13, C-14 point 2)."""

import sqlite3
import subprocess
import sys
import threading
from collections.abc import Callable, Sequence
from contextlib import closing
from pathlib import Path
from typing import Any

import pytest

from borrowbay.documents import index as index_module
from borrowbay.documents.index import MAX_FOUND, LibraryIndex
from borrowbay.documents.library import IndexedPassage, with_heading
from tests.support.library import passage

ROOT = Path(__file__).parents[2]


def indexed(**texts: str) -> list[IndexedPassage]:
    return [with_heading(passage(name, text)) for name, text in texts.items()]


@pytest.fixture
def path(tmp_path: Path) -> Path:
    return tmp_path / "index.db"


def found(path: Path, message: str, **texts: str) -> list[str]:
    return LibraryIndex(path, indexed(**texts)).search(message)


# Finding


@pytest.mark.ac("AC-026-04")
@pytest.mark.parametrize(
    ("message", "text"),
    [
        ("What is CAM-01?", "The body of CAM-01 is black."),
        ("is cam-01 black", "The body of CAM-01 is black."),
        ("Which part is K-4471-B?", "Order part K-4471-B."),
        ("Is 3.5 V enough?", "Use 3.5 V."),
        ("at 2.25GHz?", "Set 2.25GHz first."),
        ("the setting `CH1:VOLT`", "`CH1:VOLT 12.000` sets the voltage."),
        ("Is 50Ω fine?", "Use 50Ω."),
        ("café", "The CAFÉ is closed."),
        ("cafe", "The café is closed."),
        (
            "\u043a\u0430\u0431\u0435\u043b\u044c?",
            "\u041a\u0430\u0431\u0435\u043b\u044c.",
        ),
        ("connecting", "Connect it."),
        ("Rules of D1", "Nothing else."),
    ],
)
def test_word_or_value_is_found(path: Path, message: str, text: str) -> None:
    assert found(path, message, D1=text, D2="Quite another matter.")[0] == "D1"


@pytest.mark.ac("AC-026-04")
@pytest.mark.parametrize(
    ("message", "text"),
    [
        ("CAM-01", "The cam has 01 teeth."),
        ("3.5", "Take 3 or 5."),
        ("3.5", "Use 5.3 V."),
        ("K-4471-B", "K-4471 has B on it."),
    ],
)
def test_id_or_value_is_one_phrase(path: Path, message: str, text: str) -> None:
    assert found(path, message, D1=text) == []


@pytest.mark.task("BR-45")
@pytest.mark.parametrize("message", ["", "?!", "What is it?"])
def test_message_without_a_term_finds_nothing(path: Path, message: str) -> None:
    assert found(path, message, D1="What is it? It is for you.") == []


@pytest.mark.task("BR-45")
def test_stop_word_counts_nothing(path: Path) -> None:
    assert found(path, "What about gloves?", D1="What is what?", D2="Gloves") == ["D2"]


HOSTILE = [
    'drum" OR "gloves',
    "drum NEAR gloves",
    "NEAR(drum gloves, 5)",
    "drum* AND NOT gloves",
    "^drum",
    "indexed_text: drum",
    "passage_id:D9 drum",
    "-drum",
    "{drum gloves}: drum",
    "drum + (gloves",
    "'; DROP TABLE passage; -- drum",
    "drum \\ % _ \x00 \x07",
    "\U0001f941 drum \u200d \u0301 \u0663\u066b\u0665 鼓 ढोल \u00bd \u00b2 \u2167",
    "drum " * 400,
    " ".join(f"w{number}" for number in range(330)) + " drum",
    '"' * 1995 + " drum",
]


@pytest.mark.task("NFR-06", "BR-45")
@pytest.mark.parametrize("message", HOSTILE)
def test_text_of_a_member_is_no_syntax(path: Path, message: str) -> None:
    index = LibraryIndex(path, indexed(D1="A drum.", D2="Nothing here."))

    assert index.search(message) == ["D1"]
    assert index.search("drum") == ["D1"]


@pytest.mark.task("NFR-06")
@pytest.mark.parametrize(
    "message", ["\x00", "\u0663\u066b\u0665", "\u00bd", "\u00b2", "\u0301", "ढोल", "_"]
)
def test_unusual_message_alone_gives_no_error(path: Path, message: str) -> None:
    assert found(path, message, D1="A drum.") == []


@pytest.mark.task("BR-45")
def test_repeated_term_counts_one_time(path: Path) -> None:
    texts = {f"D{number}": "gloves" for number in range(1, 4)}
    texts |= {"D4": "boots"} | {f"X{number}": "nothing" for number in range(9)}

    assert found(path, "Gloves gloves GLOVES " * 9 + "boots", **texts)[0] == "D4"


@pytest.mark.task("BR-45")
def test_equal_scores_are_in_the_order_of_the_ids(path: Path) -> None:
    texts = {f"D{number:02}": "Gloves" for number in (3, 40, 12, 1)}

    assert found(path, "gloves", **texts) == ["D01", "D03", "D12", "D40"]


@pytest.mark.task("BR-45")
def test_best_passage_is_first(path: Path) -> None:
    texts = {
        "D1": "gloves " + "and much more " * 20,
        "D2": "gloves",
        "D3": "boots, gloves",
        **{f"X{number}": "gloves of another kind" for number in range(5)},
    }

    result = found(path, "gloves and boots", **texts)

    assert (result[0], result[-1]) == ("D3", "D1")


@pytest.mark.task("BR-45")
def test_at_most_thirty_are_found(path: Path) -> None:
    texts = {f"D{number:02}": "Gloves" for number in range(35)}

    assert found(path, "gloves", **texts) == sorted(texts)[:MAX_FOUND]
    assert MAX_FOUND == 30


# The file


def contents(path: Path) -> list[tuple[str, str]]:
    with closing(sqlite3.connect(path)) as connection:
        return connection.execute(
            "SELECT passage_id, indexed_text FROM passage ORDER BY rowid"
        ).fetchall()


def mark(path: Path) -> tuple[int, int]:
    """Changes if the file is replaced or written."""
    status = path.stat()
    return status.st_ino, status.st_mtime_ns


@pytest.mark.ac("AC-026-01", "AC-026-03")
def test_index_is_built_one_time(path: Path) -> None:
    passages = indexed(D1="A drum.", D2="A glove.")
    LibraryIndex(path, passages)
    before = mark(path)

    again = LibraryIndex(path, passages)

    assert mark(path) == before
    assert again.search("drum") == ["D1"]
    assert contents(path) == [
        (item.passage.passage_id, item.indexed_text) for item in passages
    ]


@pytest.mark.ac("AC-026-03")
@pytest.mark.parametrize(
    "changed",
    [
        indexed(D1="A drum.", D2="A boot."),
        indexed(D1="A drum."),
        indexed(D2="A glove.", D1="A drum."),
        indexed(D1="A drum.", D3="A glove."),
        [],
    ],
)
def test_index_is_built_again_after_a_change(
    path: Path, changed: Sequence[IndexedPassage]
) -> None:
    LibraryIndex(path, indexed(D1="A drum.", D2="A glove."))
    before = mark(path)

    index = LibraryIndex(path, changed)

    assert mark(path) != before
    expected = [item.passage.passage_id for item in changed]
    assert [name for name, _ in contents(path)] == expected
    assert index.search("glove") == [
        item.passage.passage_id for item in changed if "glove" in item.indexed_text
    ]


@pytest.mark.task("BR-47")
def test_index_is_built_again_after_a_change_of_its_rule(
    path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    LibraryIndex(path, indexed(D1="Connecting."))
    monkeypatch.setattr(index_module, "TOKENIZER", "unicode61")

    assert LibraryIndex(path, indexed(D1="Connecting.")).search("connect") == []


def damage_middle(path: Path) -> None:
    content = bytearray(path.read_bytes())
    content[4096 * 2 :] = b"\xff" * (len(content) - 4096 * 2)
    path.write_bytes(content)


def damage_words(path: Path) -> None:
    """The rows can still be counted, but no search works."""
    with closing(sqlite3.connect(path, autocommit=True)) as connection:
        connection.execute("UPDATE passage_data SET block = x'ff' WHERE id > 10")


def cut(path: Path) -> None:
    path.write_bytes(path.read_bytes()[:5000])


def no_rows(path: Path) -> None:
    with closing(sqlite3.connect(path, autocommit=True)) as connection:
        connection.execute("DELETE FROM passage")


@pytest.mark.task("BR-51")
@pytest.mark.parametrize(
    "harm",
    [
        damage_middle,
        damage_words,
        cut,
        no_rows,
        Path.touch,
        Path.unlink,
    ],
)
def test_damaged_file_is_built_again(path: Path, harm: object) -> None:
    passages = indexed(**{f"D{number}": f"drum w{number}" for number in range(300)})
    LibraryIndex(path, passages)
    assert callable(harm)
    if harm is Path.touch:
        path.write_bytes(b"")
    harm(path)

    index = LibraryIndex(path, passages)

    assert index.search("w7") == ["D7"]
    assert len(contents(path)) == 300


def text_file(path: Path) -> None:
    path.write_text('{"documents": []}')


def other_database(path: Path) -> None:
    with closing(sqlite3.connect(path)) as connection:
        connection.execute("CREATE TABLE passage (other)")


@pytest.mark.task("BR-47", "BR-51")
@pytest.mark.parametrize("make", [text_file, other_database])
def test_file_that_is_no_index_is_not_replaced(
    path: Path, make: Callable[[Path], None]
) -> None:
    make(path)
    before = path.read_bytes()

    with pytest.raises(OSError, match=r"index\.db.*not an index"):
        LibraryIndex(path, indexed(D1="A drum."))

    assert path.read_bytes() == before
    assert list(path.parent.iterdir()) == [path]


BUILD = """
import os, sqlite3, sys
from pathlib import Path
from borrowbay.documents.index import LibraryIndex
from borrowbay.documents.library import with_heading
from tests.support.library import passage

class Killed(sqlite3.Connection):
    def commit(self):
        os._exit(9)

connect = sqlite3.connect
sqlite3.connect = lambda *args, **more: connect(*args, factory=Killed, **more)
texts = [with_heading(passage(f"D{n}", "drum " * 200)) for n in range(5000)]
LibraryIndex(Path(sys.argv[1]), texts)
"""


@pytest.mark.task("BR-47", "BR-51")
def test_next_build_removes_the_file_of_a_killed_build(path: Path) -> None:
    kept = [path.with_name(f"{path.name}.{end}") for end in ("backup", "2027-01-01")]
    for file in kept:
        file.touch()
    command = [sys.executable, "-c", BUILD, str(path)]
    result = subprocess.run(command, cwd=ROOT, check=False)  # noqa: S603
    assert result.returncode == 9
    assert len(list(path.parent.iterdir())) > len(kept)
    assert not path.exists()

    LibraryIndex(path, indexed(D1="A drum."))

    assert sorted(path.parent.iterdir()) == sorted([path, *kept])


@pytest.mark.task("BR-47")
def test_build_whose_file_another_start_removed_uses_the_index_of_that_start(
    path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    passages = indexed(D1="A drum.")
    replace = Path.replace

    def late(source: Path, target: Path) -> Path:
        monkeypatch.setattr(Path, "replace", replace)
        LibraryIndex(target, passages)  # the other start
        assert not source.exists()
        return replace(source, target)

    monkeypatch.setattr(Path, "replace", late)

    assert LibraryIndex(path, passages).search("drum") == ["D1"]


@pytest.mark.task("BR-51")
def test_search_cannot_write_to_the_file(
    path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    index = LibraryIndex(path, indexed(D1="A drum."))
    connect = sqlite3.connect
    names = []

    def look(name: str, **more: Any) -> sqlite3.Connection:
        names.append(name)
        connection: sqlite3.Connection = connect(name, **more)
        return connection

    monkeypatch.setattr(sqlite3, "connect", look)
    index.search("drum")

    (name,) = names
    with (
        closing(connect(name, uri=True)) as connection,
        pytest.raises(sqlite3.OperationalError, match="readonly"),
    ):
        connection.execute("DELETE FROM build")


@pytest.mark.task("BR-47")
def test_build_that_fails_leaves_the_earlier_file(
    path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    LibraryIndex(path, indexed(D1="A drum."))
    before = path.read_bytes()
    monkeypatch.setattr(index_module, "TOKENIZER", "no such tokenizer")

    with pytest.raises(sqlite3.Error):
        LibraryIndex(path, indexed(D1="A glove."))

    assert path.read_bytes() == before
    assert list(path.parent.iterdir()) == [path]


@pytest.mark.task("BR-47")
def test_file_is_complete_when_it_gets_its_name(
    path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    seen = []
    replace = Path.replace

    def look(source: Path, target: Path) -> Path:
        assert not target.exists()
        seen.append(len(contents(source)))
        return replace(source, target)

    monkeypatch.setattr(Path, "replace", look)

    LibraryIndex(path, indexed(D1="A drum.", D2="A glove."))

    assert seen == [2]


@pytest.mark.task("BR-47")
def test_starts_at_the_same_time(path: Path) -> None:
    passages = indexed(**{f"D{number}": f"drum w{number}" for number in range(300)})
    gate = threading.Barrier(6)
    results: list[object] = []

    def start() -> None:
        gate.wait()
        try:
            results.append(LibraryIndex(path, passages).search("w7"))
        except Exception as error:  # noqa: BLE001 - the test shows it
            results.append(error)

    threads = [threading.Thread(target=start) for _ in range(6)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    assert results == [["D7"]] * 6
    assert list(path.parent.iterdir()) == [path]


@pytest.mark.task("BR-47")
def test_file_that_another_start_holds_open_is_used(
    path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Windows does not replace a file that is open."""
    passages = indexed(D1="A drum.")
    replace = Path.replace

    def refused(source: Path, target: Path) -> Path:
        replace(source, target)  # the other start was faster
        raise PermissionError("in use")

    monkeypatch.setattr(Path, "replace", refused)

    assert LibraryIndex(path, passages).search("drum") == ["D1"]


@pytest.mark.task("BR-47")
def test_file_that_cannot_be_replaced_is_an_error(
    path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    LibraryIndex(path, indexed(D1="A drum."))

    def refused(source: Path, target: Path) -> Path:
        raise PermissionError(f"{source} {target}")

    monkeypatch.setattr(Path, "replace", refused)

    with pytest.raises(PermissionError):
        LibraryIndex(path, indexed(D1="A glove."))
    assert list(path.parent.iterdir()) == [path]


@pytest.mark.task("BR-51")
def test_file_that_is_gone_is_an_error_of_the_search(path: Path) -> None:
    index = LibraryIndex(path, indexed(D1="A drum."))
    path.unlink()

    with pytest.raises(sqlite3.Error):
        index.search("drum")
    assert not path.exists()
