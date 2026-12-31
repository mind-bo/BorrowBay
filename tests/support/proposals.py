import datetime as dt
import json
from typing import Any

from borrowbay.domain import OperationType
from borrowbay.llm.port import ProposedOperation


def proposal(kind: OperationType, **values: Any) -> ProposedOperation:
    """An operation with the given values. All others are empty."""
    empty: dict[str, Any] = {
        "type": kind,
        "question": None,
        "equipment": None,
        "date": None,
        "start_time": None,
        "duration_minutes": None,
        "booking_id": None,
        "missing": frozenset(),
    }
    return ProposedOperation(**(empty | values))


def availability(**changes: Any) -> ProposedOperation:
    """A check of a free slot, the signal generator at 11:00, with changes."""
    values = {"equipment": "SIG-01", "start_time": dt.time(11)} | changes
    return proposal(OperationType.CHECK_AVAILABILITY, **values)


def reservation(**changes: Any) -> ProposedOperation:
    """A request for a free slot, the signal generator at 11:00, with changes."""
    values = {"equipment": "SIG-01", "start_time": dt.time(11)} | changes
    return proposal(OperationType.RESERVE, **values)


def cancellation(**values: Any) -> ProposedOperation:
    return proposal(OperationType.CANCEL, **values)


def booking_list(**values: Any) -> ProposedOperation:
    return proposal(OperationType.LIST_BOOKINGS, **values)


def rule_question(**changes: Any) -> ProposedOperation:
    values = {"question": "Is there a penalty for a cancellation?"} | changes
    return proposal(OperationType.SEARCH_DOCUMENTS, **values)


def answer(status: str, *statements: tuple[str, list[str]]) -> str:
    """The raw answer of the model to a rule question."""
    parts = [{"text": text, "source_ids": sources} for text, sources in statements]
    return json.dumps({"status": status, "statements": parts})


def checked(*supported: bool) -> str:
    """The raw results of the check of an answer, the last statement first."""
    results = [
        {"index": index, "supported": value} for index, value in enumerate(supported)
    ]
    return json.dumps({"results": results[::-1]})
