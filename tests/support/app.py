"""One application with replaced parts, and one chat with it."""

import json
from collections.abc import Iterator
from concurrent.futures import Future, ThreadPoolExecutor
from contextlib import contextmanager
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any

from fastapi import FastAPI
from starlette.testclient import TestClient

from borrowbay.app import Parts, create_app, real_parts
from borrowbay.domain import SessionId
from borrowbay.llm.port import LanguageModel, Proposal
from borrowbay.session import Session, SessionStore
from borrowbay.settings import Settings
from tests.support.ids import SequentialIds
from tests.support.llm import Held, ScriptedLlm
from tests.support.schedule import Row, all_rows


def build(settings: Settings, llm: LanguageModel) -> tuple[FastAPI, Parts]:
    ids = SequentialIds()
    parts = replace(real_parts(settings), llm=llm, ids=ids, sessions=SessionStore(ids))
    return create_app(settings, parts), parts


def client(app: FastAPI) -> TestClient:
    return TestClient(app, base_url="http://127.0.0.1")


@dataclass
class Chat:
    http: TestClient
    session_id: str
    epoch: int
    settings: Settings
    sessions: SessionStore

    @property
    def database(self) -> Path:
        return self.settings.database_path

    def state(self) -> Session:
        session = self.sessions.find(SessionId(self.session_id))
        assert session is not None
        return session

    @property
    def entries(self) -> list[Any]:
        """The request log."""
        if not self.settings.log_path.exists():
            return []
        lines = self.settings.log_path.read_text(encoding="utf-8").splitlines()
        return [json.loads(line) for line in lines]

    def post(self, action: str, **body: Any) -> Any:
        path = f"/api/sessions/{self.session_id}/{action}"
        response = self.http.post(path, json={"epoch": self.epoch} | body)
        assert response.status_code == 200, response.text
        return response.json()

    def send(self, text: str) -> Any:
        return self.post("messages", text=text)

    @contextmanager
    def pending(self, text: str, held: Held[Any]) -> Iterator[Future[Any]]:
        """Send a message, and release its reply at the end of the block."""
        with ThreadPoolExecutor(1) as pool:
            turn = pool.submit(self.send, text)
            held.wait_for_call()
            try:
                yield turn
            finally:
                held.release()

    def retry(self) -> Any:
        return self.post("retry")

    def confirm(self, pending_action_id: str) -> Any:
        return self.post("confirm", pending_action_id=pending_action_id)

    def back(self, pending_action_id: str) -> Any:
        return self.post("back", pending_action_id=pending_action_id)

    def switch(self, member_id: str) -> Any:
        return self._with_new_epoch(self.post("member", member_id=member_id))

    def reset(self) -> Any:
        return self._with_new_epoch(self.post("reset"))

    def _with_new_epoch(self, result: Any) -> Any:
        self.epoch = result["session"]["epoch"]
        return result


def open_chat(http: TestClient, settings: Settings, parts: Parts) -> Chat:
    response = http.post("/api/sessions")
    assert response.status_code == 200
    session = response.json()["session"]
    return Chat(http, session["session_id"], session["epoch"], settings, parts.sessions)


def ask(chat: Chat, llm: ScriptedLlm, asked: Proposal) -> Any:
    llm.will_give(asked)
    return chat.send("Please help with this slot")["reply"]


def review_of(chat: Chat, llm: ScriptedLlm, asked: Proposal) -> str:
    """The ID of the review that the request opens."""
    reply = ask(chat, llm, asked)
    assert reply["kind"] == "review", reply
    review_id: str = reply["pending_action_id"]
    return review_id


def bookings_of(chat: Chat) -> list[Row]:
    return all_rows(chat.database)["booking"]
