import datetime as dt
from typing import Any

import pytest

from borrowbay.domain import (
    BookingId,
    EquipmentId,
    Field,
    Instrument,
    OperationType,
    Slot,
)
from borrowbay.llm.port import NoOperation, SeveralOperations, SingleProposal
from borrowbay.session import Context, Continuation
from borrowbay.slot_rules import SlotRule
from borrowbay.turns.proposal_check import (
    BookingLookup,
    Cancellation,
    Checked,
    MissingDetails,
    OutsideRules,
    RuleQuestion,
    SlotRequest,
    UnknownInstrument,
    check,
    context_after,
    continuation_after,
)
from tests.support.proposals import (
    availability,
    booking_list,
    cancellation,
    proposal,
    reservation,
    rule_question,
)

DAY = dt.date(2028, 3, 1)
OTHER_DAY = dt.date(2028, 3, 2)
ANVIL = Instrument(EquipmentId("ANV-01"), "Steam anvil")
KILN = Instrument(EquipmentId("KLN-07"), "Glass kiln")
CHECK = OperationType.CHECK_AVAILABILITY
RESERVE = OperationType.RESERVE
CANCEL = OperationType.CANCEL
SLOT_OPERATIONS = pytest.mark.parametrize("kind", [CHECK, RESERVE])


def checked(asked: SingleProposal) -> Checked:
    return check(asked, (ANVIL, KILN), DAY)


def slot_check(kind: OperationType, **values: Any) -> Checked:
    return checked(proposal(kind, **values))


def missing(*fields: str) -> frozenset[Field]:
    return frozenset(Field(field) for field in fields)


@pytest.mark.task("BR-28", "BR-29")
@pytest.mark.parametrize("asked", [NoOperation(), SeveralOperations()])
def test_step_2_none_and_several_operations(asked: SingleProposal) -> None:
    assert checked(asked) == asked


@pytest.mark.task("BR-29")
@pytest.mark.parametrize("equipment", ["microscope", "", "kiln", "Glass kiln (KLN-07)"])
@pytest.mark.parametrize("kind", [CHECK, RESERVE, CANCEL])
def test_step_3_unknown_instrument(kind: OperationType, equipment: str) -> None:
    assert slot_check(kind, equipment=equipment) == UnknownInstrument(kind, None)


@pytest.mark.task("BR-29")
@pytest.mark.parametrize("equipment", ["KLN-07", "kln-07", "GLASS kiln"])
def test_id_and_name_are_known_in_any_letter_case(equipment: str) -> None:
    asked = reservation(equipment=equipment, start_time=dt.time(9))

    assert checked(asked) == SlotRequest(
        RESERVE, KILN, Slot(KILN.equipment_id, dt.datetime(2028, 3, 1, 9))
    )


@pytest.mark.task("BR-29", "BR-35")
def test_search_and_list_ignore_an_unknown_instrument() -> None:
    question = rule_question(question="Is it hot?", equipment="microscope")

    assert checked(question) == RuleQuestion("Is it hot?", None)
    assert checked(booking_list(equipment="microscope")) == BookingLookup(None)


@pytest.mark.task("BR-46")
@SLOT_OPERATIONS
@pytest.mark.parametrize(
    ("values", "rules"),
    [
        ({"start_time": dt.time(9, 30)}, (SlotRule.NOT_ON_HOUR,)),
        ({"start_time": dt.time(18)}, (SlotRule.TOO_LATE,)),
        ({"date": OTHER_DAY}, (SlotRule.OTHER_DAY,)),
        ({"duration_minutes": 90}, (SlotRule.OTHER_DURATION,)),
        (
            {"start_time": dt.time(7), "date": OTHER_DAY, "duration_minutes": 30},
            (SlotRule.TOO_EARLY, SlotRule.OTHER_DAY, SlotRule.OTHER_DURATION),
        ),
    ],
)
def test_step_4_all_broken_rules(
    kind: OperationType, values: dict[str, Any], rules: tuple[SlotRule, ...]
) -> None:
    asked = {"equipment": "KLN-07", "start_time": dt.time(9)} | values

    assert slot_check(kind, **asked) == OutsideRules(kind, KILN, rules)


@pytest.mark.task("BR-23", "BR-39")
@SLOT_OPERATIONS
@pytest.mark.parametrize(
    ("values", "instrument", "hour", "fields"),
    [
        ({"equipment": "KLN-07"}, KILN, None, ("start_time",)),
        ({"start_time": dt.time(17)}, None, 17, ("equipment",)),
        ({}, None, None, ("equipment", "start_time")),
        (
            {
                "equipment": "KLN-07",
                "start_time": dt.time(9),
                "missing": missing("start_time"),
            },
            KILN,
            None,
            ("start_time",),
        ),
        (
            {
                "equipment": "KLN-07",
                "start_time": dt.time(9),
                "missing": missing("start_time", "equipment"),
            },
            None,
            None,
            ("equipment", "start_time"),
        ),
    ],
)
def test_step_5_missing_details(
    kind: OperationType,
    values: dict[str, Any],
    instrument: Instrument | None,
    hour: int | None,
    fields: tuple[str, ...],
) -> None:
    start_at = None if hour is None else dt.datetime(2028, 3, 1, hour)

    assert slot_check(kind, **values) == MissingDetails(
        kind, instrument, start_at, tuple(Field(field) for field in fields)
    )


@pytest.mark.task("BR-23")
@SLOT_OPERATIONS
@pytest.mark.parametrize("extra", [{}, {"date": DAY, "duration_minutes": 60}])
def test_complete_request_has_a_slot(
    kind: OperationType, extra: dict[str, Any]
) -> None:
    asked = {"equipment": "ANV-01", "start_time": dt.time(8)} | extra

    assert slot_check(kind, **asked) == SlotRequest(
        kind, ANVIL, Slot(ANVIL.equipment_id, dt.datetime(2028, 3, 1, 8))
    )


@pytest.mark.task("BR-29", "BR-46")
@SLOT_OPERATIONS
@pytest.mark.parametrize(
    ("values", "start_time"),
    [
        pytest.param({"start_time": dt.time(9)}, dt.time(9), id="nothing else"),
        pytest.param({"start_time": dt.time(9, 30)}, None, id="also a slot rule"),
        pytest.param({"date": OTHER_DAY}, None, id="also a rule and no time"),
        pytest.param({}, None, id="also a missing time"),
        pytest.param(
            {"start_time": dt.time(9), "date": OTHER_DAY}, None, id="also another day"
        ),
        pytest.param(
            {"start_time": dt.time(9), "duration_minutes": 120},
            None,
            id="also another duration",
        ),
        pytest.param(
            {"start_time": dt.time(9), "date": DAY, "duration_minutes": 60},
            dt.time(9),
            id="valid values only",
        ),
        pytest.param(
            {"start_time": dt.time(9), "missing": missing("start_time")},
            None,
            id="also a time that is listed as missing",
        ),
    ],
)
def test_unknown_instrument_comes_before_steps_4_and_5(
    kind: OperationType, values: dict[str, Any], start_time: dt.time | None
) -> None:
    asked = {"equipment": "microscope"} | values

    assert slot_check(kind, **asked) == UnknownInstrument(kind, start_time)


@pytest.mark.task("BR-46")
@SLOT_OPERATIONS
@pytest.mark.parametrize(
    ("values", "instrument", "rules"),
    [
        ({"start_time": dt.time(18)}, None, (SlotRule.TOO_LATE,)),
        ({"equipment": "KLN-07", "date": OTHER_DAY}, KILN, (SlotRule.OTHER_DAY,)),
        ({"duration_minutes": 120}, None, (SlotRule.OTHER_DURATION,)),
    ],
)
def test_slot_rule_comes_before_a_missing_detail(
    kind: OperationType,
    values: dict[str, Any],
    instrument: Instrument | None,
    rules: tuple[SlotRule, ...],
) -> None:
    assert slot_check(kind, **values) == OutsideRules(kind, instrument, rules)


@pytest.mark.task("BR-23")
@SLOT_OPERATIONS
def test_value_that_is_listed_as_missing_is_not_checked(kind: OperationType) -> None:
    asked = slot_check(
        kind,
        equipment="microscope",
        start_time=dt.time(9, 30),
        missing=missing("equipment", "start_time"),
    )

    assert asked == MissingDetails(
        kind, None, None, (Field.EQUIPMENT, Field.START_TIME)
    )


@pytest.mark.task("BR-23", "BR-38")
@SLOT_OPERATIONS
def test_value_that_is_listed_as_missing_leaves_nothing(kind: OperationType) -> None:
    both = (Field.EQUIPMENT, Field.START_TIME)
    asked = slot_check(
        kind, equipment="KLN-07", start_time=dt.time(9), missing=frozenset(both)
    )

    assert context_after(BEFORE, asked) == BEFORE
    assert continuation_after(asked) == Continuation(kind, missing=both)


@pytest.mark.parametrize(
    ("asked", "result"),
    [
        (booking_list(), BookingLookup(None)),
        (booking_list(booking_id=" b7 "), BookingLookup(BookingId("B7"))),
        (booking_list(booking_id="  "), BookingLookup(None)),
        (
            booking_list(equipment="KLN-07", start_time=dt.time(9, 30)),
            BookingLookup(None),
        ),
        (rule_question(question="Hot?"), RuleQuestion("Hot?", None)),
        (
            rule_question(question="Hot?", equipment="kln-07", date=OTHER_DAY),
            RuleQuestion("Hot?", KILN),
        ),
    ],
)
def test_list_and_search_use_their_own_values_only(
    asked: SingleProposal, result: Checked
) -> None:
    assert checked(asked) == result


@pytest.mark.task("BR-30")
@pytest.mark.parametrize(
    ("values", "result"),
    [
        ({}, Cancellation(None, None, None, can_match=True)),
        (
            {"booking_id": "b12\n", "equipment": "Steam anvil"},
            Cancellation(BookingId("B12"), ANVIL, None, can_match=True),
        ),
        (
            {"start_time": dt.time(9), "duration_minutes": 60},
            Cancellation(None, None, dt.datetime(2028, 3, 1, 9), can_match=True),
        ),
        ({"date": DAY}, Cancellation(None, None, None, can_match=True)),
        ({"date": OTHER_DAY}, Cancellation(None, None, None, can_match=False)),
        (
            {"equipment": "KLN-07", "start_time": dt.time(9, 30)},
            Cancellation(None, KILN, None, can_match=False),
        ),
        (
            {"start_time": dt.time(9), "duration_minutes": 120},
            Cancellation(None, None, None, can_match=False),
        ),
        (
            {
                "equipment": "KLN-07",
                "start_time": dt.time(9),
                "missing": missing("equipment", "start_time"),
            },
            Cancellation(None, KILN, dt.datetime(2028, 3, 1, 9), can_match=True),
        ),
    ],
)
def test_cancellation_has_no_slot_rule_and_no_missing_detail(
    values: dict[str, Any], result: Cancellation
) -> None:
    assert checked(cancellation(**values)) == result


BEFORE = Context(ANVIL.equipment_id, DAY, dt.time(16))


@pytest.mark.ac("AC-015-08", "AC-015-13", "AC-015-14", "AC-015-16")
@pytest.mark.parametrize(
    ("asked", "after"),
    [
        pytest.param(NoOperation(), BEFORE, id="none"),
        pytest.param(SeveralOperations(), BEFORE, id="several"),
        pytest.param(availability(equipment="microscope"), BEFORE, id="unknown"),
        pytest.param(booking_list(equipment="KLN-07"), BEFORE, id="list"),
        pytest.param(rule_question(), BEFORE, id="search"),
        pytest.param(
            rule_question(equipment="KLN-07", start_time=dt.time(9)),
            Context(KILN.equipment_id, DAY, dt.time(16)),
            id="search with an instrument",
        ),
        pytest.param(
            availability(equipment="KLN-07", start_time=dt.time(9)),
            Context(KILN.equipment_id, DAY, dt.time(9)),
            id="complete",
        ),
        pytest.param(
            reservation(equipment="KLN-07", start_time=None),
            Context(KILN.equipment_id, DAY, dt.time(16)),
            id="no time",
        ),
        pytest.param(
            reservation(equipment=None, start_time=dt.time(9)),
            Context(ANVIL.equipment_id, DAY, dt.time(9)),
            id="no instrument",
        ),
        pytest.param(
            availability(equipment="KLN-07", start_time=dt.time(18)),
            Context(KILN.equipment_id),
            id="slot rule",
        ),
        pytest.param(
            reservation(equipment=None, start_time=dt.time(18)),
            Context(ANVIL.equipment_id),
            id="slot rule without an instrument",
        ),
        pytest.param(cancellation(booking_id="B12"), BEFORE, id="cancel by ID"),
        pytest.param(
            cancellation(equipment="KLN-07", start_time=dt.time(9)),
            Context(KILN.equipment_id, DAY, dt.time(9)),
            id="cancel by details",
        ),
        pytest.param(
            cancellation(equipment="KLN-07", start_time=dt.time(9, 30)),
            Context(KILN.equipment_id, DAY, dt.time(16)),
            id="cancel with a time that no slot has",
        ),
    ],
)
def test_context_after_a_proposal(asked: SingleProposal, after: Context) -> None:
    assert context_after(BEFORE, checked(asked)) == after


@pytest.mark.task("BR-38")
def test_valid_time_sets_the_date_too() -> None:
    asked = checked(reservation(equipment=None, start_time=dt.time(9)))

    assert context_after(Context(), asked) == Context(None, DAY, dt.time(9))


@pytest.mark.task("BR-23")
@SLOT_OPERATIONS
@pytest.mark.parametrize(
    ("values", "instrument", "start_time", "fields"),
    [
        ({"equipment": "KLN-07"}, KILN, None, ("start_time",)),
        ({"start_time": dt.time(9)}, None, dt.time(9), ("equipment",)),
        ({}, None, None, ("equipment", "start_time")),
        (
            {"equipment": "KLN-07", "start_time": dt.time(18)},
            KILN,
            None,
            ("start_time",),
        ),
        (
            {"start_time": dt.time(9), "date": OTHER_DAY},
            None,
            None,
            ("equipment", "start_time"),
        ),
        (
            {"equipment": "microscope", "start_time": dt.time(9)},
            None,
            dt.time(9),
            ("equipment",),
        ),
        ({"equipment": "microscope"}, None, None, ("equipment", "start_time")),
    ],
)
def test_unfinished_slot_request_is_kept(
    kind: OperationType,
    values: dict[str, Any],
    instrument: Instrument | None,
    start_time: dt.time | None,
    fields: tuple[str, ...],
) -> None:
    assert continuation_after(slot_check(kind, **values)) == Continuation(
        kind,
        equipment_id=instrument.equipment_id if instrument else None,
        start_time=start_time,
        missing=tuple(Field(field) for field in fields),
    )


@pytest.mark.task("BR-23")
@pytest.mark.parametrize(
    "asked",
    [
        NoOperation(),
        SeveralOperations(),
        rule_question(),
        booking_list(),
        availability(equipment="KLN-07"),
        reservation(equipment="KLN-07"),
    ],
)
def test_finished_request_keeps_nothing(asked: SingleProposal) -> None:
    assert continuation_after(checked(asked)) is None


@pytest.mark.task("BR-23")
@pytest.mark.parametrize(
    "asked", [cancellation(equipment="microscope"), cancellation(booking_id="B12")]
)
def test_cancellation_is_kept_without_values(asked: SingleProposal) -> None:
    assert continuation_after(checked(asked)) == Continuation(CANCEL)
