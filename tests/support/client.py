"""Two chats, Maya and Leo, with one application (U9)."""

import threading
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from typing import Any

from starlette.testclient import TestClient

from borrowbay.app import Parts
from borrowbay.settings import Settings
from tests.support.app import Chat, open_chat


def together(*actions: Callable[[], Any]) -> list[Any]:
    """The results of actions that start at the same time."""
    ready = threading.Barrier(len(actions))

    def run(action: Callable[[], Any]) -> Any:
        ready.wait(timeout=5)
        return action()

    with ThreadPoolExecutor(len(actions)) as pool:
        return list(pool.map(run, actions))


@dataclass
class TwoSessions:
    maya: Chat
    leo: Chat

    @classmethod
    def open(cls, http: TestClient, settings: Settings, parts: Parts) -> "TwoSessions":
        maya, leo = (open_chat(http, settings, parts) for _ in range(2))
        leo.switch("leo")
        return cls(maya, leo)

    def confirm_together(self, of_maya: str, of_leo: str) -> list[Any]:
        return together(
            lambda: self.maya.confirm(of_maya), lambda: self.leo.confirm(of_leo)
        )
