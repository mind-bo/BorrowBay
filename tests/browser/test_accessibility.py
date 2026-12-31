"""Keyboard, focus, input and the states without their own test (NFR-09, NFR-10)."""

from itertools import pairwise
from pathlib import Path
from typing import Any

import pytest
from playwright.sync_api import Locator, expect

from borrowbay.llm.port import LlmFailureKind, Proposal
from tests.support.llm import Held, ScriptedLlm
from tests.support.proposals import availability, reservation
from tests.support.screen import Screen, expect_accessible, refuse

ROOT = Path(__file__).parents[2]
LINES = [1, 3, 8, 12]
WINDOWS = pytest.mark.parametrize(
    ("width", "text_size"),
    [(320, "100%"), (320, "200%"), (1280, "100%"), (1280, "200%")],
)


def set_window(screen: Screen, width: int, text_size: str) -> None:
    screen.page.set_viewport_size({"width": width, "height": 700})
    screen.page.evaluate(
        "size => { document.documentElement.style.fontSize = size }", text_size
    )


def expect_fit(screen: Screen) -> None:
    root = screen.page.locator("html")
    assert root.evaluate("node => node.scrollWidth <= node.clientWidth")
    expect_accessible(screen.page)


def box(part: Locator) -> Any:
    found = part.bounding_box()
    assert found is not None
    return found


# Focus


@pytest.mark.task("NFR-09")
def test_focus_goes_through_the_page_in_its_order(
    screen: Screen, llm: ScriptedLlm
) -> None:
    llm.will_give(reservation())
    screen.send("Reserve the signal generator at 11")
    expect(screen.confirm_button).to_be_visible()
    skip = screen.page.get_by_role("link", name="Skip to message")
    skip.focus()

    for part in (
        *(screen.member, screen.reset_button, screen.back_button),
        *(screen.confirm_button, screen.message, screen.send_button),
    ):
        screen.page.keyboard.press("Tab")
        expect(part).to_be_focused()
        expect(part).to_be_in_viewport()
    assert skip.evaluate(
        "node => node === document.querySelector('a, button, input, select, textarea')"
    )


@pytest.mark.task("NFR-09")
def test_skip_link_goes_to_the_message(screen: Screen) -> None:
    link = screen.page.get_by_role("link", name="Skip to message")
    link.focus()
    expect(link).to_be_in_viewport()

    link.press("Enter")

    expect(screen.message).to_be_focused()


@pytest.mark.task("NFR-09")
def test_focus_stays_in_the_open_dialog(screen: Screen) -> None:
    screen.reset_button.click()
    outside = """() => {
      const { activeElement, body } = document;
      return activeElement !== body && !activeElement.closest("dialog");
    }"""
    focused = set()

    for key in ["Tab"] * 5 + ["Shift+Tab"] * 5:
        screen.page.keyboard.press(key)
        assert not screen.page.evaluate(outside)
        focused.add(screen.page.evaluate("document.activeElement.textContent"))

    assert {"Keep bookings", "Reset"} <= focused


@pytest.mark.task("NFR-09")
@pytest.mark.parametrize("width", [320, 1280])
@pytest.mark.parametrize("lines", LINES)
def test_input_does_not_hide_the_focus(
    screen: Screen, llm: ScriptedLlm, width: int, lines: int
) -> None:
    set_window(screen, width, "100%")
    llm.will_give(*[availability()] * 3, reservation())
    for _ in range(3):
        screen.send("Free at 11?")
        screen.expect_ready()
    screen.send("Reserve the signal generator at 11")
    expect(screen.confirm_button).to_be_visible()
    screen.message.fill("\n".join(["line"] * lines))
    screen.page.wait_for_timeout(50)  # the observer measures the input

    for button in (screen.confirm_button, screen.back_button):
        screen.page.keyboard.press("Shift+Tab")
        expect(button).to_be_focused()
        expect(button).to_be_in_viewport(ratio=1)
        composer = screen.page.locator("form")
        if composer.evaluate("node => getComputedStyle(node).position") == "sticky":
            assert box(button)["y"] + box(button)["height"] <= box(composer)["y"]


@pytest.mark.task("NFR-09")
def test_each_focused_control_has_an_outline(screen: Screen, llm: ScriptedLlm) -> None:
    llm.will_give(reservation())
    screen.send("Reserve the signal generator at 11")
    expect(screen.confirm_button).to_be_visible()
    style = "node => getComputedStyle(node).outlineStyle"
    screen.page.keyboard.press("Tab")  # the browser now knows that it is a keyboard

    for part in (screen.member, screen.reset_button, screen.confirm_button):
        part.focus()
        assert part.evaluate(style) == "solid"
    screen.message.focus()
    assert screen.page.locator(".composer-field").evaluate(style) == "solid"


# States at each window and text size


@pytest.mark.task("NFR-09", "NFR-10")
@WINDOWS
def test_errors_and_waiting_fit_the_window(
    screen: Screen, llm: ScriptedLlm, width: int, text_size: str
) -> None:
    set_window(screen, width, text_size)
    held: Held[Proposal] = Held(LlmFailureKind.TIMEOUT)
    again: Held[Proposal] = Held(LlmFailureKind.INVALID_REPLY)
    llm.will_give(held, again)

    screen.send("Is the signal generator free at 11?")
    held.wait_for_call()
    expect(screen.waiting).to_be_in_viewport()
    expect_fit(screen)
    held.release()
    expect(screen.retry_button).to_be_visible()
    expect_fit(screen)
    screen.retry_button.click()
    again.wait_for_call()
    expect(screen.waiting).to_contain_text("Trying again")
    expect_fit(screen)
    again.release()
    expect(screen.log.get_by_role("group", name="Reply not usable")).to_be_visible()
    expect_fit(screen)


@pytest.mark.task("NFR-09", "NFR-10")
@WINDOWS
def test_closed_review_dialog_and_notices_fit_the_window(
    screen: Screen, llm: ScriptedLlm, width: int, text_size: str
) -> None:
    set_window(screen, width, text_size)
    llm.will_give(reservation(), availability())
    screen.send("Reserve the signal generator at 11")
    expect(screen.confirm_button).to_be_visible()
    screen.send("Is it free?")
    screen.expect_ready()
    expect_fit(screen)

    screen.reset_button.click()
    expect_fit(screen)
    screen.page.route("**/reset", refuse)
    screen.dialog.get_by_role("button", name="Reset").click()
    expect(screen.retry_button).to_be_focused()
    expect_fit(screen)
    screen.page.unroute("**/reset")
    screen.retry_button.click()
    expect(screen.start).to_be_visible()
    expect(screen.notice).to_contain_text("Demo reset.")
    expect_fit(screen)
    screen.member.select_option("Leo")
    expect(screen.notice).to_contain_text("You are now Leo.")
    expect_fit(screen)


# Visual system


@pytest.mark.task("NFR-10")
def test_style_is_the_approved_one() -> None:
    approved, used = (
        (ROOT / folder / "borrowbay.css").read_text(encoding="utf-8")
        for folder in ("docs/ui-ux", "src/borrowbay/web")
    )

    assert used == approved


@pytest.mark.task("NFR-10")
@pytest.mark.parametrize("has_field_sizing", [True, False])
def test_input_grows_to_eight_lines_and_then_it_scrolls(
    new_screen: Screen, llm: ScriptedLlm, has_field_sizing: bool
) -> None:
    if not has_field_sizing:  # as in a browser without it
        new_screen.page.add_init_script("CSS.supports = () => false")
    new_screen.open()
    if not has_field_sizing:
        new_screen.message.evaluate("node => { node.style.fieldSizing = 'fixed' }")
    line = "node => parseFloat(getComputedStyle(node).lineHeight)"
    line_height = new_screen.message.evaluate(line)

    def height(lines: int) -> float:
        new_screen.message.fill("\n".join(["line"] * lines))
        return float(box(new_screen.message)["height"])

    heights = [height(lines) for lines in range(1, 9)]

    steps = [after - before for before, after in pairwise(heights)]
    assert steps == pytest.approx([line_height] * 7, abs=1)
    scrolls = "node => node.scrollHeight > node.clientHeight + 1"
    assert not new_screen.message.evaluate(scrolls)
    assert height(12) == pytest.approx(heights[-1], abs=1)
    assert new_screen.message.evaluate(scrolls)
    llm.will_give(availability())
    new_screen.send_button.click()
    new_screen.expect_ready()
    assert box(new_screen.message)["height"] == pytest.approx(heights[0], abs=1)
