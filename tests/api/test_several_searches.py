"""Two rule topics that the model proposes apart are one search (C-01, F-A4-55)."""

from typing import Any

import pytest

from borrowbay.domain import EquipmentId
from borrowbay.llm.port import ProposedOperation, SeveralSearches
from borrowbay.session import Context
from tests.support import views
from tests.support.app import Chat
from tests.support.llm import ScriptedLlm
from tests.support.proposals import answer, rule_question
from tests.support.schedule import all_rows

EARLIER = Context(EquipmentId("OSC-01"))


def search(question: str, **changes: Any) -> ProposedOperation:
    return rule_question(question=question, **changes)


@pytest.mark.task("BR-28")
@pytest.mark.parametrize(
    ("equipment", "instrument"),
    [
        ((None, None), None),
        (("CAM-01", None), "CAM-01"),
        ((None, "thermal camera", "cam-01"), "CAM-01"),
        (("CAM-01", "OSC-01"), None),
        (("an oven", "CAM-01"), "CAM-01"),
        (("an oven", "a kettle"), None),
    ],
)
def test_several_searches_are_one_search(
    chat: Chat,
    llm: ScriptedLlm,
    equipment: tuple[str | None, ...],
    instrument: str | None,
) -> None:
    chat.state().context = EARLIER
    before = all_rows(chat.database)
    questions = ["Is there a penalty?", "Where is the badge?", "What fits?"]
    searches = tuple(
        search(question, equipment=name)
        for question, name in zip(questions, equipment, strict=False)
    )
    joined = " ".join(questions[: len(equipment)])
    llm.will_give(SeveralSearches(searches))
    llm.will_plan(("penalty", "badge"))
    llm.will_compose(answer("answered", ("No.", ["P1"]), ("Bring it.", ["P3"])))

    reply = chat.send("Penalty and badge?")["reply"]

    assert [item["id"] for item in reply["citations"]] == ["P1", "P3"]
    (plan,), (compose,) = llm.plan_requests, llm.compose_requests
    assert (plan.question, compose.question) == (joined, joined)
    named = Context(EquipmentId(instrument)) if instrument else EARLIER
    assert chat.state().context == named
    (entry,) = chat.entries
    assert entry["proposed_operation"] == {"type": "SEARCH_DOCUMENTS"} | (
        {"equipment": instrument} if instrument else {}
    )
    assert all_rows(chat.database) == before


@pytest.mark.task("BR-28")
def test_name_of_the_one_instrument_is_in_the_search_without_a_plan(
    chat: Chat, llm: ScriptedLlm
) -> None:
    searches = (search("Which?", equipment="CAM-01"), search("Where?"))
    llm.will_give(SeveralSearches(searches))
    llm.will_compose(answer("not_found"))

    reply = chat.send("What do I bring?")["reply"]

    assert reply == views.NOT_FOUND
    assert reply["evidence"]["searches"] == ["What do I bring? Thermal camera"]
