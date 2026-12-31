"""The release manifest (ENB-13), over small repositories with invented files."""

import hashlib
import json
import subprocess
from pathlib import Path
from typing import Any

import pytest

from borrowbay.settings import LIBRARY, Settings
from scripts import release_manifest

KEY = "planted-key-of-this-test"
CONTENT = "src/borrowbay/content"
FILES = {
    "pyproject.toml": "[project]\n",
    "uv.lock": "version = 1\n",
    "README.md": "Read me\n",
    "src/borrowbay/app.py": "x = 1\n",
    "src/borrowbay/llm/prompts/plan.md": "Plan it\n",
    "src/borrowbay/llm/prompts/verify.md": "Verify it\n",
    f"{CONTENT}/documents.json": "[]\n",
    f"{CONTENT}/library/manifest.json": "{}\n",
    f"{CONTENT}/library/MAN-1.md": "Größe: 5 µm\n",
    f"{CONTENT}/library/vectors.npz": "\r\n\0vectors",
    f"{CONTENT}/starting_schedule.json": "{}\n",
}


def git(root: Path, *arguments: str) -> str:
    who = ["-c", "user.name=t", "-c", "user.email=t@example.com"]
    return subprocess.run(  # noqa: S603
        ["git", *who, *arguments],  # noqa: S607
        cwd=root,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()


def commit(root: Path) -> str:
    git(root, "add", "--all")
    git(root, "commit", "--quiet", "--message", "test")
    return git(root, "rev-parse", "HEAD")


@pytest.fixture
def root(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    root = tmp_path / "Leo Example" / "borrowbay"
    for name, text in FILES.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode())
    git(root, "init", "--quiet", "--initial-branch", "work")
    git(root, "config", "core.autocrlf", "false")
    commit(root)
    monkeypatch.setattr(release_manifest, "ROOT", root)
    monkeypatch.chdir(root)
    return root


def written(root: Path) -> dict[str, Any]:
    assert release_manifest.main() == 0
    text = (root / "release-manifest.json").read_bytes().decode()
    assert "\r" not in text
    manifest: dict[str, Any] = json.loads(text)
    return manifest


def digest(name: str) -> str:
    return hashlib.sha256(FILES[name].encode()).hexdigest()


@pytest.mark.task("ENB-13", "NFR-08")
def test_manifest_has_all_items_and_no_key(
    root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("BORROWBAY_LLM_API_KEY", KEY)

    manifest = written(root)

    assert manifest["commit"] == git(root, "rev-parse", "HEAD")
    assert len(manifest["release_hash"]) == 64
    assert manifest["models"] == {
        "llm": {
            "model": "deepseek/deepseek-v4.1-flash-1214",
            "provider": "primeintellect",
        },
        "embedding": {
            "model": "qwen/qwen3-embedding-8b",
            "provider": "primeintellect/bf16",
        },
        "rerank": {
            "model": "nvidia/nemotron-3.5-rerank-8b",
            "provider": "deepinfra/fp16",
        },
    }
    prompts = "src/borrowbay/llm/prompts"
    groups = {
        "prompts": [f"{prompts}/plan.md", f"{prompts}/verify.md"],
        "short_documents": [f"{CONTENT}/documents.json"],
        "library": [f"{CONTENT}/library/MAN-1.md", f"{CONTENT}/library/manifest.json"],
        "stored_vectors": [f"{CONTENT}/library/vectors.npz"],
        "starting_data": [f"{CONTENT}/starting_schedule.json"],
    }
    assert manifest["sha256"] == {
        group: {name: digest(name) for name in names} for group, names in groups.items()
    }
    assert set(manifest["settings"]) == set(Settings.model_fields) - {"llm_api_key"}
    assert manifest["settings"]["clock"] == "2027-01-14T09:00:00"
    assert manifest["settings"]["library_path"] == f"{CONTENT}/library"
    assert manifest["settings"]["database_path"] == "data/borrowbay.db"
    assert manifest["settings_not_default"] == []
    text = json.dumps(manifest)
    assert KEY not in text
    assert "key" not in text
    assert "Leo Example" not in text
    assert str(LIBRARY.parents[2]) not in text


@pytest.mark.task("ENB-13")
def test_setting_that_is_not_the_default_is_visible(
    root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    before = written(root)
    (root / ".env").write_text("BORROWBAY_ANSWER_REASONING=low\n", encoding="utf-8")
    monkeypatch.setenv("BORROWBAY_LOG_PATH", str(root / "data" / "log.jsonl"))
    monkeypatch.setenv("BORROWBAY_PORT", "8000")

    manifest = written(root)

    assert manifest["settings"]["answer_reasoning"] == "low"
    assert manifest["settings"]["log_path"] == "data/log.jsonl"
    assert manifest["settings_not_default"] == ["log_path", "answer_reasoning"]
    assert manifest["release_hash"] != before["release_hash"]


@pytest.mark.task("ENB-13")
def test_key_does_not_change_the_release_hash(
    root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    before = written(root)
    monkeypatch.setenv("BORROWBAY_LLM_API_KEY", KEY)

    assert written(root) == before


@pytest.mark.task("ENB-13")
@pytest.mark.parametrize(
    "name", ["src/borrowbay/app.py", "src/new.py", "pyproject.toml", "uv.lock"]
)
def test_changed_file_gives_another_release_hash(root: Path, name: str) -> None:
    before = written(root)
    (root / name).write_text("other = 2\n", encoding="utf-8")
    commit(root)

    assert written(root)["release_hash"] != before["release_hash"]


@pytest.mark.task("ENB-13")
def test_renamed_file_gives_another_release_hash(root: Path) -> None:
    before = written(root)
    git(root, "mv", "src/borrowbay/app.py", "src/borrowbay/main.py")
    commit(root)

    assert written(root)["release_hash"] != before["release_hash"]


@pytest.mark.task("ENB-13")
def test_file_outside_the_hash_changes_only_the_commit(root: Path) -> None:
    before = written(root)
    (root / "README.md").write_text("Other\n", encoding="utf-8")
    after_an_open_change = written(root)
    commit(root)  # also the manifest itself

    after = written(root)

    assert after_an_open_change == before
    assert after == before | {"commit": git(root, "rev-parse", "HEAD")}
    assert after["commit"] != before["commit"]


@pytest.mark.task("ENB-13")
def test_line_ends_of_the_working_folder_do_not_count(root: Path) -> None:
    before = written(root)
    git(root, "config", "core.autocrlf", "true")
    for name in ("src/borrowbay/app.py", "src/borrowbay/llm/prompts/plan.md"):
        (root / name).unlink()
        git(root, "checkout", "--", name)
        assert b"\r\n" in (root / name).read_bytes()

    assert written(root) == before


@pytest.mark.task("ENB-13")
@pytest.mark.parametrize("change", ["edited", "staged", "new", "deleted"])
def test_change_without_a_commit_writes_nothing(
    root: Path, change: str, capsys: pytest.CaptureFixture[str]
) -> None:
    name = "src/new.py" if change == "new" else "src/borrowbay/app.py"
    if change == "deleted":
        (root / name).unlink()
    else:
        (root / name).write_text("x = 3\n", encoding="utf-8")
    if change == "staged":
        git(root, "add", name)

    assert release_manifest.main() == 1

    assert name in capsys.readouterr().err
    assert not (root / "release-manifest.json").exists()


@pytest.mark.task("ENB-13")
@pytest.mark.parametrize("path", ["{outside}/x", "../../leo/x", "data/../../leo/x"])
def test_path_outside_the_project_writes_nothing(
    root: Path,
    tmp_path: Path,
    path: str,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setenv("BORROWBAY_LOG_PATH", path.format(outside=tmp_path / "leo"))

    assert release_manifest.main() == 1

    error = capsys.readouterr().err
    assert "log_path" in error
    assert "leo" not in error
    assert not (root / "release-manifest.json").exists()


@pytest.mark.task("ENB-13")
def test_path_that_returns_to_the_project_has_no_name_of_a_folder(
    root: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    around = Path("..", "..", root.parent.name, root.name, "data", "log.jsonl")
    monkeypatch.setenv("BORROWBAY_LOG_PATH", str(around))

    assert written(root)["settings"]["log_path"] == "data/log.jsonl"


@pytest.mark.task("ENB-13")
@pytest.mark.parametrize(
    "address",
    [
        "https://leo:planted@example.com/v1",
        "https://planted@example.com/v1",
        "https://example.com/v1?key=planted",
        "https://example.com/v1#planted",
    ],
)
def test_address_with_more_than_a_place_writes_nothing(
    root: Path,
    address: str,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setenv("BORROWBAY_LLM_BASE_URL", address)

    assert release_manifest.main() == 1

    error = capsys.readouterr().err
    assert "llm_base_url" in error
    assert "planted" not in error
    assert not (root / "release-manifest.json").exists()


@pytest.mark.task("ENB-13")
def test_wrong_setting_is_named_without_its_value(
    root: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setenv("BORROWBAY_LLM_API_KEY", KEY)
    monkeypatch.setenv("BORROWBAY_PORT", "planted")

    assert release_manifest.main() == 1

    error = capsys.readouterr().err
    assert "port" in error
    assert KEY not in error
    assert "planted" not in error
    assert not (root / "release-manifest.json").exists()
