"""Rule answers on the page: the text, the sources and what they open."""

import re

import pytest
from playwright.sync_api import Locator, Request, expect

from borrowbay.settings import Settings
from tests.support import views
from tests.support.llm import ScriptedLlm
from tests.support.proposals import answer, cancellation, rule_question
from tests.support.schedule import all_rows
from tests.support.screen import (
    Screen,
    disclosures,
    expect_accessible,
    expect_approved_markup,
    expect_block,
    expect_no_alert,
    rule_answer,
    show_reply,
)
from tests.support.views import M1, NOT_FOUND, P1, P2, P3

CAMERA = "Which accessories does the thermal camera support, and where do I collect it?"
CAMERA_ANSWER = (
    "The thermal camera (CAM-01) supports a tripod mount, a USB-C cable and a close-up "
    "lens. Collect it at the front desk and bring your lab badge."
)
RULES = "What are the booking and cancellation rules?"
RULES_ANSWER = (
    "You can cancel at any time before the slot starts. There is no penalty, and the "
    "slot becomes available immediately. Only the member who made the booking can "
    "cancel it. The oscilloscope (OSC-01) limit is two hours, but BorrowBay books "
    "one-hour slots only."
)
LONG = {
    "source_type": "procedure",
    "id": "MAN-CAM-01#012",
    "title": "Preparation, calibration and storage of the instruments of the workshop",
    "section": "12.4 Measurements close to an open part",
    "version": "3",
    "passage": "Wait for ten minutes. " * 12 + "x" * 300,
}


def library_source(name: str, version: str, passage: str) -> dict[str, str]:
    """A source as on screen 04b: type, ID, title and section are in the name."""
    source_type, document_id, title, section = name.split("; ")
    return {
        "source_type": source_type,
        "id": f"{document_id}#007",
        "title": title,
        "section": section,
        "version": version,
        "passage": passage,
    }


LIBRARY_SOURCES = [
    library_source(
        "manual; MAN-CAM-01; Thermal camera manual; 3.2 Warm-up",
        "2",
        "Let the camera run for 15 minutes before you record a temperature. During "
        "this time, the reading can drift by up to 2 °C.",
    ),
    library_source(
        "procedure; SOP-07; Thermal measurements; 2.1 Shiny surfaces",
        "1",
        "Bare metal reflects heat, so the camera shows a wrong temperature. Put a "
        "piece of matt tape on the metal and measure the tape.",
    ),
    library_source(
        "policy; P12; Electrical safety; 4.1 Distance from open parts",
        "1",
        "Keep your hands and each tool 30 cm or more from an open part that carries "
        "more than 50 V. Use a cover if this distance is not possible.",
    ),
]


def sources(screen: Screen) -> Locator:
    return screen.log.locator("details.source")


def passage(source: Locator) -> Locator:
    return source.locator("blockquote")


def expect_open(source: Locator, citation: dict[str, str], line: str) -> None:
    expect(passage(source)).to_be_visible()
    expect(passage(source).get_by_role("paragraph")).to_have_text(citation["passage"])
    expect(passage(source).locator("cite")).to_have_text(line)
    expect(source.locator("summary")).to_be_visible()


def expect_closed(source: Locator) -> None:
    expect(source).to_be_visible()
    expect(passage(source)).to_be_hidden()


def ask(screen: Screen, llm: ScriptedLlm, message: str, raw: str) -> None:
    llm.will_give(rule_question())
    llm.will_compose(raw)
    screen.send(message)
    screen.expect_ready()


@pytest.fixture
def camera(screen: Screen, llm: ScriptedLlm) -> Screen:
    """An answer with M1 and P3, both closed."""
    ask(screen, llm, CAMERA, answer("answered", (CAMERA_ANSWER, ["P3", "M1"])))
    return screen


@pytest.mark.ac("AC-001-08", "AC-001-09", "AC-001-15")
def test_answer_has_its_text_and_its_closed_sources(camera: Screen) -> None:
    turn = camera.turns.nth(1)

    expect(turn).to_have_attribute("data-kind", "answer")
    expect(turn).to_have_attribute("data-turn-id", re.compile(".+"))
    expect(turn.locator("p").first).to_have_text(f"BorrowBay: {CAMERA_ANSWER}")
    expect(sources(camera)).to_have_count(2)
    for index, name in enumerate(("M1 Equipment manual", "P3 Camera collection")):
        expect(sources(camera).nth(index)).to_have_attribute("data-source-id", name[:2])
        expect(sources(camera).nth(index).locator("summary")).to_have_text(name)
        expect_closed(sources(camera).nth(index))
    expect(camera.message).to_be_focused()
    expect_accessible(camera.page)


@pytest.mark.ac("AC-002-01", "AC-002-02", "AC-002-03", "AC-002-04")
def test_each_source_opens_and_closes_alone(camera: Screen) -> None:
    manual, policy = sources(camera).nth(0), sources(camera).nth(1)

    manual.locator("summary").click()
    expect_open(manual, M1, "Manual M1, version 1")
    expect_closed(policy)

    policy.locator("summary").click()
    expect_open(manual, M1, "Manual M1, version 1")
    expect_open(policy, P3, "Policy P3, version 1")
    expect_accessible(camera.page)

    manual.locator("summary").click()
    expect_closed(manual)
    expect_open(policy, P3, "Policy P3, version 1")
    expect(camera.turns.nth(1).locator("p").first).to_contain_text(CAMERA_ANSWER)


@pytest.mark.ac("AC-002-03")
def test_new_answer_leaves_an_earlier_source_open(
    camera: Screen, llm: ScriptedLlm
) -> None:
    sources(camera).nth(0).locator("summary").click()

    ask(camera, llm, RULES, answer("answered", ("No penalty.", ["P1"])))

    expect(sources(camera)).to_have_count(3)
    expect_open(sources(camera).nth(0), M1, "Manual M1, version 1")
    expect_closed(sources(camera).nth(1))
    expect_closed(sources(camera).nth(2))


@pytest.mark.ac("AC-002-01", "AC-002-04")
@pytest.mark.task("NFR-09")
def test_sources_work_with_the_keyboard(camera: Screen) -> None:
    keyboard = camera.page.keyboard
    manual, policy = sources(camera).nth(0), sources(camera).nth(1)

    keyboard.press("Shift+Tab")
    expect(camera.log.locator(".evidence summary")).to_be_focused()
    keyboard.press("Shift+Tab")
    expect(policy.locator("summary")).to_be_focused()
    keyboard.press("Shift+Tab")
    expect(manual.locator("summary")).to_be_focused()
    keyboard.press("Enter")
    expect_open(manual, M1, "Manual M1, version 1")
    expect(manual.locator("summary")).to_be_focused()
    keyboard.press("Tab")
    keyboard.press("Space")
    expect_open(policy, P3, "Policy P3, version 1")
    keyboard.press("Space")
    expect_closed(policy)
    expect_open(manual, M1, "Manual M1, version 1")


@pytest.mark.ac("AC-001-09")
@pytest.mark.task("NFR-09")
def test_source_has_a_name_and_a_state(camera: Screen) -> None:
    sources(camera).nth(1).locator("summary").click()

    assert disclosures(camera.page) == [
        ("M1 Equipment manual", False),
        ("P3 Camera collection", True),
        ("How this answer was found", False),
    ]


@pytest.mark.ac("AC-003-02", "AC-003-03")
def test_fixed_sentence_has_no_source(screen: Screen, llm: ScriptedLlm) -> None:
    llm.will_give(rule_question())
    screen.send("Is there a cafeteria?")
    screen.expect_ready()
    ask(screen, llm, CAMERA, answer("not_found"))

    for number in (1, 3):
        turn = screen.turns.nth(number)
        expect(turn).to_have_attribute("data-kind", "answer")
        expect_approved_markup(turn, "05-rule-answers.html", 7)


@pytest.mark.task("BR-45")
def test_partial_answer_shows_its_last_sentence(
    screen: Screen, llm: ScriptedLlm
) -> None:
    ask(screen, llm, CAMERA, answer("partial", ("At the front desk.", ["P3"])))

    expect(screen.turns.nth(1).locator("p").first).to_have_text(
        "BorrowBay: At the front desk. The rest is not in the lab documents."
    )
    expect(sources(screen)).to_have_count(1)


@pytest.mark.task("BR-17")
def test_answers_have_the_markup_of_the_approved_screen(
    screen: Screen, llm: ScriptedLlm
) -> None:
    ask(screen, llm, RULES, answer("answered", (RULES_ANSWER, ["P1", "P2"])))
    sources(screen).nth(0).locator("summary").click()
    expect_approved_markup(screen.turns.nth(1), "04-citations.html", 3)

    words = "A tripod mount, a USB-C cable and a close-up lens."
    ask(screen, llm, CAMERA, answer("answered", (words, ["M1"])))
    expect_approved_markup(screen.turns.nth(3), "05-rule-answers.html", 5)


@pytest.mark.task("NFR-10")
def test_ids_in_an_answer_are_kept_whole(screen: Screen) -> None:
    show_reply(
        screen,
        rule_answer("B101 is for CAM-01 (CAM-01) with USB-C, not XB101 or CAM-011."),
    )

    expect(screen.turns.nth(1).locator(".nowrap")).to_have_text(
        ["B101", "CAM-01", "(CAM-01)", "USB-C"]
    )


@pytest.mark.task("BR-17")
def test_source_with_a_section(screen: Screen) -> None:
    show_reply(screen, rule_answer("Wait.", P2, LONG))

    source = sources(screen).nth(1)
    source.locator("summary").click()

    expect(sources(screen).nth(0).locator(".source-section")).to_have_count(0)
    expect(source).to_have_attribute("data-source-id", "MAN-CAM-01#012")
    expect(source.locator(".source-id")).to_have_text("MAN-CAM-01")
    expect(source.locator(".source-title")).to_have_text(LONG["title"])
    expect(source.locator(".source-section")).to_have_text(LONG["section"])
    line = f"Procedure MAN-CAM-01, section {LONG['section']}, version 3"
    expect_open(source, LONG, line)
    expect(passage(source).locator("cite .nowrap")).to_have_text("MAN-CAM-01")


@pytest.mark.ac("AC-026-02")
@pytest.mark.task("BR-17")
def test_sources_of_the_library_have_the_markup_of_the_approved_screen(
    screen: Screen,
) -> None:
    show_reply(screen, rule_answer("Let it run.", P3, *LIBRARY_SOURCES))
    sources(screen).nth(1).locator("summary").click()

    for number in (1, 2, 3):
        expect_approved_markup(
            screen.turns.nth(1), "04b-library-citations.html", 1, source=number
        )


@pytest.mark.task("NFR-09", "NFR-10")
@pytest.mark.parametrize("text_size", ["100%", "200%"])
def test_long_id_fits_on_a_small_window(screen: Screen, text_size: str) -> None:
    page = screen.page
    page.set_viewport_size({"width": 320, "height": 700})
    page.evaluate(
        "size => { document.documentElement.style.fontSize = size }", text_size
    )
    show_reply(screen, rule_answer("Below 95 %.", LONG))
    source = sources(screen)
    source.locator("summary").click()

    assert page.evaluate("document.documentElement.scrollWidth") == 320
    area = passage(source).bounding_box()
    assert area is not None
    for part in (source.locator(".source-id"), source.locator("cite .nowrap")):
        box = part.bounding_box()
        assert box is not None
        assert box["x"] + box["width"] <= area["x"] + area["width"]
    expect_accessible(page)


@pytest.mark.task("BR-17")
def test_line_breaks_are_kept(screen: Screen) -> None:
    lines = "Bring:\n- a badge\n- a cable"
    show_reply(screen, rule_answer(lines, P3 | {"passage": lines}))
    sources(screen).locator("summary").click()

    for text in (screen.turns.nth(1).locator("p").first, passage(sources(screen))):
        assert lines in text.inner_text()


# The words of the model, of a document and of the member are characters


UNSAFE = (
    '<img src="/planted.png" onerror="window.planted = 1">'
    "<script>window.planted = 1</script> &lt;b&gt; &amp; "
    "**bold** [link](https://example.invalid/a) javascript:alert(1) </p></details>"
)


@pytest.mark.task("NFR-06")
def test_text_is_shown_as_characters(screen: Screen) -> None:
    requested: list[Request] = []
    screen.page.on("request", requested.append)
    fields = {name: f"{name} {UNSAFE}" for name in P1}
    result = {
        "session": None,
        "turn_id": "t-1",
        "reply": rule_answer(f"Text {UNSAFE}", fields),
    }
    screen.page.route("**/messages", lambda route: route.fulfill(json=result))

    screen.send(f"Message {UNSAFE}")
    screen.expect_ready()
    source = sources(screen)
    source.locator("summary").click()

    member, reply = screen.turns.nth(0), screen.turns.nth(1)
    assert member.text_content() == f"You: Message {UNSAFE}"
    assert reply.locator("p").first.text_content() == f"BorrowBay: Text {UNSAFE}"
    summary = source.locator("summary")
    for part in ("id", "title", "section"):
        shown = summary.locator(f".source-{part}").text_content()
        assert shown == fields[part]
    # Bold text is the only form of the library in this text.
    shown = passage(source).locator("p").text_content()
    assert shown == fields["passage"].replace("**", "")
    expect(passage(source).locator("strong")).to_have_text("bold")
    assert passage(source).locator("cite").text_content() == (
        f"S{fields['source_type'][1:]} {fields['id']}, section {fields['section']}, "
        f"version {fields['version']}"
    )
    expect(screen.log.locator("img, script, a, b")).to_have_count(0)
    expect(screen.log.locator("strong")).to_have_count(1)
    assert screen.page.evaluate("window.planted") is None
    assert [request.url.rsplit("/", 1)[1] for request in requested] == ["messages"]


# With the other parts of the page


@pytest.mark.task("BR-41")
def test_answer_that_cannot_be_used_can_be_tried_again(
    screen: Screen, llm: ScriptedLlm
) -> None:
    ask(screen, llm, CAMERA, answer("answered", ("At the desk.", ["N1"])))
    alert = screen.log.get_by_role("group", name=views.NOT_USABLE["title"])
    expect(alert.get_by_role("paragraph")).to_have_text(views.NOT_USABLE["text"])
    expect(sources(screen)).to_have_count(0)

    llm.will_give(rule_question())
    llm.will_compose(answer("answered", ("At the desk.", ["P3"])))
    screen.retry_button.click()

    expect(sources(screen)).to_have_count(1)
    expect(screen.turns).to_have_count(2)
    expect(screen.turns.nth(1)).to_have_attribute("data-kind", "answer")
    expect_no_alert(screen)
    screen.expect_ready()
    assert [request.message for request in llm.compose_requests] == [CAMERA] * 2


@pytest.mark.ac("AC-001-10")
def test_rule_question_closes_the_review_and_changes_no_booking(
    screen: Screen, llm: ScriptedLlm, settings: Settings
) -> None:
    before = all_rows(settings.database_path)
    llm.will_give(cancellation(booking_id="B101"))
    screen.send("Cancel B101.")
    expect(screen.confirm_button).to_be_visible()

    ask(screen, llm, RULES, answer("answered", ("No penalty.", ["P1"])))

    expect_block(
        screen,
        "BorrowBay: Review closedYou sent a new message. Booking B101 is still active."
        f"{views.place('OSC-01', 14)}",
    )
    expect(sources(screen)).to_have_count(1)
    assert all_rows(settings.database_path) == before


@pytest.mark.task("NFR-09", "NFR-10")
@pytest.mark.parametrize("text_size", ["100%", "200%"])
@pytest.mark.parametrize("width", [320, 1280])
@pytest.mark.parametrize("state", ["closed", "open", "fixed sentence"])
def test_state_is_accessible_and_fits_the_window(
    screen: Screen, state: str, width: int, text_size: str
) -> None:
    page = screen.page
    page.set_viewport_size({"width": width, "height": 700})
    page.evaluate(
        "size => { document.documentElement.style.fontSize = size }", text_size
    )
    if state == "fixed sentence":
        show_reply(screen, rule_answer(NOT_FOUND["text"]))
        expect(screen.turns.nth(1)).to_contain_text("find that in the lab documents.")
    else:
        text = f"Wait for ten minutes. {'y' * 300}"
        show_reply(screen, rule_answer(text, M1, LONG, P3, P1))
        expect(sources(screen)).to_have_count(4)
    expect(screen.message).to_be_focused()

    if state == "open":
        for source in sources(screen).all():
            source.locator("summary").click()
            expect(passage(source)).to_be_visible()
            expect(source.locator("summary")).to_be_focused()
            expect(source.locator("summary")).to_be_in_viewport(ratio=1)

    assert page.evaluate("document.documentElement.scrollWidth") == width
    expect_accessible(page)
