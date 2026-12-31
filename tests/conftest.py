import ipaddress
import os
import socket
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pytest

from borrowbay.app import create_app, real_parts
from borrowbay.documents.library import IndexedPassage, library_passages
from borrowbay.settings import LIBRARY, Settings
from tests.support.app import Chat, build, client, open_chat
from tests.support.faults import Faults
from tests.support.library import write_library
from tests.support.llm import ScriptedLlm


def _is_loopback(address: Any) -> bool:
    if not isinstance(address, tuple):
        return True  # a Unix socket
    host = address[0]
    return host == "localhost" or ipaddress.ip_address(host).is_loopback


@pytest.fixture(autouse=True)
def isolated(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """No setting, `.env` or data of the developer, and no outside connection."""
    for name in list(os.environ):
        if name.startswith("BORROWBAY_"):
            monkeypatch.delenv(name)
    monkeypatch.chdir(tmp_path)

    connect = socket.socket.connect

    def connect_to_loopback(self: socket.socket, address: Any) -> None:
        if not _is_loopback(address):
            raise AssertionError(f"A test connects to {address}")
        connect(self, address)

    monkeypatch.setattr(socket.socket, "connect", connect_to_loopback)


@pytest.fixture(scope="session")
def real_passages() -> tuple[IndexedPassage, ...]:
    """The passages of the product library, made one time."""
    return library_passages(LIBRARY)


@pytest.fixture(scope="session")
def real_index(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """The index of the product library. The first test that needs it makes it."""
    return tmp_path_factory.mktemp("index") / "library-index.db"


@pytest.fixture
def settings(tmp_path: Path) -> Settings:
    """Own files, and a library with the short documents only."""
    return Settings(
        database_path=tmp_path / "schedule.db",
        log_path=tmp_path / "log",
        library_path=write_library(tmp_path / "library"),
        index_path=tmp_path / "library-index.db",
    )


@pytest.fixture
def database(settings: Settings) -> Path:
    """A database with the starting schedule."""
    create_app(settings, real_parts(settings))
    return settings.database_path


@pytest.fixture
def faults(settings: Settings) -> Faults:
    return Faults(real_parts(settings))


@pytest.fixture
def llm() -> Iterator[ScriptedLlm]:
    scripted = ScriptedLlm()
    yield scripted
    scripted.expect_all_used()


@pytest.fixture
def chat(settings: Settings, llm: ScriptedLlm) -> Iterator[Chat]:
    app, parts = build(settings, llm)
    with client(app) as http:
        yield open_chat(http, settings, parts)
