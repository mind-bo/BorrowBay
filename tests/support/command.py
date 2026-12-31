"""The application as a real process."""

import socket
import subprocess
from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path


def free_port() -> int:
    with socket.create_server(("127.0.0.1", 0)) as listener:
        port: int = listener.getsockname()[1]
    return port


@dataclass
class Running:
    port: int
    console: str = ""  # complete after the end of the application


@contextmanager
def running(
    command: Sequence[str], folder: Path, environment: dict[str, str]
) -> Iterator[Running]:
    """Start the application, wait until it is ready, and end it after use.

    It gets the given environment and its port, and no other variable.
    """
    application = Running(free_port())
    server = subprocess.Popen(  # noqa: S603
        command,
        cwd=folder,
        env=environment | {"BORROWBAY_PORT": str(application.port)},
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    with server:
        assert server.stdout is not None
        try:
            for line in server.stdout:
                application.console += line
                if "Uvicorn running" in line:
                    break
            else:
                raise AssertionError("The server ended before it was ready")
            yield application
        finally:
            server.terminate()
            application.console += server.stdout.read()
