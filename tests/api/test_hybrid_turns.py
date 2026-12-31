"""Whole rule turns with the three hosted services on 127.0.0.1 (US-026, C-14)."""

import asyncio
import json
import logging
import time
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field, replace
from typing import Any

import pytest

from borrowbay.app import create_app, library_search, real_parts
from borrowbay.documents.library import library_passages, with_heading
from borrowbay.documents.store import approved_documents
from borrowbay.domain import EquipmentId
from borrowbay.schedule.reader import ScheduleReader
from borrowbay.session import Context
from borrowbay.settings import Settings
from borrowbay.turns.messages import MessageTurns
from tests.support import views
from tests.support.app import Chat, build, client, open_chat
from tests.support.library import entry, write_library
from tests.support.llm import ScriptedLlm
from tests.support.proposals import answer, checked, reservation, rule_question
from tests.support.provider import (
    Answer,
    FakeProvider,
    Received,
    by_request,
    embeddings,
    fake_provider,
    gives,
    gives_json,
    never_answers,
    ranking,
    replies,
)
from tests.support.vectors import (
    MODEL,
    ScriptedEmbedder,
    ScriptedReranker,
    by_words,
)
from tests.support.vectors import build as build_file

KEY = "invented-key-for-search-135790"
QUESTION = "May a friend come with me?"
MESSAGE = "Can I bring a friend tomorrow?"
VISITORS = "A guest stays with a member at all times."
OLD = "A planted-old guest needs no member."
NOTE = "A planted-note: I always bring guests."
VECTOR_OF = by_words({"guest": (1, 0), "friend": (1, 0.1), "penalty": (0, 1)})
SECTIONS = "\n\n".join(f"## {number} Part\n\nRule {number}." for number in range(1, 40))


@dataclass
class Services:
    """What each service answers. The names are the last parts of the paths."""

    embeddings: Callable[[Received], Answer]
    rerank: Callable[[Received], Answer]
    sources: list[str] = field(default_factory=lambda: ["P5#001"])
    searches: list[str] = field(default_factory=list)

    def completions(self, request: Received) -> Answer:
        name = request.json["response_format"]["json_schema"]["name"]
        if name == "compose":
            return replies(answer("answered", ("With you.", self.sources)))
        if name == "plan":
            return replies(json.dumps({"searches": self.searches}))
        if name == "verify":
            return replies(checked(True))
        operation: dict[str, Any] = {
            "type": "SEARCH_DOCUMENTS",
            "question": QUESTION,
            "equipment": None,
            "date": None,
            "start_time": None,
            "duration_minutes": None,
            "booking_id": None,
            "missing": [],
        }
        return replies(json.dumps({"outcome": "operation", "operations": [operation]}))

    def __call__(self, request: Received) -> Answer:
        chosen: Answer = getattr(self, request.path.rpartition("/")[2])(request)
        return chosen


def good_embeddings(request: Received) -> Answer:
    return gives_json(embeddings([VECTOR_OF(text) for text in request.json["input"]]))


def good_ranking(request: Received) -> Answer:
    texts = request.json["documents"]
    return gives_json(ranking([1.0 if "guest" in text else -1.0 for text in texts]))


@pytest.fixture
def services() -> Services:
    return Services(good_embeddings, good_ranking)


@pytest.fixture
def provider(services: Services) -> Iterator[FakeProvider]:
    with fake_provider(by_request(services)) as running:
        yield running


@pytest.fixture
def hybrid(settings: Settings, provider: FakeProvider) -> Settings:
    """A library with vectors, and the settings of the three services."""
    library = write_library(
        settings.library_path,
        (entry("P5", title="Visitors", replaces="P5-V1"), f"{VISITORS}\n\n{SECTIONS}"),
        (entry("P5-V1", status="superseded"), OLD),
        (entry("N7", approved=False, source_type="member_note"), NOTE),
    )
    passages = [*map(with_heading, approved_documents()), *library_passages(library)]
    build_file(library / "vectors.npz", passages, ScriptedEmbedder(VECTOR_OF))
    return Settings(
        llm_api_key=KEY,
        llm_base_url=provider.url,
        llm_model="invented/model",
        embedding_model=MODEL,
        rerank_model="invented/reranker",
        retrieval_timeout_seconds=0.5,
        answer_steps="compose",
        database_path=settings.database_path,
        log_path=settings.log_path,
        library_path=library,
        index_path=settings.index_path,
    )


@contextmanager
def chat_with(settings: Settings, **changes: Any) -> Iterator[Chat]:
    parts = replace(real_parts(settings), **changes)
    with client(create_app(settings, parts)) as http:
        yield open_chat(http, settings, parts)


def requests_of(provider: FakeProvider, name: str) -> list[Received]:
    return [item for item in provider.requests if item.path.endswith(name)]


def compose_request(provider: FakeProvider) -> Any:
    return requests_of(provider, "completions")[-1].user_message


# Both services


@pytest.mark.ac("AC-026-05", "AC-026-10")
def test_answer_comes_from_a_passage_in_other_words(
    hybrid: Settings, provider: FakeProvider
) -> None:
    with chat_with(hybrid) as chat:
        reply = chat.send(MESSAGE)["reply"]

    assert reply["text"] == "With you."
    assert [item["passage"] for item in reply["citations"]] == [VISITORS]
    assert [item.path.rpartition("/")[2] for item in provider.requests] == [
        "completions",
        "embeddings",
        "rerank",
        "completions",
    ]
    passages = compose_request(provider)["passages"]
    assert len(passages) == 8
    assert passages[0]["id"] == "P5#001"


@pytest.mark.ac("AC-026-10", "AC-026-01")
def test_only_search_texts_question_and_approved_passages_leave(
    hybrid: Settings, provider: FakeProvider
) -> None:
    with chat_with(hybrid) as chat:
        chat.send("An earlier planted-message about the penalty")
        chat.switch("leo")
        provider.requests.clear()
        chat.send(MESSAGE)

    (embedding,) = requests_of(provider, "embeddings")
    assert embedding.json == {
        "model": MODEL,
        "input": [MESSAGE],
        "dimensions": 1024,
        "encoding_format": "float",
    }
    (reranking,) = requests_of(provider, "rerank")
    passages = library_passages(hybrid.library_path)
    approved = {
        item.indexed_text
        for item in (*map(with_heading, approved_documents()), *passages)
    }
    documents = reranking.json["documents"]
    assert set(reranking.json) == {"model", "query", "documents"}
    assert reranking.json["query"] == QUESTION
    assert len(documents) == len(set(documents)) == 30
    assert set(documents) <= approved
    everything = b"".join(item.body for item in provider.requests)
    for part in (b"planted", b"Maya", b"Leo", b"B101", b"B102", KEY.encode()):
        assert part not in everything


@pytest.mark.ac("AC-026-10")
def test_name_of_the_instrument_is_in_the_search_text_only(
    hybrid: Settings, provider: FakeProvider
) -> None:
    llm = ScriptedLlm()
    llm.will_give(rule_question(question=QUESTION, equipment="LCR-01"))
    llm.will_compose(answer("not_found"))
    with chat_with(hybrid, llm=llm) as chat:
        chat.state().context = Context(EquipmentId("LCR-01"))
        chat.send(MESSAGE)

    (embedding,) = requests_of(provider, "embeddings")
    (text,) = embedding.json["input"]
    assert text.startswith(f"{MESSAGE} ")
    assert "LCR" in text
    assert requests_of(provider, "rerank")[0].json["query"] == QUESTION


@pytest.mark.ac("AC-003-02")
@pytest.mark.task("BR-24")
def test_question_without_an_answer_gets_the_fixed_sentence_from_compose(
    hybrid: Settings,
) -> None:
    llm = ScriptedLlm()
    llm.will_give(rule_question(question="What is it?"))
    llm.will_compose(answer("not_found"))

    with chat_with(hybrid, llm=llm) as chat:
        reply = chat.send("What is it?")["reply"]

    assert reply == views.NOT_FOUND
    assert len(llm.compose_requests[0].passages) == 8
    llm.expect_all_used()


# Without a service

FAULTS: dict[str, Callable[[Received], Answer]] = {
    "error": lambda _: gives(503, KEY.encode()),
    "error in a 200": lambda _: gives_json({"error": {"message": KEY}}),
    "slow": lambda _: never_answers,
    "not complete": lambda _: gives_json({"data": [], "results": []}),
}


def expect_a_fallback(
    hybrid: Settings,
    caplog: pytest.LogCaptureFixture,
    capfd: pytest.CaptureFixture[str],
    name: str,
) -> None:
    caplog.set_level(logging.DEBUG)

    with chat_with(hybrid) as chat:
        reply = chat.send("Is there a penalty for a guest?")["reply"]
        entries = chat.entries

    assert reply["text"] == "With you."
    lines = [line for line in caplog.messages if "fallback" in line]
    assert lines == [f"Search fallback: {name}"]
    printed = capfd.readouterr()
    for part in (KEY, "penalty", "friend", "guest stays"):
        assert part not in caplog.text + printed.out + printed.err
    (logged,) = entries
    assert not logged["decision"].startswith("failed")


@pytest.mark.ac("AC-026-06")
@pytest.mark.parametrize("fault", FAULTS)
def test_answer_without_embedding(
    hybrid: Settings,
    provider: FakeProvider,
    services: Services,
    caplog: pytest.LogCaptureFixture,
    capfd: pytest.CaptureFixture[str],
    fault: str,
) -> None:
    services.embeddings = FAULTS[fault]

    expect_a_fallback(hybrid, caplog, capfd, "no_vectors")

    assert len(requests_of(provider, "embeddings")) == 1
    assert compose_request(provider)["passages"][0]["id"] == "P5#001"


@pytest.mark.ac("AC-026-07")
@pytest.mark.parametrize("fault", FAULTS)
def test_answer_without_reranking(
    hybrid: Settings,
    provider: FakeProvider,
    services: Services,
    caplog: pytest.LogCaptureFixture,
    capfd: pytest.CaptureFixture[str],
    fault: str,
) -> None:
    services.rerank = FAULTS[fault]

    expect_a_fallback(hybrid, caplog, capfd, "no_reranking")

    (reranking,) = requests_of(provider, "rerank")
    texts = {item.indexed_text: item.passage for item in passages_of(hybrid)}
    first = [texts[text].passage_id for text in reranking.json["documents"][:8]]
    sent = [item["id"] for item in compose_request(provider)["passages"]]
    assert sent == first


def passages_of(settings: Settings) -> list[Any]:
    long = library_passages(settings.library_path)
    return [*map(with_heading, approved_documents()), *long]


@pytest.mark.ac("AC-026-06", "AC-026-08")
def test_application_without_models_and_vectors_uses_the_full_text(
    settings: Settings, llm: ScriptedLlm, caplog: pytest.LogCaptureFixture
) -> None:
    """Another host has no default models, and this library has no vector file."""
    llm.will_give(rule_question())
    llm.will_compose(answer("answered", ("No.", ["P1"])))
    assert settings.retrieval_mode == "hybrid_rerank"
    app, parts = build(settings, llm)

    with client(app) as http:
        reply = open_chat(http, settings, parts).send("Is there a penalty?")["reply"]

    assert reply["text"] == "No."
    lines = [line for line in caplog.messages if "ector" in line or "rerank" in line]
    assert lines == [
        "Vectors: 0 of 4 passages have one, 0 stored vectors are not used",
        "Search fallback: no_vectors",
        "Search fallback: no_reranking",
    ]


# Several searches (C-14, step 5)

SEARCHES = ["guest rules", "penalty", "camera accessories"]


@pytest.fixture
def planned(hybrid: Settings, services: Services) -> Settings:
    services.searches = SEARCHES
    return hybrid.model_copy(update={"answer_steps": "full"})


@pytest.mark.ac("AC-026-10", "AC-027-01")
def test_each_planned_search_has_its_own_reranking(
    planned: Settings, provider: FakeProvider
) -> None:
    with chat_with(planned) as chat:
        reply = chat.send(MESSAGE)["reply"]

    assert reply["text"] == "With you."
    (embedding,) = requests_of(provider, "embeddings")
    assert embedding.json["input"] == SEARCHES
    rerankings = [item.json for item in requests_of(provider, "rerank")]
    assert sorted(item["query"] for item in rerankings) == sorted(SEARCHES)
    texts = {item.indexed_text for item in passages_of(planned)}
    assert all(set(item["documents"]) <= texts for item in rerankings)


@pytest.mark.ac("AC-027-01")
@pytest.mark.parametrize("planned_texts", [["penalty"], ["penalty", " penalty\n"]])
def test_one_planned_search_is_reranked_with_the_question(
    planned: Settings,
    provider: FakeProvider,
    services: Services,
    planned_texts: list[str],
) -> None:
    services.searches = planned_texts

    with chat_with(planned) as chat:
        chat.send(MESSAGE)

    assert requests_of(provider, "embeddings")[0].json["input"] == ["penalty"]
    (reranking,) = requests_of(provider, "rerank")
    assert reranking.json["query"] == QUESTION


@pytest.mark.ac("AC-026-07")
@pytest.mark.parametrize("late", [SEARCHES[:1], SEARCHES])
def test_late_rerankings_take_the_time_of_one(
    planned: Settings,
    services: Services,
    caplog: pytest.LogCaptureFixture,
    late: list[str],
) -> None:
    services.rerank = lambda request: (
        never_answers if request.json["query"] in late else good_ranking(request)
    )

    with chat_with(planned) as chat:
        started = time.monotonic()
        reply = chat.send(MESSAGE)["reply"]

    assert reply["text"] == "With you."
    assert 0.5 <= time.monotonic() - started < 1.4  # three in turn take 1.5 s
    assert caplog.messages.count("Search fallback: no_reranking") == 1


# The parts of the application, and time


@pytest.mark.task("ENB-06")
def test_suite_can_replace_both_services(
    hybrid: Settings, provider: FakeProvider
) -> None:
    embedder = ScriptedEmbedder(VECTOR_OF)
    reranker = ScriptedReranker(len)

    with chat_with(hybrid, embedder=embedder, reranker=reranker) as chat:
        chat.send(MESSAGE)

    assert embedder.calls == [[MESSAGE]]
    assert [question for question, _ in reranker.calls] == [QUESTION]
    assert requests_of(provider, "embeddings") == requests_of(provider, "rerank") == []


@pytest.mark.task("BR-51")
@pytest.mark.parametrize("slow", ["embeddings", "rerank"])
def test_search_ends_with_the_limit_of_the_turn(
    hybrid: Settings, services: Services, slow: str
) -> None:
    setattr(services, slow, lambda _: never_answers)
    short = hybrid.model_copy(
        update={"turn_limit_seconds": 0.6, "retrieval_timeout_seconds": 10}
    )

    with chat_with(short) as chat:
        started = time.monotonic()
        reply = chat.send(MESSAGE)["reply"]

        assert time.monotonic() - started < 2
        assert reply == views.NO_REPLY
        assert chat.state().active_turn_id is None


def wait_for(provider: FakeProvider, name: str, number: int) -> None:
    deadline = time.monotonic() + 5
    while len(requests_of(provider, name)) < number:
        assert time.monotonic() < deadline
        time.sleep(0.01)


@pytest.mark.task("BR-31")
@pytest.mark.parametrize("slow", ["embeddings", "rerank"])
def test_late_turn_does_not_compose(
    hybrid: Settings, provider: FakeProvider, services: Services, slow: str
) -> None:
    def after_a_reset(request: Received) -> Answer:
        chat.state().epoch = 7
        return (
            good_embeddings(request) if slow == "embeddings" else good_ranking(request)
        )

    setattr(services, slow, after_a_reset)

    with chat_with(hybrid) as chat:
        reply = chat.send(MESSAGE)["reply"]

    assert reply == views.DISCARDED
    assert len(requests_of(provider, "completions")) == 1


@pytest.mark.task("BR-51")
@pytest.mark.parametrize(
    ("slow", "steps", "number"),
    [("embeddings", "compose", 1), ("rerank", "compose", 1), ("rerank", "full", 3)],
)
def test_cancelled_turn_ends_each_call(
    hybrid: Settings,
    provider: FakeProvider,
    services: Services,
    caplog: pytest.LogCaptureFixture,
    slow: str,
    steps: str,
    number: int,
) -> None:
    services.searches = SEARCHES
    caplog.set_level(logging.INFO)
    setattr(services, slow, lambda _: never_answers)
    patient = hybrid.model_copy(
        update={"retrieval_timeout_seconds": 10, "answer_steps": steps}
    )
    parts = real_parts(patient)
    messages = MessageTurns(
        sessions=parts.sessions,
        llm=parts.llm,
        reader=ScheduleReader(parts.connect_read),
        search=library_search(patient, parts),
        log=parts.log,
        clock=parts.clock,
        ids=parts.ids,
        answer_steps=patient.answer_steps,
    )

    async def cancel() -> None:
        session = parts.sessions.start()
        turn = asyncio.create_task(messages.send(session.session_id, 1, MESSAGE))
        await asyncio.to_thread(wait_for, provider, slow, number)
        turn.cancel()
        with pytest.raises(asyncio.CancelledError):
            await turn
        assert session.active_turn_id is None

    asyncio.run(cancel())

    name = "embed" if slow == "embeddings" else "rerank"
    lines = [line for line in caplog.messages if f"Search {name}: cancelled, " in line]
    assert len(lines) == number


@pytest.mark.task("BR-51")
def test_bookings_need_no_search_service(
    hybrid: Settings, provider: FakeProvider
) -> None:
    llm = ScriptedLlm()
    llm.will_give(reservation())
    with chat_with(hybrid, llm=llm) as chat:
        review = chat.send("Reserve the signal generator at 11")["reply"]
        assert chat.confirm(review["pending_action_id"])["reply"]["kind"] == "saved"

    assert provider.requests == []
