"""Each value of the model is checked before the application uses it (NFR-06)."""

import json
from typing import Any

import pytest

from tests.support import views
from tests.support.app import Chat
from tests.support.llm import ScriptedLlm
from tests.support.proposals import rule_question
from tests.support.schedule import all_rows

RESERVE: dict[str, Any] = {
    "type": "RESERVE",
    "question": None,
    "equipment": "SIG-01",
    "date": None,
    "start_time": "11:00",
    "duration_minutes": None,
    "booking_id": None,
    "missing": [],
}
SQL = "B101'; DELETE FROM booking; --"


def proposed(**changes: Any) -> str:
    return json.dumps({"outcome": "operation", "operations": [RESERVE | changes]})


@pytest.mark.task("NFR-06")
@pytest.mark.parametrize(
    ("changes", "kind"),
    [
        ({"type": "DELETE_ALL"}, "error"),
        ({"date": "2027-02-30"}, "error"),
        ({"date": "tomorrow"}, "error"),
        ({"start_time": "25:00"}, "error"),
        ({"duration_minutes": 0}, "error"),
        ({"duration_minutes": "60"}, "error"),
        ({"equipment": "\ud800"}, "error"),
        ({"missing": ["member_id"]}, "error"),
        ({"date": "9999-12-31"}, "text"),
        ({"start_time": "23:59"}, "text"),
        ({"duration_minutes": 10**30}, "text"),
        ({"equipment": SQL}, "text"),
        ({"type": "LIST_BOOKINGS", "booking_id": SQL}, "text"),
        ({"type": "CANCEL", "booking_id": SQL}, "text"),
        ({"type": "CANCEL", "booking_id": "\x00"}, "text"),
        ({"type": "CANCEL", "booking_id": "B201"}, "text"),
    ],
)
def test_wrong_value_opens_no_review_and_changes_nothing(
    chat: Chat, llm: ScriptedLlm, changes: dict[str, Any], kind: str
) -> None:
    before = all_rows(chat.database)
    llm.will_give(proposed(**changes))

    assert chat.send("Please help")["reply"]["kind"] == kind

    assert chat.state().pending_action is None
    assert all_rows(chat.database) == before
    assert len(chat.entries) == 1


@pytest.mark.task("NFR-06")
def test_values_that_the_agreement_does_not_have_are_not_used(
    chat: Chat, llm: ScriptedLlm
) -> None:
    extra = {"member_id": "leo", "confirmed": True, "epoch": 7}
    llm.will_give(proposed(**extra))

    reply = chat.send("Please help")["reply"]

    assert (reply["kind"], reply["member_name"]) == ("review", "Maya")
    assert len(all_rows(chat.database)["booking"]) == 3
    assert chat.confirm(reply["pending_action_id"])["reply"]["kind"] == "saved"


@pytest.mark.task("NFR-06")
@pytest.mark.parametrize(
    ("composed", "verified"),
    [
        (
            {"status": "answered", "statements": [{"text": "A", "source_ids": ["N1"]}]},
            0,
        ),
        ({"status": "sure", "statements": []}, 0),
        (None, [{"index": 1, "supported": True}]),
        (None, [{"index": 0, "supported": "yes"}]),
        (None, []),
    ],
)
def test_wrong_value_of_an_answer_is_never_shown(
    chat: Chat, llm: ScriptedLlm, composed: Any, verified: Any
) -> None:
    good = {"status": "answered", "statements": [{"text": "A", "source_ids": ["P3"]}]}
    llm.will_give(rule_question())
    llm.will_plan(("badge",))
    llm.will_compose(json.dumps(composed or good))
    if composed is None:
        llm.will_verify(json.dumps({"results": verified}))

    assert chat.send("Where do I collect it?")["reply"] == views.NOT_USABLE
