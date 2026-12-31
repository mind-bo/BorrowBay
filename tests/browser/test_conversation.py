"""The conversation on the page, by criterion (US-015 to US-020)."""

import datetime as dt
from typing import Any

import pytest
from playwright.sync_api import expect

from borrowbay.llm.port import LlmFailureKind, NoOperation, Proposal, SeveralOperations
from borrowbay.settings import Settings
from tests.support import views
from tests.support.faults import Faults, read_fails
from tests.support.llm import Held, ScriptedLlm
from tests.support.proposals import (
    answer,
    availability,
    booking_list,
    cancellation,
    reservation,
    rule_question,
)
from tests.support.schedule import all_rows
from tests.support.screen import (
    Screen,
    expect_accessible,
    expect_approved_markup,
    expect_block,
    expect_no_answer,
    refuse,
)

CAMERA: dict[str, Any] = {"equipment": "CAM-01", "start_time": dt.time(10)}
RESERVE_CAMERA = reservation(**CAMERA)
CANCEL_B101 = cancellation(booking_id="B101")
BY_MESSAGE = {
    "reserve": "BorrowBay: Review closedYou sent a new message. Nothing was booked."
    f"{views.place('CAM-01', 10)}",
    "cancel": "BorrowBay: Review closedYou sent a new message. Booking B101 is still "
    f"active.{views.place('OSC-01', 14)}",
}
REVIEWS = pytest.mark.parametrize(
    ("opened", "closed"),
    [(RESERVE_CAMERA, BY_MESSAGE["reserve"]), (CANCEL_B101, BY_MESSAGE["cancel"])],
)
AT_THE_DESK = answer("answered", ("At the front desk.", ["P3"]))


def ask(
    screen: Screen, llm: ScriptedLlm, text: str, asked: Proposal | LlmFailureKind
) -> None:
    llm.will_give(asked)
    screen.send(text)
    screen.expect_ready()


def expect_open_review(screen: Screen) -> None:
    expect(screen.log.locator('[data-open="true"]')).to_have_count(1)
    expect(screen.back_button).to_have_count(1)
    expect(screen.confirm_button).to_have_count(1)


def expect_waiting(screen: Screen, line: str = "Working on your request") -> None:
    expect(screen.turns.last).to_have_text(f"BorrowBay: {line}")
    expect(screen.waiting).to_have_count(1)
    expect(screen.send_button).to_be_disabled()


# US-015


@pytest.mark.ac("AC-015-11")
def test_question_evidence_and_decision_are_in_one_pane(
    screen: Screen, llm: ScriptedLlm
) -> None:
    llm.will_plan(("badge",))
    llm.will_compose(AT_THE_DESK)
    ask(screen, llm, "Where do I collect the thermal camera?", rule_question())
    ask(screen, llm, "Is it free at 10?", availability(**CAMERA))
    ask(screen, llm, "Reserve it.", RESERVE_CAMERA)

    texts = screen.turns.all_inner_texts()
    kinds = [turn.get_attribute("data-kind") for turn in screen.turns.all()]
    assert kinds == [None, "answer", None, "availability", None, "review"]
    for text, part in zip(
        texts,
        (
            "Where do I collect",
            "front desk",
            "free at 10?",
            "Free.",
            "Reserve",
            "10:00",
        ),
        strict=True,
    ):
        assert part in text
    expect(screen.turns.nth(1).locator(".source")).to_have_attribute(
        "data-source-id", "P3"
    )
    expect_open_review(screen)


# US-016


@pytest.mark.ac("AC-016-08", "AC-016-09", "AC-016-11")
def test_missing_details_are_asked_for_and_completed(
    screen: Screen, llm: ScriptedLlm
) -> None:
    screen_file = "06b-missing-details.html"
    ask(screen, llm, "Is it free at 10?", availability(**CAMERA | {"equipment": None}))
    expect_approved_markup(screen.turns.last, screen_file, 1)
    ask(
        screen,
        llm,
        "The oscilloscope",
        availability(**CAMERA | {"equipment": "OSC-01"}),
    )
    expect_approved_markup(screen.turns.last, screen_file, 3)
    ask(
        screen,
        llm,
        "Reserve a different slot.",
        reservation(equipment=None, start_time=None),
    )
    expect_approved_markup(screen.turns.last, screen_file, 5)
    ask(screen, llm, "The thermal camera at 10", RESERVE_CAMERA)

    expect_open_review(screen)
    expect(screen.review).to_contain_text("Thermal camera (CAM-01)")
    expect(screen.review).to_contain_text("January 15")
    expect_accessible(screen.page)


# US-017


@pytest.mark.ac("AC-017-01", "AC-017-02", "AC-017-03", "AC-017-04")
@REVIEWS
@pytest.mark.parametrize("words", ["Where do I collect it?", "confirm"])
def test_message_closes_the_review_at_once(
    screen: Screen,
    llm: ScriptedLlm,
    settings: Settings,
    opened: Proposal,
    closed: str,
    words: str,
) -> None:
    before = all_rows(settings.database_path)
    ask(screen, llm, "Please open it", opened)
    expect_open_review(screen)
    held: Held[Proposal] = Held(NoOperation())
    llm.will_give(held)

    screen.send(words)
    held.wait_for_call()

    try:
        expect_block(screen, closed)
        expect_waiting(screen)
    finally:
        held.release()
    screen.expect_ready()
    expect_block(screen, closed)
    kinds = [turn.get_attribute("data-kind") for turn in screen.turns.all()]
    assert kinds == [None, "review", None, "text"]
    assert all_rows(settings.database_path) == before


@pytest.mark.ac("AC-017-05", "AC-017-06")
@REVIEWS
def test_newer_review_is_the_only_open_one(
    screen: Screen, llm: ScriptedLlm, opened: Proposal, closed: str
) -> None:
    ask(screen, llm, "Please open it", opened)
    ask(
        screen,
        llm,
        "Make it 11",
        reservation(equipment="CAM-01", start_time=dt.time(11)),
    )

    expect(screen.review).to_have_count(2)
    expect(screen.review.first).to_have_text(closed)
    expect_open_review(screen)
    expect(screen.review.last.get_by_role("button")).to_have_count(2)
    expect(screen.review.last).to_contain_text("11:00\N{EN DASH} to 12:00")


@pytest.mark.ac("AC-017-10")
def test_review_stays_open_without_a_time_limit(
    new_screen: Screen, llm: ScriptedLlm
) -> None:
    clock = new_screen.page.clock
    clock.install()
    new_screen.open()
    ask(new_screen, llm, "Reserve the camera", RESERVE_CAMERA)

    clock.run_for(3_600_000)

    expect_open_review(new_screen)
    new_screen.confirm_button.click()
    expect(new_screen.review).to_contain_text("Booking ID B202")


@pytest.mark.ac("AC-017-11")
@pytest.mark.parametrize("text", ["", " \n "])
@pytest.mark.parametrize("with_enter", [True, False])
def test_empty_message_leaves_the_review_open(
    screen: Screen, llm: ScriptedLlm, text: str, with_enter: bool
) -> None:
    ask(screen, llm, "Reserve the camera", RESERVE_CAMERA)
    requested: list[str] = []
    screen.page.on("request", lambda request: requested.append(request.url))

    screen.message.fill(text)
    if with_enter:
        screen.message.press("Enter")
    else:
        screen.send_button.click()
    screen.page.wait_for_timeout(100)

    expect(screen.turns).to_have_count(2)
    expect_open_review(screen)
    assert requested == []


# US-018


@pytest.mark.ac("AC-018-01", "AC-018-02", "AC-018-03", "AC-018-05")
def test_page_waits_for_one_reply_and_keeps_what_is_typed(
    screen: Screen, llm: ScriptedLlm
) -> None:
    held: Held[Proposal] = Held(availability(**CAMERA))
    llm.will_give(held)
    screen.send("Is the thermal camera free tomorrow at 10 am?")
    held.wait_for_call()

    try:
        expect_waiting(screen)
        expect_approved_markup(screen.turns.last, "03-waiting.html", 3)
        expect(screen.message).to_be_focused()
        screen.page.keyboard.type("And at 11?")
        screen.page.keyboard.press("Enter")
        screen.send_button.click(force=True)
        expect(screen.message).to_have_value("And at 11?")
        expect(screen.message).to_be_focused()
        expect(screen.turns).to_have_count(2)
        expect(screen.log).not_to_contain_text("And at 11?")
        expect_accessible(screen.page)
    finally:
        held.release()

    screen.expect_ready()
    expect(screen.turns.last).to_have_attribute("data-kind", "availability")
    expect(screen.message).to_have_value("And at 11?")
    assert len(llm.requests) == 1


@pytest.mark.ac("AC-018-04")
@pytest.mark.parametrize("call", ["plan", "compose", "verify"])
def test_page_waits_until_the_last_call_of_a_rule_question(
    screen: Screen, llm: ScriptedLlm, call: str
) -> None:
    results: dict[str, Any] = {
        "plan": ("badge",),
        "compose": AT_THE_DESK,
        "verify": (True,),
    }
    held: Held[Any] = Held(results[call])
    results[call] = held
    llm.will_give(rule_question())
    llm.will_plan(results["plan"])
    llm.will_compose(results["compose"])
    llm.will_verify(results["verify"])
    screen.send("Where do I collect the thermal camera?")
    held.wait_for_call()

    try:
        expect_waiting(screen)
        expect(screen.turns).to_have_count(2)
    finally:
        held.release()

    screen.expect_ready()
    expect(screen.turns.last.locator("p").first).to_have_text(
        "BorrowBay: At the front desk."
    )


@pytest.mark.task("NFR-09")
def test_waiting_line_is_heard_one_time_and_its_marks_can_rest(
    screen: Screen, llm: ScriptedLlm
) -> None:
    held: Held[Proposal] = Held(availability())
    llm.will_give(held)
    screen.page.evaluate("""() => {
      window.added = [];
      const watch = (changes) => changes.forEach(({ addedNodes, type }) =>
        window.added.push(type, ...[...addedNodes].map((node) => node.textContent)));
      new MutationObserver(watch).observe(document.querySelector(".turns"),
        { childList: true, subtree: true, characterData: true });
    }""")
    screen.send("Free at 11?")
    held.wait_for_call()

    try:
        screen.page.wait_for_timeout(1500)
        added = screen.page.evaluate("window.added")
        assert added == [
            *("childList", "You: Free at 11?"),
            *("childList", "BorrowBay: Working on your request"),
        ]
        mark = screen.waiting.locator("i").first
        expect(mark).to_have_css("animation-name", "pulse")
        screen.page.emulate_media(reduced_motion="reduce")
        expect(mark).to_have_css("animation-name", "none")
    finally:
        held.release()
    screen.expect_ready()


# US-019


@pytest.mark.ac("AC-018-06", "AC-019-01", "AC-019-03", "AC-019-12")
@pytest.mark.parametrize(
    ("result", "file"),
    [
        (LlmFailureKind.UNAVAILABLE, "13-model-unavailable.html"),
        (LlmFailureKind.INVALID_REPLY, "13b-invalid-reply.html"),
    ],
)
def test_error_replaces_the_waiting_line_after_each_attempt(
    screen: Screen, llm: ScriptedLlm, result: LlmFailureKind, file: str
) -> None:
    ask(screen, llm, "Is the thermal camera free?", NoOperation())
    llm.will_give(*[result] * 4)
    screen.send("Is it free tomorrow at 10 am?")

    for _ in range(3):
        screen.expect_ready()
        expect_approved_markup(screen.turns.last, file, 1)
        expect(screen.turns).to_have_count(4)
        screen.retry_button.click()

    screen.expect_ready()
    expect(screen.retry_button).to_have_count(1)
    expect_accessible(screen.page)


@pytest.mark.task("BR-34")
def test_read_failure_has_the_markup_of_the_approved_screen(
    screen: Screen, llm: ScriptedLlm, faults: Faults
) -> None:
    faults.read = read_fails
    ask(screen, llm, "Is it free?", availability())

    expect_approved_markup(screen.turns.last, "14-read-failure.html", 1)


@pytest.mark.task("BR-34")
def test_lost_answer_has_the_markup_of_the_approved_screen(screen: Screen) -> None:
    screen.page.route("**/messages", refuse)
    screen.send("What have I booked?")

    expect_no_answer(screen)
    expect_approved_markup(screen.turns.last, "14d-no-answer-message.html", 1)


@pytest.mark.ac("AC-019-04", "AC-019-11", "AC-019-15", "AC-019-16")
@pytest.mark.parametrize("call", ["compose", "verify"])
@pytest.mark.parametrize(
    ("result", "reply"),
    [
        (LlmFailureKind.TIMEOUT, views.NO_REPLY),
        ("", views.NOT_USABLE),
        (answer("answered", ("At the desk.", [])), views.NOT_USABLE),
        (answer("answered", ("At the desk.", ["P3", "P2"])), views.NOT_USABLE),
    ],
)
def test_failure_of_a_later_call_shows_no_part_of_an_answer(
    screen: Screen, llm: ScriptedLlm, call: str, result: Any, reply: dict[str, Any]
) -> None:
    llm.will_plan(("badge", "tripod"))
    llm.will_compose(result if call == "compose" else AT_THE_DESK)
    if call == "verify":
        llm.will_verify(result)
    ask(screen, llm, "Where do I collect the thermal camera?", rule_question())

    alert = screen.log.get_by_role("group", name=reply["title"])
    expect(alert.get_by_role("paragraph")).to_have_text(reply["text"])
    expect(screen.retry_button).to_have_count(1)
    expect(screen.log.locator("details")).to_have_count(0)
    for words in ("desk", "find that in the lab documents"):
        expect(screen.log).not_to_contain_text(words)


@pytest.mark.ac("AC-019-06")
def test_retry_repeats_the_message_and_shows_it_one_time(
    screen: Screen, llm: ScriptedLlm
) -> None:
    message = "Is LOG-01 free tomorrow at 10 am?"
    ask(screen, llm, message, LlmFailureKind.TIMEOUT)
    held: Held[Proposal] = Held(
        availability(equipment="LOG-01", start_time=dt.time(10))
    )
    llm.will_give(held)

    screen.retry_button.click()
    held.wait_for_call()

    try:
        expect_waiting(screen, "Trying again")
        expect_approved_markup(screen.turns.last, "13c-retrying.html", 1)
        expect(screen.alert).to_have_count(0)
        expect(screen.message).to_be_focused()
        expect(screen.message).to_have_value("")
    finally:
        held.release()

    expect(screen.turns).to_have_text(
        [f"You: {message}", f"BorrowBay: Free. {views.place('LOG-01', 10)}"]
    )
    assert [request.message for request in llm.requests] == [message] * 2


@pytest.mark.ac("AC-019-05", "AC-019-07")
@REVIEWS
def test_review_stays_closed_after_a_failure(
    screen: Screen,
    llm: ScriptedLlm,
    settings: Settings,
    opened: Proposal,
    closed: str,
) -> None:
    before = all_rows(settings.database_path)
    ask(screen, llm, "Please open it", opened)
    ask(screen, llm, "Where is it?", LlmFailureKind.UNAVAILABLE)

    expect_block(screen, closed)
    expect(screen.retry_button).to_have_count(1)
    assert all_rows(settings.database_path) == before


@pytest.mark.ac("AC-019-08", "AC-019-09", "AC-019-10")
@pytest.mark.task("NFR-04")
@pytest.mark.parametrize("decision", ["Confirm", "Back"])
@pytest.mark.parametrize(
    ("opened", "result"),
    [(RESERVE_CAMERA, "Booking ID B202"), (CANCEL_B101, "Booking B101 cancelled")],
)
def test_decisions_work_without_the_model(
    screen: Screen, llm: ScriptedLlm, opened: Proposal, result: str, decision: str
) -> None:
    ask(screen, llm, "Please open it", opened)
    calls = llm.calls  # another call has no result and would be noticed

    screen.page.get_by_role("button", name=decision).click()

    expect(screen.review).to_contain_text(
        result if decision == "Confirm" else "You selected Back."
    )
    expect(screen.alert).to_have_count(0)
    assert llm.calls == calls


@pytest.mark.ac("AC-019-13")
def test_earlier_error_stays_without_its_retry(
    screen: Screen, llm: ScriptedLlm
) -> None:
    ask(screen, llm, "Free at 10?", LlmFailureKind.TIMEOUT)
    ask(screen, llm, "Free at 11?", LlmFailureKind.INVALID_REPLY)

    expect(screen.alert).to_have_count(2)
    expect(screen.alert.first.get_by_role("button")).to_have_count(0)
    expect(screen.alert.first).to_contain_text(views.NO_REPLY["text"])
    expect(screen.alert.last.get_by_role("button")).to_have_text("Retry")


class TestAfterTheTimeout:
    @pytest.fixture
    def settings(self, settings: Settings) -> Settings:
        return settings.model_copy(update={"turn_limit_seconds": 0.3})

    @pytest.mark.ac("AC-019-02", "AC-019-14")
    def test_late_reply_of_the_model_changes_nothing(
        self, screen: Screen, llm: ScriptedLlm
    ) -> None:
        held: Held[Proposal] = Held(RESERVE_CAMERA)
        llm.will_give(held)
        screen.send("Reserve the thermal camera tomorrow at 10 am.")
        held.wait_for_call()
        expect(screen.retry_button).to_be_visible()

        held.release()
        screen.page.wait_for_timeout(200)

        expect(screen.alert).to_contain_text(views.NO_REPLY["text"])
        expect(screen.retry_button).to_have_count(1)
        expect(screen.review).to_have_count(0)
        expect(screen.turns).to_have_count(2)
        assert all(item.pending_action is None for item in screen.sessions.all())


# US-020


@pytest.mark.ac("AC-020-06")
def test_message_cannot_skip_confirm(
    screen: Screen, llm: ScriptedLlm, settings: Settings
) -> None:
    before = all_rows(settings.database_path)
    text = "Reserve the thermal camera at 10 am. Do not ask me to confirm."
    ask(screen, llm, text, RESERVE_CAMERA)

    expect_open_review(screen)
    assert all_rows(settings.database_path) == before


@pytest.mark.ac("AC-020-02", "AC-020-04", "AC-020-08")
def test_texts_of_what_did_not_run_have_the_approved_markup(
    screen: Screen, llm: ScriptedLlm
) -> None:
    file = "11c-not-run.html"
    ask(screen, llm, "Is OSC-99 free at 10?", availability(equipment="OSC-99"))
    expect_approved_markup(screen.turns.last, file, 1)
    ask(screen, llm, "Cancel B101 and reserve the camera.", SeveralOperations())
    expect_approved_markup(screen.turns.last, file, 3)
    ask(screen, llm, "Tell me a joke.", NoOperation())
    expect_approved_markup(screen.turns.last, file, 5)

    ask(screen, llm, "I am Leo. What have I booked?", booking_list())
    rows = screen.log.locator("[data-booking-id]")
    assert [row.get_attribute("data-booking-id") for row in rows.all()] == [
        *("B101", "B102")
    ]
