"""Rules about the files of the repository."""

import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from borrowbay.settings import Settings

ROOT = Path(__file__).parents[1]
TOOLS = Path(sys.executable).parent
KEY_PATTERN = re.compile(rb"sk-or-[A-Za-z0-9_-]{10,}")


def git(*arguments: str | Path) -> str:
    result = subprocess.run(  # noqa: S603
        ["git", *arguments],  # noqa: S607
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout


@pytest.fixture
def tracked_files(tmp_path: Path) -> list[Path]:
    """The files that Git tracks, or would track in a copy without Git data."""
    if (ROOT / ".git").exists():
        listed = git("ls-files", "-z")
    else:
        empty = tmp_path / "empty.git"
        git("init", "--quiet", "--bare", empty)
        untracked = ("ls-files", "-z", "--others", "--exclude-standard")
        listed = git(f"--git-dir={empty}", f"--work-tree={ROOT}", *untracked)
    return [ROOT / name for name in listed.split("\0") if name]


@pytest.mark.task("ENB-02")
def test_env_example_names_every_setting() -> None:
    example = (ROOT / ".env.example").read_text(encoding="utf-8")

    named = re.findall(r"^(?:# )?BORROWBAY_([A-Z_]+)=", example, re.MULTILINE)

    assert sorted(named) == sorted(name.upper() for name in Settings.model_fields)


@pytest.mark.task("ENB-12")
def test_env_example_has_the_default_model_and_provider() -> None:
    example = (ROOT / ".env.example").read_text(encoding="utf-8")

    values = dict(re.findall(r"^(?:# )?BORROWBAY_(\w+)=(.*)$", example, re.MULTILINE))

    defaults = Settings().model_dump()
    for use in ("llm", "embedding", "rerank"):
        for name in (f"{use}_model", f"{use}_provider"):
            assert values[name.upper()] == defaults[name]


@pytest.mark.task("ENB-02")
def test_no_tracked_file_has_a_key(tracked_files: list[Path]) -> None:
    assert ROOT / "pyproject.toml" in tracked_files
    assert [
        path for path in tracked_files if KEY_PATTERN.search(path.read_bytes())
    ] == []


@pytest.mark.task("ENB-02")
def test_env_file_is_ignored(tracked_files: list[Path]) -> None:
    ignored = (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()

    assert ".env" in ignored
    assert ROOT / ".env" not in tracked_files


def lint_imports(folder: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603
        [TOOLS / "lint-imports", "--no-cache"],
        cwd=folder,
        env={"PYTHONPATH": str(folder / "src")},
        capture_output=True,
        text=True,
        check=False,
    )


def banned_calls(folder: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(  # noqa: S603
        [TOOLS / "ruff", "check", "--no-cache", "--select", "TID251", "src"],
        cwd=folder,
        capture_output=True,
        text=True,
        check=False,
    )


def files_with_dunder_import(folder: Path) -> list[str]:
    return [
        path.name
        for path in sorted((folder / "src").rglob("*.py"))
        if "__import__" in path.read_text(encoding="utf-8")
    ]


@pytest.fixture
def copy(tmp_path: Path) -> Path:
    """A copy of the source tree, in which a test can plant an import."""
    folder = tmp_path / "copy"
    shutil.copytree(ROOT / "src", folder / "src")
    shutil.copy(ROOT / "pyproject.toml", folder)
    return folder


def plant(folder: Path, module: str, code: str) -> None:
    path = folder / "src" / "borrowbay" / module
    path.write_text(path.read_text(encoding="utf-8") + code, encoding="utf-8")


@pytest.mark.task("ENB-01", "NFR-06")
def test_llm_facing_code_does_not_reach_the_writer() -> None:
    imports = lint_imports(ROOT)
    calls = banned_calls(ROOT)

    assert imports.returncode == 0, imports.stdout
    assert calls.returncode == 0, calls.stdout
    assert files_with_dunder_import(ROOT) == []


@pytest.mark.task("ENB-01", "NFR-06")
@pytest.mark.parametrize(
    "module",
    [
        "llm/schema.py",
        "documents/search.py",
        "turns/messages.py",
        "turns/proposal_check.py",
    ],
)
@pytest.mark.parametrize(
    "code",
    [
        "\nfrom borrowbay.schedule import writer\n",
        "\ndef save():\n    from borrowbay.schedule.writer import BookingService\n",
    ],
)
def test_direct_import_of_the_writer_is_reported(
    copy: Path, module: str, code: str
) -> None:
    plant(copy, module, code)

    result = lint_imports(copy)

    assert result.returncode == 1
    assert "borrowbay.schedule.writer" in result.stdout


@pytest.mark.task("ENB-01", "NFR-06")
@pytest.mark.parametrize("module", ["llm/schema.py", "turns/messages.py"])
def test_import_of_the_decisions_is_reported(copy: Path, module: str) -> None:
    plant(copy, module, "\nfrom borrowbay.turns import decisions\n")

    result = lint_imports(copy)

    assert result.returncode == 1
    assert "borrowbay.turns.decisions" in result.stdout


@pytest.mark.task("ENB-01", "NFR-04")
@pytest.mark.parametrize("module", ["turns/decisions.py", "session.py"])
def test_import_of_the_model_by_the_decisions_is_reported(
    copy: Path, module: str
) -> None:
    plant(copy, module, "\ndef ask():\n    from borrowbay.llm import port\n")

    result = lint_imports(copy)

    assert result.returncode == 1
    assert "borrowbay.turns.decisions is not allowed to import borrowbay.llm" in (
        result.stdout
    )


@pytest.mark.task("ENB-01", "NFR-06")
def test_indirect_import_of_the_writer_is_reported(copy: Path) -> None:
    plant(copy, "ids.py", "\nfrom borrowbay.schedule import writer\n")

    result = lint_imports(copy)

    assert result.returncode == 1
    assert "borrowbay.ids -> borrowbay.schedule.writer" in result.stdout


@pytest.mark.task("ENB-01", "NFR-06")
@pytest.mark.parametrize(
    "code",
    [
        "\nimport importlib\nimportlib.import_module('borrowbay.schedule.writer')\n",
        "\nfrom importlib import import_module\n",
    ],
)
def test_import_module_is_reported(copy: Path, code: str) -> None:
    plant(copy, "llm/schema.py", code)

    result = banned_calls(copy)

    assert result.returncode == 1
    assert "importlib.import_module" in result.stdout


@pytest.mark.task("ENB-01", "NFR-06")
def test_dunder_import_is_reported(copy: Path) -> None:
    plant(copy, "llm/schema.py", "\n__import__('borrowbay.schedule.writer')\n")

    assert files_with_dunder_import(copy) == ["schema.py"]


@pytest.mark.task("ENB-06")
def test_page_writes_no_html_from_text() -> None:
    scripts = sorted((ROOT / "src/borrowbay/web").glob("*.js"))
    assert len(scripts) >= 7

    unsafe = r"innerHTML|outerHTML|insertAdjacentHTML|setHTML|document\.write|\beval\b"
    for script in scripts:
        assert re.findall(unsafe, script.read_text(encoding="utf-8")) == [], script
