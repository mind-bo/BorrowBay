"""The routes, the page and the security headers. No rules of the lab."""

from pathlib import Path
from typing import Annotated, Literal

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import AfterValidator, BaseModel, StrictInt, StringConstraints
from starlette.datastructures import MutableHeaders
from starlette.middleware.trustedhost import TrustedHostMiddleware
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from borrowbay import texts
from borrowbay.clock import Clock
from borrowbay.domain import MemberId, PendingActionId, SessionId
from borrowbay.lab import INSTRUMENTS, MEMBER_NAMES
from borrowbay.replies import (
    MemberView,
    SessionView,
    StartResult,
    StartView,
    TurnResult,
)
from borrowbay.session import SessionStore
from borrowbay.turns.decisions import DecisionTurns
from borrowbay.turns.messages import MessageTurns

WEB = Path(__file__).with_name("web")


def _not_blank(text: str) -> str:
    if not text.strip():
        raise ValueError("the text is blank")
    return text


class EpochBody(BaseModel):
    epoch: StrictInt


class MessageBody(BaseModel):
    epoch: StrictInt
    text: Annotated[
        str, StringConstraints(max_length=2_000), AfterValidator(_not_blank)
    ]


class ReviewBody(BaseModel):
    epoch: StrictInt
    pending_action_id: str


class MemberBody(BaseModel):
    epoch: StrictInt
    member_id: Literal["maya", "leo"]


class ContentSecurityPolicy:
    def __init__(self, app: ASGIApp) -> None:
        self._app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        async def send_with_policy(message: Message) -> None:
            if message["type"] == "http.response.start":
                headers = MutableHeaders(scope=message)
                headers["Content-Security-Policy"] = "default-src 'self'"
            await send(message)

        await self._app(scope, receive, send_with_policy)


def _start_view(clock: Clock) -> StartView:
    return StartView(
        today=clock.today().isoformat(),
        booking_day=clock.booking_day().isoformat(),
        slot_rule=texts.EACH_SLOT,
        instruments=INSTRUMENTS,
        members=tuple(MemberView(*member) for member in MEMBER_NAMES.items()),
        examples=texts.EXAMPLES,
    )


def build_http(
    sessions: SessionStore,
    messages: MessageTurns,
    decisions: DecisionTurns,
    clock: Clock,
) -> FastAPI:
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost"])
    app.add_middleware(ContentSecurityPolicy)

    @app.exception_handler(RequestValidationError)
    async def refuse_body(_: Request, error: RequestValidationError) -> JSONResponse:
        """Name the problems without the input, which JSON cannot always hold."""
        problems = [{"loc": item["loc"], "msg": item["msg"]} for item in error.errors()]
        return JSONResponse({"detail": problems}, status_code=422)

    @app.post("/api/sessions")
    async def start_session() -> StartResult:
        session = await sessions.critical(sessions.start)
        view = SessionView(session.session_id, session.epoch, session.member_id)
        return StartResult(view, _start_view(clock))

    @app.post("/api/sessions/{session_id}/messages")
    async def send_message(session_id: str, body: MessageBody) -> TurnResult:
        return await messages.send(SessionId(session_id), body.epoch, body.text)

    @app.post("/api/sessions/{session_id}/retry")
    async def retry(session_id: str, body: EpochBody) -> TurnResult:
        return await messages.retry(SessionId(session_id), body.epoch)

    @app.post("/api/sessions/{session_id}/confirm")
    async def confirm(session_id: str, body: ReviewBody) -> TurnResult:
        action = PendingActionId(body.pending_action_id)
        return await decisions.confirm(SessionId(session_id), body.epoch, action)

    @app.post("/api/sessions/{session_id}/back")
    async def back(session_id: str, body: ReviewBody) -> TurnResult:
        action = PendingActionId(body.pending_action_id)
        return await decisions.back(SessionId(session_id), body.epoch, action)

    @app.post("/api/sessions/{session_id}/member")
    async def switch_member(session_id: str, body: MemberBody) -> TurnResult:
        member = MemberId(body.member_id)
        return await decisions.switch_member(SessionId(session_id), body.epoch, member)

    @app.post("/api/sessions/{session_id}/reset")
    async def reset(session_id: str, body: EpochBody) -> TurnResult:
        return await decisions.reset(SessionId(session_id), body.epoch)

    @app.get("/")
    async def page() -> FileResponse:
        return FileResponse(WEB / "index.html")

    app.mount("/static", StaticFiles(directory=WEB))
    return app
