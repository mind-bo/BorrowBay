"""No data of the other member, in any kind of reply, entry or call (NFR-03)."""

import datetime as dt
from dataclasses import dataclass, field
from typing import Any, get_args

import pytest

from borrowbay.llm.port import LlmFailureKind, Proposal
from borrowbay.replies import Reply
from tests.support import views
from tests.support.app import Chat
from tests.support.client import TwoSessions
from tests.support.faults import Faults, read_fails, write_fails_at
from tests.support.llm import Held, ScriptedLlm
from tests.support.proposals import (
    answer,
    availability,
    booking_list,
    cancellation,
    reservation,
    rule_question,
)

NOON = {"equipment": "SIG-01", "start_time": dt.time(12)}
AT_13 = {"equipment": "SIG-01", "start_time": dt.time(13)}
KINDS = {kind.__dataclass_fields__["kind"].default for kind in get_args(Reply)}


@dataclass
class Record:
    """One member who tries everything, and what the application says and writes."""

    member: Chat
    other: Chat
    own_id: str
    others_id: str
    llm: ScriptedLlm
    faults: Faults
    results: list[Any] = field(default_factory=list)
    entries: list[Any] = field(default_factory=list)

    def ask(self, asked: Proposal | LlmFailureKind) -> Any:
        self.llm.will_give(asked)
        return self._keep(self.member.send("Please help with this slot"))

    def confirm(self, review: Any) -> None:
        self._keep(self.member.confirm(review["pending_action_id"]))

    def _keep(self, result: Any) -> Any:
        self.results.append(result)
        self.entries.append(self.member.entries[-1])
        return result["reply"]

    def other_books(self, slot: dict[str, Any]) -> None:
        self.llm.will_give(reservation(**slot))
        review = self.other.send("Reserve it")["reply"]["pending_action_id"]
        assert self.other.confirm(review)["reply"]["kind"] == "saved"

    def ask_about_the_other(self) -> None:
        self.other_books(NOON)  # B202
        self.ask(availability(**NOON))
        self.ask(reservation(**NOON))
        self.ask(cancellation(**NOON))
        self.ask(booking_list())
        review = self.ask(reservation(**AT_13))
        self.faults.write = write_fails_at(self.member.database, "INSERT")
        self.confirm(review)
        self.faults.end()
        self.other_books(AT_13)  # B203
        self.confirm(review)
        self.confirm(review)

    def use_the_own_bookings(self) -> None:
        self.llm.will_plan(("badge",))
        self.llm.will_compose(answer("answered", ("At the front desk.", ["P3"])))
        self.ask(rule_question())
        review = self.ask(cancellation(booking_id=self.own_id))
        self._keep(self.member.back(review["pending_action_id"]))
        self.confirm(self.ask(cancellation(booking_id=self.own_id)))
        self.confirm(self.ask(reservation(equipment="ELD-01")))  # B204

    def meet_failures(self) -> None:
        self.ask(LlmFailureKind.UNAVAILABLE)
        self.faults.read = read_fails
        self.ask(booking_list())
        self.faults.end()
        held = Held(booking_list())
        self.llm.will_give(held)
        with self.member.pending("My bookings", held):
            self.results.append(self.member.send("And now?"))
            same = self.member.state().member_id
            self.results.append(self.member.switch(same))


@pytest.fixture(params=["maya", "leo"])
def record(
    request: pytest.FixtureRequest, two: TwoSessions, llm: ScriptedLlm, faults: Faults
) -> Record:
    if request.param == "maya":
        return Record(two.maya, two.leo, "B101", "B201", llm, faults)
    return Record(two.leo, two.maya, "B201", "B101", llm, faults)


@pytest.mark.task("NFR-03")
def test_each_kind_of_reply_is_about_the_member_only(record: Record) -> None:
    member, other = record.member, record.other
    name, others_name = member.state().member_id, other.state().member_id
    record.ask_about_the_other()
    record.use_the_own_bookings()
    record.meet_failures()

    others = ("B102",) if name == "leo" else ()
    leaked = (others_name, record.others_id, "B202", "B203", *others)
    assert views.words_in([record.results, record.entries], *leaked) == []
    assert views.words_in(record.results, "B204", name) == ["B204", name]

    # A Reset and a switch name nobody but the member who is selected then.
    ends = [other.reset(), member.send("Hello"), other.switch("leo")]
    assert views.words_in(ends, "B101", "B102", "B201", "B202", "B204") == []
    kinds = {result["reply"]["kind"] for result in [*record.results, *ends]}
    assert kinds == KINDS


@pytest.mark.task("NFR-03")
def test_id_of_the_other_member_gets_the_text_of_an_unknown_id(record: Record) -> None:
    asked = [booking_list, cancellation]
    known = [str(record.ask(kind(booking_id=record.others_id))) for kind in asked]
    unknown = [str(record.ask(kind(booking_id="B900"))) for kind in asked]

    assert [text.replace(record.others_id, "B900") for text in known] == unknown
    decisions = [entry["decision"] for entry in record.entries]
    assert decisions[:2] == decisions[2:]


@pytest.mark.task("NFR-03")
def test_no_call_of_the_model_has_data_of_a_member(record: Record) -> None:
    record.ask_about_the_other()
    record.use_the_own_bookings()
    record.meet_failures()

    llm = record.llm
    calls = (*llm.requests, *llm.plan_requests, *llm.compose_requests)
    sent = repr((*calls, *llm.verify_requests)).casefold()
    bookings = ("b101", "b102", "b201", "b202", "b203", "b204")
    for value in ("maya", "leo", *bookings, record.member.session_id):
        assert value not in sent
    assert all((llm.plan_requests, llm.compose_requests, llm.verify_requests))
