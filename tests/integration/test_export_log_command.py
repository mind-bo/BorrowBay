"""The command `borrowbay export-log` as a real process (US-025, BR-33)."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from borrowbay.llm.port import LlmFailureKind
from borrowbay.request_log import export_log
from tests.support.app import Chat, ask, review_of
from tests.support.llm import ScriptedLlm
from tests.support.proposals import (
    answer,
    booking_list,
    cancellation,
    reservation,
    rule_question,
)

KEY = "invented-key-for-the-export"
LINES = '{"request_id": "a"}\n{"request_id": "b"}\n'


def run(folder: Path, **changes: str) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        [sys.executable, "-m", "borrowbay", "export-log"],
        cwd=folder,
        env=os.environ | changes,
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
    )
    for part in (KEY, "Traceback"):
        assert part not in result.stdout + result.stderr
    return result


@pytest.fixture
def log(tmp_path: Path) -> Path:
    path = tmp_path / "data" / "request-log.jsonl"
    path.parent.mkdir()
    return path


@pytest.fixture
def export(tmp_path: Path) -> Path:
    return tmp_path / "request-log.json"


@pytest.mark.ac("AC-025-01", "AC-025-02", "AC-025-03", "AC-025-04", "AC-025-05")
@pytest.mark.task("NFR-07")
def test_export_has_each_entry_one_time(
    chat: Chat, llm: ScriptedLlm, export: Path
) -> None:
    llm.will_plan(("badge",))
    llm.will_compose(answer("answered", ("At the front desk.", ["P3"])))
    ask(chat, llm, rule_question(question="Where do I collect the camera?"))
    chat.confirm(review_of(chat, llm, cancellation(booking_id="B101")))
    chat.back(review_of(chat, llm, reservation()))
    llm.will_give(LlmFailureKind.TIMEOUT)
    chat.send("Hello")
    ask(chat, llm, booking_list())
    files = (chat.settings.log_path, chat.database)
    before = [file.read_bytes() for file in files]

    result = run(export.parent, BORROWBAY_LOG_PATH=str(chat.settings.log_path))

    assert (result.returncode, result.stderr) == (0, "")
    assert result.stdout == "request-log.json: 7 entries\n"
    exported = json.loads(export.read_text(encoding="utf-8"))
    assert exported == chat.entries
    assert len({entry["request_id"] for entry in exported}) == 7
    assert (exported[0]["source_ids"], exported[2]["affected_record_ids"]) == (
        ["P3"],
        ["B101"],
    )
    assert [file.read_bytes() for file in files] == before


@pytest.mark.ac("AC-025-06")
@pytest.mark.parametrize("is_absent", [True, False])
def test_empty_log_gives_an_empty_list(
    log: Path, export: Path, is_absent: bool
) -> None:
    if not is_absent:
        log.touch()
    export.write_text("of an earlier export", encoding="utf-8")

    result = run(export.parent)

    assert (result.returncode, result.stderr) == (0, "")
    assert json.loads(export.read_text(encoding="utf-8")) == []
    assert log.exists() is not is_absent


@pytest.mark.task("BR-33")
@pytest.mark.parametrize(
    ("content", "number"),
    [(f'{LINES}{{"request_id": "c", "sour', 3), (f"{LINES}\n{LINES}", 3)],
)
def test_line_that_is_no_entry_is_named_and_nothing_is_written(
    log: Path, export: Path, content: str, number: int
) -> None:
    log.write_text(content, encoding="utf-8")
    export.write_text("of an earlier export", encoding="utf-8")

    result = run(export.parent)

    assert (result.returncode, result.stdout) == (1, "")
    assert result.stderr == (
        "The log was not exported and no file changed: line "
        f"{number} of {Path('data/request-log.jsonl')} is not a complete entry\n"
    )
    assert export.read_text(encoding="utf-8") == "of an earlier export"
    assert log.read_text(encoding="utf-8") == content


@pytest.mark.task("BR-33")
def test_export_that_cannot_be_written_leaves_no_file(log: Path, export: Path) -> None:
    log.write_text(LINES, encoding="utf-8")
    export.mkdir()

    result = run(export.parent)

    assert (result.returncode, result.stdout) == (1, "")
    assert result.stderr.startswith("The log was not exported and no file changed: ")
    assert sorted(path.name for path in export.parent.iterdir()) == [
        *("data", "request-log.json"),
    ]


@pytest.mark.task("BR-33")
def test_export_that_stops_leaves_the_old_file(
    log: Path, export: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    log.write_text(LINES, encoding="utf-8")
    export.write_text("of an earlier export", encoding="utf-8")

    def stop(*_: object) -> None:
        raise OSError("planted")

    monkeypatch.setattr(Path, "replace", stop)
    with pytest.raises(OSError, match="planted"):
        export_log(log, export)

    assert export.read_text(encoding="utf-8") == "of an earlier export"
    assert len(list(export.parent.iterdir())) == 2


@pytest.mark.task("ENB-02")
def test_export_needs_no_key_and_never_shows_it(log: Path, export: Path) -> None:
    log.write_text(LINES, encoding="utf-8")

    with_key = run(export.parent, BORROWBAY_LLM_API_KEY=KEY)
    content = export.read_text(encoding="utf-8")
    wrong = run(export.parent, BORROWBAY_LLM_API_KEY=KEY, BORROWBAY_PORT="x")

    assert with_key.returncode == 0
    assert json.loads(content) == [{"request_id": "a"}, {"request_id": "b"}]
    assert wrong.returncode == 1
    assert wrong.stderr.startswith("BORROWBAY_PORT: ")
    assert list(log.parent.iterdir()) == [log]  # no database, no index
