"""Maya and Leo with one application (NFR-02, U9)."""

import datetime as dt
from collections.abc import Iterator

import pytest

from borrowbay.settings import Settings
from tests.support import views
from tests.support.app import build, client
from tests.support.client import TwoSessions
from tests.support.llm import ScriptedLlm
from tests.support.proposals import booking_list, cancellation, reservation
from tests.support.schedule import all_rows, change_rows

ROUNDS = 25


@pytest.fixture
def two(settings: Settings, llm: ScriptedLlm) -> Iterator[TwoSessions]:
    app, parts = build(settings, llm)
    with client(app) as http:
        yield TwoSessions.open(http, settings, parts)


@pytest.mark.ac("AC-010-04")
@pytest.mark.task("NFR-02", "NFR-01")
def test_one_of_two_members_gets_the_slot(two: TwoSessions, llm: ScriptedLlm) -> None:
    before = all_rows(two.maya.database)
    for number in range(ROUNDS):
        llm.will_give(reservation(), reservation())
        reviews = [
            chat.send("Reserve it")["reply"]["pending_action_id"]
            for chat in (two.maya, two.leo)
        ]

        results = two.confirm_together(*reviews)

        kinds = [result["reply"]["kind"] for result in results]
        assert sorted(kinds) == ["conflict", "saved"], number
        winner = ("maya", "leo")[kinds.index("saved")]
        times = ("2027-01-15T11:00", "2027-01-15T12:00")
        row = ("B202", winner, "SIG-01", *times, "Active")
        rows = all_rows(two.maya.database)
        assert rows["booking"] == sorted([*before["booking"], row])
        refused = results[kinds.index("conflict")]["reply"]
        assert views.words_in(refused, winner, "B202") == []
        change_rows(two.maya.database, "DELETE FROM booking WHERE booking_id = 'B202'")


@pytest.mark.task("NFR-02")
def test_sessions_stay_apart(two: TwoSessions, llm: ScriptedLlm) -> None:
    llm.will_give(
        reservation(),
        reservation(equipment="LCR-01", start_time=dt.time(9)),
        booking_list(),
    )
    of_maya = two.maya.send("Reserve the generator at 11")["reply"]
    of_leo = two.leo.send("Reserve the meter at 9")["reply"]

    assert two.leo.confirm(of_maya["pending_action_id"])["reply"]["kind"] == (
        "review_closed"
    )
    assert two.maya.back(of_leo["pending_action_id"])["reply"]["reason"] == "not_open"
    saved = two.leo.confirm(of_leo["pending_action_id"])["reply"]
    assert saved["booking"] == views.booking("B202", "leo", "LCR-01", 9)
    assert two.maya.state().context.equipment_id == "SIG-01"
    assert two.leo.state().context.equipment_id == "LCR-01"
    assert two.maya.confirm(of_maya["pending_action_id"])["reply"]["booking"] == (
        views.booking("B203", "maya", "SIG-01", 11)
    )
    assert two.maya.confirm(of_leo["pending_action_id"])["reply"]["kind"] == (
        "review_closed"
    )
    listed = two.maya.send("My bookings")["reply"]["bookings"]
    assert [item["booking_id"] for item in listed] == ["B203", "B101", "B102"]


@pytest.mark.ac("AC-022-07")
@pytest.mark.task("NFR-02", "BR-20")
def test_reset_ends_the_reviews_of_both(two: TwoSessions, llm: ScriptedLlm) -> None:
    before = all_rows(two.maya.database)
    llm.will_give(reservation(), cancellation(booking_id="B201"))
    of_maya = two.maya.send("Reserve it")["reply"]["pending_action_id"]
    of_leo = two.leo.send("Cancel B201")["reply"]["pending_action_id"]

    two.maya.reset()

    assert two.maya.confirm(of_maya)["reply"]["kind"] == "review_closed"
    assert two.leo.confirm(of_leo)["reply"]["kind"] == "review_closed"
    assert two.leo.send("Hello")["reply"]["kind"] == "session_ended"
    state = two.leo.state()
    assert (state.member_id, state.epoch) == ("maya", 3)
    assert state.pending_action is None
    assert all_rows(two.maya.database) == before
