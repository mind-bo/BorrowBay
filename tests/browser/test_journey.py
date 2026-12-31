"""The journey of the PRD in one conversation without a Reset (UJ-01, Q-87)."""

import datetime as dt
import json

import pytest
from playwright.sync_api import expect

from borrowbay.request_log import export_log
from borrowbay.settings import Settings
from tests.support.llm import ScriptedLlm
from tests.support.proposals import (
    answer,
    availability,
    booking_list,
    cancellation,
    reservation,
    rule_question,
)
from tests.support.schedule import all_rows, booked_row
from tests.support.screen import Screen, expect_accessible

CAMERA = {"equipment": "CAM-01", "start_time": dt.time(10)}
SLOT = "CAM-01 2027-01-15T10:00"


def say(screen: Screen, text: str) -> None:
    screen.send(text)
    screen.expect_ready()


def expect_unique_ids(screen: Screen) -> None:
    ids = screen.page.locator("[id]").evaluate_all(
        "nodes => nodes.map(node => node.id)"
    )
    assert len(ids) == len(set(ids))


def expect_entries(settings: Settings) -> None:
    export_log(settings.log_path, settings.export_path)
    entries = json.loads(settings.export_path.read_text(encoding="utf-8"))
    assert [
        (
            (entry["proposed_operation"] or {}).get("type"),
            entry["source_ids"],
            entry["decision"],
            entry["affected_record_ids"],
        )
        for entry in entries
    ] == [
        ("SEARCH_DOCUMENTS", ["P3"], "answered: 1 source cited", []),
        ("CHECK_AVAILABILITY", [], f"answered: {SLOT} free", []),
        ("RESERVE", [], f"review_opened: reserve {SLOT}", []),
        (None, [], f"saved: reserve {SLOT} as B202", ["B202"]),
        ("LIST_BOOKINGS", [], "answered: 3 active bookings", []),
        ("CANCEL", [], "review_opened: cancel B202", []),
        (None, [], "saved: cancel B202", ["B202"]),
        ("CHECK_AVAILABILITY", [], f"answered: {SLOT} free", []),
    ]


@pytest.mark.task("SR-067", "NFR-07", "NFR-09")
def test_member_books_the_camera_and_releases_only_the_earlier_slot(
    screen: Screen, llm: ScriptedLlm, settings: Settings
) -> None:
    llm.will_give(
        rule_question(question="Where is the thermal camera collected?"),
        availability(**CAMERA),
        reservation(**CAMERA),
        booking_list(),
        cancellation(**CAMERA),
        availability(**CAMERA),
    )
    llm.will_plan(("collect badge",))
    llm.will_compose(answer("answered", ("At the front desk, with a badge.", ["P3"])))

    say(screen, "Where do I collect the thermal camera?")
    expect(screen.turns.last).to_contain_text("At the front desk, with a badge.")
    source = screen.turns.last.locator(".source")
    expect(source).to_have_attribute("data-source-id", "P3")

    say(screen, "Is it free tomorrow at 10?")
    expect(screen.turns.last).to_have_attribute("data-state", "free")

    say(screen, "Reserve it.")
    expect(screen.review).to_contain_text("Review reservation for Maya on January 15")
    assert len(all_rows(settings.database_path)["booking"]) == 3
    screen.confirm_button.click()
    expect(screen.review).to_contain_text("Booking ID B202")

    say(screen, "What have I booked?")
    rows = screen.turns.last.locator("[data-booking-id]")
    listed = [row.get_attribute("data-booking-id") for row in rows.all()]
    assert sorted(str(item) for item in listed) == ["B101", "B102", "B202"]

    say(screen, "Cancel only the 10:00 slot.")
    review = screen.review.last
    expect(review).to_contain_text("Review cancellation for Maya on January 15")
    expect(review).to_contain_text("B202")
    screen.confirm_button.click()
    expect(review).to_contain_text("Booking B202 cancelled")

    say(screen, "Is it free again?")
    expect(screen.turns.last).to_have_attribute("data-state", "free")

    assert all_rows(settings.database_path)["booking"] == [
        booked_row("B101", "maya", "OSC-01", 14),
        booked_row("B102", "maya", "CAM-01", 15),
        booked_row("B201", "leo", "LOG-01", 16),
        booked_row("B202", "maya", "CAM-01", 10, "Cancelled"),
    ]
    expect_unique_ids(screen)
    expect_accessible(screen.page)

    expect_entries(settings)
