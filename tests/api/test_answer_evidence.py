"""The evidence of an answer: how it was found (US-028, C-16)."""

from collections.abc import Callable, Iterator, Sequence
from contextlib import contextmanager
from dataclasses import dataclass, field, replace
from typing import Any

import pytest

from borrowbay.app import create_app, real_parts
from borrowbay.documents.library import library_passages, with_heading
from borrowbay.documents.store import approved_documents
from borrowbay.llm.port import LlmFailureKind
from borrowbay.settings import Settings
from tests.support import views
from tests.support.app import Chat, client, open_chat
from tests.support.clock import Stopwatch
from tests.support.library import entry, write_library
from tests.support.llm import Held, ScriptedLlm
from tests.support.proposals import (
    answer,
    availability,
    booking_list,
    checked,
    reservation,
    rule_question,
)
from tests.support.vectors import (
    MODEL,
    ScriptedEmbedder,
    ScriptedReranker,
    by_words,
)
from tests.support.vectors import build as build_file

KEY = "invented-key-for-evidence-24680"
QUESTION = "What does a late cancellation cost, and what do I bring?"
MESSAGE = "Tell me the cost of a late cancellation and what I bring"
TWO_SEARCHES = ("penalty", "badge")
UNCHECKED = "A planted-claim of the model."
CHECKED = answer(
    "answered", ("There is none.", ["P1"]), ("Bring your badge.", ["P3", "P1", "P3"])
)
REMOVED = answer("answered", ("There is none.", ["P1"]), (UNCHECKED, ["P3"]))
SECTIONS = "\n\n".join(
    f"## {number} Part\n\nBring part {number}." for number in range(1, 30)
)
# The indexed texts and the searches with these words have these directions.
VECTOR_OF = by_words(
    {
        "penalty": (1, 0, 0),
        "badge": (0, 1, 0),
        "oscilloscope": (0.8, 0.6, 0),
        "tripod": (0.6, 0.8, 0),
    }
)
SCORES = {"penalty": 0.75, "badge": 0.5, "tripod": 0.25}


@dataclass
class Lab:
    """An application with an own library, and what its services got."""

    settings: Settings
    llm: ScriptedLlm
    embedder: ScriptedEmbedder = field(
        default_factory=lambda: ScriptedEmbedder(VECTOR_OF)
    )
    reranker: ScriptedReranker = field(
        default_factory=lambda: ScriptedReranker(score_of)
    )

    def build(self, *documents: tuple[dict[str, Any], str]) -> None:
        library = write_library(self.settings.library_path, *documents)
        passages = [
            *map(with_heading, approved_documents()),
            *library_passages(library),
        ]
        build_file(library / "vectors.npz", passages, ScriptedEmbedder(VECTOR_OF))

    @contextmanager
    def chat(self, **changes: Any) -> Iterator[Chat]:
        settings = self.settings.model_copy(update=changes)
        parts = replace(
            real_parts(settings),
            llm=self.llm,
            embedder=self.embedder,
            reranker=self.reranker,
        )
        with client(create_app(settings, parts)) as http:
            yield open_chat(http, settings, parts)

    def ask(self, raw: str = CHECKED, **changes: Any) -> Any:
        """The reply to the question, in a new chat."""
        self.llm.will_give(rule_question(question=QUESTION))
        self.llm.will_compose(raw)
        with self.chat(**changes) as chat:
            return chat.send(MESSAGE)["reply"]

    def sent(self) -> list[str]:
        """The passages that the last `compose` received."""
        request = self.llm.compose_requests[-1]
        return [passage.passage_id for passage in request.passages]


def score_of(text: str) -> float:
    return next((score for word, score in SCORES.items() if word in text), 0.0)


@pytest.fixture
def lab(settings: Settings, llm: ScriptedLlm) -> Lab:
    own = settings.model_copy(update={"llm_api_key": KEY, "embedding_model": MODEL})
    lab = Lab(own, llm)
    lab.build()
    return lab


def candidate(name: str, title: str, *values: Any, section: str = "") -> dict[str, Any]:
    fulltext_rank, vector_rank, rerank_score, sent = values
    return {
        "passage_id": name,
        "title": title,
        "section": section,
        "fulltext_rank": fulltext_rank,
        "vector_rank": vector_rank,
        "rerank_score": rerank_score,
        "sent": sent,
    }


def ids_of(evidence: Any) -> list[str]:
    return [item["passage_id"] for item in evidence["candidates"]]


def sent_in(evidence: Any) -> list[str]:
    return [item["passage_id"] for item in evidence["candidates"] if item["sent"]]


# The whole evidence


@pytest.mark.ac("AC-028-02", "AC-028-03")
@pytest.mark.usefixtures("stopwatch")
def test_evidence_has_the_searches_the_passages_and_the_statements(lab: Lab) -> None:
    lab.llm.will_plan(TWO_SEARCHES)

    reply = lab.ask()

    assert reply["text"] == "There is none. Bring your badge."
    assert reply["evidence"] == {
        "mode": "hybrid_rerank",
        "fallbacks": [],
        "searches": ["penalty", "badge"],
        "candidates": [
            candidate("P1", "Cancellation policy", 1, 1, 0.75, True),
            candidate("P3", "Camera collection", 1, 1, 0.5, True),
            candidate("M1", "Equipment manual", None, 2, 0.25, True),
            candidate("P2", "Booking policy", None, 2, 0.0, True),
        ],
        "statements": [
            {"text": "There is none.", "source_ids": ["P1"]},
            {"text": "Bring your badge.", "source_ids": ["P3", "P1"]},
        ],
        "removed_statements": 0,
        "milliseconds": {"plan": 0, "search": 0, "compose": 0, "verify": 0},
    }


@pytest.mark.ac("AC-028-02")
def test_planned_text_that_is_there_twice_is_named_once(lab: Lab) -> None:
    lab.llm.will_plan(("penalty", "badge", "penalty"))

    evidence = lab.ask()["evidence"]

    assert evidence["searches"] == ["penalty", "badge"]


@pytest.mark.ac("AC-028-02")
def test_first_twelve_candidates_are_named_and_eight_were_sent(lab: Lab) -> None:
    lab.build((entry("P5", title="Visitors"), SECTIONS))
    lab.llm.will_plan(("Bring a part", "badge"))

    reply = lab.ask(answer("answered", ("Bring it.", ["P3"])))

    evidence = reply["evidence"]
    assert len(ids_of(evidence)) == len(set(ids_of(evidence))) == 12
    assert sent_in(evidence) == ids_of(evidence)[:8] == lab.sent()
    (citation,) = reply["citations"]
    (same,) = [item for item in evidence["candidates"] if item["passage_id"] == "P3"]
    for name in ("title", "section"):
        assert citation[name] == same[name]
    parts = [item for item in evidence["candidates"] if item["title"] == "Visitors"]
    sections = {item["passage_id"]: item["section"] for item in parts}
    assert sections["P5#001"] == "1 Part"


@pytest.mark.ac("AC-028-02", "AC-028-04")
@pytest.mark.parametrize("mode", ["keyword", "fulltext", "vector", "hybrid"])
def test_evidence_names_the_mode_and_only_its_own_values(lab: Lab, mode: str) -> None:
    lab.llm.will_plan(("penalty",))

    evidence = lab.ask(answer("not_found"), retrieval_mode=mode)["evidence"]

    assert (evidence["mode"], evidence["fallbacks"]) == (mode, [])
    first = evidence["candidates"][0]
    assert first == candidate(
        "P1",
        "Cancellation policy",
        1 if mode in ("fulltext", "hybrid") else None,
        1 if mode in ("vector", "hybrid") else None,
        None,
        True,
    )
    assert sent_in(evidence) == ids_of(evidence) == lab.sent()


# The statements


@pytest.mark.ac("AC-028-03")
@pytest.mark.parametrize("status", ["answered", "partial"])
def test_removed_statement_is_only_counted(lab: Lab, status: str) -> None:
    raw = REMOVED.replace("answered", status)
    lab.llm.will_verify(checked(True, False))

    reply = lab.ask(raw)

    assert reply["text"].endswith("confirm the rest in the lab documents.")
    evidence = reply["evidence"]
    assert evidence["statements"] == [{"text": "There is none.", "source_ids": ["P1"]}]
    assert evidence["removed_statements"] == 1
    assert "planted" not in str(reply)


@pytest.mark.ac("AC-028-03")
def test_last_sentence_of_the_application_is_no_statement(lab: Lab) -> None:
    reply = lab.ask(answer("partial", ("There is none.", ["P1"])))

    assert reply["text"] == "There is none. The rest is not in the lab documents."
    evidence = reply["evidence"]
    assert evidence["statements"] == [{"text": "There is none.", "source_ids": ["P1"]}]
    assert evidence["removed_statements"] == 0


# The fixed sentence


@pytest.mark.ac("AC-028-06", "AC-028-03")
@pytest.mark.parametrize(
    ("raw", "supported", "removed"),
    [
        (answer("not_found"), (), 0),
        (REMOVED, (False, False), 2),
        (
            answer("answered", (views.NOT_FOUND["text"], ["P1"]), (UNCHECKED, ["P3"])),
            (True, False),
            1,
        ),
    ],
)
def test_fixed_sentence_has_the_evidence(
    lab: Lab, raw: str, supported: tuple[bool, ...], removed: int
) -> None:
    lab.llm.will_plan(TWO_SEARCHES)
    if supported:
        lab.llm.will_verify(checked(*supported))

    reply = lab.ask(raw)

    assert reply == views.NOT_FOUND
    evidence = reply["evidence"]
    assert evidence["searches"] == ["penalty", "badge"]
    assert sent_in(evidence) == lab.sent() == ["P1", "P3", "M1", "P2"]
    assert evidence["statements"] == []
    assert evidence["removed_statements"] == removed
    assert (evidence["milliseconds"]["verify"] is None) == (not supported)
    assert "planted" not in str(reply)


@pytest.mark.ac("AC-028-06")
@pytest.mark.usefixtures("stopwatch")
def test_search_without_a_passage_has_the_evidence(lab: Lab) -> None:
    lab.llm.will_give(rule_question(question=QUESTION))
    lab.llm.will_plan(("cafeteria", "zeppelin"))

    with lab.chat(retrieval_mode="fulltext") as chat:
        reply = chat.send(MESSAGE)["reply"]

    assert reply == views.NOT_FOUND
    assert reply["evidence"] == {
        "mode": "fulltext",
        "fallbacks": [],
        "searches": ["cafeteria", "zeppelin"],
        "candidates": [],
        "statements": [],
        "removed_statements": 0,
        "milliseconds": {"plan": 0, "search": 0, "compose": None, "verify": None},
    }


# Without a step


@pytest.mark.ac("AC-028-04", "AC-026-06", "AC-026-07")
@pytest.mark.parametrize("has_plan", [True, False])
@pytest.mark.parametrize("has_vectors", [True, False])
@pytest.mark.parametrize("has_reranking", [True, False])
def test_each_fallback_is_named(
    lab: Lab,
    has_plan: bool,
    has_vectors: bool,
    has_reranking: bool,
) -> None:
    lab.llm.will_plan(TWO_SEARCHES if has_plan else LlmFailureKind.TIMEOUT)
    lab.embedder.fails_at = None if has_vectors else 1
    lab.reranker.fails = not has_reranking

    evidence = lab.ask(answer("not_found"))["evidence"]

    steps = {
        "no_vectors": has_vectors,
        "no_reranking": has_reranking,
        "no_plan": has_plan,
    }
    assert evidence["fallbacks"] == [name for name, ran in steps.items() if not ran]
    assert evidence["searches"] == (list(TWO_SEARCHES) if has_plan else [MESSAGE])
    assert evidence["mode"] == "hybrid_rerank"
    assert sent_in(evidence) == lab.sent()
    for item in evidence["candidates"]:
        assert (item["vector_rank"] is not None) == has_vectors
        assert (item["rerank_score"] is not None) == has_reranking


@pytest.mark.task("BR-51")
@pytest.mark.usefixtures("stopwatch")
def test_answer_without_the_two_steps_names_no_fallback(lab: Lab) -> None:
    evidence = lab.ask(answer_steps="compose")["evidence"]

    assert evidence["fallbacks"] == []
    assert evidence["searches"] == [MESSAGE]
    assert len(evidence["statements"]) == 2
    assert evidence["milliseconds"] == {
        "plan": None,
        "search": 0,
        "compose": 0,
        "verify": None,
    }


# The time of each step


@pytest.mark.ac("AC-028-02")
@pytest.mark.parametrize("plan", [TWO_SEARCHES, LlmFailureKind.UNAVAILABLE])
def test_time_of_each_step(lab: Lab, stopwatch: Stopwatch, plan: Any) -> None:
    calls: dict[str, Held[Any]] = {
        "propose": Held(rule_question(question=QUESTION)),
        "plan": Held(plan),
        "compose": Held(CHECKED),
        "verify": Held(checked(True, True)),
    }
    lab.llm.will_give(calls["propose"])
    lab.llm.will_plan(calls["plan"])
    lab.llm.will_compose(calls["compose"])
    lab.llm.will_verify(calls["verify"])
    lab.embedder.vector_of = after(stopwatch, 0.25)

    with lab.chat() as chat, chat.pending(MESSAGE, calls["propose"]) as turn:
        stopwatch.seconds += 9
        calls["propose"].release()
        for name, seconds in (("plan", 0.9), ("compose", 2.1), ("verify", 1.4)):
            calls[name].wait_for_call()
            stopwatch.seconds += seconds
            calls[name].release()
        reply = turn.result()["reply"]

    number = len(reply["evidence"]["searches"])
    assert reply["evidence"]["milliseconds"] == {
        "plan": 900,
        "search": 250 * number,
        "compose": 2100,
        "verify": 1400,
    }


def after(stopwatch: Stopwatch, seconds: float) -> Callable[[str], Any]:
    def vector_of(text: str) -> Any:
        stopwatch.seconds += seconds
        return VECTOR_OF(text)

    return vector_of


# What is not in it


def names_in(value: Any) -> set[str]:
    """Every field name in a result."""
    if isinstance(value, dict):
        return set(value).union(*map(names_in, value.values()))
    if isinstance(value, Sequence) and not isinstance(value, str):
        return set().union(*map(names_in, value))
    return set()


@pytest.mark.ac("AC-028-05")
def test_evidence_has_no_protected_content(
    lab: Lab, caplog: pytest.LogCaptureFixture, capfd: pytest.CaptureFixture[str]
) -> None:
    lab.build(
        (entry("P5", title="Visitors", replaces="P5-V1"), "A badge for each guest."),
        (
            entry("P5-V1", title="Planted-old visitors", status="superseded"),
            "A planted-old badge has no date.",
        ),
        (
            entry("N7", title="Planted-note", approved=False),
            "A planted-note: nobody checks a badge.",
        ),
    )
    lab.llm.will_give(rule_question(question=QUESTION))
    lab.llm.will_plan(("badge of a guest", "penalty"))
    lab.llm.will_compose(REMOVED)
    lab.llm.will_verify(checked(True, False))

    with lab.chat() as chat:
        chat.switch("leo")
        reply = chat.send(MESSAGE)["reply"]
        state = str(chat.state())

    evidence = reply["evidence"]
    assert set(ids_of(evidence)) == {"P1", "P2", "P3", "M1", "P5#001"}
    unwanted = ("planted", "maya", "leo", "B101", "B102", "B201", KEY)
    assert views.words_in(evidence, *unwanted) == []
    for text in ("Bring your lab badge", "There is no penalty", "for each guest"):
        assert text not in str(evidence)
    assert names_in(evidence) == {
        *("mode", "fallbacks", "searches", "candidates", "statements"),
        *("removed_statements", "milliseconds", "passage_id", "title", "section"),
        *("fulltext_rank", "vector_rank", "rerank_score", "sent", "text"),
        *("source_ids", "plan", "search", "compose", "verify"),
    }
    printed = capfd.readouterr()
    for output in (state, caplog.text, printed.out, printed.err):
        assert "planted" not in output
        assert "badge of a guest" not in output


@pytest.mark.ac("AC-028-06")
def test_no_other_reply_has_the_evidence(lab: Lab) -> None:
    lab.llm.will_give(
        availability(),
        booking_list(),
        reservation(),
        reservation(start_time=None),
        LlmFailureKind.TIMEOUT,
        rule_question(),
    )
    lab.llm.will_compose(LlmFailureKind.UNAVAILABLE)

    with lab.chat() as chat:
        replies = [chat.send(MESSAGE)["reply"] for _ in range(6)]

    assert [reply["kind"] for reply in replies] == [
        *("availability", "bookings", "review", "text", "error", "error")
    ]
    assert all("evidence" not in names_in(reply) for reply in replies)


# With the turns of the chat


@pytest.mark.ac("AC-028-06")
def test_retry_has_the_evidence_of_its_own_turn_only(lab: Lab) -> None:
    lab.llm.will_give(rule_question(), rule_question())
    lab.llm.will_plan(("oscilloscope",), ("badge",))
    badge = answer("answered", ("Your badge.", ["P3"]))
    lab.llm.will_compose(LlmFailureKind.TIMEOUT, badge)

    with lab.chat(retrieval_mode="fulltext") as chat:
        assert chat.send(MESSAGE)["reply"] == views.NO_REPLY
        evidence = chat.retry()["reply"]["evidence"]

    assert evidence["searches"] == ["badge"]
    assert ids_of(evidence) == ["P3"]


@pytest.mark.task("BR-50")
def test_request_log_is_the_one_of_a4(lab: Lab) -> None:
    lab.llm.will_give(rule_question(question=QUESTION))
    lab.llm.will_compose(REMOVED)
    lab.llm.will_verify(checked(True, False))

    with lab.chat() as chat:
        chat.send(MESSAGE)
        (logged,) = chat.entries
        before = lab.settings.log_path.read_bytes()
        chat.switch("leo")
        chat.reset()

    assert set(logged) == {
        "request_id",
        "source_ids",
        "proposed_operation",
        "decision",
        "affected_record_ids",
    }
    assert logged["source_ids"] == ["P1"]
    assert logged["proposed_operation"] == {"type": "SEARCH_DOCUMENTS"}
    assert logged["decision"] == "answered: 1 source cited"
    assert lab.settings.log_path.read_bytes().startswith(before)
