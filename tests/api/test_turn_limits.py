"""The limit of a whole message turn (C-09)."""

import json
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import pytest

from borrowbay.documents.retrieval import LibrarySearch, Retrieval
from borrowbay.domain import EquipmentId, OperationType
from borrowbay.llm.port import ComposedAnswer, LlmFailureKind
from borrowbay.session import Context, Continuation
from borrowbay.settings import Settings
from tests.support import views
from tests.support.app import Chat, build, client, open_chat
from tests.support.clock import Stopwatch
from tests.support.llm import Held, ScriptedLlm
from tests.support.proposals import reservation, rule_question

ANSWER = json.dumps(
    {"status": "answered", "statements": [{"text": "No.", "source_ids": ["P1"]}]}
)
EARLIER = Context(EquipmentId("LCR-01"))
UNFINISHED = Continuation(OperationType.CANCEL)
QUESTION = "Is there a penalty?"


@pytest.fixture
def short_chat(settings: Settings, llm: ScriptedLlm) -> Iterator[Chat]:
    """A chat with an application that ends a turn soon."""
    short = settings.model_copy(update={"turn_limit_seconds": 0.2})
    app, parts = build(short, llm)
    with client(app) as http:
        yield with_earlier_state(open_chat(http, short, parts))


def with_earlier_state(chat: Chat) -> Chat:
    chat.state().context = EARLIER
    chat.state().continuation = UNFINISHED
    return chat


def expect_timeout(chat: Chat, reply: object) -> None:
    assert reply == views.NO_REPLY
    assert chat.state().active_turn_id is None
    assert chat.state().pending_action is None
    assert chat.state().context == EARLIER
    assert chat.state().continuation == UNFINISHED
    assert chat.state().retry is not None


@pytest.mark.task("BR-51", "BR-31")
def test_slow_first_call_ends_as_a_timeout(short_chat: Chat, llm: ScriptedLlm) -> None:
    llm.will_give(Held(reservation()), reservation())

    expect_timeout(short_chat, short_chat.send("Reserve it")["reply"])
    second = short_chat.retry()

    assert second["reply"]["kind"] == "review"
    first_entry, second_entry = short_chat.entries
    assert first_entry["decision"] == (
        "failed_llm: the turn failed; the bookings did not change"
    )
    assert first_entry["proposed_operation"] is None
    assert second_entry["decision"].startswith("review_opened: ")


@pytest.mark.task("BR-51", "BR-31")
def test_slow_second_call_ends_as_a_timeout(short_chat: Chat, llm: ScriptedLlm) -> None:
    llm.will_give(rule_question(equipment="CAM-01"))
    llm.will_compose(Held(ANSWER))

    expect_timeout(short_chat, short_chat.send(QUESTION)["reply"])

    (entry,) = short_chat.entries
    assert entry["decision"].startswith("failed_llm: ")
    assert entry["proposed_operation"]["type"] == "SEARCH_DOCUMENTS"


@pytest.mark.task("BR-51")
@pytest.mark.parametrize(("seconds", "in_time"), [(44, True), (46, False)])
def test_two_calls_together_have_90_seconds(
    chat: Chat,
    llm: ScriptedLlm,
    stopwatch: Stopwatch,
    seconds: float,
    in_time: bool,
) -> None:
    with_earlier_state(chat)
    first = Held(rule_question(equipment="CAM-01"))
    second: Held[ComposedAnswer] = Held(ANSWER)
    llm.will_give(first)
    llm.will_compose(second)

    with ThreadPoolExecutor(1) as pool:
        turn = pool.submit(chat.send, QUESTION)
        for call in (first, second):
            call.wait_for_call()
            stopwatch.seconds += seconds
            call.release()
    reply = turn.result()["reply"]

    if in_time:
        assert reply["text"] == "No."
    else:
        expect_timeout(chat, reply)


@pytest.mark.ac("AC-027-09")
@pytest.mark.task("NFR-14", "BR-51")
@pytest.mark.parametrize(("seconds", "in_time"), [(22, True), (23, False)])
def test_four_calls_together_have_90_seconds(
    chat: Chat, llm: ScriptedLlm, stopwatch: Stopwatch, seconds: float, in_time: bool
) -> None:
    with_earlier_state(chat)
    calls: list[Held[Any]] = [
        Held(rule_question(equipment="CAM-01")),
        Held(("penalty",)),
        Held(ANSWER),
        Held((True,)),
    ]
    propose, plan, compose, verify = calls
    llm.will_give(propose)
    llm.will_plan(plan)
    llm.will_compose(compose)
    llm.will_verify(verify)

    with ThreadPoolExecutor(1) as pool:
        turn = pool.submit(chat.send, QUESTION)
        for call in calls:
            call.wait_for_call()
            stopwatch.seconds += seconds
            call.release()
    reply = turn.result()["reply"]

    assert llm.calls == 4
    if in_time:
        assert reply["text"] == "No."
    else:
        expect_timeout(chat, reply)


@pytest.mark.ac("AC-027-09")
@pytest.mark.task("NFR-14", "BR-51")
@pytest.mark.parametrize("step", ["plan", "verify"])
def test_slow_new_call_ends_with_the_turn(
    short_chat: Chat, llm: ScriptedLlm, step: str
) -> None:
    llm.will_give(rule_question(equipment="CAM-01"))
    if step == "plan":
        llm.will_plan(Held(("penalty",)))
    else:
        llm.will_compose(ANSWER)
        llm.will_verify(Held((True,)))

    expect_timeout(short_chat, short_chat.send(QUESTION)["reply"])

    assert llm.calls == (2 if step == "plan" else 4)
    (entry,) = short_chat.entries
    assert entry["decision"].startswith("failed_llm: ")


@pytest.mark.ac("AC-027-09")
@pytest.mark.parametrize("result", [("penalty",), LlmFailureKind.UNAVAILABLE])
def test_plan_that_ends_at_the_limit_starts_no_search(
    chat: Chat,
    llm: ScriptedLlm,
    stopwatch: Stopwatch,
    monkeypatch: pytest.MonkeyPatch,
    caplog: pytest.LogCaptureFixture,
    result: Any,
) -> None:
    searches: list[object] = []

    async def watched(_: LibrarySearch, *arguments: object) -> Retrieval:
        searches.append(arguments)
        return Retrieval("fulltext", (), ())

    monkeypatch.setattr(LibrarySearch, "search", watched)
    with_earlier_state(chat)
    held: Held[tuple[str, ...]] = Held(result)
    llm.will_give(rule_question(equipment="CAM-01"))
    llm.will_plan(held)

    with chat.pending(QUESTION, held) as turn:
        stopwatch.seconds += 90

    expect_timeout(chat, turn.result()["reply"])
    assert searches == []
    assert "Search fallback: no_plan" not in caplog.messages
    assert llm.calls == 2


@pytest.mark.ac("AC-027-09")
def test_search_that_ends_at_the_limit_starts_no_compose(
    chat: Chat,
    llm: ScriptedLlm,
    stopwatch: Stopwatch,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    search = LibrarySearch.search

    async def slow(self: LibrarySearch, texts: Any, question: str) -> Retrieval:
        found = await search(self, texts, question)
        assert found.candidates
        stopwatch.seconds += 90
        return found

    monkeypatch.setattr(LibrarySearch, "search", slow)
    with_earlier_state(chat)
    llm.will_give(rule_question(equipment="CAM-01"))
    llm.will_plan(("penalty",))

    expect_timeout(chat, chat.send(QUESTION)["reply"])

    assert llm.compose_requests == []


@pytest.mark.ac("AC-027-09")
def test_compose_that_ends_at_the_limit_starts_no_check(
    chat: Chat, llm: ScriptedLlm, stopwatch: Stopwatch
) -> None:
    with_earlier_state(chat)
    held: Held[ComposedAnswer] = Held(ANSWER)
    llm.will_give(rule_question(equipment="CAM-01"))
    llm.will_compose(held)

    with chat.pending(QUESTION, held) as turn:
        stopwatch.seconds += 90

    expect_timeout(chat, turn.result()["reply"])
    assert llm.verify_requests == []


@pytest.mark.task("BR-31", "BR-51")
def test_reply_after_the_limit_is_not_used(
    chat: Chat, llm: ScriptedLlm, stopwatch: Stopwatch
) -> None:
    with_earlier_state(chat)
    held = Held(reservation())
    llm.will_give(held)

    with chat.pending("Reserve it", held) as turn:
        stopwatch.seconds += 91

    expect_timeout(chat, turn.result()["reply"])
    assert len(chat.entries) == 1


@pytest.mark.task("BR-32")
def test_timeout_of_one_call_has_the_same_result(chat: Chat, llm: ScriptedLlm) -> None:
    with_earlier_state(chat)
    llm.will_give(LlmFailureKind.TIMEOUT)

    expect_timeout(chat, chat.send("Reserve it")["reply"])
