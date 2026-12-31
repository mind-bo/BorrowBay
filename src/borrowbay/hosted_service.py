"""One careful request to the hosted service, for the LLM and for the search."""

import asyncio
import logging
import math
import time
from collections.abc import Callable
from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any
from urllib.parse import urlsplit

import httpx2
from pydantic_core import from_json

from borrowbay.settings import Settings, is_loopback

MAX_PRINTED = 80
MAX_WAIT_SECONDS = 60

logger = logging.getLogger(__name__)
# At lower levels these two print the headers of a reply, which can repeat the key.
logging.getLogger("httpx2").setLevel(logging.WARNING)
logging.getLogger("httpcore2").setLevel(logging.WARNING)


class FailureKind(StrEnum):
    NOT_CONFIGURED = "not_configured"
    TIMEOUT = "timeout"
    UNAVAILABLE = "unavailable"  # network, 4xx, 5xx, error inside a 200
    INVALID_REPLY = "invalid_reply"


@dataclass(frozen=True, slots=True)
class Call[Result]:
    """`read` makes the result from the JSON of a reply without an error.

    After a 429, the same request goes out again, one time for each of `waits`.
    """

    name: str  # for the console
    path: str
    seconds: float
    body: dict[str, Any] = field(repr=False)
    read: Callable[[Any], Result | FailureKind] = field(repr=False)
    waits: tuple[float, ...] = ()  # in seconds, if the reply names no other


class HostedService:
    """The key and both bodies are in no result, no exception and no frame of one."""

    def __init__(self, settings: Settings) -> None:
        self._base_url = settings.llm_base_url.rstrip("/")
        self._secret = settings.llm_api_key

    async def ask[Result](self, call: Call[Result]) -> Result | FailureKind:
        try:
            for wait in call.waits:
                result, pause = await self._ask(call, wait)
                if pause is None:
                    return result
                await asyncio.sleep(pause)
            result, _ = await self._ask(call)
            return result
        except asyncio.CancelledError as error:
            raise error.with_traceback(None) from None

    async def _ask[Result](
        self, call: Call[Result], wait: float = 0
    ) -> tuple[Result | FailureKind, float | None]:
        """The result and, after a 429, the seconds before another try."""
        started, pause = time.monotonic(), None
        outcome, status, reply = "cancelled", None, None
        try:
            response = await self._post(call)
            if isinstance(response, FailureKind):
                result: Result | FailureKind = response
            else:
                status, reply = response.status_code, _json(response.content)
                result = _read(call, status, reply)
                if status == httpx2.codes.TOO_MANY_REQUESTS:
                    pause = _pause(response.headers.get("Retry-After"), wait)
            outcome = result.value if isinstance(result, FailureKind) else "ok"
            return result, pause
        finally:
            values = reply if isinstance(reply, dict) else {}
            logger.info(
                "%s: %s, status %s, response %s, model %s, %.2f s",
                call.name,
                outcome,
                status or "-",
                self._printable(values.get("id")),
                self._printable(values.get("model")),
                time.monotonic() - started,
            )

    async def _post(self, call: Call[Any]) -> httpx2.Response | FailureKind:
        if not self._key() or not call.body["model"]:
            return FailureKind.NOT_CONFIGURED
        host = urlsplit(self._base_url).hostname or ""
        try:
            async with (
                asyncio.timeout(call.seconds),
                httpx2.AsyncClient(
                    timeout=None,
                    follow_redirects=False,
                    trust_env=not is_loopback(host),
                ) as client,
            ):
                return await client.post(
                    self._base_url + call.path,
                    json=call.body,
                    headers={"Authorization": f"Bearer {self._key()}"},
                )
        except TimeoutError:
            return FailureKind.TIMEOUT
        except Exception:  # noqa: BLE001
            # Any type: a key that no header can hold is an error of the encoder.
            return FailureKind.UNAVAILABLE

    def _key(self) -> str:
        return self._secret.get_secret_value().strip() if self._secret else ""

    def _printable(self, value: Any) -> str:
        if not isinstance(value, str):
            return "-"
        shown = "".join(character for character in value if character.isprintable())
        return shown.replace(self._key(), "[key]")[:MAX_PRINTED]


def pinned(provider: str) -> dict[str, Any]:
    """The routing of OpenRouter to one provider that does not keep the texts."""
    return {"order": [provider], "allow_fallbacks": False, "data_collection": "deny"}


def _json(content: bytes) -> Any:
    try:
        return from_json(content)
    except ValueError:
        return None


def _pause(retry_after: str | None, wait: float) -> float:
    """The seconds of the header. A date or another text gives `wait`."""
    try:
        seconds = float(retry_after or "")
    except ValueError:
        return wait
    is_usable = math.isfinite(seconds) and seconds >= 0
    return min(seconds, MAX_WAIT_SECONDS) if is_usable else wait


def _read[Result](call: Call[Result], status: int, reply: Any) -> Result | FailureKind:
    if status != httpx2.codes.OK:
        return FailureKind.UNAVAILABLE
    if isinstance(reply, dict) and reply.get("error") is not None:
        return FailureKind.UNAVAILABLE
    return call.read(reply)
