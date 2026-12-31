"""The command `borrowbay build-vectors` as a real process (C-13)."""

import json
import os
import signal
import subprocess
import sys
from collections.abc import Iterator
from pathlib import Path

import numpy as np
import pytest

from tests.support.library import entry, write_library
from tests.support.provider import (
    Answer,
    FakeProvider,
    Received,
    by_request,
    embeddings,
    fake_provider,
    gives,
    gives_json,
    never_answers,
)
from tests.support.vectors import direction

KEY = "invented-key-for-the-command"
TEXT = "The planted drum turns."


def good(request: Received) -> Answer:
    return gives_json(
        embeddings([direction(1, len(text)) for text in request.json["input"]])
    )


@pytest.fixture
def provider() -> Iterator[FakeProvider]:
    with fake_provider(by_request(good)) as running:
        yield running


@pytest.fixture
def library(tmp_path: Path) -> Path:
    return write_library(tmp_path / "library", (entry("D-1"), TEXT))


def run(
    library: Path, url: str, *arguments: str, **changes: str
) -> subprocess.CompletedProcess[str]:
    environment = os.environ | {
        "BORROWBAY_LLM_API_KEY": KEY,
        "BORROWBAY_LLM_BASE_URL": url,
        "BORROWBAY_LLM_MODEL": "invented/model",
        "BORROWBAY_EMBEDDING_MODEL": "invented/embedder",
        "BORROWBAY_EMBEDDING_PROVIDER": "invented-host/bf16",
        "BORROWBAY_LIBRARY_PATH": str(library),
    }
    result = subprocess.run(  # noqa: S603
        [sys.executable, "-m", "borrowbay", *(arguments or ["build-vectors"])],
        cwd=library.parent,
        env=environment | changes,
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
    )
    for part in (KEY, "planted", "Traceback"):
        assert part not in result.stdout + result.stderr
    return result


@pytest.mark.task("ENB-15")
def test_command_writes_one_vector_for_each_passage(
    library: Path, provider: FakeProvider
) -> None:
    first = run(library, provider.url)

    file = library / "vectors.npz"
    assert (first.returncode, first.stdout) == (
        0,
        f"{file}: 5 passages, 5 new vectors\n",
    )
    with np.load(file, allow_pickle=False) as stored:
        assert stored["vectors"].shape == (5, 1024)
        assert str(stored["model"]) == "invented/embedder"
        assert str(stored["provider"]) == "invented-host/bf16"
    (request,) = provider.requests
    assert len(request.json["input"]) == 5
    assert request.json["input"][-1] == f"Rules of D-1\n{TEXT}"
    before = file.read_bytes()

    second = run(library, provider.url)

    assert (second.returncode, second.stdout) == (
        0,
        f"{file}: 5 passages, 0 new vectors\n",
    )
    assert len(provider.requests) == 1
    assert file.read_bytes() == before
    assert not (library.parent / "data" / "library-index.db").exists()


@pytest.mark.task("ENB-15")
def test_failure_leaves_the_old_file_and_gives_one_sentence(
    library: Path, provider: FakeProvider
) -> None:
    file = library / "vectors.npz"
    run(library, provider.url)
    before = file.read_bytes()
    write_library(library, (entry("D-1"), "Another planted text."))
    provider.answer = gives(503, json.dumps({"error": {"message": KEY}}).encode())

    result = run(library, provider.url)

    assert result.returncode == 1
    assert result.stdout == ""
    assert result.stderr.splitlines()[-1] == (
        "This command built no vectors and changed no file: "
        "the embedding service: unavailable"
    )
    assert len(provider.requests) == 2  # one of each command
    assert file.read_bytes() == before
    assert sorted(library.iterdir()) == sorted(
        [file, library / "manifest.json", library / "D-1.md"]
    )


@pytest.mark.task("ENB-15")
def test_command_asks_again_after_too_many_requests(
    library: Path, provider: FakeProvider
) -> None:
    def busy_two_times(request: Received) -> Answer:
        is_busy = len(provider.requests) < 3
        return gives(429, headers={"Retry-After": "0"}) if is_busy else good(request)

    provider.answer = by_request(busy_two_times)

    result = run(library, provider.url)

    assert (result.returncode, result.stdout) == (
        0,
        f"{library / 'vectors.npz'}: 5 passages, 5 new vectors\n",
    )
    first, second, third = [request.body for request in provider.requests]
    assert first == second == third


@pytest.mark.task("ENB-15")
def test_command_stops_after_three_tries(library: Path, provider: FakeProvider) -> None:
    (library / "vectors.npz").write_bytes(b"old")
    provider.answer = gives(429, KEY.encode(), {"Retry-After": "0"})

    result = run(library, provider.url)

    assert result.returncode == 1
    assert result.stderr.splitlines()[-1].endswith(": unavailable")
    assert len(provider.requests) == 3
    assert (library / "vectors.npz").read_bytes() == b"old"


@pytest.mark.task("ENB-15")
@pytest.mark.parametrize(
    ("missing", "reason"),
    [
        ("BORROWBAY_EMBEDDING_MODEL", "set BORROWBAY_EMBEDDING_MODEL"),
        ("BORROWBAY_LLM_API_KEY", "the embedding service: not_configured"),
    ],
)
def test_command_needs_a_model_and_a_key(
    library: Path, provider: FakeProvider, missing: str, reason: str
) -> None:
    changes = {missing: ""}
    if "MODEL" in missing:
        changes["BORROWBAY_EMBEDDING_PROVIDER"] = ""

    result = run(library, provider.url, **changes)

    assert result.returncode == 1
    assert result.stderr.splitlines()[-1].endswith(f": {reason}")
    assert provider.requests == []
    assert not (library / "vectors.npz").exists()


@pytest.mark.task("ENB-15", "BR-47")
def test_wrong_library_stops_the_command(library: Path, provider: FakeProvider) -> None:
    write_library(library, (entry("D-1", scope=["ANV-01"]), "Text."))

    result = run(library, provider.url)

    assert result.returncode == 1
    assert "D-1" in result.stderr.splitlines()[-1]
    assert provider.requests == []


@pytest.mark.task("ENB-15")
@pytest.mark.skipif(sys.platform == "win32", reason="Windows has no SIGINT for this")
def test_interrupted_command_leaves_the_old_file(
    library: Path, provider: FakeProvider
) -> None:
    provider.answer = never_answers
    environment = os.environ | {
        "BORROWBAY_LLM_API_KEY": KEY,
        "BORROWBAY_LLM_BASE_URL": provider.url,
        "BORROWBAY_LLM_MODEL": "invented/model",
        "BORROWBAY_EMBEDDING_MODEL": "invented/embedder",
        "BORROWBAY_LIBRARY_PATH": str(library),
    }
    (library / "vectors.npz").write_bytes(b"old")

    with subprocess.Popen(
        [sys.executable, "-m", "borrowbay", "build-vectors"],
        cwd=library.parent,
        env=environment,
        stderr=subprocess.PIPE,
        text=True,
    ) as command:
        assert provider.called.wait(10)
        command.send_signal(signal.SIGINT)
        _, printed = command.communicate(timeout=10)

    assert command.returncode == 1
    assert printed.splitlines()[-1].endswith("changed no file: interrupted")
    assert "Traceback" not in printed
    assert (library / "vectors.npz").read_bytes() == b"old"


@pytest.mark.task("ENB-15")
def test_unknown_command_is_refused(library: Path, provider: FakeProvider) -> None:
    result = run(library, provider.url, "build-everything")

    assert result.returncode == 2
    assert "build-everything" in result.stderr


@pytest.mark.task("ENB-02", "ENB-15")
def test_wrong_setting_stops_the_command_and_is_named(
    library: Path, provider: FakeProvider
) -> None:
    result = run(library, provider.url, BORROWBAY_PORT="1")

    assert result.returncode == 1
    assert result.stderr.startswith("BORROWBAY_PORT: ")
