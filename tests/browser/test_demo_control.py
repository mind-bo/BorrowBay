"""Member selector and Reset dialog on the page (US-021, US-022, screens 12b to 14f)."""

import datetime as dt
from collections.abc import Callable
from typing import Any

import pytest
from playwright.sync_api import Locator, Route, expect

from borrowbay.llm.port import LlmFailureKind, Proposal
from borrowbay.settings import Settings
from tests.support import views
from tests.support.faults import Faults, write_fails_at
from tests.support.llm import Held, ScriptedLlm
from tests.support.proposals import (
    answer,
    availability,
    booking_list,
    cancellation,
    reservation,
    rule_question,
)
from tests.support.schedule import Row, all_rows, booked_row
from tests.support.screen import (
    CHAT_ENDED,
    NO_ANSWER_TO_CONFIRM,
    SCREENS,
    HeldReplies,
    Screen,
    expect_accessible,
    refuse,
    refuse_after_handling,
)

CAMERA_AT_10 = reservation(equipment="CAM-01", start_time=dt.time(10))
CANCEL_B101 = cancellation(booking_id="B101")
STARTING = [
    booked_row("B101", "maya", "OSC-01", 14),
    booked_row("B102", "maya", "CAM-01", 15),
    booked_row("B201", "leo", "LOG-01", 16),
]
CAMERA_BOOKED = booked_row("B202", "maya", "CAM-01", 10)
NOW_LEO = "You are now Leo. The chat and any open review were cleared."
NOW_MAYA = "You are now Maya. The chat and any open review were cleared."
DEMO_RESET = "Demo reset. The three starting bookings are active again."
NOT_RESET = "BorrowBay could not reset the demo. Nothing changed."
NOT_SWITCHED = "BorrowBay did not answer. Select the member again."
IS_THE_SAME = """
(node, [screen, selector]) => {
  const approved = new DOMParser().parseFromString(screen, "text/html");
  const [first, second] = [approved.querySelector(selector), node].map((part) =>
    part.outerHTML
      .replace(/ (selected|open|autofocus)=""/g, "")
      .replace(/ value="[^"]*"/g, "")
      .replace(/ autocomplete="off"/g, "")
      .replace(/>\\s+</g, "><"));
  return first === second ? "" : `${first}\\n${second}`;
}
"""


def bookings(settings: Settings) -> list[Row]:
    return all_rows(settings.database_path)["booking"]


def ask(screen: Screen, llm: ScriptedLlm, asked: Proposal) -> None:
    llm.will_give(asked)
    screen.send("Please help with this slot")
    screen.expect_ready()


def switch_to_leo(screen: Screen) -> None:
    screen.member.select_option("Leo")


SWITCH_AND_RESET = pytest.mark.parametrize(
    ("act", "member", "notice"),
    [
        pytest.param(switch_to_leo, "Leo", NOW_LEO, id="switch"),
        pytest.param(Screen.confirm_reset, "Maya", DEMO_RESET, id="reset"),
    ],
)


def expect_member(screen: Screen, name: str) -> None:
    expect(screen.member.locator("option:checked")).to_have_text(name)


def expect_empty_chat(screen: Screen, member: str, notice: str) -> None:
    expect(screen.notice).to_have_text(notice)
    expect_member(screen, member)
    expect(screen.turns).to_have_count(0)
    expect(screen.start).to_be_visible()
    expect(screen.dialog).to_have_count(0)
    screen.expect_ready()


def expect_approved(part: Locator, file: str, selector: str) -> None:
    approved = (SCREENS / file).read_text(encoding="utf-8")
    assert part.evaluate(IS_THE_SAME, [approved, selector]) == ""


def expect_open_review(screen: Screen) -> None:
    expect(screen.review.last).to_have_attribute("data-open", "true")
    expect(screen.back_button).to_have_count(1)
    expect(screen.confirm_button).to_have_count(1)


# US-021


@pytest.mark.ac("AC-021-01", "AC-021-03", "AC-021-15", "AC-025-05")
def test_first_load_has_the_member_selector(screen: Screen) -> None:
    expect(screen.page.get_by_role("button")).to_have_text(["Reset", "Send"])
    expect(screen.member.get_by_role("option")).to_have_text(["Maya", "Leo"])
    expect_member(screen, "Maya")
    expect(screen.member).to_have_accessible_description("Switching clears the chat")
    expect(screen.page.get_by_text("Switching clears the chat")).to_be_visible()
    expect_approved(screen.page.locator("header"), "02-start.html", "header")


@pytest.mark.ac(
    *("AC-021-02", "AC-021-03", "AC-021-04", "AC-021-06", "AC-021-14"),
    *("AC-021-09", "AC-023-05"),
)
@pytest.mark.parametrize("asked", [CAMERA_AT_10, CANCEL_B101])
def test_switch_clears_the_chat(
    screen: Screen, llm: ScriptedLlm, settings: Settings, asked: Proposal
) -> None:
    expect(screen.start).to_be_visible()
    start = screen.start.inner_text()
    ask(screen, llm, booking_list())
    ask(screen, llm, CAMERA_AT_10)
    screen.back_button.click()
    ask(screen, llm, asked)
    screen.message.fill("Cancel B101")
    screen.member.focus()

    switch_to_leo(screen)

    expect_empty_chat(screen, "Leo", NOW_LEO)
    expect(screen.message).to_have_value("")
    expect(screen.member).to_be_focused()
    expect(screen.page.locator("input[type=password]")).to_have_count(0)
    assert screen.start.inner_text() == start
    for booking_id in ("B101", "B102"):
        expect(screen.page.get_by_text(booking_id)).to_have_count(0)
    assert bookings(settings) == STARTING
    expect_accessible(screen.page)

    ask(screen, llm, booking_list())
    rows = screen.turns.last.locator("[data-booking-id]")
    expect(rows).to_have_count(1)
    expect(rows).to_have_attribute("data-booking-id", "B201")
    ask(screen, llm, CAMERA_AT_10)
    expect(screen.review).to_contain_text("Review reservation for Leo")
    expect(screen.notice).to_have_text("")


@pytest.mark.ac("AC-021-10", "AC-021-13", "AC-022-11")
@SWITCH_AND_RESET
@pytest.mark.parametrize(
    "late", [booking_list(), CAMERA_AT_10, LlmFailureKind.UNAVAILABLE]
)
def test_late_reply_does_not_appear(
    screen: Screen,
    llm: ScriptedLlm,
    late: Proposal | LlmFailureKind,
    act: Callable[[Screen], None],
    member: str,
    notice: str,
) -> None:
    held: Held[Proposal] = Held(late)
    llm.will_give(held, availability())
    screen.send("What have I booked?")
    held.wait_for_call()

    act(screen)

    expect_empty_chat(screen, member, notice)
    screen.send("Is it free?")
    expect(screen.turns).to_have_count(2)
    screen.expect_ready()
    shown = screen.turns.all_inner_texts()
    with screen.page.expect_response("**/messages"):
        held.release()
    screen.page.wait_for_timeout(50)

    assert screen.turns.all_inner_texts() == shown
    expect(screen.notice).to_have_text("")
    expect_member(screen, member)
    screen.expect_ready()


@pytest.mark.ac("AC-021-13", "AC-022-11")
@SWITCH_AND_RESET
def test_late_reply_does_not_end_the_wait_of_the_next_message(
    screen: Screen,
    llm: ScriptedLlm,
    act: Callable[[Screen], None],
    member: str,
    notice: str,
) -> None:
    first, second = Held(availability()), Held(availability())
    llm.will_give(first, second)
    screen.send("Is it free?")
    first.wait_for_call()
    act(screen)
    expect_empty_chat(screen, member, notice)
    screen.send("And now?")
    second.wait_for_call()

    with screen.page.expect_response("**/messages"):
        first.release()
    screen.page.wait_for_timeout(50)

    try:
        expect(screen.waiting).to_have_count(1)
        expect(screen.send_button).to_be_disabled()
    finally:
        second.release()
    screen.expect_ready()
    expect(screen.turns).to_have_count(2)


@pytest.mark.ac("AC-021-13")
def test_late_reply_before_the_answer_to_the_switch(
    screen: Screen, llm: ScriptedLlm
) -> None:
    held = Held(availability())
    llm.will_give(held)
    screen.send("Is it free?")
    held.wait_for_call()
    requested: list[str] = []
    screen.page.on("request", lambda request: requested.append(request.url))
    switches = HeldReplies(screen.page, "**/member")
    switch_to_leo(screen)
    switches.wait_for(1)
    with screen.page.expect_response("**/messages"):
        held.release()
    screen.page.wait_for_timeout(50)

    expect(screen.notice).to_have_text("")
    switches.release(0)

    expect_empty_chat(screen, "Leo", NOW_LEO)
    assert not [url for url in requested if url.endswith("/api/sessions")]
    ask(screen, llm, booking_list())
    expect(screen.turns.last.locator("[data-booking-id]")).to_have_attribute(
        "data-booking-id", "B201"
    )


@pytest.mark.ac("AC-021-08", "AC-021-10")
@pytest.mark.task("NFR-03")
@SWITCH_AND_RESET
@pytest.mark.parametrize("is_lost", [False, True])
def test_late_answer_to_confirm_does_not_appear(
    screen: Screen,
    llm: ScriptedLlm,
    act: Callable[[Screen], None],
    member: str,
    notice: str,
    is_lost: bool,
) -> None:
    ask(screen, llm, CAMERA_AT_10)
    confirms = HeldReplies(screen.page, "**/confirm")
    screen.confirm_button.click()
    confirms.wait_for(1)

    act(screen)
    expect_empty_chat(screen, member, notice)
    (confirms.lose if is_lost else confirms.release)(0)

    expect_empty_chat(screen, member, notice)


@pytest.mark.ac("AC-021-11")
def test_first_member_returns_to_an_empty_chat(
    screen: Screen, llm: ScriptedLlm
) -> None:
    ask(screen, llm, CAMERA_AT_10)

    switch_to_leo(screen)
    expect_empty_chat(screen, "Leo", NOW_LEO)
    ask(screen, llm, booking_list())
    screen.member.select_option("Maya")

    expect_empty_chat(screen, "Maya", NOW_MAYA)


@pytest.mark.ac("AC-021-12")
def test_same_member_changes_nothing(
    screen: Screen, llm: ScriptedLlm, settings: Settings
) -> None:
    ask(screen, llm, CAMERA_AT_10)
    screen.message.fill("Wait")

    screen.member.select_option("Maya")
    screen.member.press("Enter")
    screen.member.press("Escape")

    expect_open_review(screen)
    expect(screen.message).to_have_value("Wait")
    expect(screen.notice).to_have_text("")
    screen.confirm_button.click()
    expect(screen.review).to_contain_text("Booked for Maya")
    assert CAMERA_BOOKED in bookings(settings)


@pytest.mark.task("BR-31", "NFR-03")
@pytest.mark.parametrize("was_handled", [False, True])
def test_switch_without_an_answer_keeps_the_name_and_the_chat_together(
    screen: Screen, llm: ScriptedLlm, was_handled: bool
) -> None:
    ask(screen, llm, booking_list())
    screen.message.fill("Cancel B101")
    lost = refuse_after_handling if was_handled else refuse
    screen.page.route("**/member", lost)

    switch_to_leo(screen)

    expect(screen.notice).to_have_text(NOT_SWITCHED)
    expect_member(screen, "Maya")
    expect(screen.turns).to_have_count(2)
    expect(screen.message).to_have_value("Cancel B101")
    expect_accessible(screen.page)
    screen.page.unroute("**/member")
    switch_to_leo(screen)
    if was_handled:  # the server has Leo and does not know the chat of Maya any more
        expect_empty_chat(screen, "Maya", CHAT_ENDED)
    else:
        expect_empty_chat(screen, "Leo", NOW_LEO)


@pytest.mark.task("BR-31")
def test_switch_shows_the_new_name_together_with_the_empty_chat(
    screen: Screen, llm: ScriptedLlm
) -> None:
    ask(screen, llm, booking_list())
    switches = HeldReplies(screen.page, "**/member")

    switch_to_leo(screen)
    switches.wait_for(1)

    expect_member(screen, "Maya")
    expect(screen.turns).to_have_count(2)
    screen.send("Is it free?")  # it would be of neither member
    expect(screen.turns).to_have_count(2)
    switches.release(0)
    expect_empty_chat(screen, "Leo", NOW_LEO)
    assert len(llm.requests) == 1


@pytest.mark.task("BR-20")
def test_second_switch_during_a_switch_makes_one_request(screen: Screen) -> None:
    switches = HeldReplies(screen.page, "**/member")

    for _ in range(2):
        switch_to_leo(screen)
        switches.wait_for(1)

    with pytest.raises(AssertionError, match="1 of 2"):
        switches.wait_for(2)
    switches.release(0)
    expect_empty_chat(screen, "Leo", NOW_LEO)


@pytest.mark.task("BR-20")
def test_retry_of_a_message_during_a_switch_sends_nothing(
    screen: Screen, llm: ScriptedLlm
) -> None:
    llm.will_give(LlmFailureKind.UNAVAILABLE)
    screen.send("Is it free?")
    expect(screen.retry_button).to_be_visible()
    shown = screen.turns.all_inner_texts()
    switches = HeldReplies(screen.page, "**/member")
    switch_to_leo(screen)
    switches.wait_for(1)

    screen.retry_button.click()

    assert screen.turns.all_inner_texts() == shown
    switches.release(0)
    expect_empty_chat(screen, "Leo", NOW_LEO)
    assert len(llm.requests) == 1


@pytest.mark.task("BR-31")
def test_ended_chat_without_a_new_session_shows_the_first_member(
    screen: Screen, llm: ScriptedLlm
) -> None:
    switch_to_leo(screen)
    expect_empty_chat(screen, "Leo", NOW_LEO)
    screen.sessions.restart()
    screen.page.route("**/api/sessions", refuse)

    screen.send("What have I booked?")

    expect(screen.notice).to_have_text(CHAT_ENDED)
    expect_member(screen, "Maya")
    screen.page.unroute("**/api/sessions")
    ask(screen, llm, CAMERA_AT_10)
    expect(screen.review).to_contain_text("Review reservation for Maya")


@pytest.mark.task("BR-31")
def test_switch_in_an_ended_chat_is_not_sent_again(screen: Screen) -> None:
    screen.sessions.restart()
    switches = HeldReplies(screen.page, "**/member")
    switch_to_leo(screen)
    switches.wait_for(1)

    switches.release(0)

    with pytest.raises(AssertionError, match="1 of 2"):
        switches.wait_for(2)
    expect_empty_chat(screen, "Maya", CHAT_ENDED)


# US-022


@pytest.mark.ac("AC-022-01")
def test_reset_asks_first(screen: Screen, llm: ScriptedLlm, settings: Settings) -> None:
    ask(screen, llm, CAMERA_AT_10)
    screen.confirm_button.click()
    expect(screen.review).to_contain_text("Booked")

    screen.reset_button.click()

    expect_approved(screen.dialog, "12c-reset-confirm.html", "dialog")
    expect(screen.dialog).to_have_accessible_description(
        "Reset restores the starting bookings, removes all other bookings and clears "
        "the chat."
    )
    assert screen.dialog.evaluate("dialog => dialog.matches(':modal')")
    expect(screen.dialog.get_by_role("button", name="Keep bookings")).to_be_focused()
    assert CAMERA_BOOKED in bookings(settings)
    expect_accessible(screen.page)


@pytest.mark.ac("AC-022-02")
@pytest.mark.parametrize("way", ["button", "Escape"])
def test_keep_bookings_changes_nothing(
    screen: Screen, llm: ScriptedLlm, settings: Settings, way: str
) -> None:
    for asked in (CANCEL_B101, CAMERA_AT_10):
        ask(screen, llm, asked)
        screen.confirm_button.click()
        expect(screen.confirm_button).to_have_count(0)
    ask(screen, llm, reservation(equipment="LOG-01", start_time=dt.time(10)))
    screen.message.fill("Wait")
    shown = screen.turns.all_inner_texts()
    before = bookings(settings)

    for _ in range(2):  # the second time, the dialog is as the first time
        screen.reset_button.click()
        expect_approved(screen.dialog, "12c-reset-confirm.html", "dialog")
        if way == "Escape":
            screen.page.keyboard.press("Escape")
        else:
            screen.dialog.get_by_role("button", name="Keep bookings").click()
        expect(screen.dialog).to_have_count(0)
        expect(screen.reset_button).to_be_focused()

    assert bookings(settings) == before
    assert len(before) == 4
    assert screen.turns.all_inner_texts() == shown
    expect_member(screen, "Maya")
    expect_open_review(screen)
    expect(screen.message).to_have_value("Wait")


@pytest.mark.ac(
    *("AC-022-03", "AC-022-04", "AC-022-06", "AC-022-09", "AC-022-10", "AC-022-12"),
    "AC-023-05",
)
@pytest.mark.parametrize("width", [320, 1280])
def test_confirmed_reset_starts_the_demo_again(
    screen: Screen, llm: ScriptedLlm, settings: Settings, width: int
) -> None:
    screen.page.set_viewport_size({"width": width, "height": 700})
    expect(screen.start).to_be_visible()
    start = screen.start.inner_text()
    ask(screen, llm, CANCEL_B101)
    screen.confirm_button.click()
    expect(screen.review).to_contain_text("cancelled")
    switch_to_leo(screen)
    expect_empty_chat(screen, "Leo", NOW_LEO)
    ask(screen, llm, CAMERA_AT_10)
    screen.message.fill("Cancel B201")
    assert bookings(settings) != STARTING

    screen.confirm_reset()

    expect_empty_chat(screen, "Maya", DEMO_RESET)
    expect(screen.message).to_have_value("")
    expect(screen.message).to_be_focused()
    expect(screen.notice).to_be_in_viewport()
    assert screen.start.inner_text() == start
    assert bookings(settings) == STARTING
    expect_accessible(screen.page)


def retry_and_fail_again(screen: Screen) -> None:
    old_alert = screen.dialog.get_by_role("alert").element_handle()
    screen.retry_button.click()
    old_alert.wait_for_element_state("hidden")  # the new one has the same text


@pytest.mark.ac("AC-022-13", "AC-022-14", "AC-024-17")
def test_reset_that_is_not_saved_offers_retry(
    screen: Screen, llm: ScriptedLlm, settings: Settings, faults: Faults
) -> None:
    ask(screen, llm, CANCEL_B101)
    screen.confirm_button.click()
    expect(screen.confirm_button).to_have_count(0)
    ask(screen, llm, CAMERA_AT_10)
    shown = screen.turns.all_inner_texts()
    before = bookings(settings)
    logged = settings.log_path.read_bytes()
    faults.write = write_fails_at(settings.database_path, "INSERT INTO booking")

    screen.confirm_reset()

    for _ in range(2):  # the second one is the answer to Retry
        expect(screen.dialog.get_by_role("alert")).to_have_text(NOT_RESET)
        expect_approved(screen.dialog, "14c-reset-failure.html", "dialog")
        expect(screen.retry_button).to_be_focused()
        retry_and_fail_again(screen)
    expect(screen.dialog.get_by_role("alert")).to_have_text(NOT_RESET)
    expect_accessible(screen.page)
    assert bookings(settings) == before
    assert screen.turns.all_inner_texts() == shown
    expect_member(screen, "Maya")

    screen.dialog.get_by_role("button", name="Keep bookings").click()
    expect_open_review(screen)
    screen.reset_button.click()
    expect_approved(screen.dialog, "12c-reset-confirm.html", "dialog")
    screen.dialog.get_by_role("button", name="Reset").click()
    expect(screen.dialog.get_by_role("alert")).to_have_text(NOT_RESET)
    faults.end()
    screen.retry_button.click()

    expect_empty_chat(screen, "Maya", DEMO_RESET)
    expect(screen.message).to_be_focused()
    assert bookings(settings) == STARTING
    assert settings.log_path.read_bytes() == logged


@pytest.mark.task("BR-34")
@pytest.mark.parametrize("was_handled", [False, True])
def test_reset_without_an_answer_offers_retry(
    screen: Screen, llm: ScriptedLlm, settings: Settings, was_handled: bool
) -> None:
    ask(screen, llm, CANCEL_B101)
    screen.confirm_button.click()
    expect(screen.confirm_button).to_have_count(0)
    screen.message.fill("Wait")
    lost = refuse_after_handling if was_handled else refuse
    screen.page.route("**/reset", lost)

    screen.confirm_reset()

    expect(screen.dialog.get_by_role("alert")).to_have_text(NO_ANSWER_TO_CONFIRM)
    expect_approved(screen.dialog, "14f-no-answer-reset.html", "dialog")
    expect(screen.retry_button).to_be_focused()
    expect(screen.turns).to_have_count(2)
    expect_accessible(screen.page)
    screen.page.unroute("**/reset")
    screen.retry_button.click()

    expect_empty_chat(screen, "Maya", DEMO_RESET)
    expect(screen.message).to_be_focused()
    expect(screen.message).to_have_value("")
    assert bookings(settings) == STARTING


@pytest.mark.task("BR-20")
@pytest.mark.parametrize("name", ["Reset", "Retry"])
def test_two_quick_presses_make_one_request(screen: Screen, name: str) -> None:
    if name == "Retry":
        screen.page.route("**/reset", refuse)
        screen.confirm_reset()
        expect(screen.retry_button).to_be_visible()
        screen.page.unroute("**/reset")
    else:
        screen.reset_button.click()
    resets = HeldReplies(screen.page, "**/reset")

    screen.dialog.get_by_role("button", name=name).evaluate(
        "button => { button.click(); button.click(); }"
    )
    resets.wait_for(1)
    screen.dialog.get_by_role("button", name="Keep bookings").click()
    screen.page.keyboard.press("Escape")
    expect(screen.dialog).to_be_visible()  # it is too late to keep them
    resets.release(0)

    expect_empty_chat(screen, "Maya", DEMO_RESET)
    with pytest.raises(AssertionError, match="1 of 2"):
        resets.wait_for(2)


def book_as_leo(screen: Screen, llm: ScriptedLlm) -> None:
    switch_to_leo(screen)
    expect_empty_chat(screen, "Leo", NOW_LEO)
    ask(screen, llm, CAMERA_AT_10)
    screen.confirm_button.click()
    expect(screen.review).to_contain_text("Booked for Leo")


@pytest.mark.task("BR-31")
def test_reset_after_a_restart_resets(
    screen: Screen, llm: ScriptedLlm, settings: Settings
) -> None:
    book_as_leo(screen, llm)
    screen.sessions.restart()

    screen.confirm_reset()

    expect_empty_chat(screen, "Maya", DEMO_RESET)
    expect(screen.message).to_be_focused()
    assert bookings(settings) == STARTING


@pytest.mark.task("BR-31", "BR-34")
@pytest.mark.parametrize("failure", ["no new session", "no answer", "ended again"])
def test_reset_after_a_restart_that_fails_offers_retry(
    screen: Screen, llm: ScriptedLlm, settings: Settings, failure: str
) -> None:
    book_as_leo(screen, llm)
    before = bookings(settings)
    screen.sessions.restart()
    resets: list[Route] = []

    def reset(route: Route) -> None:
        resets.append(route)
        if failure == "ended again":
            screen.sessions.restart()
        if failure == "no answer" and len(resets) == 2:
            refuse(route)
        else:
            route.continue_()

    screen.page.route("**/reset", reset)
    if failure == "no new session":
        screen.page.route("**/api/sessions", refuse)

    screen.confirm_reset()

    expect(screen.dialog.get_by_role("alert")).to_have_text(NO_ANSWER_TO_CONFIRM)
    expect(screen.retry_button).to_be_focused()
    expect_member(screen, "Maya")
    assert bookings(settings) == before
    assert len(resets) == (1 if failure == "no new session" else 2)
    screen.page.unroute_all()
    screen.retry_button.click()
    expect_empty_chat(screen, "Maya", DEMO_RESET)
    assert bookings(settings) == STARTING


@pytest.mark.task("BR-31")
def test_reset_waits_for_the_answer_to_a_switch(
    screen: Screen, llm: ScriptedLlm, settings: Settings
) -> None:
    ask(screen, llm, CANCEL_B101)
    screen.confirm_button.click()
    expect(screen.confirm_button).to_have_count(0)
    switches = HeldReplies(screen.page, "**/member")
    resets = HeldReplies(screen.page, "**/reset")
    switch_to_leo(screen)
    switches.wait_for(1)

    screen.confirm_reset()
    screen.dialog.get_by_role("button", name="Reset").click()  # changes nothing

    expect_approved(screen.dialog, "12c-reset-confirm.html", "dialog")
    with pytest.raises(AssertionError, match="0 of 1"):
        resets.wait_for(1)
    switches.release(0)
    resets.wait_for(1)
    resets.release(0)
    expect_empty_chat(screen, "Maya", DEMO_RESET)
    assert bookings(settings) == STARTING
    with pytest.raises(AssertionError, match="1 of 2"):
        resets.wait_for(2)


@pytest.mark.task("BR-31")
@pytest.mark.parametrize("way", ["Keep bookings", "Escape"])
@pytest.mark.parametrize("was_confirmed", [False, True])
@pytest.mark.parametrize("is_opened_again", [False, True])
def test_keep_bookings_works_during_a_switch(
    screen: Screen, way: str, was_confirmed: bool, is_opened_again: bool
) -> None:
    switches = HeldReplies(screen.page, "**/member")
    resets = HeldReplies(screen.page, "**/reset")
    switch_to_leo(screen)
    switches.wait_for(1)
    screen.reset_button.click()
    if was_confirmed:
        screen.dialog.get_by_role("button", name="Reset").click()

    if way == "Escape":
        screen.page.keyboard.press("Escape")
    else:
        screen.dialog.get_by_role("button", name=way).click()

    expect(screen.dialog).to_have_count(0)
    expect(screen.reset_button).to_be_focused()
    if is_opened_again:  # a new question, without its answer
        screen.reset_button.click()
    switches.release(0)
    with pytest.raises(AssertionError, match="0 of 1"):
        resets.wait_for(1)
    screen.page.keyboard.press("Escape")
    expect_empty_chat(screen, "Leo", NOW_LEO)


@pytest.mark.task("BR-20")
def test_press_during_a_reset_that_fails_sends_nothing(screen: Screen) -> None:
    resets = HeldReplies(screen.page, "**/reset")
    screen.confirm_reset()
    resets.wait_for(1)

    screen.dialog.get_by_role("button", name="Reset").click()
    resets.lose(0)

    expect(screen.dialog.get_by_role("alert")).to_have_text(NO_ANSWER_TO_CONFIRM)
    with pytest.raises(AssertionError, match="1 of 2"):
        resets.wait_for(2)


@pytest.mark.task("BR-34")
def test_failure_of_a_reset_opens_a_dialog_that_the_browser_closed(
    screen: Screen,
) -> None:
    resets = HeldReplies(screen.page, "**/reset")
    screen.confirm_reset()
    resets.wait_for(1)
    screen.dialog.evaluate("dialog => dialog.close()")  # as a second Escape can

    resets.lose(0)

    expect(screen.dialog.get_by_role("alert")).to_have_text(NO_ANSWER_TO_CONFIRM)
    expect(screen.retry_button).to_be_focused()


# Both


@pytest.mark.ac("AC-028-07")
@SWITCH_AND_RESET
def test_evidence_ends_with_the_chat(
    screen: Screen,
    llm: ScriptedLlm,
    settings: Settings,
    act: Callable[[Screen], None],
    member: str,
    notice: str,
) -> None:
    llm.will_plan(("badge",))
    llm.will_compose(answer("answered", ("At the front desk.", ["P3"])))
    ask(screen, llm, rule_question(question="Where do I collect the camera?"))
    expect(screen.page.locator(".evidence, .source")).not_to_have_count(0)
    logged = settings.log_path.read_bytes()

    act(screen)

    expect_empty_chat(screen, member, notice)
    expect(screen.page.locator(".evidence, .source")).to_have_count(0)
    assert settings.log_path.read_bytes() == logged


@pytest.mark.ac("AC-023-05")
def test_start_content_that_came_after_the_first_message(
    new_screen: Screen, llm: ScriptedLlm
) -> None:
    late: list[Route] = []
    llm.will_give(availability())
    new_screen.page.route("**/api/sessions", late.append)
    with new_screen.page.expect_request("**/api/sessions"):
        new_screen.open()
    new_screen.send("Free at 11?")
    late[0].continue_()
    new_screen.expect_ready()

    switch_to_leo(new_screen)

    expect_empty_chat(new_screen, "Leo", NOW_LEO)
    expect(new_screen.start.get_by_role("listitem")).to_have_count(
        len(views.NAMES) + len(views.START["examples"])
    )


@pytest.mark.task("NFR-09", "NFR-10")
@pytest.mark.parametrize("width", [320, 1280])
@pytest.mark.parametrize("text_size", ["100%", "200%"])
def test_controls_fit_the_window(screen: Screen, width: int, text_size: str) -> None:
    page = screen.page
    page.set_viewport_size({"width": width, "height": 700})
    page.evaluate(
        "size => { document.documentElement.style.fontSize = size }", text_size
    )
    fits: Any = "node => node.scrollWidth <= node.clientWidth"
    page.route("**/reset", refuse)

    screen.confirm_reset()

    expect(screen.retry_button).to_be_focused()
    assert screen.dialog.evaluate(fits)
    expect(screen.retry_button).to_be_in_viewport()
    page.keyboard.press("Escape")
    switch_to_leo(screen)
    expect(screen.notice).to_have_text(NOW_LEO)
    assert page.locator("html").evaluate(fits)
