"""The search for the data of the other member, which many tests of a reply use."""

import copy
from typing import Any

import pytest

from tests.support import views

RANDOM = "3fb20180-9b10-4b20-8b10-2b1012b20199"
RESULT: dict[str, Any] = {
    "session": {"session_id": RANDOM, "epoch": 1, "member_id": "maya"},
    "turn_id": RANDOM,
    "reply": views.bookings("Yours", views.booking("B101", "maya", "OSC-01", 14))
    | {"pending_action_id": RANDOM},
}


@pytest.mark.task("NFR-03")
def test_random_id_does_not_count() -> None:
    assert "b201" in RANDOM
    assert views.words_in(RESULT, "B201", "leo") == []
    assert views.words_in(RESULT, "B101", "leo", "Maya") == ["B101", "Maya"]


@pytest.mark.task("NFR-03")
@pytest.mark.parametrize("leak", ["B201", "b201", f"{RANDOM} B201", f"B201{RANDOM}"])
@pytest.mark.parametrize(
    "path",
    [
        ("session", "session_id"),
        ("session", "member_id"),
        ("turn_id",),
        ("reply", "title"),
        ("reply", "pending_action_id"),
        ("reply", "bookings", 0, "booking_id"),
        ("reply", "bookings", 0, "slot", "name"),
        ("reply", "new field"),
    ],
)
def test_planted_leak_is_found(path: tuple[str | int, ...], leak: str) -> None:
    result = copy.deepcopy(RESULT)
    place: Any = result
    for step in path[:-1]:
        place = place[step]
    place[path[-1]] = leak

    assert views.words_in(result, "B201") == ["B201"]
