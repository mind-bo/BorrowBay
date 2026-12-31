"""The long documents: manifest, form and splitting into passages (C-13)."""

import datetime as dt
import json
import re
from collections import Counter
from collections.abc import Iterable, Iterator, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Annotated, Any, Literal

from pydantic import (
    BaseModel,
    BeforeValidator,
    ConfigDict,
    Field,
    StrictBool,
    ValidationError,
)

from borrowbay.domain import Passage
from borrowbay.lab import INSTRUMENTS

WHOLE_LAB = "lab"
MANIFEST = "manifest.json"
WARNING = "> **Warning:**"
TARGET_WORDS = 220
MAX_WORDS = 320
MAX_WARNING_WORDS = 60
MAX_SENTENCE_WORDS = 60
MAX_ITEM_WORDS = 200
MAX_ROW_WORDS = 80
MAX_HEADER_WORDS = 40

_INSTRUMENT_NAMES = {str(item.equipment_id): item.name for item in INSTRUMENTS}
_HEADING = re.compile(r"(#+) +(\S.*)")
_HEADING_LINE = re.compile(r"^ {0,3}(#{1,6}(?:[ \t].*)?)$", re.MULTILINE)
_ITEM = re.compile(r"(\d+\.|[-*+]) ")
_TABLE_LINE = re.compile(r"\|[\s|:-]*-[\s|:-]*\|\s*")
_NOT_PERMITTED = re.compile(r"</?[A-Za-z]|<!|!\[|^\s*(```|~~~)", re.MULTILINE)
# After a full stop, also with a closing sign behind it, and before a capital letter.
_SENTENCE_END = re.compile(
    r"""(?:(?<=[.!?])|(?<=[.!?][)"'*])|(?<=[.!?]\*\*))\s+(?=[("'*]*[A-Z])"""
)


class LibraryError(Exception):
    """The library breaks a rule. The text names the document."""


@dataclass(frozen=True, slots=True)
class IndexedPassage:
    passage: Passage
    indexed_text: str  # what the search sees: title, path, instruments and text


def library_passages(
    folder: Path, *, target_words: int = TARGET_WORDS
) -> tuple[IndexedPassage, ...]:
    """The passages of the approved and current documents. No other text is read."""
    if not 1 <= target_words <= MAX_WORDS:
        raise ValueError(f"target_words is from 1 to {MAX_WORDS}")
    return tuple(
        passage
        for entry in current_documents(folder)
        for passage in _passages_of(entry, _read(folder / entry.file), target_words)
    )


def whole_documents(folder: Path) -> tuple[Passage, ...]:
    """Each approved and current document as one passage, for the keyword search."""
    return tuple(
        _passage(entry, entry.document_id, "", _read(folder / entry.file))
        for entry in current_documents(folder)
    )


def with_heading(passage: Passage, path: Sequence[str] = ()) -> IndexedPassage:
    names = ", ".join(
        f"{item} {_INSTRUMENT_NAMES[item]}"
        for item in passage.scope
        if item in _INSTRUMENT_NAMES
    )
    lines = [passage.title, " > ".join(path), names, passage.text]
    return IndexedPassage(passage, "\n".join(filter(None, lines)))


# The manifest


def _date(value: Any) -> dt.date:
    if not isinstance(value, str):
        raise ValueError("a date is YYYY-MM-DD")
    return dt.date.fromisoformat(value)


def _scope(value: Any) -> tuple[str, ...]:
    if value == WHOLE_LAB:
        return (WHOLE_LAB,)
    if not isinstance(value, list) or not value:
        raise ValueError("a scope is `lab` or a list of instruments")
    names = list(_INSTRUMENT_NAMES)  # a value can be of a type without a hash
    if unknown := [item for item in value if item not in names]:
        raise ValueError(f"unknown instrument {unknown[0]}")
    return tuple(value)


class ManifestEntry(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    document_id: Annotated[str, Field(pattern=r"^[A-Za-z0-9][A-Za-z0-9._-]*$")]
    file: Annotated[str, Field(pattern=r"^[A-Za-z0-9][A-Za-z0-9._-]*$")]
    title: Annotated[str, Field(pattern=r"^\S.*$")]
    source_type: Literal["policy", "manual", "procedure", "member_note"]
    version: Annotated[int, Field(strict=True, ge=1)]
    status: Literal["current", "superseded"]
    approved: StrictBool
    effective_date: Annotated[dt.date, BeforeValidator(_date)]
    scope: Annotated[tuple[str, ...], BeforeValidator(_scope)]
    replaces: str | None

    @property
    def is_used(self) -> bool:
        return self.approved and self.status == "current"


def current_documents(folder: Path) -> list[ManifestEntry]:
    """The approved and current entries of a manifest without an error."""
    entries = [_entry(item) for item in _manifest(folder)]
    by_id = {entry.document_id: entry for entry in entries}
    for name, number in Counter(entry.document_id for entry in entries).items():
        if number > 1:
            raise LibraryError(f"{name}: the ID is used twice in the manifest")
    for entry in entries:
        if not (folder / entry.file).is_file():
            raise LibraryError(f"{entry.document_id}: the file {entry.file} is absent")
        if entry.replaces is None:
            continue
        if entry.replaces not in by_id:
            raise LibraryError(f"{entry.document_id}: it replaces an unknown document")
    used: dict[str, ManifestEntry] = {}  # by the first version of the document
    for entry in entries:
        first = _first_version(entry, by_id)
        if not entry.is_used:
            continue
        if other := used.get(first):
            raise LibraryError(
                f"{entry.document_id}: {other.document_id}, another version of it,"
                " is current too"
            )
        used[first] = entry
    return list(used.values())


def _first_version(entry: ManifestEntry, by_id: dict[str, ManifestEntry]) -> str:
    seen = [entry.document_id]
    while (earlier := by_id[seen[-1]].replaces) is not None:
        if earlier in seen:
            raise LibraryError(f"{entry.document_id}: its versions replace each other")
        seen.append(earlier)
    return seen[-1]


def _manifest(folder: Path) -> list[Any]:
    try:
        content = json.loads((folder / MANIFEST).read_text(encoding="utf-8"))
    except (OSError, ValueError, RecursionError) as error:
        raise LibraryError(f"{MANIFEST}: it cannot be read") from error
    entries = content.get("documents") if isinstance(content, dict) else None
    if not isinstance(entries, list):
        raise LibraryError(f"{MANIFEST}: it has no list `documents`")
    return entries


def _entry(item: Any) -> ManifestEntry:
    try:
        return ManifestEntry.model_validate(item)
    except ValidationError as error:
        name = item.get("document_id") if isinstance(item, dict) else item
        problem = error.errors(include_url=False)[0]
        field = ".".join(map(str, problem["loc"]))
        raise LibraryError(
            f"{name}: `{field}` in the manifest: {problem['msg']}"
        ) from error


# The form of a document


@dataclass(frozen=True, slots=True)
class _Block:
    """A paragraph, a list or a table, as parts that stay whole."""

    parts: tuple[str, ...]
    joint: str  # between two parts
    header: str = ""  # the first two lines of a table


@dataclass(frozen=True, slots=True)
class _Step:
    """A block with the warnings before it."""

    warnings: str
    block: _Block


def _read(file: Path) -> str:
    try:
        return file.read_text(encoding="utf-8")
    except (OSError, ValueError) as error:
        raise LibraryError(f"{file.stem}: the file cannot be read") from error


def count_words(text: str) -> int:
    """Runs of characters between spaces. The bars and lines of a table do not count."""
    return sum(
        len((line.replace("|", " ") if line.startswith("|") else line).split())
        for line in text.splitlines()
        if not _TABLE_LINE.fullmatch(line)
    )


def _limited(text: str, limit: int, kind: str) -> str:
    if (number := count_words(text)) > limit:
        raise LibraryError(f"a {kind} has {number} words, and {limit} are permitted")
    return text


def _sections(text: str) -> Iterator[tuple[tuple[str, ...], list[str]]]:
    """The path and the blocks of text of each section. The title has no path."""
    if _NOT_PERMITTED.search(text):
        raise LibraryError("HTML, an image or a block of code is not permitted")
    title, *blocks = re.split(r"\n(?:[ \t]*\n)+", text.strip("\n"))
    if not re.fullmatch(r"# +\S.*", title):
        raise LibraryError("the first line is not a title")
    path: tuple[str, ...] = ()
    section: list[str] = []
    for block in blocks:
        if not block.startswith("#"):
            if line := _HEADING_LINE.search(block):
                raise LibraryError(f"`{line[1]}` needs an empty line before it")
            section.append(block)
            continue
        yield path, section
        heading = _HEADING.fullmatch(block)
        if heading is None or len(heading[1]) not in {2, 3}:
            raise LibraryError(f"`{block}` is not a heading of level 2 or 3")
        path = (*path[: len(heading[1]) - 2], heading[2])
        section = []
    yield path, section


def _steps(blocks: Iterable[str], target_words: int) -> Iterator[_Step]:
    warnings: list[str] = []
    for text in blocks:
        if text.startswith(WARNING):
            warnings.append(_limited(text, MAX_WARNING_WORDS, "warning"))
        else:
            before = "\n\n".join(warnings)
            room = MAX_WORDS - count_words(before)
            yield _Step(before, _block(text, target_words, room))
            warnings = []
    if warnings:  # no step follows in this section
        yield _Step("", _Block(tuple(warnings), "\n\n"))


def _block(text: str, target_words: int, room: int) -> _Block:
    """The parts of a block. The warnings before it leave `room` words for one part."""
    if text.startswith(">"):
        raise LibraryError(f"a quote is a warning and starts with `{WARNING}`")
    if text.startswith("|"):
        return _table(text.splitlines())
    if _ITEM.match(text):
        items = re.split(r"\n(?=(?:\d+\.|[-*+]) )", text)
        for item in items:
            _limited(item, MAX_ITEM_WORDS, "list item")
        return _Block(tuple(part for item in items for part in _fit(item, room)), "\n")
    sentences = _sentences(text)
    for sentence in sentences:
        _limited(sentence, MAX_SENTENCE_WORDS, "sentence")
    is_whole = count_words(text) <= min(target_words, room)
    return _Block((text,) if is_whole else sentences, " ")


def _table(lines: list[str]) -> _Block:
    if len(lines) < 3 or not _TABLE_LINE.fullmatch(lines[1]):
        raise LibraryError("a table has a header row, a line and rows")
    if not all(line.startswith("|") for line in lines):
        raise LibraryError("a table has text without a bar")
    rows = tuple(_limited(line, MAX_ROW_WORDS, "table row") for line in lines[2:])
    header = _limited("\n".join(lines[:2]), MAX_HEADER_WORDS, "header row")
    return _Block(rows, "\n", f"{header}\n")


def _fit(item: str, room: int) -> Iterator[str]:
    """The item, or parts of up to `room` words that end with a sentence."""
    if count_words(item) <= room:
        yield item
        return
    part, *sentences = _sentences(item)
    for sentence in sentences:
        longer = f"{part} {sentence}"
        if count_words(longer) <= room:
            part = longer
        else:
            yield part
            part = sentence
    yield part


def _sentences(text: str) -> tuple[str, ...]:
    return tuple(_SENTENCE_END.split(text))


# Passages


def _passages_of(
    entry: ManifestEntry, text: str, target_words: int
) -> Iterator[IndexedPassage]:
    number = 0
    try:
        for path, blocks in _sections(text):
            for part in _join(_steps(blocks, target_words), target_words):
                number += 1
                passage = _passage(
                    entry,
                    f"{entry.document_id}#{number:03}",
                    path[-1] if path else "",
                    _limited(part, MAX_WORDS, "passage"),
                )
                yield with_heading(passage, path)
    except LibraryError as error:
        raise LibraryError(f"{entry.document_id}: {error}") from None


def _passage(entry: ManifestEntry, passage_id: str, section: str, text: str) -> Passage:
    return Passage(
        passage_id=passage_id,
        document_id=entry.document_id,
        source_type=entry.source_type,
        title=entry.title,
        section=section,
        version=str(entry.version),
        scope=entry.scope,
        effective_date=entry.effective_date,
        text=text,
    )


def _join(steps: Iterable[_Step], target_words: int) -> Iterator[str]:
    """Join whole parts up to the target size."""
    passage = ""
    for step in steps:
        parts = step.block.parts
        start = f"{step.warnings}\n\n" if step.warnings else ""
        start += step.block.header
        whole = start + step.block.joint.join(parts)
        if step.warnings and count_words(whole) <= MAX_WORDS:
            parts = (whole.removeprefix(start),)  # a warning keeps its step whole
        joint = f"\n\n{start}"
        for part in parts:
            longer = f"{passage}{joint}{part}"
            if passage and count_words(longer) <= target_words:
                passage = longer
            else:
                if passage:
                    yield passage
                passage = start + part
            joint = step.block.joint
    if passage:
        yield passage
