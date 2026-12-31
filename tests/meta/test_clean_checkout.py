"""A new folder with the tracked files only. Not part of `scripts/check.py`."""

import os
import shutil
import subprocess
from pathlib import Path

import httpx2
import pytest

from tests.support.command import running

ROOT = Path(__file__).parents[2]


@pytest.fixture
def environment() -> dict[str, str]:
    return {name: value for name, value in os.environ.items() if name != "VIRTUAL_ENV"}


@pytest.fixture
def checkout(tmp_path: Path, environment: dict[str, str]) -> Path:
    folder = tmp_path / "checkout"
    listed = subprocess.run(
        ["git", "ls-files", "-z"],  # noqa: S607
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    for name in filter(None, listed.stdout.split("\0")):
        target = folder / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, target)
    subprocess.run(
        ["uv", "sync", "--locked"],  # noqa: S607
        cwd=folder,
        env=environment,
        check=True,
    )
    return folder


@pytest.mark.task("ENB-01")
def test_clean_checkout_starts(checkout: Path, environment: dict[str, str]) -> None:
    with running(["uv", "run", "borrowbay"], checkout, environment) as server:
        page = httpx2.get(f"http://127.0.0.1:{server.port}/", trust_env=False)

    assert page.status_code == 200
    assert '<h1 class="wordmark">BorrowBay</h1>' in page.text
    assert (checkout / "data" / "borrowbay.db").is_file()


@pytest.mark.task("ENB-01")
def test_clean_checkout_checks_itself(
    checkout: Path, environment: dict[str, str], request: pytest.FixtureRequest
) -> None:
    channel = request.config.getoption("--browser-channel")
    option = ["--browser-channel", channel] if channel else []

    result = subprocess.run(  # noqa: S603
        ["uv", "run", "python", "scripts/check.py", *option],  # noqa: S607
        cwd=checkout,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stdout + result.stderr
    assert " skipped" not in result.stdout
