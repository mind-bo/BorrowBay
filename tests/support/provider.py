"""A provider on 127.0.0.1 in the place of OpenRouter."""

import json
import threading
from collections.abc import Callable, Iterator, Mapping, Sequence
from contextlib import contextmanager, suppress
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

BYTE_INTERVAL_SECONDS = 0.01
PATIENCE_SECONDS = 3  # then a slow answer ends, so a client without a deadline fails


@dataclass(frozen=True)
class Received:
    method: str
    path: str
    headers: dict[str, str]  # names in lower case
    body: bytes

    @property
    def json(self) -> Any:
        return json.loads(self.body)

    @property
    def user_message(self) -> Any:
        return json.loads(self.json["messages"][1]["content"])


Answer = Callable[[BaseHTTPRequestHandler, threading.Event], None]


@dataclass
class FakeProvider:
    """Gives the same answer to each request until it gets another one."""

    url: str
    answer: Answer
    requests: list[Received] = field(default_factory=list)
    called: threading.Event = field(default_factory=threading.Event)


def gives(
    status: int, body: bytes = b"", headers: Mapping[str, str] | None = None
) -> Answer:
    def answer(handler: BaseHTTPRequestHandler, _: threading.Event) -> None:
        handler.send_response(status)
        for name, value in (headers or {}).items():
            handler.send_header(name, value)
        handler.send_header("Content-Length", str(len(body)))
        handler.end_headers()
        handler.wfile.write(body)

    return answer


def completion(content: Any, **changes: Any) -> dict[str, Any]:
    """The body of a good reply, with changes of its top level."""
    return {
        "id": "gen-invented-1",
        "model": "invented/model-0101",
        "choices": [
            {
                "index": 0,
                "finish_reason": "stop",
                "message": {"role": "assistant", "content": content},
            }
        ],
        "usage": {"prompt_tokens": 11, "completion_tokens": 7, "cost": 0.00001},
    } | changes


def embeddings(vectors: Sequence[Any], **changes: Any) -> dict[str, Any]:
    """The body of a good reply of the embedding service, with changes."""
    return {
        "id": "emb-invented-1",
        "model": "invented/embedder-0101",
        "data": [
            {"index": index, "embedding": vector, "object": "embedding"}
            for index, vector in enumerate(vectors)
        ],
        "usage": {"prompt_tokens": 5},
    } | changes


def ranking(scores: Sequence[Any], **changes: Any) -> dict[str, Any]:
    """The body of a good reply of the reranking service, best first, with changes."""
    order = sorted(range(len(scores)), key=lambda index: scores[index], reverse=True)
    return {
        "id": "rank-invented-1",
        "model": "invented/reranker-0101",
        "results": [
            {
                "index": index,
                "relevance_score": scores[index],
                "document": {"text": "an echo"},
            }
            for index in order
        ],
        "usage": {"search_units": 1},
    } | changes


def gives_json(body: Any) -> Answer:
    return gives(200, json.dumps(body).encode())


def by_request(answer_to: Callable[[Received], Answer]) -> Answer:
    """Another answer for each request."""

    def answer(handler: BaseHTTPRequestHandler, stopped: threading.Event) -> None:
        received: Received = handler.received  # type: ignore[attr-defined]
        answer_to(received)(handler, stopped)

    return answer


def replies(content: Any, **changes: Any) -> Answer:
    return gives_json(completion(content, **changes))


def breaks_the_connection(handler: BaseHTTPRequestHandler, _: threading.Event) -> None:
    handler.send_response(200)
    handler.send_header("Content-Length", "500")
    handler.end_headers()
    handler.wfile.write(b'{"id": "gen-')


def never_answers(_: BaseHTTPRequestHandler, stopped: threading.Event) -> None:
    stopped.wait(PATIENCE_SECONDS)


def answers_byte_by_byte(
    handler: BaseHTTPRequestHandler, stopped: threading.Event
) -> None:
    handler.send_response(200)
    handler.end_headers()
    with suppress(ConnectionError):  # the client ends the call
        for _ in range(int(PATIENCE_SECONDS / BYTE_INTERVAL_SECONDS)):
            if stopped.wait(BYTE_INTERVAL_SECONDS):
                break
            handler.wfile.write(b" ")


@contextmanager
def fake_provider(answer: Answer) -> Iterator[FakeProvider]:
    stopped = threading.Event()

    class Handler(BaseHTTPRequestHandler):
        def _handle(self) -> None:
            length = int(self.headers.get("Content-Length", 0))
            headers = {name.lower(): value for name, value in self.headers.items()}
            self.received = Received(
                self.command, self.path, headers, self.rfile.read(length)
            )
            provider.requests.append(self.received)
            provider.called.set()
            provider.answer(self, stopped)

        do_GET = do_POST = do_CONNECT = _handle

        def log_message(self, format: str, *args: Any) -> None:
            """Keep the console free for the application."""

    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        server.daemon_threads = False  # the end waits for each answer
        provider = FakeProvider(f"http://127.0.0.1:{server.server_port}/v1", answer)
        thread = threading.Thread(target=server.serve_forever, args=(0.01,))
        thread.start()
        try:
            yield provider
        finally:
            stopped.set()
            server.shutdown()
            thread.join()
