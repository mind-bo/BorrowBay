"""Maya and Leo with one application, and a test for each of them."""

from collections.abc import Iterator
from dataclasses import replace

import pytest

from borrowbay.app import create_app, real_parts
from borrowbay.settings import Settings
from borrowbay.turns import messages
from tests.support.app import client
from tests.support.client import TwoSessions
from tests.support.clock import Stopwatch
from tests.support.faults import Faults
from tests.support.llm import ScriptedLlm


@pytest.fixture
def two(settings: Settings, llm: ScriptedLlm, faults: Faults) -> Iterator[TwoSessions]:
    parts = replace(
        real_parts(settings),
        llm=llm,
        connect_read=lambda: faults.read(),
        connect_write=lambda: faults.write(),
    )
    with client(create_app(settings, parts)) as http:
        yield TwoSessions.open(http, settings, parts)


@pytest.fixture(params=["maya", "leo"])
def member(request: pytest.FixtureRequest) -> str:
    name: str = request.param
    return name


@pytest.fixture
def stopwatch(monkeypatch: pytest.MonkeyPatch) -> Stopwatch:
    """The time that the application measures for a turn."""
    stopwatch = Stopwatch()
    monkeypatch.setattr(messages, "monotonic", stopwatch)
    return stopwatch
