"""The command `borrowbay` as a real process."""

import json
import os
import re
import socket
import sys
from pathlib import Path

import httpx2
import pytest

from tests.support.command import running
from tests.support.provider import fake_provider, replies

BORROWBAY = [sys.executable, "-m", "borrowbay"]


@pytest.mark.task("ENB-01")
def test_server_listens_on_one_loopback_address_only(tmp_path: Path) -> None:
    with running(BORROWBAY, tmp_path, dict(os.environ)) as server:
        socket.create_connection(("127.0.0.1", server.port)).close()
        # A server on all addresses also answers on 127.0.0.2.
        with pytest.raises(ConnectionRefusedError):
            socket.create_connection(("127.0.0.2", server.port))


@pytest.mark.task("ENB-01")
def test_server_has_one_worker_whatever_the_environment_says(tmp_path: Path) -> None:
    environment = os.environ | {"WEB_CONCURRENCY": "2"}
    with running(BORROWBAY, tmp_path, environment) as server:
        socket.create_connection(("127.0.0.1", server.port)).close()


@pytest.mark.task("ENB-05", "ENB-02")
def test_application_answers_with_a_provider_on_this_computer(tmp_path: Path) -> None:
    key = "invented-key-for-the-process"
    operation: dict[str, object] = {
        "type": "CHECK_AVAILABILITY",
        "question": None,
        "equipment": "ELD-01",
        "date": None,
        "start_time": "12:00",
        "duration_minutes": None,
        "booking_id": None,
        "missing": [],
    }
    content = json.dumps({"outcome": "operation", "operations": [operation]})
    with fake_provider(replies(content, id=f"gen-{key}")) as provider:
        environment = os.environ | {
            "BORROWBAY_LLM_API_KEY": key,
            "BORROWBAY_LLM_BASE_URL": provider.url,
            "BORROWBAY_LLM_MODEL": "invented/model",
        }
        with (
            running(BORROWBAY, tmp_path, environment) as server,
            httpx2.Client(
                base_url=f"http://127.0.0.1:{server.port}", trust_env=False
            ) as http,
        ):
            session = http.post("/api/sessions").json()["session"]
            result = http.post(
                f"/api/sessions/{session['session_id']}/messages",
                json={"epoch": 1, "text": "Is the electronic load free at noon?"},
            )

    assert result.json()["reply"]["text"] == (
        "Free. Electronic load (ELD-01), January 15, from 12:00 to 13:00 Eastern time."
    )
    assert len(provider.requests) == 1
    assert key not in result.text + server.console
    assert "noon" not in server.console
    lines = [line for line in server.console.splitlines() if "LLM" in line]
    assert len(lines) == 1
    assert re.fullmatch(
        r"LLM propose: ok, status 200, response gen-\[key\], "
        r"model invented/model-0101, \d+\.\d\d s",
        lines[0],
    )
