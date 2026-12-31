"""Check step 1 of C-01 and the table of C-02."""

import datetime as dt
import json
from collections.abc import Callable
from typing import Any

import pytest

from borrowbay.domain import Field, OperationType
from borrowbay.llm.port import (
    ComposedAnswer,
    LlmFailure,
    LlmFailureKind,
    NoOperation,
    ProposedOperation,
    SeveralOperations,
    SeveralSearches,
    Statement,
)
from borrowbay.llm.schema import (
    parse_compose,
    parse_plan,
    parse_propose,
    parse_verify,
)

SENT = ["N-7", "P-20#1", "P-20#2", "MAN-3#4", "SOP-8#1"]


def operation(**changes: Any) -> dict[str, Any]:
    return {
        "type": "CHECK_AVAILABILITY",
        "question": None,
        "equipment": "Laser cutter",
        "date": "2027-03-02",
        "start_time": "13:30",
        "duration_minutes": 90,
        "booking_id": None,
        "missing": ["start_time"],
    } | changes


def reply(*operations: Any, outcome: Any = "operation") -> str:
    return json.dumps({"outcome": outcome, "operations": operations})


def without(key: str, values: dict[str, Any]) -> dict[str, Any]:
    return {name: value for name, value in values.items() if name != key}


def assert_propose_refuses(raw: str) -> None:
    with pytest.raises(LlmFailure) as failure:
        parse_propose(raw)

    assert failure.value.kind is LlmFailureKind.INVALID_REPLY
    assert failure.value.__cause__ is None
    assert failure.value.__context__ is None


@pytest.mark.task("ENB-05")
def test_operation_keeps_the_values_of_the_model() -> None:
    assert parse_propose(reply(operation(member_id="leo"))) == ProposedOperation(
        type=OperationType.CHECK_AVAILABILITY,
        question=None,
        equipment="Laser cutter",
        date=dt.date(2027, 3, 2),
        start_time=dt.time(13, 30),
        duration_minutes=90,
        booking_id=None,
        missing=frozenset({Field.START_TIME}),
    )


@pytest.mark.task("ENB-05")
@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("SEARCH_DOCUMENTS", OperationType.SEARCH_DOCUMENTS),
        ("CHECK_AVAILABILITY", OperationType.CHECK_AVAILABILITY),
        ("LIST_BOOKINGS", OperationType.LIST_BOOKINGS),
        ("RESERVE", OperationType.RESERVE),
        ("CANCEL", OperationType.CANCEL),
    ],
)
def test_each_operation_type_is_accepted(name: str, expected: OperationType) -> None:
    raw = reply(
        operation(
            type=name,
            question=" May I eat near it? ",
            equipment=None,
            date=None,
            start_time=None,
            duration_minutes=None,
            booking_id=" b77 ",
            missing=["equipment", "start_time"],
        )
    )

    assert parse_propose(raw) == ProposedOperation(
        type=expected,
        question=" May I eat near it? ",
        equipment=None,
        date=None,
        start_time=None,
        duration_minutes=None,
        booking_id=" b77 ",
        missing=frozenset({Field.EQUIPMENT, Field.START_TIME}),
    )


@pytest.mark.task("ENB-05")
def test_values_at_the_limits_are_accepted() -> None:
    first = parse_propose(
        reply(operation(date="2028-02-29", start_time="00:00", duration_minutes=1))
    )
    last = parse_propose(reply(operation(start_time="23:59", duration_minutes=1440)))

    assert isinstance(first, ProposedOperation)
    assert isinstance(last, ProposedOperation)
    assert (first.date, first.start_time) == (dt.date(2028, 2, 29), dt.time(0, 0))
    assert first.duration_minutes == 1
    assert (last.start_time, last.duration_minutes) == (dt.time(23, 59), 1440)


@pytest.mark.task("ENB-05")
def test_no_operation_and_several_operations() -> None:
    no_operation = json.dumps({"outcome": "none", "operations": [], "why": "a joke"})

    assert parse_propose(no_operation) == NoOperation()
    for count in (2, 3):
        assert parse_propose(reply(*[operation()] * count)) == SeveralOperations()


@pytest.mark.task("BR-28")
def test_only_searches_are_several_searches() -> None:
    searches = [
        operation(type="SEARCH_DOCUMENTS", question=question)
        for question in ("May I eat?", "May I drink?", "Where?")
    ]

    for several in (searches[:2], searches):
        proposal = parse_propose(reply(*several))
        assert isinstance(proposal, SeveralSearches)
        assert [item.question for item in proposal.searches] == [
            item["question"] for item in several
        ]
    for other in ("LIST_BOOKINGS", "CHECK_AVAILABILITY"):
        mixed = reply(*searches, operation(type=other))
        assert parse_propose(mixed) == SeveralOperations()


@pytest.mark.task("ENB-05")
@pytest.mark.parametrize(
    "raw",
    [
        pytest.param("", id="empty"),
        pytest.param("The laser cutter is free.", id="not JSON"),
        pytest.param(f"```json\n{reply(operation())}\n```", id="JSON in a fence"),
        pytest.param(reply(operation())[:-1], id="cut"),
        pytest.param(reply(operation()) + "{}", id="two values"),
        pytest.param("[" * 100_000, id="very deep"),
        pytest.param('{"outcome": "\ud800", "operations": []}', id="lone surrogate"),
        pytest.param("[]", id="not an object"),
        pytest.param('{"operations": []}', id="no outcome"),
        pytest.param('{"outcome": "none"}', id="no operations"),
        pytest.param('{"outcome": "none", "operations": null}', id="null operations"),
        pytest.param(reply(outcome="maybe"), id="unknown outcome"),
        pytest.param(reply(outcome=None), id="null outcome"),
        pytest.param(reply(), id="operation without an entry"),
        pytest.param(reply(operation(), outcome="none"), id="none with an entry"),
    ],
)
def test_reply_without_the_agreed_form_is_invalid(raw: str) -> None:
    assert_propose_refuses(raw)


@pytest.mark.task("ENB-05")
@pytest.mark.parametrize("position", ["only", "second"])
@pytest.mark.parametrize(
    "wrong",
    [
        *(
            pytest.param(without(key, operation()), id=f"no {key}")
            for key in operation()
        ),
        pytest.param("CANCEL", id="no object"),
        pytest.param(operation(type="BUY"), id="unknown type"),
        pytest.param(operation(type="cancel"), id="type in lower case"),
        pytest.param(operation(type=None), id="null type"),
        pytest.param(operation(type="SEARCH_DOCUMENTS"), id="search, null question"),
        pytest.param(
            operation(type="SEARCH_DOCUMENTS", question=""), id="search, no question"
        ),
        pytest.param(
            operation(type="SEARCH_DOCUMENTS", question=" \n\u00a0"),
            id="search, blank question",
        ),
        pytest.param(operation(question=5), id="question is a number"),
        pytest.param(operation(equipment=["OSC-01"]), id="equipment is a list"),
        pytest.param(operation(booking_id=77), id="booking ID is a number"),
        pytest.param(operation(date="2027-02-30"), id="date that does not exist"),
        pytest.param(operation(date="0000-01-01"), id="year 0"),
        pytest.param(operation(date="2027-3-2"), id="short date"),
        pytest.param(operation(date="20270302"), id="date without lines"),
        pytest.param(operation(date="2027-W09-2"), id="week date"),
        pytest.param(operation(date="2027-03-02T00:00"), id="date with a time"),
        pytest.param(operation(date="2027-03-02\n"), id="date with a line end"),
        pytest.param(operation(date="\u0662027-03-02"), id="date in other digits"),
        pytest.param(operation(date="tomorrow"), id="date in words"),
        pytest.param(operation(date=""), id="empty date"),
        pytest.param(operation(date=1804032000), id="date is a number"),
        pytest.param(operation(start_time="25:00"), id="hour 25"),
        pytest.param(operation(start_time="24:00"), id="hour 24"),
        pytest.param(operation(start_time="13:60"), id="minute 60"),
        pytest.param(operation(start_time="9:00"), id="short time"),
        pytest.param(operation(start_time="13"), id="hour only"),
        pytest.param(operation(start_time="13:30:00"), id="time with seconds"),
        pytest.param(operation(start_time="13:30Z"), id="time with a zone"),
        pytest.param(operation(start_time=" 13:30"), id="time with a space"),
        pytest.param(operation(start_time="1 pm"), id="time in words"),
        pytest.param(operation(start_time=""), id="empty time"),
        pytest.param(operation(start_time=13), id="time is a number"),
        pytest.param(operation(duration_minutes=0), id="no duration"),
        pytest.param(operation(duration_minutes=-60), id="negative duration"),
        pytest.param(operation(duration_minutes=60.5), id="part of a minute"),
        pytest.param(operation(duration_minutes=60.0), id="whole number as 60.0"),
        pytest.param(operation(duration_minutes="60"), id="duration as text"),
        pytest.param(operation(duration_minutes=True), id="duration is true"),
        pytest.param(operation(missing=None), id="null missing"),
        pytest.param(operation(missing="equipment"), id="missing is a text"),
        pytest.param(operation(missing=["date"]), id="unknown missing detail"),
        pytest.param(operation(missing=[None]), id="null in missing"),
    ],
)
def test_operation_with_a_wrong_value_is_invalid(position: str, wrong: Any) -> None:
    others = [operation()] if position == "second" else []

    assert_propose_refuses(reply(*others, wrong))


def statement(text: Any = "Close the lid.", *sources: Any) -> dict[str, Any]:
    return {"text": text, "source_ids": list(sources or ["N-7"])}


def answer(*statements: Any, status: Any = "answered") -> str:
    return json.dumps({"status": status, "statements": statements})


@pytest.mark.task("ENB-05")
@pytest.mark.parametrize("status", ["answered", "partial"])
def test_answer_keeps_its_texts_and_sources(status: str) -> None:
    raw = json.dumps(
        {
            "status": status,
            "statements": [
                statement(" Wear  goggles\u2026 ", "P-20#2", "N-7") | {"rank": 1},
                statement("Close the lid.", "N-7", "N-7"),
            ],
            "comment": "unknown keys are ignored",
        }
    )

    parsed = parse_compose(raw, SENT)

    assert parsed.status == status
    assert parsed.statements == (
        Statement(" Wear  goggles\u2026 ", ("P-20#2", "N-7")),
        Statement("Close the lid.", ("N-7", "N-7")),
    )


@pytest.mark.task("ENB-05")
def test_answer_at_the_limits_is_accepted() -> None:
    sources = ["N-7", "P-20#1", "P-20#2", "MAN-3#4"] * 2

    parsed = parse_compose(answer(*(statement("Yes.", one) for one in sources)), SENT)

    assert [item.source_ids for item in parsed.statements] == [
        (one,) for one in sources
    ]


@pytest.mark.task("ENB-05")
@pytest.mark.parametrize(
    "statements",
    [
        pytest.param([], id="no statement"),
        pytest.param([statement()], id="a statement"),
        pytest.param([statement("", "X-99")] * 9, id="statements beyond each limit"),
    ],
)
def test_not_found_ignores_the_statements(statements: list[Any]) -> None:
    assert parse_compose(answer(*statements, status="not_found"), SENT) == (
        ComposedAnswer("not_found", ())
    )


@pytest.mark.task("ENB-05")
@pytest.mark.parametrize("status", ["answered", "partial"])
@pytest.mark.parametrize(
    "statements",
    [
        pytest.param(
            [statement("I couldn\u2019t find that in the lab documents.")], id="exact"
        ),
        pytest.param(
            [statement("I couldn't find that in the lab documents.")],
            id="straight apostrophe",
        ),
        pytest.param(
            [statement("I couldn\u2018t find that in the lab documents.")],
            id="opening quotation mark",
        ),
        pytest.param(
            [statement("I couldn\u02bct find that in the lab documents.")],
            id="letter apostrophe",
        ),
        pytest.param(
            [statement("i COULDN\u2019T find that in the Lab Documents.")],
            id="letter case",
        ),
        pytest.param(
            [statement("  I couldn\u2019t  find\nthat in the lab\u00a0documents . ")],
            id="spaces",
        ),
        pytest.param(
            [statement("I couldn\u2019t find that in the lab documents")],
            id="no final stop",
        ),
        pytest.param(
            [
                statement("I couldn't find that", "P-20#1"),
                statement("in the lab documents", "X-99"),
            ],
            id="two statements",
        ),
        pytest.param(
            [
                {
                    "text": "I couldn\u2019t find that in the lab documents.",
                    "source_ids": [],
                }
            ],
            id="no source",
        ),
    ],
)
def test_fixed_sentence_counts_as_not_found(status: str, statements: list[Any]) -> None:
    assert parse_compose(answer(*statements, status=status), SENT) == (
        ComposedAnswer("not_found", ())
    )


@pytest.mark.task("ENB-05")
def test_text_around_the_fixed_sentence_is_an_answer() -> None:
    fixed = "I couldn\u2019t find that in the lab documents."

    parsed = parse_compose(answer(statement("Wear goggles."), statement(fixed)), SENT)

    assert parsed.status == "answered"
    assert [item.text for item in parsed.statements] == ["Wear goggles.", fixed]


NO_SOURCE: dict[str, Any] = {"text": "Close the lid.", "source_ids": []}


@pytest.mark.task("ENB-05")
@pytest.mark.parametrize(
    "raw",
    [
        pytest.param("", id="empty"),
        pytest.param("Close the lid.", id="not JSON"),
        pytest.param(answer(statement())[:-2], id="cut"),
        pytest.param("null", id="not an object"),
        pytest.param('{"statements": []}', id="no status"),
        pytest.param('{"status": "answered"}', id="no statements"),
        pytest.param('{"status": "not_found"}', id="not found without statements"),
        pytest.param(answer("Yes.", status="not_found"), id="not found, wrong form"),
        pytest.param(answer(statement(), status="ok"), id="unknown status"),
        pytest.param(answer(statement(), status=None), id="null status"),
        pytest.param(answer(without("text", statement())), id="no text"),
        pytest.param(answer(without("source_ids", statement())), id="no source_ids"),
        pytest.param(answer(statement(None)), id="null text"),
        pytest.param(answer(statement(7)), id="text is a number"),
        pytest.param(
            answer({"text": "Yes.", "source_ids": "N-7"}), id="source_ids is a text"
        ),
        pytest.param(answer(statement("Yes.", 7)), id="source is a number"),
        pytest.param(answer(), id="no statement"),
        pytest.param(answer(status="partial"), id="partial without a statement"),
        pytest.param(answer(statement("")), id="empty text"),
        pytest.param(answer(statement(), statement(" \n\u00a0")), id="blank text"),
        pytest.param(answer(statement(), NO_SOURCE), id="statement without a source"),
        pytest.param(answer(statement("Yes.", "N-7", "X-99")), id="source not sent"),
        pytest.param(answer(statement("Yes.", "n-7")), id="source in lower case"),
        pytest.param(answer(*[statement()] * 9), id="nine statements"),
        pytest.param(answer(statement("Yes.", *SENT)), id="five sources"),
        pytest.param(
            answer(*(statement("Yes.", one) for one in SENT)),
            id="five sources in five statements",
        ),
    ],
)
def test_other_answer_is_invalid(raw: str) -> None:
    with pytest.raises(LlmFailure) as failure:
        parse_compose(raw, SENT)

    assert failure.value.kind is LlmFailureKind.INVALID_REPLY
    assert failure.value.__cause__ is None
    assert failure.value.__context__ is None


# The searches of `plan` and the results of `verify` (C-15)


def expect_invalid(parse: Callable[[], object]) -> None:
    with pytest.raises(LlmFailure) as failure:
        parse()

    assert failure.value.kind is LlmFailureKind.INVALID_REPLY
    assert failure.value.__context__ is None


@pytest.mark.ac("AC-027-01")
@pytest.mark.parametrize(
    ("sent", "expected"),
    [
        (["fume hood"], ("fume hood",)),
        (["b", "a", "c"], ("b", "a", "c")),
        ([" \n fume hood\t"], ("fume hood",)),
        (["x"], ("x",)),
        (["\u00e9" * 200], ("\u00e9" * 200,)),
        ([" " * 9 + "x" * 200 + " "], ("x" * 200,)),
    ],
)
def test_plan_gives_its_searches(sent: list[str], expected: tuple[str, ...]) -> None:
    assert parse_plan(json.dumps({"searches": sent})) == expected


@pytest.mark.ac("AC-027-01")
@pytest.mark.parametrize(
    "raw",
    [
        "",
        "fume hood",
        "null",
        '["fume hood"]',
        "{}",
        *(
            json.dumps({"searches": searches})
            for searches in (
                None,
                "fume hood",
                [],
                ["a", "b", "c", "d"],
                [""],
                ["fume hood", " \n"],
                ["x" * 201],
                [7],
                [None],
                [["fume hood"]],
            )
        ),
    ],
)
def test_other_plan_is_invalid(raw: str) -> None:
    expect_invalid(lambda: parse_plan(raw))


def checks(*results: tuple[Any, Any]) -> str:
    listed = [{"index": index, "supported": value} for index, value in results]
    return json.dumps({"results": listed})


@pytest.mark.ac("AC-027-05")
def test_results_of_the_check_are_in_the_order_of_the_statements() -> None:
    assert parse_verify(checks((0, True)), 1) == (True,)
    assert parse_verify(checks((2, False), (0, False), (1, True)), 3) == (
        False,
        True,
        False,
    )


@pytest.mark.ac("AC-027-07")
@pytest.mark.parametrize(
    "raw",
    [
        "",
        "true",
        "{}",
        '{"results": null}',
        '{"results": [{"index": 0}, {"index": 1}]}',
        '{"results": [{"supported": true}, {"supported": true}]}',
        checks(),
        checks((0, True)),
        checks((0, True), (0, True)),
        checks((0, True), (1, True), (1, True)),
        checks((0, True), (1, True), (2, True)),
        checks((0, True), (2, True)),
        checks((1, True), (2, True)),
        checks((-1, True), (0, True)),
        checks((0, "true"), (1, True)),
        checks((0, 1), (1, True)),
        checks((0, None), (1, True)),
        checks(("0", True), (1, True)),
        checks((False, True), (True, True)),
        checks((0.5, True), (1, True)),
    ],
)
def test_other_result_of_the_check_is_invalid(raw: str) -> None:
    expect_invalid(lambda: parse_verify(raw, 2))
