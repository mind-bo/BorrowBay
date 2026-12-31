"""The full-text index of the passages, in a file of its own (C-13, C-14)."""

import hashlib
import json
import re
import sqlite3
from collections.abc import Sequence
from contextlib import closing
from pathlib import Path

from borrowbay.documents.files import complete_file
from borrowbay.documents.library import IndexedPassage
from borrowbay.documents.search import STOP_WORDS

MAX_FOUND = 30
APPLICATION_ID = 0x42424958  # "BBIX", in the header of the file
_ID_PLACE = slice(68, 72)
TOKENIZER = "porter unicode61"
# An ID such as cam-01 and a value such as 3.5 stay whole.
_TERM = re.compile(r"[^\W_]+(?:(?:-|(?<=\d)\.(?=\d))[^\W_]+)*")


class LibraryIndex:
    """Builds the file if it is absent, damaged or made from other passages."""

    def __init__(self, path: Path, passages: Sequence[IndexedPassage]) -> None:
        self._path = path
        rows = [(item.passage.passage_id, item.indexed_text) for item in passages]
        made_from = hashlib.sha256(json.dumps([TOKENIZER, rows]).encode()).hexdigest()
        if not self._is_usable(made_from, len(rows)):
            self._build(made_from, rows)

    def search(self, text: str) -> list[str]:
        """The IDs of the passages with a term of the text, best first."""
        # A quoted term is a phrase, so no text of a member is syntax.
        terms = dict.fromkeys(_TERM.findall(text.lower()))
        query = " OR ".join(f'"{term}"' for term in terms if term not in STOP_WORDS)
        if not query:
            return []
        with closing(self._connect()) as connection:
            rows = connection.execute(
                "SELECT passage_id FROM passage WHERE passage MATCH ?"
                " ORDER BY bm25(passage), passage_id LIMIT ?",
                (query, MAX_FOUND),
            ).fetchall()
        return [passage_id for (passage_id,) in rows]

    def _connect(self) -> sqlite3.Connection:
        uri = f"{self._path.resolve().as_uri()}?mode=ro"
        return sqlite3.connect(uri, uri=True, timeout=5, autocommit=True)

    def _is_usable(self, made_from: str, number: int) -> bool:
        try:
            with closing(self._connect()) as connection:
                found = connection.execute(
                    "SELECT made_from, (SELECT count(*) FROM passage) FROM build"
                ).fetchall()
                state = connection.execute("PRAGMA quick_check").fetchall()
        except sqlite3.Error:
            return False
        return found == [(made_from, number)] and state == [("ok",)]

    def _build(self, made_from: str, rows: list[tuple[str, str]]) -> None:
        self._path.parent.mkdir(parents=True, exist_ok=True)
        self._expect_an_index()
        try:
            with complete_file(self._path) as unfinished:
                _write(unfinished, made_from, rows)
        except (OSError, sqlite3.Error):
            # Another start of the application made the same file. Then it removed this
            # one, or it has its file open, and Windows does not replace an open file.
            if not self._is_usable(made_from, len(rows)):
                raise

    def _expect_an_index(self) -> None:
        """A damaged index has its header. An empty file has nothing to lose."""
        if not self._path.exists():
            return
        with self._path.open("rb") as file:
            header = file.read(_ID_PLACE.stop)
        if header and header[_ID_PLACE] != APPLICATION_ID.to_bytes(4):
            raise FileExistsError(
                f"{self._path} is not an index of this application. Remove the file"
                " or set BORROWBAY_INDEX_PATH to another one."
            )


def _write(path: Path, made_from: str, rows: list[tuple[str, str]]) -> None:
    with closing(sqlite3.connect(path, autocommit=False)) as connection:
        connection.execute(
            "CREATE VIRTUAL TABLE passage USING fts5"
            f"(passage_id UNINDEXED, indexed_text, tokenize = '{TOKENIZER}')"
        )
        connection.executemany("INSERT INTO passage VALUES (?, ?)", rows)
        connection.execute("CREATE TABLE build (made_from TEXT NOT NULL)")
        connection.execute("INSERT INTO build VALUES (?)", (made_from,))
        connection.execute(f"PRAGMA application_id = {APPLICATION_ID}")
        connection.commit()
