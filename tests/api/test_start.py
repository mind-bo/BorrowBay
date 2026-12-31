"""The start content in the reply to a new session (US-023)."""

import pytest

from borrowbay.app import create_app, real_parts
from borrowbay.settings import Settings
from tests.support import views
from tests.support.app import Chat, client
from tests.support.llm import ScriptedLlm
from tests.support.proposals import booking_list
from tests.support.schedule import all_rows


@pytest.mark.ac("AC-023-01", "AC-023-02", "AC-023-03", "AC-023-04")
def test_start_has_the_values_of_the_lab(chat: Chat) -> None:
    before = all_rows(chat.database)

    assert chat.http.post("/api/sessions").json()["start"] == views.START
    assert all_rows(chat.database) == before


@pytest.mark.ac("AC-023-01")
@pytest.mark.parametrize(
    ("clock", "today", "booking_day"),
    [
        ("2027-01-14T23:59", "2027-01-14", "2027-01-15"),
        ("2027-04-30T00:00", "2027-04-30", "2027-05-01"),
        ("2027-12-31T09:00", "2027-12-31", "2028-01-01"),
        ("2028-02-28T09:00", "2028-02-28", "2028-02-29"),
    ],
)
def test_dates_come_from_the_demo_clock(
    settings: Settings,
    monkeypatch: pytest.MonkeyPatch,
    clock: str,
    today: str,
    booking_day: str,
) -> None:
    monkeypatch.setenv("BORROWBAY_CLOCK", clock)
    changed = Settings(database_path=settings.database_path)
    with client(create_app(changed, real_parts(changed))) as http:
        start = http.post("/api/sessions").json()["start"]

    assert start == views.START | {"today": today, "booking_day": booking_day}


@pytest.mark.ac("AC-023-02")
@pytest.mark.task("BR-34")
def test_start_needs_no_schedule_and_no_key(settings: Settings) -> None:
    settings.database_path.mkdir()
    assert settings.llm_api_key is None

    with client(create_app(settings, real_parts(settings))) as http:
        assert http.post("/api/sessions").json()["start"] == views.START


@pytest.mark.task("BR-20")
def test_new_session_after_a_conversation_has_the_same_start(
    chat: Chat, llm: ScriptedLlm
) -> None:
    llm.will_give(booking_list())
    chat.switch("leo")
    chat.send("What have I booked?")

    result = chat.http.post("/api/sessions").json()

    assert result["start"] == views.START
    assert result["session"]["member_id"] == "maya"
