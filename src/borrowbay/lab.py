"""The instruments and members of the lab, from the starting schedule."""

import json
from pathlib import Path

from borrowbay.domain import EquipmentId, Instrument, MemberId

STARTING_SCHEDULE = Path(__file__).with_name("content") / "starting_schedule.json"

_schedule = json.loads(STARTING_SCHEDULE.read_text(encoding="utf-8"))

INSTRUMENTS = tuple(
    Instrument(EquipmentId(item["equipment_id"]), item["name"])
    for item in _schedule["instruments"]
)
MEMBER_NAMES = {
    MemberId(item["member_id"]): str(item["display_name"])
    for item in _schedule["members"]
}
