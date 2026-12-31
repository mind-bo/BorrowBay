"""The answers about the schedule on the page (US-004 to US-006)."""

import datetime as dt
import re

import pytest
from playwright.sync_api import Locator, expect

from borrowbay.llm.port import NoOperation, Proposal, SeveralOperations
from borrowbay.settings import Settings
from tests.support import views
from tests.support.faults import Faults, read_fails
from tests.support.llm import Held, ScriptedLlm
from tests.support.proposals import (
    availability,
    booking_list,
    cancellation,
    reservation,
)
from tests.support.schedule import change_rows, insert_booking
from tests.support.screen import (
    Screen,
    expect_accessible,
    expect_approved_markup,
    refuse,
)

LIST_TITLE = "Your active bookings, Eastern time"
HEADERS = ["Booking", "Instrument", "Date", "Start", "End", "Status"]
B101 = ["Oscilloscope (OSC-01)", "January 15", "14:00", "15:00", "Active"]
B102 = ["Thermal camera (CAM-01)", "January 15", "15:00", "16:00", "Active"]
NAMES = [f"{name} ({equipment_id})" for equipment_id, name in views.NAMES.items()]


def expect_rows(table: Locator, rows: dict[str, list[str]]) -> None:
    expect(table.get_by_role("columnheader")).to_have_text(HEADERS)
    expect(table.get_by_role("rowheader")).to_have_text(list(rows))
    lines = table.get_by_role("row")
    expect(lines).to_have_count(len(rows) + 1)
    for number, (booking_id, cells) in enumerate(rows.items(), start=1):
        expect(lines.nth(number)).to_have_attribute("data-booking-id", booking_id)
        expect(lines.nth(number).get_by_role("cell")).to_have_text(cells)


# Tables


@pytest.mark.ac("AC-005-02", "AC-006-02")
@pytest.mark.parametrize("width", [320, 1280])
def test_list_and_lookup_are_tables(
    screen: Screen, llm: ScriptedLlm, width: int
) -> None:
    screen.page.set_viewport_size({"width": width, "height": 700})
    llm.will_give(booking_list(), booking_list(booking_id="B101"))

    screen.send("What have I booked?")
    listed = screen.log.get_by_role("table", name=LIST_TITLE)
    expect_rows(listed, {"B101": B101, "B102": B102})
    screen.send("Look up B101.")
    looked_up = screen.log.get_by_role("table", name="Booking B101, Eastern time")
    expect_rows(looked_up, {"B101": B101})

    for number in (1, 3):
        turn = screen.turns.nth(number)
        expect(turn).to_have_attribute("data-kind", "bookings")
        expect(turn).to_have_attribute("data-turn-id", re.compile(".+"))
    assert "January\N{NO-BREAK SPACE}15" in (listed.text_content() or "")
    expect(listed.locator("caption")).to_have_text(f"BorrowBay: {LIST_TITLE}")


@pytest.mark.ac("AC-005-02")
@pytest.mark.task("BR-35")
def test_rows_keep_the_order_of_the_reply(
    screen: Screen, llm: ScriptedLlm, settings: Settings
) -> None:
    for booking_id, equipment, start, end in (
        ("B301", "SPA-01", "14:00", "15:00"),
        ("B302", "ELD-01", "14:00", "15:00"),
        ("B303", "VNA-01", "09:00", "10:00"),
    ):
        times = f"2027-01-15T{start}", f"2027-01-15T{end}"
        row = (booking_id, "maya", equipment, *times, "Active")
        insert_booking(settings.database_path, row)
    llm.will_give(booking_list())

    screen.send("What have I booked?")

    expect(screen.log.get_by_role("rowheader")).to_have_text(
        ["B303", "B302", "B101", "B301", "B102"]
    )


@pytest.mark.ac("AC-005-02")
def test_list_with_one_booking_has_the_caption_of_a_list(
    screen: Screen, llm: ScriptedLlm, settings: Settings
) -> None:
    change_rows(settings.database_path, "DELETE FROM booking WHERE booking_id = 'B102'")
    llm.will_give(booking_list())

    screen.send("What have I booked?")

    expect_rows(screen.log.get_by_role("table", name=LIST_TITLE), {"B101": B101})


# Markup of the approved screens


@pytest.mark.parametrize(
    ("asked", "file", "number"),
    [
        (booking_list(booking_id="B101"), "08-my-bookings.html", 3),
        (availability(equipment=None), "06b-missing-details.html", 1),
        (reservation(equipment=None, start_time=None), "06b-missing-details.html", 5),
        (reservation(start_time=dt.time(7)), "11b-slot-rules.html", 3),
        (SeveralOperations(), "11c-not-run.html", 3),
    ],
)
def test_turn_has_the_markup_of_the_approved_screen(
    screen: Screen, llm: ScriptedLlm, asked: Proposal, file: str, number: int
) -> None:
    llm.will_give(asked)
    screen.send("Please help")
    screen.expect_ready()

    expect_approved_markup(screen.turns.nth(1), file, number)


@pytest.mark.task("BR-30")
def test_booking_id_in_a_text_is_kept_whole(
    screen: Screen, llm: ScriptedLlm, settings: Settings
) -> None:
    change_rows(
        settings.database_path,
        "UPDATE booking SET status = 'Cancelled' WHERE booking_id = 'B101'",
    )
    llm.will_give(booking_list(booking_id="B101"))
    screen.send("Look up B101.")
    screen.expect_ready()

    expect_approved_markup(screen.turns.nth(1), "08b-no-bookings.html", 3)


# Availability and texts


@pytest.mark.ac("AC-004-02", "AC-004-03", "AC-004-04")
@pytest.mark.parametrize(
    ("equipment", "hour", "lead", "state"),
    [
        ("LOG-01", 10, "Free.", "free"),
        ("LOG-01", 16, "Occupied.", "occupied"),
        ("CAM-01", 15, "Occupied by your booking B102.", "own"),
    ],
)
def test_slot_answer_starts_with_the_state(
    screen: Screen,
    llm: ScriptedLlm,
    equipment: str,
    hour: int,
    lead: str,
    state: str,
) -> None:
    llm.will_give(availability(equipment=equipment, start_time=dt.time(hour)))

    screen.send("Is it free?")

    turn = screen.turns.nth(1)
    expect(turn).to_have_text(f"BorrowBay: {lead} {views.place(equipment, hour)}")
    expect(turn.locator("strong")).to_have_text(lead)
    expect(turn).to_have_attribute("data-state", state)
    expect(turn.locator(".nowrap", has_text=equipment)).to_have_text(f"({equipment})")


HOURS = "Slots start on the hour, from 08:00 to 17:00 Eastern time."


@pytest.mark.ac("AC-004-09", "AC-004-13", "AC-006-03", "AC-006-04")
@pytest.mark.parametrize(
    ("asked", "lead", "words"),
    [
        pytest.param(
            availability(start_time=dt.time(10, 30)),
            None,
            "Slots are one hour long and start on the hour, from 08:00 to 17:00 "
            "Eastern time, for tomorrow, January 15, only.",
            id="slot rule",
        ),
        pytest.param(
            availability(start_time=None), None, f"What time? {HOURS}", id="question"
        ),
        pytest.param(
            reservation(start_time=dt.time(7)),
            "Not booked.",
            "Not booked. The first slot starts at 08:00 Eastern time.",
            id="refusal",
        ),
        pytest.param(
            NoOperation(),
            None,
            "BorrowBay can answer rule questions, check a slot, list your bookings, "
            "reserve a slot and cancel a booking.",
            id="capabilities",
        ),
        pytest.param(
            SeveralOperations(),
            "Nothing was done.",
            "Nothing was done. Send one request at a time.",
            id="one request",
        ),
        pytest.param(
            booking_list(booking_id="B201"),
            None,
            "You have no booking with ID B201.",
            id="no match",
        ),
        pytest.param(
            booking_list(booking_id="<img src=x>"),
            None,
            "You have no booking with ID <IMG SRC=X>.",
            id="markup in the ID",
        ),
    ],
)
def test_text_without_instruments(
    screen: Screen, llm: ScriptedLlm, asked: Proposal, lead: str | None, words: str
) -> None:
    llm.will_give(asked)

    screen.send("Please help")

    turn = screen.turns.nth(1)
    expect(turn.get_by_role("paragraph")).to_have_text(f"BorrowBay: {words}")
    expect(turn.locator("strong")).to_have_text([lead] if lead else [])
    expect(turn).to_have_attribute("data-kind", "text")
    expect(turn.locator("ul, button, img")).to_have_count(0)
    screen.expect_ready()


@pytest.mark.task("Q-93")
@pytest.mark.parametrize(
    ("asked", "words"),
    [
        (availability(equipment=None), "Which instrument?"),
        (
            reservation(equipment=None, start_time=None),
            f"Which instrument and what time? {HOURS}",
        ),
        (cancellation(equipment="oven"), "BorrowBay has 12 instruments."),
    ],
)
def test_text_with_the_list_of_instruments(
    screen: Screen, llm: ScriptedLlm, asked: Proposal, words: str
) -> None:
    llm.will_give(asked)

    screen.send("Please help")

    turn = screen.turns.nth(1)
    expect(turn.get_by_role("paragraph")).to_have_text(f"BorrowBay: {words}")
    instruments = turn.get_by_role("list", name="Instruments")
    expect(instruments.get_by_role("listitem")).to_have_text(NAMES)
    expect(turn).to_have_attribute("data-kind", "text")


# A schedule that cannot be read


@pytest.mark.ac("AC-004-11", "AC-004-14", "AC-005-10", "AC-006-09")
@pytest.mark.parametrize(
    ("asked", "answer"),
    [
        (availability(), "BorrowBay: Free."),
        (booking_list(), f"BorrowBay: {LIST_TITLE}"),
        (booking_list(booking_id="B101"), "BorrowBay: Booking B101, Eastern time"),
    ],
)
def test_retry_after_a_read_failure(
    screen: Screen, llm: ScriptedLlm, faults: Faults, asked: Proposal, answer: str
) -> None:
    held = Held(asked)
    llm.will_give(asked, held)
    faults.read = read_fails

    screen.send("Please check the schedule")

    alert = screen.log.get_by_role("group", name="Schedule not available")
    expect(alert.get_by_role("paragraph")).to_have_text(views.NOT_READ["text"])
    screen.expect_ready()
    expect_accessible(screen.page)

    faults.end()
    screen.retry_button.click()
    held.wait_for_call()

    try:
        expect(alert).to_have_count(0)
        expect(screen.message).to_be_focused()
    finally:
        held.release()

    expect(screen.turns).to_have_count(2)
    expect(screen.turns.nth(0)).to_have_text("You: Please check the schedule")
    expect(screen.turns.nth(1)).to_contain_text(answer)
    expect(screen.retry_button).to_have_count(0)
    assert llm.requests[1] == llm.requests[0]


# Each state on a small window and with large text


ASKED: dict[str, tuple[Proposal, str]] = {
    "list": (booking_list(), "bookings"),
    "lookup": (booking_list(booking_id="B101"), "bookings"),
    "slot": (
        availability(equipment="CAM-01", start_time=dt.time(15)),
        "availability",
    ),
    "instruments": (reservation(equipment=None, start_time=None), "text"),
    "text": (SeveralOperations(), "text"),
}


@pytest.mark.task("NFR-09", "NFR-10")
@pytest.mark.parametrize("text_size", ["100%", "200%"])
@pytest.mark.parametrize("width", [320, 1280])
@pytest.mark.parametrize(
    "state",
    ["start", *ASKED, "read failure", "no answer"],
)
def test_state_is_accessible_and_fits_the_window(
    screen: Screen,
    llm: ScriptedLlm,
    faults: Faults,
    state: str,
    width: int,
    text_size: str,
) -> None:
    page = screen.page
    page.set_viewport_size({"width": width, "height": 700})
    page.evaluate(
        "size => { document.documentElement.style.fontSize = size }", text_size
    )
    if state in ASKED:
        llm.will_give(ASKED[state][0])
    if state == "read failure":
        llm.will_give(booking_list())
        faults.read = read_fails
    if state == "no answer":
        page.route("**/messages", refuse)

    if state == "start":
        expect(screen.start).to_be_visible()
    else:
        screen.send("Please check the schedule for tomorrow")
        turn = screen.turns.nth(1)
        if state in ASKED:
            expect(turn).to_have_attribute("data-kind", ASKED[state][1])
        else:
            expect(turn.locator(".is-alert")).to_be_visible()
        screen.expect_ready()
        expect(screen.message).to_be_focused()

    assert page.evaluate("document.documentElement.scrollWidth") == width
    expect_accessible(page)
