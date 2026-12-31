"""The schemas that a provider gets (C-01, C-02)."""

import pytest

from borrowbay.llm.schema import (
    COMPOSE_SCHEMA,
    PLAN_SCHEMA,
    PROPOSE_SCHEMA,
    VERIFY_SCHEMA,
)


@pytest.mark.task("ENB-05")
def test_schema_of_propose_is_the_one_of_the_contract() -> None:
    assert PROPOSE_SCHEMA == {
        "type": "object",
        "properties": {
            "outcome": {"type": "string", "enum": ["operation", "none"]},
            "operations": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "type": {
                            "type": "string",
                            "enum": [
                                "SEARCH_DOCUMENTS",
                                "CHECK_AVAILABILITY",
                                "LIST_BOOKINGS",
                                "RESERVE",
                                "CANCEL",
                            ],
                        },
                        "question": {"type": ["string", "null"]},
                        "equipment": {"type": ["string", "null"]},
                        "date": {"type": ["string", "null"]},
                        "start_time": {"type": ["string", "null"]},
                        "duration_minutes": {"type": ["integer", "null"]},
                        "booking_id": {"type": ["string", "null"]},
                        "missing": {
                            "type": "array",
                            "items": {
                                "type": "string",
                                "enum": ["equipment", "start_time"],
                            },
                        },
                    },
                    "required": [
                        "type",
                        "question",
                        "equipment",
                        "date",
                        "start_time",
                        "duration_minutes",
                        "booking_id",
                        "missing",
                    ],
                    "additionalProperties": False,
                },
            },
        },
        "required": ["outcome", "operations"],
        "additionalProperties": False,
    }


@pytest.mark.task("ENB-05")
def test_schema_of_compose_is_the_one_of_the_contract() -> None:
    assert COMPOSE_SCHEMA == {
        "type": "object",
        "properties": {
            "status": {"type": "string", "enum": ["answered", "partial", "not_found"]},
            "statements": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "text": {"type": "string"},
                        "source_ids": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": ["text", "source_ids"],
                    "additionalProperties": False,
                },
            },
        },
        "required": ["status", "statements"],
        "additionalProperties": False,
    }


@pytest.mark.task("BR-51")
def test_schema_of_plan_is_the_one_of_the_contract() -> None:
    assert PLAN_SCHEMA == {
        "type": "object",
        "properties": {"searches": {"type": "array", "items": {"type": "string"}}},
        "required": ["searches"],
        "additionalProperties": False,
    }


@pytest.mark.task("BR-49")
def test_schema_of_verify_is_the_one_of_the_contract() -> None:
    assert VERIFY_SCHEMA == {
        "type": "object",
        "properties": {
            "results": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "index": {"type": "integer"},
                        "supported": {"type": "boolean"},
                    },
                    "required": ["index", "supported"],
                    "additionalProperties": False,
                },
            },
        },
        "required": ["results"],
        "additionalProperties": False,
    }
