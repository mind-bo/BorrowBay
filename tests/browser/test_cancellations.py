"""A cancellation on the page, from the question to its end (US-012 to US-014)."""

import datetime as dt
import re
from itertools import permutations

import pytest
from playwright.sync_api import expect

from borrowbay.settings import Settings
from tests.support import views
from tests.support.faults import Faults, read_fails, write_fails_at
from tests.support.llm import Held, ScriptedLlm
from tests.support.proposals import (
    availability,
    booking_list,
    cancellation,
    reservation,
)
from tests.support.schedule import (
    Row,
    all_rows,
    booked_row,
    change_rows,
    insert_booking,
)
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
)

PLACE = views.place("OSC-01", 14)
REVIEW = (
    "BorrowBay: Review cancellation for Maya on January 1514:00\N{EN DASH} to 15:00"
    "Oscilloscope (OSC-01), Eastern timeBooking ID B101Not cancelled yet. The booking "
    "stays active until you confirm.BackConfirm"
)
OTHERS = "Your other bookings did not change."
CANCELLED = f"BorrowBay: Booking B101 cancelled{PLACE} The slot is free again. {OTHERS}"
CANCELLED_NOT_FREE = f"BorrowBay: Booking B101 cancelled{PLACE} {OTHERS}"
CANCELLED_NOT_READ = f"BorrowBay: Booking B101 cancelled{OTHERS}"
CLOSED = "BorrowBay: Review closed"
BY_BACK = f"{CLOSED}You selected Back. Booking B101 is still active.{PLACE}"
BY_MESSAGE = f"{CLOSED}You sent a new message. Booking B101 is still active.{PLACE}"
PERHAPS_SAVED = f"{CLOSED}You sent a new message. The change may be saved.{PLACE}"
NOT_OPEN = "This review is closed. This action changed nothing."
NOT_KNOWN = f"{CLOSED}{PLACE}{NOT_OPEN}"
CLOSED_PERHAPS_SAVED = f"{CLOSED}{PLACE}This review is closed. The change may be saved."
NOT_ACTIVE = (
    "BorrowBay: Booking B101 is not activeBooking B101 was no longer active when you "
    "confirmed. Nothing changed. Ask \N{LEFT DOUBLE QUOTATION MARK}What have I booked?"
    "\N{RIGHT DOUBLE QUOTATION MARK} to see your active bookings."
)
OF_LEO = booked_row("B300", "leo", "OSC-01", 14)


def rows(settings: Settings) -> list[Row]:
    return all_rows(settings.database_path)["booking"]


def cancelled_rows(before: list[Row]) -> list[Row]:
    return [(*row[:-1], "Cancelled") if row[0] == "B101" else row for row in before]


def set_status(settings: Settings, booking_id: str, status: str) -> None:
    change_rows(
        settings.database_path,
        f"UPDATE booking SET status = '{status}' WHERE booking_id = '{booking_id}'",  # noqa: S608
    )


@pytest.fixture
def reviewed(screen: Screen, llm: ScriptedLlm) -> Screen:
    """A page with an open review of a cancellation."""
    llm.will_give(cancellation(equipment="OSC-01"))
    screen.send("Cancel my oscilloscope booking")
    expect(screen.review).to_have_text(REVIEW)
    screen.expect_ready()
    return screen


# The review


@pytest.mark.ac("AC-012-06", "AC-012-07", "AC-012-10")
def test_review_after_the_question(
    screen: Screen, llm: ScriptedLlm, settings: Settings
) -> None:
    insert_booking(settings.database_path, booked_row("B103", "maya", "CAM-01", 10))
    before = rows(settings)
    llm.will_give(
        cancellation(equipment="CAM-01"),
        cancellation(equipment="CAM-01", start_time=dt.time(10)),
    )

    screen.send("Cancel my camera booking.")
    screen.expect_ready()
    expect_approved_markup(screen.turns.nth(1), "09-cancel-review.html", 1)
    expect(screen.review).to_have_count(0)
    screen.send("10:00")
    screen.expect_ready()

    turn = screen.turns.nth(3)
    expect_approved_markup(turn, "09-cancel-review.html", 3)
    expect(turn).to_have_attribute("data-kind", "review")
    expect(turn).to_have_attribute("data-turn-id", re.compile(".+"))
    expect(screen.review).to_have_attribute("data-open", "true")
    expect(screen.review.locator(".nowrap")).to_have_text(["(CAM-01)", "B103"])
    region = screen.log.get_by_role(
        "group", name="Review cancellation for Maya on January 15"
    )
    expect(region).to_have_accessible_description(
        "Not cancelled yet. The booking stays active until you confirm."
    )
    expect(screen.message).to_be_focused()
    assert rows(settings) == before


# Confirm


@pytest.mark.ac("AC-013-01", "AC-013-03", "AC-013-08")
def test_confirm_replaces_the_review_with_the_result(
    reviewed: Screen, settings: Settings
) -> None:
    before = rows(settings)

    reviewed.confirm_button.click()

    expect_block(reviewed, CANCELLED)
    expect(reviewed.turns).to_have_count(2)
    expect(reviewed.turns.nth(1)).to_have_attribute("data-kind", "cancelled")
    expect(reviewed.review).to_have_attribute("data-booking-id", "B101")
    expect(reviewed.review).to_have_class("review is-record")
    expect(heading(reviewed.review)).to_be_focused()
    expect_no_alert(reviewed)
    assert rows(settings) == cancelled_rows(before)


def press_confirm(screen: Screen, replies: HeldReplies, number: int) -> None:
    screen.confirm_button.click()
    replies.wait_for(number)


@pytest.mark.ac("AC-013-09")
@pytest.mark.parametrize("order", [(0, 1), (1, 0)])
def test_second_press_shows_the_same_result(
    reviewed: Screen, settings: Settings, order: tuple[int, int]
) -> None:
    before = rows(settings)
    replies = HeldReplies(reviewed.page, "**/confirm")
    press_confirm(reviewed, replies, 1)
    press_confirm(reviewed, replies, 2)

    for index in order:
        replies.release(index)
        expect_block(reviewed, CANCELLED)

    expect(reviewed.turns).to_have_count(2)
    assert rows(settings) == cancelled_rows(before)


@pytest.mark.ac("AC-013-10")
@pytest.mark.parametrize("order", permutations(range(3)))
def test_result_does_not_say_that_a_booked_slot_is_free(
    reviewed: Screen, settings: Settings, order: tuple[int, ...]
) -> None:
    replies = HeldReplies(reviewed.page, "**/confirm")
    press_confirm(reviewed, replies, 1)
    insert_booking(settings.database_path, OF_LEO)
    press_confirm(reviewed, replies, 2)
    set_status(settings, "B300", "Cancelled")
    press_confirm(reviewed, replies, 3)

    for index in order:
        replies.release(index)

    expect_block(reviewed, CANCELLED_NOT_FREE)


@pytest.mark.task("BR-12")
@pytest.mark.parametrize("order", [(0, 1), (1, 0)])
def test_repeated_result_without_a_readable_schedule(
    reviewed: Screen, faults: Faults, order: tuple[int, int]
) -> None:
    replies = HeldReplies(reviewed.page, "**/confirm")
    press_confirm(reviewed, replies, 1)
    faults.read = read_fails
    press_confirm(reviewed, replies, 2)

    for index in order:
        replies.release(index)

    expect_block(reviewed, CANCELLED_NOT_READ)
    expect(reviewed.review).to_have_attribute("data-booking-id", "B101")
    expect_no_alert(reviewed)


@pytest.mark.ac("AC-014-01", "AC-014-04", "AC-014-05")
@pytest.mark.parametrize("order", [(0, 1), (1, 0)])
def test_booking_that_is_no_longer_active(
    reviewed: Screen, settings: Settings, order: tuple[int, int]
) -> None:
    set_status(settings, "B101", "Cancelled")
    before = rows(settings)
    replies = HeldReplies(reviewed.page, "**/confirm")
    press_confirm(reviewed, replies, 1)
    press_confirm(reviewed, replies, 2)

    replies.release(order[0])
    expect_block(reviewed, NOT_ACTIVE if order[0] == 0 else CLOSED_PERHAPS_SAVED)
    expect(heading(reviewed.review)).to_be_focused()
    replies.release(order[1])

    expect_block(reviewed, NOT_ACTIVE + NOT_OPEN)
    expect(reviewed.review).to_have_class("review is-alert")
    expect(reviewed.turns.nth(1)).to_have_attribute("data-kind", "conflict")
    assert rows(settings) == before


# Back


@pytest.mark.ac("AC-012-13", "AC-012-14", "AC-012-19")
def test_back_leaves_a_record(reviewed: Screen, settings: Settings) -> None:
    before = rows(settings)

    reviewed.back_button.click()

    expect_block(reviewed, BY_BACK)
    expect(reviewed.review).to_have_class("review is-record")
    expect(reviewed.turns.nth(1)).to_have_attribute("data-kind", "review_closed")
    expect(heading(reviewed.review)).to_be_focused()
    assert rows(settings) == before


@pytest.mark.ac("AC-012-15")
@pytest.mark.task("BR-36")
@pytest.mark.parametrize("order", [(0, 1), (1, 0)])
@pytest.mark.parametrize(
    ("first", "second", "end"),
    [
        ("Confirm", "Back", CANCELLED + NOT_OPEN),
        ("Back", "Confirm", BY_BACK + NOT_OPEN),
        ("Back", "Back", BY_BACK + NOT_OPEN),
    ],
)
def test_two_decisions_close_together(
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
    after = cancelled_rows(before) if first == "Confirm" else before
    assert rows(settings) == after


def test_no_answer_to_back_keeps_the_review(reviewed: Screen) -> None:
    reviewed.page.route("**/back", refuse)

    reviewed.back_button.click()

    alert = reviewed.log.get_by_role("group", name="No answer")
    expect(alert.get_by_role("paragraph")).to_have_text(NO_ANSWER)
    expect(reviewed.retry_button).to_have_count(0)
    expect(reviewed.review).to_have_text(REVIEW)


# A new message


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
    finally:
        held.release()
    reviewed.expect_ready()
    assert rows(settings) == before


@pytest.mark.task("BR-36")
@pytest.mark.parametrize("is_lost", [False, True])
def test_message_before_the_reply_to_confirm(
    reviewed: Screen, llm: ScriptedLlm, is_lost: bool
) -> None:
    replies = HeldReplies(reviewed.page, "**/confirm")
    press_confirm(reviewed, replies, 1)
    llm.will_give(availability())
    reviewed.send("Is the generator free at 11?")
    expect_block(reviewed, PERHAPS_SAVED)
    reviewed.expect_ready()

    if is_lost:
        replies.lose(0)
    else:
        replies.release(0)

    expect_block(reviewed, PERHAPS_SAVED if is_lost else CANCELLED)
    expect_no_alert(reviewed)
    expect(reviewed.message).to_be_focused()


# A change that is not saved, and a lost answer


@pytest.mark.ac("AC-013-11", "AC-013-12")
def test_cancellation_that_is_not_saved(
    reviewed: Screen, faults: Faults, settings: Settings
) -> None:
    before = rows(settings)
    faults.write = write_fails_at(settings.database_path, "COMMIT")

    for button in (reviewed.confirm_button, reviewed.retry_button):
        button.click()
        expect(
            reviewed.log.get_by_role("group", name="Change not saved")
        ).to_be_visible()
        expect(reviewed.waiting).to_have_count(0)
        expect_approved_markup(reviewed.turns.nth(2), "14b-save-failure.html", 2)
        expect(reviewed.review).to_have_text(REVIEW)
        assert rows(settings) == before

    faults.end()
    reviewed.retry_button.click()

    expect_block(reviewed, CANCELLED)
    expect_no_alert(reviewed)
    assert rows(settings) == cancelled_rows(before)


@pytest.mark.ac("AC-013-09")
@pytest.mark.parametrize("was_handled", [True, False])
def test_retry_after_a_lost_answer(
    reviewed: Screen, settings: Settings, was_handled: bool
) -> None:
    before = rows(settings)
    lose_the_answer(reviewed, was_handled=was_handled)
    expect_approved_markup(reviewed.turns.nth(2), "14e-no-answer-confirm.html", 2)

    reviewed.retry_button.click()

    expect_block(reviewed, CANCELLED)
    expect_no_alert(reviewed)
    assert rows(settings) == cancelled_rows(before)


@pytest.mark.task("BR-12", "BR-34")
def test_retry_after_a_lost_answer_without_a_readable_schedule(
    reviewed: Screen, faults: Faults
) -> None:
    lose_the_answer(reviewed, was_handled=True)
    faults.read = read_fails

    reviewed.retry_button.click()

    expect_block(reviewed, CANCELLED_NOT_READ)
    expect_no_alert(reviewed)


@pytest.mark.task("BR-36")
def test_back_after_a_lost_answer(reviewed: Screen) -> None:
    lose_the_answer(reviewed, was_handled=True)

    reviewed.back_button.click()

    expect(reviewed.review).to_have_text(CLOSED_PERHAPS_SAVED)
    expect_lost(reviewed)

    reviewed.retry_button.click()

    expect_block(reviewed, CANCELLED)
    expect_no_alert(reviewed)


@pytest.mark.task("BR-36")
def test_message_after_a_lost_answer(reviewed: Screen, llm: ScriptedLlm) -> None:
    lose_the_answer(reviewed, was_handled=True)
    llm.will_give(availability())

    reviewed.send("Is the generator free at 11?")

    expect_block(reviewed, PERHAPS_SAVED)
    expect_no_alert(reviewed)
    reviewed.expect_ready()


@pytest.mark.task("BR-34", "BR-36")
@pytest.mark.parametrize("ends", ["lost then failed", "failed then lost", "saved"])
def test_failed_confirm_and_another_one(
    reviewed: Screen, confirms: HeldReplies, ends: str
) -> None:
    if ends == "lost then failed":
        confirms.lose(1)
        confirms.release(0)
    else:
        confirms.release(0)
    if ends == "failed then lost":
        confirms.lose(1)
    if ends != "saved":
        expect_lost(reviewed)
        expect(reviewed.review).to_have_text(REVIEW)
        reviewed.page.unroute("**/confirm")
        reviewed.retry_button.click()
    else:
        confirms.release(1)

    expect_block(reviewed, CANCELLED)
    expect_no_alert(reviewed)


@pytest.mark.task("BR-20", "BR-36")
@pytest.mark.parametrize("name", ["Confirm", "Back"])
def test_decision_after_a_restart(
    reviewed: Screen, settings: Settings, name: str
) -> None:
    before = rows(settings)
    reviewed.sessions.restart()

    reviewed.page.get_by_role("button", name=name).click()

    expect_block(reviewed, NOT_KNOWN)
    assert rows(settings) == before


# The circle, and the texts without a block


@pytest.mark.ac("AC-009-08", "AC-013-04", "AC-013-05", "AC-006-08")
def test_reserve_list_cancel_and_reserve_again(
    screen: Screen, llm: ScriptedLlm, settings: Settings
) -> None:
    # The new bookings have the numbers of the screens.
    change_rows(settings.database_path, "DELETE FROM booking WHERE booking_id = 'B201'")
    camera = reservation(equipment="CAM-01", start_time=dt.time(10))
    llm.will_give(
        *(camera, booking_list(), cancellation(booking_id="B103"), booking_list()),
        *(booking_list(booking_id="B103"),),
        *(availability(equipment="CAM-01", start_time=dt.time(10)), camera),
    )
    ids = screen.log.get_by_role("table").get_by_role("row")

    def ask(text: str) -> None:
        screen.send(text)
        screen.expect_ready()

    def confirm() -> None:
        screen.confirm_button.click()
        expect(screen.confirm_button).to_have_count(0)

    ask("Reserve the camera at 10")
    confirm()
    ask("What have I booked?")
    expect(ids.filter(has_text="B103")).to_have_count(1)
    ask("Cancel booking B103.")
    confirm()
    expect_approved_markup(screen.turns.nth(5), "10d-rebooked.html", 1)
    ask("What have I booked?")
    expect(screen.log.get_by_role("table")).to_have_count(2)
    expect(ids.filter(has_text="B103")).to_have_count(1)
    ask("Look up B103")
    expect(screen.turns.last).to_contain_text(
        "You have no active booking with ID B103."
    )
    ask("Is the same slot free now?")
    expect_approved_markup(screen.turns.last, "09b-cancelled.html", 5)
    ask("Reserve it again.")
    confirm()

    expect_approved_markup(screen.turns.last, "10d-rebooked.html", 3)
    expect(screen.review).to_have_count(3)
    expect(screen.review.nth(1)).to_contain_text("Booking B103 cancelled")
    assert rows(settings)[2:] == [
        booked_row("B103", "maya", "CAM-01", 10, "Cancelled"),
        booked_row("B104", "maya", "CAM-01", 10),
    ]


@pytest.mark.ac("AC-005-06", "AC-012-11", "AC-012-12", "AC-012-16")
def test_texts_without_a_block(
    screen: Screen, llm: ScriptedLlm, settings: Settings
) -> None:
    llm.will_give(
        cancellation(booking_id="B201"),
        cancellation(equipment="LOG-01"),
        cancellation(booking_id="B101"),
        cancellation(booking_id="B101"),
        booking_list(),
        booking_list(booking_id="B101"),
    )
    change_rows(settings.database_path, "DELETE FROM booking WHERE booking_id = 'B102'")

    def ask(text: str) -> None:
        screen.send(text)
        screen.expect_ready()

    ask("Cancel booking B201.")
    expect_approved_markup(screen.turns.last, "10e-no-active-match.html", 1)
    ask("Cancel my logic analyzer booking.")
    expect_approved_markup(screen.turns.last, "10e-no-active-match.html", 3)
    ask("Cancel B101")
    screen.confirm_button.click()
    expect_block(screen, CANCELLED)
    ask("Cancel B101")
    expect(screen.turns.last).to_have_text(
        "BorrowBay: Already cancelled. Booking B101 is not active. Nothing changed."
    )
    expect(screen.review).to_have_count(1)
    ask("What have I booked?")
    expect_approved_markup(screen.turns.last, "08b-no-bookings.html", 1)
    ask("Look up B101.")
    expect_approved_markup(screen.turns.last, "08b-no-bookings.html", 3)


# Markup and size of each state


@pytest.mark.parametrize("name", ["Back", "Confirm"])
def test_block_has_the_markup_of_the_approved_screen(
    screen: Screen, llm: ScriptedLlm, settings: Settings, name: str
) -> None:
    insert_booking(settings.database_path, booked_row("B103", "maya", "CAM-01", 10))
    llm.will_give(cancellation(booking_id="B103"))
    screen.send("Cancel B103")
    screen.page.get_by_role("button", name=name).click()
    expect(screen.review).to_have_attribute("data-open", "false")

    file = {"Back": "09c-cancel-back.html", "Confirm": "09b-cancelled.html"}[name]
    expect_approved_markup(screen.turns.nth(1), file, 3)


@pytest.mark.ac("AC-014-01")
def test_conflict_has_the_markup_of_the_approved_screen(
    reviewed: Screen, settings: Settings
) -> None:
    set_status(settings, "B101", "Cancelled")

    reviewed.confirm_button.click()

    expect_block(reviewed, NOT_ACTIVE)
    expect(heading(reviewed.review)).to_be_focused()
    expect_approved_markup(reviewed.turns.nth(1), "10c-no-longer-active.html", 1)


STATES = ["review", "cancelled", "back", "not active", "not saved", "lost", "doubt"]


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
    if state == "not active":
        set_status(settings, "B101", "Cancelled")
    if state == "not saved":
        faults.write = write_fails_at(settings.database_path, "UPDATE")
    if state in ("lost", "doubt"):
        lose_the_answer(reviewed, was_handled=True)
    elif state in ("cancelled", "not active", "not saved"):
        reviewed.confirm_button.click()
    if state in ("back", "doubt"):
        reviewed.back_button.click()

    if state in ("not saved", "lost"):
        expect(heading(reviewed.turns.nth(2))).to_be_in_viewport()
        expect(reviewed.retry_button).to_be_visible()
    elif state != "review":
        expect(reviewed.review).to_have_attribute("data-open", "false")
        expect(heading(reviewed.review)).to_be_focused()
        expect(heading(reviewed.review)).to_be_in_viewport()

    assert page.evaluate("document.documentElement.scrollWidth") == width
    expect_accessible(page)
