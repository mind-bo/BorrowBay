"""The three questions about the schedule, as Maya and as Leo (US-004 to US-006)."""

import datetime as dt
import json
from collections.abc import Iterator
from dataclasses import replace
from typing import Any

import pytest

from borrowbay.app import Parts, create_app, real_parts
from borrowbay.domain import Field
from borrowbay.llm.port import Proposal
from borrowbay.settings import Settings
from tests.support import views
from tests.support.app import Chat, client, open_chat
from tests.support.faults import Faults, read_fails
from tests.support.llm import ScriptedLlm
from tests.support.proposals import availability, booking_list
from tests.support.schedule import all_rows

SLOT_RULE = (
    "Slots are one hour long and start on the hour, from 08:00 to 17:00 Eastern time, "
    "for tomorrow, January 15, only."
)
OTHER_DAY = dt.date(2027, 1, 16)
WORDS_ABOUT = {"maya": ("maya", "b101", "b102"), "leo": ("leo", "b201")}


@pytest.fixture
def parts(settings: Settings, llm: ScriptedLlm, faults: Faults) -> Parts:
    return replace(real_parts(settings), llm=llm, connect_read=lambda: faults.read())


@pytest.fixture
def chat(settings: Settings, parts: Parts) -> Iterator[Chat]:
    with client(create_app(settings, parts)) as http:
        yield open_chat(http, settings, parts)


def slot_check(equipment: str, hour: int, minute: int = 0, **values: Any) -> Proposal:
    return availability(equipment=equipment, start_time=dt.time(hour, minute), **values)


def ask(chat: Chat, llm: ScriptedLlm, asked: Proposal) -> Any:
    llm.will_give(asked)
    return chat.send("Please check the schedule")


def expect_nothing_about(member: str, result: Any) -> None:
    assert views.words_in(result, *WORDS_ABOUT[member]) == []


# Availability


@pytest.mark.ac("AC-004-02", "AC-004-05", "AC-004-06")
@pytest.mark.parametrize("member", ["maya", "leo"])
@pytest.mark.parametrize(
    ("equipment", "hour"),
    [
        pytest.param("LOG-01", 10, id="free"),
        pytest.param("OSC-01", 8, id="first slot"),
        pytest.param("OSC-01", 17, id="last slot"),
        pytest.param("OSC-01", 13, id="hour before a booking"),
        pytest.param("OSC-01", 15, id="hour after a booking"),
        pytest.param("CAM-01", 14, id="same hour, other instrument"),
        pytest.param("LOG-01", 17, id="hour after a booking of Leo"),
        pytest.param("SPA-01", 16, id="same hour as a booking of Leo"),
    ],
)
def test_free_slot(
    chat: Chat, llm: ScriptedLlm, member: str, equipment: str, hour: int
) -> None:
    if member == "leo":
        chat.switch("leo")

    result = ask(chat, llm, slot_check(equipment, hour))

    assert result["reply"] == views.availability("free", "Free.", equipment, hour)


@pytest.mark.ac("AC-004-03")
@pytest.mark.task("BR-07", "NFR-03")
@pytest.mark.parametrize(
    ("member", "other", "equipment", "hour"),
    [
        ("maya", "leo", "LOG-01", 16),
        ("leo", "maya", "OSC-01", 14),
        ("leo", "maya", "CAM-01", 15),
    ],
)
def test_slot_of_another_member_is_only_occupied(
    chat: Chat, llm: ScriptedLlm, member: str, other: str, equipment: str, hour: int
) -> None:
    if member == "leo":
        chat.switch("leo")

    result = ask(chat, llm, slot_check(equipment, hour))

    assert result["reply"] == views.availability(
        "occupied", "Occupied.", equipment, hour
    )
    expect_nothing_about(other, result)


@pytest.mark.ac("AC-004-04")
@pytest.mark.parametrize(
    ("member", "booking_id", "equipment", "hour"),
    [
        ("maya", "B101", "OSC-01", 14),
        ("maya", "B102", "CAM-01", 15),
        ("leo", "B201", "LOG-01", 16),
    ],
)
def test_own_slot_has_its_booking_id(
    chat: Chat,
    llm: ScriptedLlm,
    member: str,
    booking_id: str,
    equipment: str,
    hour: int,
) -> None:
    if member == "leo":
        chat.switch("leo")

    assert ask(chat, llm, slot_check(equipment, hour))["reply"] == views.availability(
        "own", f"Occupied by your booking {booking_id}.", equipment, hour, booking_id
    )


NO_TIME = frozenset({Field.START_TIME})


@pytest.mark.ac("AC-004-09", "AC-004-13")
@pytest.mark.task("BR-26", "BR-46")
@pytest.mark.parametrize(
    "asked",
    [
        pytest.param(slot_check("OSC-01", 10, 30), id="not on the hour"),
        pytest.param(slot_check("OSC-01", 18), id="too late"),
        pytest.param(slot_check("OSC-01", 7), id="too early"),
        pytest.param(slot_check("OSC-01", 10, date=OTHER_DAY), id="another day"),
        pytest.param(slot_check("OSC-01", 10, date=dt.date(2027, 1, 14)), id="today"),
        pytest.param(slot_check("OSC-01", 10, duration_minutes=120), id="two hours"),
        pytest.param(slot_check("LOG-01", 16, date=OTHER_DAY), id="occupied tomorrow"),
        pytest.param(
            availability(
                equipment="OSC-01", start_time=None, date=OTHER_DAY, missing=NO_TIME
            ),
            id="another day, no time",
        ),
        pytest.param(
            availability(equipment="OSC-01", start_time=None, duration_minutes=120),
            id="two hours, no time",
        ),
        pytest.param(
            availability(equipment=None, start_time=dt.time(18)),
            id="too late, no instrument",
        ),
    ],
)
def test_slot_outside_the_rules_gets_the_rule(
    chat: Chat, llm: ScriptedLlm, asked: Proposal
) -> None:
    result = ask(chat, llm, asked)

    assert result["reply"] == views.text("slot_rule", SLOT_RULE)


# List and lookup


@pytest.mark.ac("AC-005-02", "AC-005-03")
@pytest.mark.task("BR-06", "NFR-03")
def test_list_has_only_the_bookings_of_the_member(chat: Chat, llm: ScriptedLlm) -> None:
    of_maya = ask(chat, llm, booking_list())
    chat.switch("leo")
    of_leo = ask(chat, llm, booking_list())

    assert of_maya["reply"] == views.bookings(
        "Your active bookings",
        views.booking("B101", "maya", "OSC-01", 14),
        views.booking("B102", "maya", "CAM-01", 15),
    )
    assert of_leo["reply"] == views.bookings(
        "Your active bookings", views.booking("B201", "leo", "LOG-01", 16)
    )
    expect_nothing_about("leo", of_maya)
    expect_nothing_about("maya", of_leo)


@pytest.mark.ac("AC-006-02", "AC-006-05")
def test_lookup_of_an_own_booking(chat: Chat, llm: ScriptedLlm) -> None:
    of_maya = ask(chat, llm, booking_list(booking_id="B101"))
    chat.switch("leo")
    of_leo = ask(chat, llm, booking_list(booking_id="B201"))

    assert of_maya["reply"] == views.bookings(
        "Booking B101", views.booking("B101", "maya", "OSC-01", 14)
    )
    assert of_leo["reply"] == views.bookings(
        "Booking B201", views.booking("B201", "leo", "LOG-01", 16)
    )


@pytest.mark.ac("AC-006-03", "AC-006-04", "AC-006-05")
@pytest.mark.task("BR-06", "NFR-03")
@pytest.mark.parametrize(
    ("member", "of_other"), [("maya", "B201"), ("leo", "B101"), ("leo", "B102")]
)
def test_booking_of_another_member_looks_like_an_unknown_id(
    chat: Chat, llm: ScriptedLlm, member: str, of_other: str
) -> None:
    if member == "leo":
        chat.switch("leo")

    unknown, other = (
        ask(chat, llm, booking_list(booking_id=booking_id))
        for booking_id in ("B999", of_other)
    )

    assert unknown["reply"] == views.text(
        "no_match", "You have no booking with ID B999."
    )
    same = json.dumps(unknown["reply"]).replace("B999", of_other)
    assert json.dumps(other["reply"]) == same
    assert unknown["session"] == other["session"]


# For each question

QUESTIONS = [
    pytest.param(slot_check("LOG-01", 10), id="slot"),
    pytest.param(booking_list(), id="list"),
    pytest.param(booking_list(booking_id="B101"), id="lookup"),
]


@pytest.mark.ac("AC-004-08", "AC-005-07", "AC-006-07")
@pytest.mark.parametrize("member", ["maya", "leo"])
@pytest.mark.parametrize(
    "asked",
    [
        *QUESTIONS,
        pytest.param(slot_check("LOG-01", 16), id="booking of Leo"),
        pytest.param(slot_check("CAM-01", 15), id="booking of Maya"),
        pytest.param(slot_check("CAM-01", 15, 30), id="outside the rules"),
        pytest.param(booking_list(booking_id="B999"), id="unknown ID"),
    ],
)
def test_question_changes_no_row_and_opens_no_review(
    chat: Chat, llm: ScriptedLlm, member: str, asked: Proposal
) -> None:
    if member == "leo":
        chat.switch("leo")
    before = all_rows(chat.database)

    result = ask(chat, llm, asked)

    assert result["reply"]["kind"] in ("availability", "bookings", "text")
    assert chat.state().pending_action is None
    assert all_rows(chat.database) == before


@pytest.mark.ac("AC-004-11", "AC-004-14", "AC-005-10", "AC-006-09")
@pytest.mark.task("BR-34")
@pytest.mark.parametrize("asked", QUESTIONS)
def test_retry_after_a_read_failure_handles_the_same_message(
    chat: Chat, llm: ScriptedLlm, faults: Faults, asked: Proposal
) -> None:
    expected = ask(chat, llm, asked)["reply"]
    faults.read = read_fails
    failed = ask(chat, llm, asked)["reply"]
    faults.end()
    llm.will_give(asked)

    repeated = chat.retry()["reply"]

    assert failed == views.NOT_READ
    assert repeated == expected
    assert llm.requests[2] == llm.requests[1]
