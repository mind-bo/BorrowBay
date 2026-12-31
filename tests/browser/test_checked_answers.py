"""Checked answers on the page, from an own library (screen 05b)."""

import pytest
from playwright.sync_api import expect

from borrowbay.llm.port import LlmFailureKind
from borrowbay.settings import Settings
from tests.support import views
from tests.support.library import entry, write_library
from tests.support.llm import ScriptedLlm
from tests.support.proposals import answer, checked, rule_question
from tests.support.screen import Screen, expect_accessible, expect_approved_markup

SCREEN = "05b-checked-answer.html"
DOCUMENTS = [
    (
        entry("MAN-VNA-01", title="Network analyzer manual", source_type="manual"),
        "## 4.1 Before a measurement\n\nLet the network analyzer warm up for 60 "
        "minutes. Calibrate it after this time, not before.",
    ),
    (
        entry("P9", title="Calibration and measurement quality"),
        "## 3.2 Warm-up time\n\nLet an instrument warm up for 20 minutes, unless its "
        "manual gives a longer time.",
    ),
    (
        entry(
            "SOP-04",
            title="Care of RF connectors",
            source_type="procedure",
            version=2,
        ),
        "## 3.1 Cleaning\n\nClean the thread and the contact surface with a dry, "
        "lint-free swab. Use isopropyl alcohol only if dirt stays. Let the connector "
        "dry for two minutes before you connect a cable.",
    ),
]
WARM_UP = "How long must the network analyzer warm up?"
WARM_UP_SEARCHES = ("network analyzer warm up", "warm-up time of an instrument")
WARM_UP_ANSWER = answer(
    "answered",
    (
        "Let the network analyzer (VNA-01) warm up for 60 minutes. This rule is for "
        "VNA-01 and applies before the general lab rule of 20 minutes.",
        ["P9#001", "MAN-VNA-01#001"],
    ),
)
CLEANING = "How do I clean the connectors of the spectrum analyzer, and how often?"
CLEANING_ANSWER = answer(
    "answered",
    (
        "Clean an RF connector of the spectrum analyzer (SPA-01) with a dry, lint-free "
        "swab, and use isopropyl alcohol only if dirt stays.",
        ["SOP-04#001"],
    ),
    ("A planted-claim: clean it each day.", ["P9#001"]),
)


@pytest.fixture
def settings(settings: Settings) -> Settings:
    write_library(settings.library_path, *DOCUMENTS)
    return settings


def ask(
    screen: Screen,
    llm: ScriptedLlm,
    message: str,
    searches: tuple[str, ...],
    raw: str,
    result: str | LlmFailureKind,
) -> None:
    llm.will_give(rule_question(question=message))
    llm.will_plan(searches)
    llm.will_compose(raw)
    llm.will_verify(result)
    screen.send(message)
    screen.expect_ready()


@pytest.mark.ac("AC-027-05", "AC-027-10")
@pytest.mark.parametrize("width", [320, 1280])
def test_answers_have_the_markup_of_the_approved_screen(
    screen: Screen, llm: ScriptedLlm, width: int
) -> None:
    screen.page.set_viewport_size({"width": width, "height": 900})
    ask(screen, llm, WARM_UP, WARM_UP_SEARCHES, WARM_UP_ANSWER, checked(True))
    screen.turns.nth(1).locator("summary").first.click()
    ask(
        screen,
        llm,
        CLEANING,
        ("clean an RF connector", "calibration time of an instrument"),
        CLEANING_ANSWER,
        checked(True, False),
    )

    expect_approved_markup(screen.turns.nth(1), SCREEN, 1)
    expect_approved_markup(screen.turns.nth(3), SCREEN, 3)
    expect(screen.log).not_to_contain_text("planted")
    page_width = screen.page.evaluate("document.documentElement.scrollWidth")
    assert page_width == width
    expect_accessible(screen.page)


@pytest.mark.ac("AC-027-07")
def test_failed_check_shows_an_error_and_no_part_of_the_answer(
    screen: Screen, llm: ScriptedLlm
) -> None:
    searches = ("clean an RF connector", "calibration time of an instrument")
    failure = LlmFailureKind.UNAVAILABLE
    ask(screen, llm, CLEANING, searches, CLEANING_ANSWER, failure)

    alert = screen.log.get_by_role("group", name=views.NO_REPLY["title"])
    expect(alert.get_by_role("paragraph")).to_have_text(views.NO_REPLY["text"])
    expect(screen.log.locator("details")).to_have_count(0)
    for part in ("swab", "planted"):
        expect(screen.log).not_to_contain_text(part)

    llm.will_give(rule_question(question=CLEANING))
    llm.will_plan(searches)
    llm.will_compose(CLEANING_ANSWER)
    llm.will_verify(checked(False, False))
    screen.retry_button.click()

    expect(screen.turns.nth(1).locator("p").first).to_have_text(
        f"BorrowBay: {views.NOT_FOUND['text']}"
    )
    screen.expect_ready()
