"""A reservation on the page, from the review to its end (US-007 to US-011)."""

import datetime as dt
import re
from collections.abc import Callable
from typing import Any

import pytest
from playwright.sync_api import Request, expect

from borrowbay.llm.port import LlmFailureKind, NoOperation
from borrowbay.settings import Settings
from tests.support import views
from tests.support.faults import Faults, read_fails, write_fails_at
from tests.support.llm import Held, ScriptedLlm
from tests.support.proposals import availability, reservation
from tests.support.schedule import Row, all_rows, change_rows, insert_booking
from tests.support.screen import (
    NO_ANSWER,
    HeldReplies,
    Screen,
    expect_accessible,
    expect_approved_markup,
    expect_block,
    expect_lost,
    expect_no_alert,
    heading,
    lose_the_answer,
    refuse,
    refuse_after_handling,
)

CAMERA_AT_10 = reservation(equipment="CAM-01", start_time=dt.time(10))
PLACE = views.place("CAM-01", 10)
BOOKED = ("B202", "maya", "CAM-01", "2027-01-15T10:00", "2027-01-15T11:00", "Active")
TAKEN = ("B300", "leo", *BOOKED[2:])

REVIEW = (
    "BorrowBay: Review reservation for Maya on January 1510:00\N{EN DASH} to 11:00"
    "Thermal camera (CAM-01), Eastern timeNot booked yet. This slot is still "
    "available to other members.BackConfirm"
)
SAVED = (
    "BorrowBay: Booked for Maya on January 1510:00\N{EN DASH} to 11:00"
    "Thermal camera (CAM-01), Eastern timeBooking ID B202"
)
AGAIN = "Already booked. You confirmed this before. No second booking was made."
CLOSED = "BorrowBay: Review closed"
BY_BACK = f"{CLOSED}You selected Back. Nothing was booked.{PLACE}"
BY_MESSAGE = f"{CLOSED}You sent a new message. Nothing was booked.{PLACE}"
PERHAPS_SAVED = f"{CLOSED}You sent a new message. The change may be saved.{PLACE}"
NOT_OPEN = "This review is closed. This action changed nothing."
NOT_KNOWN = f"{CLOSED}{PLACE}{NOT_OPEN}"
NOT_SAVED = (
    "BorrowBay could not save the change. Nothing changed. The review is still open."
)


def rows(settings: Settings) -> list[Row]:
    return all_rows(settings.database_path)["booking"]


@pytest.fixture
def reviewed(screen: Screen, llm: ScriptedLlm) -> Screen:
    """A page with an open review."""
    llm.will_give(CAMERA_AT_10)
    screen.send("Reserve the camera tomorrow at 10")
    expect(screen.review).to_have_text(REVIEW)
    screen.expect_ready()
    return screen


# The review


@pytest.mark.ac("AC-007-03", "AC-007-06", "AC-007-07")
def test_review_shows_the_change_and_what_it_means(
    screen: Screen, llm: ScriptedLlm, settings: Settings
) -> None:
    before = rows(settings)
    llm.will_give(CAMERA_AT_10)

    screen.send("Reserve the camera tomorrow at 10")

    expect(screen.review).to_have_text(REVIEW)
    expect(screen.review).to_have_attribute("data-review-id", re.compile(".+"))
    expect(screen.review).to_have_attribute("data-open", "true")
    turn = screen.turns.nth(1)
    expect(turn).to_have_attribute("data-kind", "review")
    expect(turn).to_have_attribute("data-turn-id", re.compile(".+"))
    region = screen.log.get_by_role(
        "group", name="Review reservation for Maya on January 15"
    )
    expect(region).to_have_accessible_description(
        "Not booked yet. This slot is still available to other members."
    )
    expect(region.get_by_role("button")).to_have_text(["Back", "Confirm"])
    expect(screen.message).to_be_focused()
    expect_approved_markup(turn, "01-reservation-review.html", 5)
    assert rows(settings) == before


@pytest.mark.task("BR-08")
def test_keys_in_the_input_and_a_message_confirm_nothing(
    reviewed: Screen, llm: ScriptedLlm, settings: Settings
) -> None:
    before = rows(settings)
    reviewed.message.press("Enter")
    reviewed.message.press("Escape")
    expect(reviewed.review).to_have_text(REVIEW)
    llm.will_give(NoOperation())

    reviewed.message.fill("Confirm")
    reviewed.message.press("Enter")

    reviewed.expect_ready()
    expect(reviewed.turns).to_have_count(4)
    expect_block(reviewed, BY_MESSAGE)
    assert rows(settings) == before


# Confirm


@pytest.mark.ac("AC-009-01", "AC-009-02", "AC-009-05")
def test_confirm_replaces_the_review_with_the_booking(
    reviewed: Screen, settings: Settings
) -> None:
    before = rows(settings)
    turn_of_review = reviewed.turns.nth(1).get_attribute("data-turn-id")
    assert turn_of_review

    reviewed.confirm_button.click()

    expect_block(reviewed, SAVED)
    expect(reviewed.turns.nth(1)).not_to_have_attribute("data-turn-id", turn_of_review)
    expect(reviewed.turns).to_have_count(2)
    expect(reviewed.turns.nth(1)).to_have_attribute("data-kind", "saved")
    expect(reviewed.review).to_have_attribute("data-booking-id", "B202")
    expect(reviewed.review).to_have_class("review is-booked")
    expect(heading(reviewed.review)).to_be_focused()
    expect_no_alert(reviewed)
    assert rows(settings) == [*before, BOOKED]


@pytest.mark.ac("AC-009-06")
@pytest.mark.parametrize("order", [(0, 1), (1, 0)])
def test_second_press_shows_the_same_booking(
    reviewed: Screen, settings: Settings, order: tuple[int, int]
) -> None:
    before = rows(settings)
    replies = HeldReplies(reviewed.page, "**/confirm")
    reviewed.confirm_button.click()
    replies.wait_for(1)
    expect(reviewed.confirm_button).to_be_enabled()
    reviewed.confirm_button.click()
    replies.wait_for(2)

    replies.release(order[0])
    expect(reviewed.review).to_have_class("review is-booked")
    replies.release(order[1])

    expect_block(reviewed, SAVED + AGAIN)
    expect(heading(reviewed.review)).to_be_focused()
    expect(reviewed.turns).to_have_count(2)
    assert rows(settings) == [*before, BOOKED]


@pytest.mark.task("BR-36")
@pytest.mark.parametrize("order", [(0, 1), (1, 0)])
@pytest.mark.parametrize(
    ("first", "second", "end"),
    [("Confirm", "Back", SAVED + NOT_OPEN), ("Back", "Confirm", BY_BACK + NOT_OPEN)],
)
def test_back_and_confirm_close_together(
    reviewed: Screen,
    settings: Settings,
    first: str,
    second: str,
    end: str,
    order: tuple[int, int],
) -> None:
    before = rows(settings)
    replies = HeldReplies(reviewed.page, re.compile("/(confirm|back)$"))
    for number, name in enumerate((first, second), start=1):
        reviewed.page.get_by_role("button", name=name).click()
        replies.wait_for(number)

    for index in order:
        replies.release(index)

    expect_block(reviewed, end)
    expect(reviewed.turns).to_have_count(2)
    assert rows(settings) == [*before, *([BOOKED] if first == "Confirm" else [])]


@pytest.mark.ac("AC-010-01", "AC-010-03", "AC-010-05", "AC-010-06")
def test_slot_that_was_taken(reviewed: Screen, settings: Settings) -> None:
    insert_booking(settings.database_path, TAKEN)
    before = rows(settings)
    replies = HeldReplies(reviewed.page, "**/confirm")
    reviewed.confirm_button.click()
    reviewed.confirm_button.click()
    replies.wait_for(2)

    replies.release(0)

    block = (
        f"BorrowBay: Not bookedThis slot was taken before you confirmed: {PLACE} "
        "Nothing changed. Ask for another time."
    )
    expect_block(reviewed, block)
    expect(reviewed.review).to_have_class("review is-alert")
    expect(reviewed.turns.nth(1)).to_have_attribute("data-kind", "conflict")
    expect(heading(reviewed.review)).to_be_focused()
    expect_approved_markup(reviewed.turns.nth(1), "10b-taken-at-confirm.html", 1)

    replies.release(1)

    expect_block(reviewed, block + NOT_OPEN)
    assert rows(settings) == before


# Back


@pytest.mark.ac("AC-011-01", "AC-011-02", "AC-011-04")
def test_back_leaves_a_record(reviewed: Screen, settings: Settings) -> None:
    before = rows(settings)

    reviewed.back_button.click()

    expect_block(reviewed, BY_BACK)
    expect(reviewed.review).to_have_class("review is-record")
    expect(reviewed.turns).to_have_count(2)
    expect(reviewed.turns.nth(1)).to_have_attribute("data-kind", "review_closed")
    expect(heading(reviewed.review)).to_be_focused()
    expect_no_alert(reviewed)
    assert rows(settings) == before


def test_no_answer_to_back_keeps_the_review(
    reviewed: Screen, settings: Settings
) -> None:
    before = rows(settings)
    reviewed.page.route("**/back", refuse)

    reviewed.back_button.click()

    alert = reviewed.log.get_by_role("group", name="No answer")
    expect(alert.get_by_role("paragraph")).to_have_text(NO_ANSWER)
    expect(heading(alert)).to_be_focused()
    expect(reviewed.retry_button).to_have_count(0)
    expect(reviewed.review).to_have_text(REVIEW)

    reviewed.page.unroute("**/back")
    reviewed.back_button.click()

    expect_block(reviewed, BY_BACK)
    expect_no_alert(reviewed)
    assert rows(settings) == before


@pytest.mark.parametrize("decision", ["confirm", "back"])
@pytest.mark.parametrize(
    "result",
    [
        {"turn_id": "t-1", "reply": {"kind": "poem", "text": "Planted. Planted."}},
        {"turn_id": "t-1", "reply": {"kind": "constructor", "text": "Planted."}},
        {"turn_id": "t-1", "reply": {"kind": "saved", "text": "Planted."}},
        {"turn_id": "t-1", "reply": {"kind": "review_closed"}},
        {"turn_id": "t-1"},
        "planted",
    ],
)
def test_answer_that_cannot_be_drawn_is_no_answer(
    reviewed: Screen, settings: Settings, decision: str, result: Any
) -> None:
    pattern = f"**/{decision}"
    reviewed.page.route(pattern, lambda route: route.fulfill(json=result))
    button = {"confirm": reviewed.confirm_button, "back": reviewed.back_button}

    button[decision].click()

    alert = reviewed.log.get_by_role("group", name="No answer")
    expect(heading(alert)).to_be_focused()
    expect(reviewed.review).to_have_text(REVIEW)
    expect(reviewed.review).to_have_attribute("data-open", "true")

    if decision == "confirm":
        expect_lost(reviewed)
        reviewed.retry_button.click()
        expect(reviewed.waiting).to_have_count(0)
        expect_lost(reviewed)
    reviewed.page.unroute(pattern)
    button[decision].click()

    expect_block(reviewed, SAVED if decision == "confirm" else BY_BACK)
    expect_no_alert(reviewed)
    assert (BOOKED in rows(settings)) == (decision == "confirm")


# A new message


@pytest.mark.ac("AC-007-07")
@pytest.mark.task("BR-08", "BR-36")
def test_message_ends_the_review_at_once(
    reviewed: Screen, llm: ScriptedLlm, settings: Settings
) -> None:
    before = rows(settings)
    held = Held(availability())
    llm.will_give(held)

    reviewed.send("Is the generator free at 11?")
    held.wait_for_call()

    try:
        expect_block(reviewed, BY_MESSAGE)
        expect(reviewed.review).to_have_class("review is-record")
        expect_approved_markup(reviewed.turns.nth(1), "12-replaced-review.html", 1)
        expect(reviewed.message).to_be_focused()
    finally:
        held.release()

    reviewed.expect_ready()
    expect(reviewed.turns).to_have_count(4)
    assert rows(settings) == before


@pytest.mark.task("BR-36")
def test_message_before_the_reply_to_confirm(
    reviewed: Screen, llm: ScriptedLlm, settings: Settings
) -> None:
    before = rows(settings)
    replies = HeldReplies(reviewed.page, "**/confirm")
    reviewed.confirm_button.click()
    replies.wait_for(1)
    llm.will_give(availability())

    reviewed.send("Is the generator free at 11?")

    expect_block(reviewed, PERHAPS_SAVED)
    reviewed.expect_ready()

    replies.release(0)

    expect_block(reviewed, SAVED)
    expect(reviewed.message).to_be_focused()
    assert rows(settings) == [*before, BOOKED]


@pytest.mark.task("BR-36")
def test_confirm_that_arrives_after_the_message(
    reviewed: Screen, llm: ScriptedLlm, settings: Settings
) -> None:
    before = rows(settings)
    waiting: list[Any] = []
    reviewed.page.route("**/confirm", waiting.append)
    with reviewed.page.expect_request("**/confirm"):
        reviewed.confirm_button.click()
    llm.will_give(availability())
    reviewed.send("Is the generator free at 11?")
    reviewed.expect_ready()

    waiting[0].continue_()

    expect_block(reviewed, BY_MESSAGE + NOT_OPEN)
    assert rows(settings) == before


# A change that is not saved


@pytest.mark.ac("AC-009-09", "AC-009-10")
@pytest.mark.task("BR-34")
def test_change_that_is_not_saved(
    reviewed: Screen, faults: Faults, settings: Settings
) -> None:
    before = rows(settings)
    faults.write = write_fails_at(settings.database_path, "COMMIT")

    for button in (reviewed.confirm_button, reviewed.retry_button):
        button.click()
        alert = reviewed.log.get_by_role("group", name="Change not saved")
        expect(alert.get_by_role("paragraph")).to_have_text(NOT_SAVED)
        expect(reviewed.waiting).to_have_count(0)
        expect(reviewed.alert).to_have_count(1)
        expect(reviewed.review).to_have_text(REVIEW)
        expect(reviewed.review).to_have_attribute("data-open", "true")
        expect_approved_markup(reviewed.turns.nth(1), "14b-save-failure.html", 1)
        expect_approved_markup(reviewed.turns.nth(2), "14b-save-failure.html", 2)
        assert rows(settings) == before

    faults.end()
    reviewed.retry_button.click()

    expect_block(reviewed, SAVED)
    expect_no_alert(reviewed)
    expect(reviewed.turns).to_have_count(2)
    expect(reviewed.message).to_be_focused()
    assert rows(settings) == [*before, BOOKED]


@pytest.mark.ac("AC-009-09")
def test_alert_of_a_failed_confirm_has_the_focus(
    reviewed: Screen, faults: Faults, settings: Settings
) -> None:
    faults.write = write_fails_at(settings.database_path, "INSERT")

    reviewed.confirm_button.click()

    alert = reviewed.log.get_by_role("group", name="Change not saved")
    expect(heading(alert)).to_be_focused()
    expect(heading(alert)).to_have_accessible_description(NOT_SAVED)
    expect(reviewed.turns.nth(2)).to_have_attribute("data-kind", "error")
    expect(reviewed.turns.nth(2)).to_have_attribute("data-turn-id", re.compile(".+"))


@pytest.mark.task("BR-34")
@pytest.mark.parametrize(
    ("end_review", "block"),
    [
        (lambda screen: screen.confirm_button.click(), SAVED),
        (lambda screen: screen.back_button.click(), BY_BACK),
        (lambda screen: screen.send("Is the generator free at 11?"), BY_MESSAGE),
    ],
)
def test_end_of_the_review_removes_its_alert(
    reviewed: Screen,
    llm: ScriptedLlm,
    faults: Faults,
    settings: Settings,
    end_review: Callable[[Screen], None],
    block: str,
) -> None:
    faults.write = write_fails_at(settings.database_path, "INSERT")
    reviewed.confirm_button.click()
    expect(reviewed.retry_button).to_be_visible()
    faults.end()
    if block == BY_MESSAGE:
        llm.will_give(availability())

    end_review(reviewed)

    expect_block(reviewed, block)
    expect_no_alert(reviewed)
    reviewed.expect_ready()


@pytest.mark.task("BR-34")
@pytest.mark.parametrize("order", [(0, 1), (1, 0)])
def test_late_failure_does_not_open_a_saved_review(
    reviewed: Screen, faults: Faults, settings: Settings, order: tuple[int, int]
) -> None:
    replies = HeldReplies(reviewed.page, "**/confirm")
    faults.write = write_fails_at(settings.database_path, "INSERT")
    reviewed.confirm_button.click()
    replies.wait_for(1)
    faults.end()
    reviewed.confirm_button.click()
    replies.wait_for(2)

    for index in order:
        replies.release(index)

    expect_block(reviewed, SAVED)
    expect_no_alert(reviewed)


@pytest.mark.task("BR-34")
def test_failure_of_a_message_after_a_failed_confirm_has_the_only_retry(
    reviewed: Screen, llm: ScriptedLlm, faults: Faults, settings: Settings
) -> None:
    faults.write = write_fails_at(settings.database_path, "INSERT")
    reviewed.confirm_button.click()
    expect(reviewed.retry_button).to_be_visible()
    llm.will_give(LlmFailureKind.TIMEOUT, availability())

    reviewed.send("Is the generator free at 11?")

    expect(reviewed.log.get_by_role("group", name="No reply")).to_be_visible()
    expect(reviewed.retry_button).to_have_count(1)
    reviewed.retry_button.click()
    expect(reviewed.log.locator('[data-kind="availability"]')).to_be_visible()


# No answer to Confirm


@pytest.mark.ac("AC-009-07")
@pytest.mark.parametrize(
    ("was_handled", "block"), [(True, SAVED + AGAIN), (False, SAVED)]
)
def test_retry_after_no_answer_to_confirm(
    reviewed: Screen, settings: Settings, was_handled: bool, block: str
) -> None:
    before = rows(settings)
    requests: list[Request] = []
    reviewed.page.on("request", requests.append)
    review_id = reviewed.review.get_attribute("data-review-id")

    lose_the_answer(reviewed, was_handled=was_handled)

    alert_turn = reviewed.turns.nth(2)
    expect(heading(alert_turn)).to_be_focused()
    expect_approved_markup(alert_turn, "14e-no-answer-confirm.html", 2)

    reviewed.retry_button.click()

    expect_block(reviewed, block)
    expect_no_alert(reviewed)
    expect(reviewed.message).to_be_focused()
    assert rows(settings) == [*before, BOOKED]
    first, second = [item for item in requests if item.url.endswith("/confirm")]
    assert first.url == second.url
    for request in (first, second):
        body = {"epoch": 1, "pending_action_id": review_id}
        assert request.post_data_json == body


@pytest.mark.task("BR-36")
def test_message_after_no_answer_to_confirm_does_not_say_that_nothing_was_booked(
    reviewed: Screen, llm: ScriptedLlm, settings: Settings
) -> None:
    lose_the_answer(reviewed, was_handled=True)
    llm.will_give(availability())

    reviewed.send("Is the generator free at 11?")

    expect_block(reviewed, PERHAPS_SAVED)
    expect_no_alert(reviewed)
    reviewed.expect_ready()
    assert BOOKED in rows(settings)


@pytest.mark.task("BR-12", "BR-34")
def test_saved_booking_that_cannot_be_read_again(
    reviewed: Screen, faults: Faults, settings: Settings
) -> None:
    lose_the_answer(reviewed, was_handled=True)
    after = rows(settings)
    faults.read = read_fails

    reviewed.retry_button.click()

    expect(reviewed.waiting).to_have_count(0)
    expect_lost(reviewed)
    expect(reviewed.review).to_have_text(REVIEW)

    faults.end()
    reviewed.retry_button.click()

    expect_block(reviewed, SAVED + AGAIN)
    expect_no_alert(reviewed)
    assert rows(settings) == after


@pytest.mark.task("BR-12", "BR-34")
def test_read_failure_before_the_first_answer_does_not_say_that_nothing_changed(
    reviewed: Screen, faults: Faults
) -> None:
    replies = HeldReplies(reviewed.page, "**/confirm")
    reviewed.confirm_button.click()
    replies.wait_for(1)
    faults.read = read_fails
    reviewed.confirm_button.click()
    replies.wait_for(2)

    replies.release(1)

    expect_lost(reviewed)

    replies.release(0)

    expect_block(reviewed, SAVED)
    expect_no_alert(reviewed)


@pytest.mark.task("BR-12", "BR-34")
def test_second_press_that_cannot_read_the_booking(
    reviewed: Screen, faults: Faults
) -> None:
    replies = HeldReplies(reviewed.page, "**/confirm")
    reviewed.confirm_button.click()
    replies.wait_for(1)
    faults.read = read_fails
    reviewed.confirm_button.click()
    replies.wait_for(2)

    replies.release(0)
    replies.release(1)

    expect_block(reviewed, SAVED)
    expect(
        reviewed.log.get_by_role("group", name="Schedule not available")
    ).to_be_visible()

    reviewed.page.unroute("**/confirm")
    faults.end()
    reviewed.retry_button.click()

    expect_block(reviewed, SAVED + AGAIN)
    expect_no_alert(reviewed)


# A lost answer stays lost until an answer says what was saved

CLOSED_PERHAPS_SAVED = f"{CLOSED}{PLACE}This review is closed. The change may be saved."


@pytest.mark.task("BR-34", "BR-36")
@pytest.mark.parametrize("order", ["lost first", "lost last"])
def test_failed_confirm_does_not_end_the_doubt(
    reviewed: Screen, llm: ScriptedLlm, confirms: HeldReplies, order: str
) -> None:
    if order == "lost first":
        confirms.lose(1)
        expect_lost(reviewed)
        confirms.release(0)
    else:
        confirms.release(0)
        confirms.lose(1)

    expect_lost(reviewed)
    llm.will_give(availability())
    reviewed.send("Is the generator free at 11?")

    expect_block(reviewed, PERHAPS_SAVED)
    expect_no_alert(reviewed)
    reviewed.expect_ready()


@pytest.mark.task("BR-34", "BR-36")
def test_failed_confirm_after_the_message_does_not_end_the_doubt(
    reviewed: Screen, llm: ScriptedLlm, confirms: HeldReplies
) -> None:
    llm.will_give(availability())
    reviewed.send("Is the generator free at 11?")
    reviewed.expect_ready()

    confirms.lose(1)
    confirms.release(0)

    expect_block(reviewed, PERHAPS_SAVED)
    expect_no_alert(reviewed)


@pytest.mark.task("BR-36")
def test_message_after_a_failed_confirm_while_another_one_waits(
    reviewed: Screen, llm: ScriptedLlm, confirms: HeldReplies
) -> None:
    confirms.release(0)
    llm.will_give(availability())
    reviewed.send("Is the generator free at 11?")

    expect_block(reviewed, PERHAPS_SAVED)
    reviewed.expect_ready()

    confirms.release(1)

    expect_block(reviewed, SAVED)


@pytest.mark.ac("AC-009-06")
@pytest.mark.parametrize("lost", [0, 1])
def test_one_answer_of_two_is_enough(reviewed: Screen, lost: int) -> None:
    replies = HeldReplies(reviewed.page, "**/confirm")
    for number in (1, 2):
        reviewed.confirm_button.click()
        replies.wait_for(number)

    if lost == 0:
        replies.lose(0)
        expect_lost(reviewed)
        replies.release(1)
    else:
        replies.release(0)
        replies.lose(1)

    expect_block(reviewed, SAVED + AGAIN if lost == 0 else SAVED)
    expect_no_alert(reviewed)


@pytest.mark.task("BR-36")
def test_late_back_of_a_booked_review_while_a_confirm_waits(reviewed: Screen) -> None:
    replies = HeldReplies(reviewed.page, re.compile("/(confirm|back)$"))
    buttons = [reviewed.confirm_button, reviewed.confirm_button, reviewed.back_button]
    for number, button in enumerate(buttons, start=1):
        button.click()
        replies.wait_for(number)

    replies.release(0)
    replies.release(2)

    expect_block(reviewed, SAVED + NOT_OPEN)


@pytest.mark.task("BR-20", "BR-34")
@pytest.mark.parametrize("order", [(0, 1), (1, 0)])
def test_closed_review_has_no_alert_that_it_is_still_open(
    reviewed: Screen, faults: Faults, settings: Settings, order: tuple[int, int]
) -> None:
    faults.write = write_fails_at(settings.database_path, "INSERT")
    replies = HeldReplies(reviewed.page, re.compile("/(confirm|back)$"))
    reviewed.confirm_button.click()
    replies.wait_for(1)
    reviewed.sessions.restart()
    reviewed.back_button.click()
    replies.wait_for(2)

    for index in order:
        replies.release(index)

    expect_block(reviewed, NOT_KNOWN)
    expect_no_alert(reviewed)


@pytest.mark.task("BR-36")
def test_back_after_a_lost_answer(reviewed: Screen, settings: Settings) -> None:
    lose_the_answer(reviewed, was_handled=True)
    alert = reviewed.alert.element_handle()

    reviewed.back_button.click()

    expect(reviewed.review).to_have_text(CLOSED_PERHAPS_SAVED)
    # A new alert with the same text would be read aloud again.
    assert alert.evaluate("node => node.isConnected")
    expect(reviewed.review.get_by_role("button")).to_have_count(0)
    expect(heading(reviewed.review)).to_be_focused()
    expect_lost(reviewed)

    reviewed.retry_button.click()

    expect_block(reviewed, SAVED + AGAIN)
    expect_no_alert(reviewed)
    assert rows(settings).count(BOOKED) == 1


@pytest.mark.task("BR-36")
def test_back_while_a_confirm_has_no_answer_yet(reviewed: Screen) -> None:
    replies = HeldReplies(reviewed.page, "**/confirm")
    reviewed.confirm_button.click()
    replies.wait_for(1)

    reviewed.back_button.click()

    expect_block(reviewed, CLOSED_PERHAPS_SAVED)
    expect_no_alert(reviewed)

    replies.lose(0)

    expect_block(reviewed, CLOSED_PERHAPS_SAVED)
    expect_lost(reviewed)


@pytest.mark.task("BR-20", "BR-36")
def test_closed_answer_to_retry_does_not_end_the_doubt(reviewed: Screen) -> None:
    lose_the_answer(reviewed, was_handled=True)
    reviewed.sessions.restart()

    reviewed.retry_button.click()

    expect_block(reviewed, CLOSED_PERHAPS_SAVED)
    expect_lost(reviewed)


@pytest.mark.task("BR-34")
def test_retry_that_is_not_saved_does_not_end_the_doubt(
    reviewed: Screen, faults: Faults, settings: Settings
) -> None:
    lose_the_answer(reviewed, was_handled=False)
    faults.write = write_fails_at(settings.database_path, "INSERT")

    reviewed.retry_button.click()

    expect_lost(reviewed)
    expect(reviewed.waiting).to_have_count(0)
    expect(reviewed.review).to_have_text(REVIEW)


def test_no_answer_to_back_keeps_the_retry_of_a_lost_confirm(
    reviewed: Screen,
) -> None:
    lose_the_answer(reviewed, was_handled=True)
    reviewed.page.route("**/back", refuse)

    with reviewed.page.expect_event("requestfailed"):
        reviewed.back_button.click()

    expect(heading(reviewed.alert)).to_be_focused()
    expect_lost(reviewed)


def test_back_ends_the_doubt_if_the_review_was_still_open(
    reviewed: Screen, settings: Settings
) -> None:
    before = rows(settings)
    lose_the_answer(reviewed, was_handled=False)

    reviewed.back_button.click()

    expect_block(reviewed, BY_BACK)
    expect_no_alert(reviewed)
    assert rows(settings) == before


# One alert with a Retry


@pytest.mark.task("BR-34")
def test_two_failed_confirms_have_one_alert(
    reviewed: Screen, faults: Faults, settings: Settings
) -> None:
    faults.write = write_fails_at(settings.database_path, "INSERT")
    replies = HeldReplies(reviewed.page, "**/confirm")
    for number in (1, 2):
        reviewed.confirm_button.click()
        replies.wait_for(number)

    for index in (0, 1):
        replies.release(index)

        expect(reviewed.alert).to_have_count(1)
        expect(reviewed.retry_button).to_have_count(1)
        expect(heading(reviewed.alert)).to_be_focused()


@pytest.mark.task("BR-34")
def test_alert_is_away_while_retry_waits(reviewed: Screen) -> None:
    lose_the_answer(reviewed, was_handled=True)
    replies = HeldReplies(reviewed.page, re.compile("/(confirm|back)$"))

    reviewed.retry_button.click()
    replies.wait_for(1)

    expect(reviewed.waiting).to_have_text("BorrowBay: Trying again")
    expect(reviewed.message).to_be_focused()
    expect_no_alert(reviewed)

    reviewed.back_button.click()
    replies.wait_for(2)
    replies.release(1)

    expect_block(reviewed, CLOSED_PERHAPS_SAVED)
    expect(reviewed.waiting).to_have_count(1)
    expect_no_alert(reviewed)

    replies.release(0)

    expect_block(reviewed, SAVED + AGAIN)
    expect(reviewed.waiting).to_have_count(0)
    expect_no_alert(reviewed)


@pytest.mark.task("BR-34")
@pytest.mark.parametrize("answer", ["saved", "lost", "not read"])
def test_late_answer_keeps_the_retry_of_a_newer_message(
    reviewed: Screen, llm: ScriptedLlm, faults: Faults, answer: str
) -> None:
    replies = HeldReplies(reviewed.page, "**/confirm")
    reviewed.confirm_button.click()
    replies.wait_for(1)
    if answer == "not read":
        faults.read = read_fails
        reviewed.confirm_button.click()
        replies.wait_for(2)
        replies.release(0)
        expect_block(reviewed, SAVED)
        faults.end()
    llm.will_give(LlmFailureKind.TIMEOUT, availability())
    reviewed.send("Is the generator free at 11?")
    message_alert = reviewed.log.get_by_role("group", name="No reply")
    expect(message_alert).to_be_visible()

    if answer == "lost":
        replies.lose(0)
    else:
        replies.release(1 if answer == "not read" else 0)

    expect(reviewed.alert).to_have_count(1)
    expect(reviewed.retry_button).to_have_count(1)
    message_alert.get_by_role("button", name="Retry").click()
    expect(reviewed.log.locator('[data-kind="availability"]')).to_be_visible()
    expect_block(reviewed, PERHAPS_SAVED if answer == "lost" else SAVED)


# An earlier review and a newer one

NEWER = REVIEW.replace("10:00", "12:00").replace("11:00", "13:00")


@pytest.mark.ac("AC-009-11")
@pytest.mark.task("BR-36")
@pytest.mark.parametrize("answer", ["saved", "lost"])
@pytest.mark.parametrize("has_alert", [False, True])
def test_answer_of_an_earlier_review_leaves_the_newer_one(
    reviewed: Screen,
    llm: ScriptedLlm,
    faults: Faults,
    settings: Settings,
    answer: str,
    has_alert: bool,
) -> None:
    replies = HeldReplies(reviewed.page, "**/confirm")
    reviewed.confirm_button.click()
    replies.wait_for(1)
    llm.will_give(reservation(equipment="CAM-01", start_time=dt.time(12)))
    reviewed.send("Reserve the camera at 12")
    reviewed.expect_ready()
    earlier, newer = reviewed.review.nth(0), reviewed.review.nth(1)
    if has_alert:
        faults.write = write_fails_at(settings.database_path, "INSERT")
        reviewed.confirm_button.click()
        replies.wait_for(2)
        replies.release(1)
        expect(reviewed.retry_button).to_be_visible()
        faults.end()
    reviewed.confirm_button.focus()

    if answer == "lost":
        replies.lose(0)
    else:
        replies.release(0)

    expect(earlier).to_have_text(PERHAPS_SAVED if answer == "lost" else SAVED)
    expect(newer).to_have_text(NEWER)
    expect(newer).to_have_attribute("data-open", "true")
    expect(reviewed.confirm_button).to_be_focused()
    expect(reviewed.retry_button).to_have_count(1 if has_alert else 0)


CANCELLED = f"{CLOSED}Booking B202 was saved and is cancelled now.{PLACE}"


def cancel_the_booking(settings: Settings) -> None:
    change_rows(
        settings.database_path,
        "UPDATE booking SET status = 'Cancelled' WHERE booking_id = 'B202'",
    )


@pytest.mark.task("BR-12")
def test_booking_that_was_cancelled_since_then(
    reviewed: Screen, settings: Settings
) -> None:
    lose_the_answer(reviewed, was_handled=True)
    cancel_the_booking(settings)

    reviewed.retry_button.click()

    expect_block(reviewed, CANCELLED)
    expect(reviewed.review).to_have_class("review is-record")
    expect(reviewed.turns.nth(1)).to_have_attribute("data-kind", "saved")
    expect_no_alert(reviewed)


@pytest.mark.task("BR-12")
@pytest.mark.parametrize("order", [(0, 1), (1, 0)])
def test_cancelled_booking_does_not_look_booked_again(
    reviewed: Screen, settings: Settings, order: tuple[int, int]
) -> None:
    replies = HeldReplies(reviewed.page, "**/confirm")
    reviewed.confirm_button.click()
    replies.wait_for(1)
    cancel_the_booking(settings)
    reviewed.confirm_button.click()
    replies.wait_for(2)

    for index in order:
        replies.release(index)

    expect_block(reviewed, CANCELLED)


@pytest.mark.task("BR-12", "BR-34")
def test_retry_for_a_cancelled_booking_removes_the_alert(
    reviewed: Screen, faults: Faults, settings: Settings
) -> None:
    replies = HeldReplies(reviewed.page, "**/confirm")
    reviewed.confirm_button.click()
    replies.wait_for(1)
    cancel_the_booking(settings)
    reviewed.confirm_button.click()
    replies.wait_for(2)
    faults.read = read_fails
    reviewed.confirm_button.click()
    replies.wait_for(3)
    for index in range(3):
        replies.release(index)
    expect(reviewed.review).to_have_text(CANCELLED)
    expect(reviewed.retry_button).to_be_visible()

    faults.end()
    reviewed.page.unroute("**/confirm")
    reviewed.retry_button.click()

    expect_block(reviewed, CANCELLED)
    expect(reviewed.waiting).to_have_count(0)
    expect_no_alert(reviewed)


# A session that ended


@pytest.mark.ac("AC-011-03")
@pytest.mark.task("BR-20", "BR-36")
@pytest.mark.parametrize("name", ["Confirm", "Back"])
@pytest.mark.parametrize("is_known", [False, True])
def test_decision_after_a_restart_or_with_an_old_epoch(
    reviewed: Screen, settings: Settings, name: str, is_known: bool
) -> None:
    before = rows(settings)
    if is_known:
        reviewed.sessions.clear_all()
    else:
        reviewed.sessions.restart()

    reviewed.page.get_by_role("button", name=name).click()

    expect_block(reviewed, NOT_KNOWN)
    expect(reviewed.review.get_by_role("paragraph")).to_have_text([PLACE, NOT_OPEN])
    expect(reviewed.review).to_have_class("review is-record")
    expect(heading(reviewed.review)).to_be_focused()
    assert rows(settings) == before


@pytest.mark.task("BR-31")
@pytest.mark.parametrize("has_answer", [True, False])
def test_late_reply_does_not_appear_in_a_new_chat(
    reviewed: Screen, has_answer: bool
) -> None:
    waiting: list[Any] = []
    reviewed.page.route("**/confirm", waiting.append)
    with reviewed.page.expect_request("**/confirm"):
        reviewed.confirm_button.click()
    reviewed.sessions.restart()
    reviewed.send("Hello")
    expect(reviewed.start).to_be_visible()
    expect(reviewed.turns).to_have_count(0)

    if has_answer:
        waiting[0].continue_()
    else:
        waiting[0].abort()
    reviewed.page.wait_for_timeout(300)

    expect(reviewed.turns).to_have_count(0)
    expect(reviewed.start).to_be_visible()


@pytest.mark.task("BR-31")
def test_late_read_failure_does_not_appear_in_a_new_chat(
    reviewed: Screen, faults: Faults
) -> None:
    replies = HeldReplies(reviewed.page, "**/confirm")
    reviewed.confirm_button.click()
    replies.wait_for(1)
    faults.read = read_fails
    reviewed.confirm_button.click()
    replies.wait_for(2)
    replies.release(0)
    expect_block(reviewed, SAVED)
    faults.end()
    reviewed.sessions.restart()
    reviewed.send("Hello")
    expect(reviewed.start).to_be_visible()

    with reviewed.page.expect_event("requestfinished"):
        replies.release(1)
    reviewed.page.wait_for_timeout(300)

    expect(reviewed.turns).to_have_count(0)


# Two reviews, focus, time zone


@pytest.mark.ac("AC-009-11")
def test_each_block_confirms_its_own_review(
    reviewed: Screen, llm: ScriptedLlm, settings: Settings
) -> None:
    before = rows(settings)
    reviewed.confirm_button.click()
    expect_block(reviewed, SAVED)
    llm.will_give(reservation(equipment="LOG-01", start_time=dt.time(11)))
    reviewed.send("Reserve the logic analyzer at 11")

    reviewed.confirm_button.click()

    blocks = reviewed.review
    expect(blocks).to_have_count(2)
    expect(blocks.nth(0)).to_have_text(SAVED)
    expect(blocks.nth(1)).to_contain_text("Booking ID B203")
    expect(reviewed.log.get_by_role("button")).to_have_count(0)
    second = ("B203", "maya", "LOG-01", "2027-01-15T11:00", "2027-01-15T12:00")
    assert rows(settings) == [*before, BOOKED, (*second, "Active")]


def test_reply_takes_a_focus_that_is_nowhere(reviewed: Screen) -> None:
    replies = HeldReplies(reviewed.page, "**/confirm")
    reviewed.confirm_button.click()
    replies.wait_for(1)
    reviewed.confirm_button.blur()

    replies.release(0)

    expect(heading(reviewed.review)).to_be_focused()


def test_reply_does_not_take_the_focus_from_the_input(reviewed: Screen) -> None:
    replies = HeldReplies(reviewed.page, "**/confirm")
    reviewed.confirm_button.click()
    replies.wait_for(1)
    reviewed.message.click()
    reviewed.message.press_sequentially("What have")

    replies.release(0)

    expect_block(reviewed, SAVED)
    expect(reviewed.message).to_be_focused()
    expect(reviewed.message).to_have_value("What have")


@pytest.mark.ac("AC-023-07")
@pytest.mark.parametrize("date", ["2026-12-31T23:30:00Z", "2031-07-01T00:30:00Z"])
class TestAnotherComputerDate:
    def check(self, screen: Screen, llm: ScriptedLlm, date: str) -> None:
        screen.page.clock.set_fixed_time(date)
        screen.open()
        day = screen.start.get_by_role("heading", level=2)
        expect(day).to_have_text("January 15")
        llm.will_give(CAMERA_AT_10)
        screen.send("Reserve the camera tomorrow at 10")

        expect(screen.review).to_have_text(REVIEW)
        expect(screen.review.locator("time").nth(0)).to_have_attribute(
            "datetime", "2027-01-15T10:00"
        )
        screen.confirm_button.click()
        expect_block(screen, SAVED)

    @pytest.mark.browser_context_args(timezone_id="America/Los_Angeles")
    def test_west_of_the_lab(
        self, new_screen: Screen, llm: ScriptedLlm, date: str
    ) -> None:
        self.check(new_screen, llm, date)

    @pytest.mark.browser_context_args(timezone_id="Pacific/Kiritimati")
    def test_east_of_the_lab(
        self, new_screen: Screen, llm: ScriptedLlm, date: str
    ) -> None:
        self.check(new_screen, llm, date)


# Markup and size of each state


@pytest.mark.parametrize(
    ("actions", "file"),
    [
        (["confirm"], "07-saved.html"),
        (["confirm", "confirm"], "07b-confirm-again.html"),
        (["back"], "07c-back.html"),
        (["back", "confirm"], "07d-already-closed.html"),
        (["back", "back"], "07d-already-closed.html"),
    ],
)
def test_block_has_the_markup_of_the_approved_screen(
    reviewed: Screen, settings: Settings, actions: list[str], file: str
) -> None:
    # The new booking has the number of the screen.
    change_rows(settings.database_path, "DELETE FROM booking WHERE booking_id = 'B201'")
    replies = HeldReplies(reviewed.page, re.compile("/(confirm|back)$"))
    for number, action in enumerate(actions, start=1):
        reviewed.page.get_by_role("button", name=action.capitalize()).click()
        replies.wait_for(number)
    for index in range(len(actions)):
        replies.release(index)

    expect_approved_markup(reviewed.turns.nth(1), file, 1)


STATES = ["review", "booked", "again", "back", "closed", "taken", "not saved", "lost"]


@pytest.mark.task("NFR-09", "NFR-10")
@pytest.mark.parametrize("text_size", ["100%", "200%"])
@pytest.mark.parametrize("width", [320, 1280])
@pytest.mark.parametrize("state", STATES)
def test_state_is_accessible_and_fits_the_window(
    reviewed: Screen,
    faults: Faults,
    settings: Settings,
    state: str,
    width: int,
    text_size: str,
) -> None:
    page = reviewed.page
    page.set_viewport_size({"width": width, "height": 700})
    page.evaluate(
        "size => { document.documentElement.style.fontSize = size }", text_size
    )
    if state == "taken":
        insert_booking(settings.database_path, TAKEN)
    if state == "not saved":
        faults.write = write_fails_at(settings.database_path, "INSERT")
    if state == "closed":
        reviewed.sessions.restart()
    if state == "again":
        page.route("**/confirm", refuse_after_handling)
        reviewed.confirm_button.click()
        expect(reviewed.retry_button).to_be_visible()
        page.unroute("**/confirm")
    if state == "lost":
        page.route("**/confirm", refuse)
    if state == "back":
        reviewed.back_button.click()
    elif state != "review":
        reviewed.confirm_button.click()

    if state in ("not saved", "lost"):
        expect(heading(reviewed.turns.nth(2))).to_be_in_viewport()
        expect(reviewed.retry_button).to_be_visible()
    elif state != "review":
        expect(reviewed.review).to_have_attribute("data-open", "false")
        expect(heading(reviewed.review)).to_be_focused()
        expect(heading(reviewed.review)).to_be_in_viewport()

    assert page.evaluate("document.documentElement.scrollWidth") == width
    expect_accessible(page)
