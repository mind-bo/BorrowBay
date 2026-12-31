import re
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import Any

import pytest
from playwright.sync_api import Route, expect

from borrowbay.llm.port import LlmFailureKind, Proposal
from tests.support.llm import Held, ScriptedLlm
from tests.support.proposals import availability, reservation
from tests.support.screen import (
    CHAT_ENDED,
    Screen,
    expect_accessible,
    expect_no_answer,
    fail,
    refuse,
)

SCREENSHOT = Path(__file__).parents[2] / "test-results" / "m0-page.png"
ANSWER = (
    "Free. Signal generator (SIG-01), January 15, from 11:00 to 12:00 Eastern time."
)


@pytest.mark.task("ENB-06")
@pytest.mark.ac("AC-018-01", "AC-018-05")
def test_page_waits_and_shows_the_reply(screen: Screen, llm: ScriptedLlm) -> None:
    held = Held(availability())
    llm.will_give(held)
    expect(screen.page.get_by_role("heading", name="BorrowBay")).to_be_visible()

    screen.send("Is the <b>signal generator</b>\nfree at 11?")
    held.wait_for_call()

    try:
        turns = screen.log.get_by_role("listitem")
        expect(turns).to_have_count(2)
        expect(turns.nth(0)).to_have_text(
            "You: Is the <b>signal generator</b>\nfree at 11?", use_inner_text=True
        )
        expect(turns.nth(1)).to_have_text("BorrowBay: Working on your request")
        expect(turns.nth(1)).to_have_attribute("data-kind", "waiting")
        expect(screen.send_button).to_be_disabled()
        expect(screen.message).to_have_value("")
        expect(screen.message).to_be_focused()
        expect_accessible(screen.page)
    finally:
        held.release()

    expect(turns.nth(1)).to_have_text(f"BorrowBay: {ANSWER}")
    expect(turns.nth(1)).to_have_attribute("data-kind", "availability")
    expect(turns.nth(1)).to_have_attribute("data-state", "free")
    expect(turns.nth(1)).to_have_attribute("data-turn-id", re.compile(".+"))
    expect(turns).to_have_count(2)
    screen.expect_ready()
    expect_accessible(screen.page)
    SCREENSHOT.parent.mkdir(exist_ok=True)
    screen.page.screenshot(path=SCREENSHOT)


@pytest.mark.task("ENB-06")
def test_nothing_is_sent_while_a_reply_is_pending(
    screen: Screen, llm: ScriptedLlm
) -> None:
    held = Held(availability())
    llm.will_give(held)
    screen.send("Free at 11?")
    held.wait_for_call()

    try:
        screen.message.fill("And at 12?")
        screen.message.press("Enter")
        screen.send_button.click(force=True)
        expect(screen.message).to_have_value("And at 12?")
        expect(screen.log.get_by_role("listitem")).to_have_count(2)
    finally:
        held.release()

    screen.expect_ready()
    assert len(llm.requests) == 1


@pytest.mark.task("ENB-06", "BR-42")
def test_enter_sends_and_shift_enter_adds_a_line(
    screen: Screen, llm: ScriptedLlm
) -> None:
    llm.will_give(availability())

    screen.message.press("Enter")
    screen.message.fill("Free")
    screen.message.press("Shift+Enter")
    screen.message.press_sequentially("at 11?")
    screen.message.press("Enter")

    expect(screen.log).to_contain_text(ANSWER)
    assert [request.message for request in llm.requests] == ["Free\nat 11?"]


@pytest.mark.task("ENB-06", "BR-42")
def test_enter_of_an_input_method_does_not_send(screen: Screen) -> None:
    screen.message.fill("Free at 11?")

    screen.message.dispatch_event("keydown", {"key": "Enter", "isComposing": True})

    expect(screen.message).to_have_value("Free at 11?")
    expect(screen.log.get_by_role("listitem")).to_have_count(0)


@pytest.mark.task("ENB-06")
@pytest.mark.ac("AC-019-01", "AC-018-06")
def test_error_offers_retry_and_retry_shows_the_answer(
    screen: Screen, llm: ScriptedLlm
) -> None:
    held = Held(availability())
    llm.will_give(LlmFailureKind.TIMEOUT, held)
    screen.send("Free at 11?")
    alert = screen.log.get_by_role("group", name="No reply")
    expect(alert).to_contain_text(
        "BorrowBay could not reach the assistant. Your bookings did not change."
    )
    screen.expect_ready()
    expect_accessible(screen.page)

    screen.retry_button.click()
    held.wait_for_call()

    try:
        expect(screen.waiting).to_have_text("BorrowBay: Trying again")
        expect(alert).to_have_count(0)
        expect(screen.send_button).to_be_disabled()
        expect(screen.message).to_be_focused()
    finally:
        held.release()

    expect(screen.log.get_by_role("listitem")).to_have_text(
        ["You: Free at 11?", f"BorrowBay: {ANSWER}"]
    )
    screen.expect_ready()


@pytest.mark.task("ENB-06")
def test_new_message_removes_the_retry_of_an_earlier_error(
    screen: Screen, llm: ScriptedLlm
) -> None:
    llm.will_give(LlmFailureKind.TIMEOUT, availability())
    screen.send("Free at 10?")
    expect(screen.retry_button).to_be_visible()

    screen.send("Free at 11?")

    expect(screen.log).to_contain_text(ANSWER)
    expect(screen.log.get_by_role("group", name="No reply")).to_be_visible()
    expect(screen.retry_button).to_have_count(0)


@pytest.mark.task("ENB-06", "NFR-09")
def test_equal_blocks_in_one_conversation_are_accessible(
    screen: Screen, llm: ScriptedLlm
) -> None:
    llm.will_give(*[LlmFailureKind.TIMEOUT] * 2, *[reservation()] * 3)
    for number in range(1, 3):
        screen.send("Free at 10?")
        alerts = screen.log.get_by_role("group", name="No reply")
        expect(alerts).to_have_count(number)
    for _ in range(3):
        screen.send("Reserve the signal generator at 11")
        expect(screen.confirm_button).to_be_visible()
        screen.expect_ready()

    expect(screen.log.get_by_role("group", name="Review closed")).to_have_count(2)
    expect(screen.log.get_by_role("region")).to_have_count(0)
    expect_accessible(screen.page)


@pytest.mark.task("ENB-06", "BR-20", "BR-31")
@pytest.mark.parametrize("is_retry", [False, True])
def test_reset_of_another_session_ends_a_chat_that_waits(
    screen: Screen, llm: ScriptedLlm, is_retry: bool
) -> None:
    held = Held(availability())
    llm.will_give(*([LlmFailureKind.TIMEOUT] if is_retry else []), held)
    screen.send("Free at 11?")
    if is_retry:
        screen.retry_button.click()
    held.wait_for_call()
    try:
        post = screen.page.request.post
        other = post(f"{screen.address}/api/sessions").json()["session"]
        reset = f"{screen.address}/api/sessions/{other['session_id']}/reset"
        assert post(reset, data={"epoch": 1}).json()["reply"]["kind"] == "demo_reset"
        expect(screen.waiting).to_have_count(1)
    finally:
        held.release()

    expect(screen.page.get_by_role("status")).to_have_text(CHAT_ENDED)
    expect(screen.log.get_by_role("listitem")).to_have_count(0)
    expect(screen.start).to_be_visible()
    screen.expect_ready()
    expect_accessible(screen.page)

    llm.will_give(availability())
    screen.send("And now?")
    expect(screen.turns.last).to_have_text(f"BorrowBay: {ANSWER}")


@pytest.mark.task("ENB-06")
def test_restart_of_the_server_starts_a_new_chat(
    screen: Screen, llm: ScriptedLlm
) -> None:
    llm.will_give(availability(), availability())
    screen.send("Free at 11?")
    expect(screen.log).to_contain_text(ANSWER)
    notice = screen.page.get_by_role("status")
    expect(notice).to_have_text("")
    screen.sessions.restart()

    screen.send("And at 12?")

    expect(notice).to_have_text(CHAT_ENDED)
    expect(screen.log.get_by_role("listitem")).to_have_count(0)
    screen.expect_ready()
    expect_accessible(screen.page)

    screen.send("Free at 11?")

    expect(screen.log.get_by_role("listitem")).to_have_text(
        ["You: Free at 11?", f"BorrowBay: {ANSWER}"]
    )
    assert [request.message for request in llm.requests] == ["Free at 11?"] * 2


@pytest.mark.task("ENB-06")
@pytest.mark.parametrize("failure", [refuse, fail])
def test_message_without_an_answer_gives_the_alert(
    screen: Screen, llm: ScriptedLlm, failure: Callable[[Route], None]
) -> None:
    llm.will_give(availability())
    screen.page.route("**/messages", failure)

    screen.send("Free at 11?")

    expect_no_answer(screen)
    expect_accessible(screen.page)

    screen.page.unroute("**/messages")
    screen.send("Free at 11?")
    expect(screen.log).to_contain_text(ANSWER)


@pytest.mark.task("ENB-06")
def test_page_stops_waiting_after_100_seconds(
    new_screen: Screen, llm: ScriptedLlm
) -> None:
    held = Held(availability())
    llm.will_give(held)
    clock = new_screen.page.clock
    clock.install()
    new_screen.open()
    new_screen.send("Free at 11?")
    held.wait_for_call()

    try:
        clock.run_for(99_000)
        expect(new_screen.waiting).to_be_visible()
        clock.run_for(2_000)
        expect_no_answer(new_screen)
    finally:
        held.release()


@pytest.mark.task("ENB-06")
def test_send_starts_the_session_that_the_page_could_not_start(
    new_screen: Screen, llm: ScriptedLlm
) -> None:
    llm.will_give(availability())
    new_screen.page.route("**/api/sessions", refuse)
    new_screen.open()

    new_screen.send("Free at 11?")
    expect_no_answer(new_screen)

    new_screen.page.unroute("**/api/sessions")
    new_screen.send("Free at 11?")
    expect(new_screen.log).to_contain_text(ANSWER)


@pytest.mark.task("ENB-06")
@pytest.mark.parametrize("width", [320, 1280])
def test_page_fits_its_width(screen: Screen, llm: ScriptedLlm, width: int) -> None:
    llm.will_give(LlmFailureKind.TIMEOUT)
    screen.page.set_viewport_size({"width": width, "height": 700})
    screen.send("Free at 11?")
    expect(screen.retry_button).to_be_visible()

    assert screen.page.evaluate("document.documentElement.scrollWidth") == width


@pytest.mark.task("ENB-06")
def test_composer_does_not_hide_the_newest_turn(
    screen: Screen, llm: ScriptedLlm
) -> None:
    llm.will_give(*[availability()] * 6, LlmFailureKind.TIMEOUT)
    screen.page.set_viewport_size({"width": 900, "height": 560})
    for number in range(6):
        screen.send("Free at 11?\n" * 3)
        expect(screen.log.locator('[data-kind="availability"]')).to_have_count(
            number + 1
        )
    screen.send("Free at 11?")
    expect(screen.retry_button).to_be_visible()

    button = screen.retry_button.bounding_box()
    composer = screen.page.locator("form").bounding_box()

    assert button is not None
    assert composer is not None
    assert button["y"] + button["height"] <= composer["y"]


@pytest.mark.task("ENB-06")
@pytest.mark.parametrize(
    "result",
    [
        {"turn_id": "t-1", "reply": {"kind": "poem", "text": "planted"}},
        {"turn_id": "t-1", "reply": {"kind": "constructor", "text": "planted"}},
        {"turn_id": "t-1", "reply": {"kind": "answer", "text": "planted"}},
        {"turn_id": "t-1", "reply": {"kind": "answer", "citations": []}},
        {"turn_id": "t-1", "reply": {"kind": "review", "text": "planted"}},
        {"turn_id": "t-1", "reply": None},
        {"turn_id": "t-1"},
        "planted",
    ],
)
def test_reply_that_cannot_be_drawn_is_no_answer(
    screen: Screen, llm: ScriptedLlm, result: Any
) -> None:
    screen.page.route("**/messages", lambda route: route.fulfill(json=result))

    screen.send("Free at 11?")

    expect_no_answer(screen)
    expect(screen.log).not_to_contain_text("planted")

    screen.page.unroute("**/messages")
    llm.will_give(availability())
    screen.send("Free at 11?")
    expect(screen.log).to_contain_text(ANSWER)


STILL_WORKING = (
    "BorrowBay is still working on an earlier message. This message was not handled."
)


@pytest.fixture
def interrupted(screen: Screen, llm: ScriptedLlm) -> Iterator[Held[Proposal]]:
    """The connection of a first message was lost, but the server still works."""
    held: Held[Proposal] = Held(availability())
    llm.will_give(held)
    screen.page.evaluate("window.realTimeout = AbortSignal.timeout")
    screen.page.evaluate("AbortSignal.timeout = () => window.realTimeout(300)")
    screen.send("Free at 10?")
    held.wait_for_call()
    expect_no_answer(screen)
    screen.page.evaluate("AbortSignal.timeout = window.realTimeout")
    yield held
    held.release()


@pytest.mark.task("BR-34")
def test_message_during_an_earlier_one_can_be_sent_again(
    screen: Screen, llm: ScriptedLlm, interrupted: Held[Proposal]
) -> None:
    llm.will_give(availability())
    screen.send("Free at 11?")

    alert = screen.turns.last.get_by_role("group", name="No answer")
    for _ in range(2):  # the second one is the answer to Retry
        expect(alert.get_by_role("paragraph")).to_have_text(STILL_WORKING)
        expect(screen.turns).to_have_count(4)
        screen.expect_ready()
        expect_accessible(screen.page)
        with screen.page.expect_response("**/messages") as sent:
            screen.retry_button.click()
        body: Any = sent.value.request.post_data_json
        assert body["text"] == "Free at 11?"

    interrupted.release()
    expect_turn_to_end(screen)
    screen.retry_button.click()

    expect(screen.turns.last).to_have_text(f"BorrowBay: {ANSWER}")
    expect(screen.log.get_by_text("Free at 11?")).to_have_count(1)
    expect(screen.retry_button).to_have_count(0)
    expect(screen.message).to_be_focused()
    assert [request.message for request in llm.requests] == [
        *("Free at 10?", "Free at 11?")
    ]


def expect_turn_to_end(screen: Screen) -> None:
    for _ in range(200):
        if all(item.active_turn_id is None for item in screen.sessions.all()):
            return
        screen.page.wait_for_timeout(25)
    raise AssertionError("The turn did not end")


@pytest.mark.task("ENB-06")
def test_two_quick_presses_of_retry_make_one_turn(
    screen: Screen, llm: ScriptedLlm
) -> None:
    held = Held(availability())
    llm.will_give(LlmFailureKind.TIMEOUT, held)
    screen.send("Free at 11?")
    expect(screen.retry_button).to_be_visible()
    posted: list[str] = []
    screen.page.on("request", lambda request: posted.append(request.url))

    screen.retry_button.evaluate("button => { button.click(); button.click(); }")
    held.wait_for_call()

    try:
        expect(screen.waiting).to_have_count(1)
    finally:
        held.release()
    screen.expect_ready()
    expect(screen.turns).to_have_text(["You: Free at 11?", f"BorrowBay: {ANSWER}"])
    assert len(posted) == 1


@pytest.mark.task("ENB-06", "BR-31")
def test_reply_of_an_old_turn_shows_no_line(screen: Screen) -> None:
    result = {"turn_id": None, "reply": {"kind": "discarded", "text": None}}
    screen.page.route("**/messages", lambda route: route.fulfill(json=result))

    screen.send("Free at 11?")

    screen.expect_ready()
    expect(screen.log.get_by_role("listitem")).to_have_text(["You: Free at 11?"])
