"""The helper that starts the application must not add to the environment."""

import os
import sys
from pathlib import Path

import pytest

from tests.support.command import running

# One line: the helper ends the process as soon as it has read "Uvicorn running".
PRINT_VARIABLE = (
    "import os, sys;"
    "print('Uvicorn running, variable:', os.environ.get('PLANTED'), file=sys.stderr)"
)


@pytest.mark.task("ENB-01")
def test_caller_can_remove_a_variable(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv("PLANTED", "from outside")
    without = {name: value for name, value in os.environ.items() if name != "PLANTED"}

    with running([sys.executable, "-c", PRINT_VARIABLE], tmp_path, without) as server:
        pass

    assert server.console == "Uvicorn running, variable: None\n"
