"""Builds all objects of the application. No other module does so."""

import logging
import sqlite3
from collections.abc import Callable
from dataclasses import dataclass
from functools import partial

from fastapi import FastAPI

from borrowbay.clock import Clock, FixedClock
from borrowbay.documents.build_vectors import build_vectors
from borrowbay.documents.hosted import HostedEmbedder, HostedReranker
from borrowbay.documents.retrieval import (
    Embedder,
    LibrarySearch,
    Reranker,
    indexed_passages,
)
from borrowbay.documents.store import approved_documents
from borrowbay.documents.vectors import FILE_NAME
from borrowbay.http import build_http
from borrowbay.ids import IdSource, RandomIds
from borrowbay.llm.openrouter import HostedLlmClient
from borrowbay.llm.port import LanguageModel
from borrowbay.request_log import FileRequestLog, RequestLog
from borrowbay.schedule.reader import ScheduleReader, connect_read_only
from borrowbay.schedule.writer import BookingService, connect_writable
from borrowbay.session import SessionStore
from borrowbay.settings import Settings
from borrowbay.turns.decisions import DecisionTurns
from borrowbay.turns.messages import MessageTurns

WAITS_OF_THE_BUILD = (5, 20)  # seconds, after a 429: a failed build loses paid work

logger = logging.getLogger(__name__)


@dataclass(frozen=True, slots=True)
class Parts:
    llm: LanguageModel
    embedder: Embedder
    reranker: Reranker
    clock: Clock
    ids: IdSource
    connect_read: Callable[[], sqlite3.Connection]
    connect_write: Callable[[], sqlite3.Connection]  # for schedule/writer.py only
    sessions: SessionStore
    log: RequestLog


def real_parts(settings: Settings) -> Parts:
    ids = RandomIds()
    return Parts(
        llm=HostedLlmClient(settings),
        embedder=HostedEmbedder(settings),
        reranker=HostedReranker(settings),
        clock=FixedClock(settings.clock),
        ids=ids,
        connect_read=partial(connect_read_only, settings.database_path),
        connect_write=partial(connect_writable, settings.database_path),
        sessions=SessionStore(ids),
        log=FileRequestLog(settings.log_path),
    )


def library_search(settings: Settings, parts: Parts) -> LibrarySearch | None:
    """Bookings do not need the library, so the application starts without it."""
    try:
        return LibrarySearch(
            approved_documents(),
            settings.library_path,
            settings.index_path,
            settings.retrieval_mode,
            parts.embedder,
            parts.reranker,
            settings.embedding_model,
        )
    except Exception as error:  # noqa: BLE001 - bookings go on, whatever the cause
        logger.error("Rule questions get no answer. Cannot use the library: %s", error)
        return None


async def build_vector_file(settings: Settings) -> str:
    """The command `build-vectors`. The result is a line for the console."""
    if settings.embedding_model is None:
        raise ValueError("set BORROWBAY_EMBEDDING_MODEL")
    passages = indexed_passages(approved_documents(), settings.library_path)
    file = settings.library_path / FILE_NAME
    number = await build_vectors(
        passages,
        HostedEmbedder(settings, WAITS_OF_THE_BUILD),
        file,
        settings.embedding_model,
        settings.embedding_provider,
    )
    return f"{file}: {len(passages)} passages, {number} new vectors"


def create_app(settings: Settings, parts: Parts) -> FastAPI:
    bookings = BookingService(parts.connect_write, parts.clock)
    try:
        bookings.create_if_empty()
    except sqlite3.Error as error:
        logger.error("Cannot open the database %s: %s", settings.database_path, error)
    reader = ScheduleReader(parts.connect_read)
    messages = MessageTurns(
        sessions=parts.sessions,
        llm=parts.llm,
        reader=reader,
        search=library_search(settings, parts),
        log=parts.log,
        clock=parts.clock,
        ids=parts.ids,
        turn_limit_seconds=settings.turn_limit_seconds,
        answer_steps=settings.answer_steps,
    )
    decisions = DecisionTurns(
        sessions=parts.sessions,
        bookings=bookings,
        reader=reader,
        log=parts.log,
        ids=parts.ids,
    )
    return build_http(parts.sessions, messages, decisions, parts.clock)
