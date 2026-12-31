"""The start content of an empty conversation (US-023, screens 02 and 12e)."""

import re

import pytest
from playwright.sync_api import Page, Route, expect

from borrowbay.llm.port import LlmFailureKind, Proposal
from borrowbay.settings import Settings
from tests.support import views
from tests.support.llm import Held, ScriptedLlm
from tests.support.proposals import availability, booking_list
from tests.support.screen import (
    CHAT_ENDED,
    Screen,
    expect_accessible,
    expect_no_answer,
    refuse,
)

NOTE = "Sample data. Today is January 14 on the demo clock."


def note(page: Page) -> str:
    return page.locator(".demo-note").inner_text()


def expect_start(screen: Screen) -> None:
    start = screen.start
    expect(start).to_be_visible()
    expect(start.get_by_role("heading", level=2)).to_have_text("January 15")
    expect(start.locator("h2 time")).to_have_attribute("datetime", "2027-01-15")
    expect(start.get_by_text("Book lab equipment for tomorrow.")).to_be_visible()
    instruments = start.get_by_role("list", name="Equipment you can book")
    expect(instruments.get_by_role("listitem")).to_have_text(
        [f"{name} ({equipment_id})" for equipment_id, name in views.NAMES.items()]
    )
    rule = f"{views.START['slot_rule']} Nothing changes until you select Confirm."
    expect(start.get_by_text(rule, exact=True)).to_be_visible()
    expect(start.get_by_role("heading", name="You can ask", level=3)).to_be_visible()
    expect(start.locator(".examples li")).to_have_text(
        [
            f"\N{LEFT DOUBLE QUOTATION MARK}{text}\N{RIGHT DOUBLE QUOTATION MARK}"
            for text in views.START["examples"]
        ]
    )
    expect(start.locator("a, button, input, [tabindex], [role]")).to_have_count(0)
    expect(screen.page.locator(".demo-note")).to_have_text(NOTE)


@pytest.mark.ac("AC-023-01", "AC-023-02", "AC-023-03", "AC-023-04")
def test_empty_conversation_shows_the_start_content(screen: Screen) -> None:
    expect_start(screen)
    expect(screen.start).to_have_accessible_name("January 15")
    expect(screen.page.get_by_role("status")).to_have_text("")
    expect(screen.turns).to_have_count(0)


@pytest.mark.ac("AC-023-01", "AC-023-02", "AC-023-03", "AC-023-04")
def test_each_value_comes_from_the_server(new_screen: Screen) -> None:
    start = {
        "today": "2031-02-28",
        "booking_day": "2031-03-01",
        "slot_rule": "Each slot is <b>two</b> hours.",
        "instruments": [
            {"equipment_id": "KLN-07", "name": "Glass kiln"},
            {"equipment_id": "ANV-01", "name": "Steam anvil"},
        ],
        "members": [{"member_id": "maya", "display_name": "Maya"}],
        "examples": ["Is the kiln hot?"],
    }
    session = {"session_id": "s", "epoch": 1, "member_id": "maya"}
    new_screen.page.route(
        "**/api/sessions",
        lambda route: route.fulfill(json={"session": session, "start": start}),
    )
    new_screen.open()

    expect(new_screen.start.get_by_role("heading", level=2)).to_have_text("March 1")
    expect(new_screen.start.locator(".instruments li")).to_have_text(
        ["Glass kiln (KLN-07)", "Steam anvil (ANV-01)"]
    )
    expect(new_screen.start.locator(".examples li")).to_have_text(
        [re.compile("^.Is the kiln hot\\?.$")]
    )
    text = new_screen.page.locator("main").inner_text()
    assert "Each slot is <b>two</b> hours." in text
    assert "Today is February 28 on the demo clock." in text
    assert "January" not in text
    assert "08:00" not in text


@pytest.mark.ac("AC-023-01")
@pytest.mark.parametrize(
    ("clock", "today", "booking_day"),
    [
        ("2027-04-30T09:00", "April 30", "May 1"),
        ("2027-12-31T09:00", "December 31", "January 1"),
    ],
)
class TestAnotherDemoClock:
    @pytest.fixture
    def settings(
        self, settings: Settings, monkeypatch: pytest.MonkeyPatch, clock: str
    ) -> Settings:
        monkeypatch.setenv("BORROWBAY_CLOCK", clock)
        return Settings(
            database_path=settings.database_path, log_path=settings.log_path
        )

    def test_start_shows_its_dates(
        self, screen: Screen, today: str, booking_day: str
    ) -> None:
        heading = screen.start.get_by_role("heading", level=2)
        expect(heading).to_have_text(booking_day)
        assert note(screen.page) == f"Sample data. Today is {today} on the demo clock."


@pytest.mark.ac("AC-023-06")
@pytest.mark.parametrize("result", [booking_list(), LlmFailureKind.UNAVAILABLE])
def test_first_message_removes_the_start_content(
    screen: Screen, llm: ScriptedLlm, result: Proposal | LlmFailureKind
) -> None:
    held = Held[Proposal](result)
    llm.will_give(held)
    expect_start(screen)

    screen.send("What have I booked?")
    held.wait_for_call()

    try:
        expect(screen.turns.first).to_have_text("You: What have I booked?")
        expect(screen.start).to_be_hidden()
        assert note(screen.page) == NOTE
    finally:
        held.release()

    screen.expect_ready()
    expect(screen.turns).to_have_count(2)
    expect(screen.start).to_be_hidden()
    assert note(screen.page) == NOTE


@pytest.mark.ac("AC-023-06")
def test_message_without_an_answer_removes_the_start_content(screen: Screen) -> None:
    screen.page.route("**/messages", refuse)
    expect_start(screen)

    screen.send("What have I booked?")

    expect_no_answer(screen)
    expect(screen.start).to_be_hidden()


@pytest.mark.task("BR-20")
def test_reload_shows_the_start_content_again(screen: Screen, llm: ScriptedLlm) -> None:
    llm.will_give(booking_list())
    screen.send("What have I booked?")
    screen.expect_ready()
    expect(screen.start).to_be_hidden()

    screen.page.reload()

    expect_start(screen)
    expect(screen.turns).to_have_count(0)


@pytest.mark.task("BR-20")
@pytest.mark.parametrize("width", [320, 1280])
def test_new_chat_after_a_restart_shows_the_start_content_and_the_notice(
    screen: Screen, llm: ScriptedLlm, width: int
) -> None:
    llm.will_give(booking_list(), booking_list())
    screen.page.set_viewport_size({"width": width, "height": 700})
    screen.send("What have I booked?")
    screen.expect_ready()
    screen.sessions.restart()

    screen.send("Look up B101.")

    expect_start(screen)
    notice = screen.page.get_by_role("status")
    expect(notice).to_have_text(CHAT_ENDED)
    expect(notice).to_be_in_viewport()
    expect(screen.turns).to_have_count(0)
    expect(screen.message).to_be_focused()
    screen.expect_ready()
    expect_accessible(screen.page)

    screen.send("What have I booked?")

    expect(screen.turns).to_have_count(2)
    expect(screen.start).to_be_hidden()
    expect(notice).to_have_text("")


@pytest.mark.ac("AC-023-06")
def test_page_without_the_start_content_shows_no_empty_part(
    new_screen: Screen, llm: ScriptedLlm
) -> None:
    llm.will_give(availability())
    new_screen.page.route("**/api/sessions", refuse)
    with new_screen.page.expect_event("requestfailed"):
        new_screen.open()

    expect(new_screen.start).to_be_hidden()
    assert new_screen.page.locator("main").inner_text().split() == ["Message", "Send"]
    expect_accessible(new_screen.page)

    new_screen.page.unroute("**/api/sessions")
    new_screen.send("Free at 11?")

    expect(new_screen.log.locator('[data-kind="availability"]')).to_be_visible()
    expect(new_screen.start).to_be_hidden()
    assert note(new_screen.page) == NOTE


@pytest.mark.ac("AC-023-06")
def test_late_start_content_does_not_appear_behind_a_message(
    new_screen: Screen, llm: ScriptedLlm
) -> None:
    llm.will_give(availability())
    late: list[Route] = []
    new_screen.page.route("**/api/sessions", late.append)
    with new_screen.page.expect_request("**/api/sessions"):
        new_screen.open()
    new_screen.send("Free at 11?")
    expect(new_screen.waiting).to_be_visible()

    late[0].continue_()

    expect(new_screen.log.locator('[data-kind="availability"]')).to_be_visible()
    expect(new_screen.start).to_be_hidden()
    assert len(late) == 1


@pytest.mark.task("BR-20")
def test_send_works_with_a_start_content_that_cannot_be_drawn(
    new_screen: Screen, llm: ScriptedLlm
) -> None:
    def without_start(route: Route) -> None:
        response = route.fetch()
        route.fulfill(response=response, json=response.json() | {"start": None})

    llm.will_give(availability())
    new_screen.page.route("**/api/sessions", without_start)
    with new_screen.page.expect_response("**/api/sessions"):
        new_screen.open()

    new_screen.send("Free at 11?")

    expect(new_screen.log.locator('[data-kind="availability"]')).to_be_visible()
    expect(new_screen.start).to_be_hidden()
    expect(new_screen.page.locator(".demo-note")).to_be_hidden()


COMPUTER_DATES = ["2026-12-31T23:30:00Z", "2031-07-01T00:30:00Z"]


def open_and_look_up(screen: Screen, llm: ScriptedLlm, date: str) -> None:
    llm.will_give(booking_list(booking_id="B101"))
    screen.page.clock.set_fixed_time(date)
    screen.open()
    expect_start(screen)

    screen.send("Look up B101.")

    expect(screen.log.get_by_role("cell")).to_have_text(
        ["Oscilloscope (OSC-01)", "January 15", "14:00", "15:00", "Active"]
    )


@pytest.mark.ac("AC-023-08")
@pytest.mark.parametrize("date", COMPUTER_DATES)
@pytest.mark.browser_context_args(timezone_id="America/Los_Angeles")
def test_computer_west_of_the_lab(
    new_screen: Screen, llm: ScriptedLlm, date: str
) -> None:
    open_and_look_up(new_screen, llm, date)


@pytest.mark.ac("AC-023-08")
@pytest.mark.parametrize("date", COMPUTER_DATES)
@pytest.mark.browser_context_args(timezone_id="Pacific/Kiritimati")
def test_computer_east_of_the_lab(
    new_screen: Screen, llm: ScriptedLlm, date: str
) -> None:
    open_and_look_up(new_screen, llm, date)


@pytest.mark.task("NFR-08")
def test_text_of_the_start_content_is_not_a_control(screen: Screen) -> None:
    expect_start(screen)

    screen.start.get_by_text("What have I booked?").click()

    expect(screen.message).to_have_value("")
    expect(screen.turns).to_have_count(0)
