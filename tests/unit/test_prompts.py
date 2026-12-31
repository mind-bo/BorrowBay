"""The four system prompts: what they name, what they never hold, their examples."""

import asyncio
import datetime as dt
import json
import re
from collections.abc import Iterator
from importlib.resources import files
from typing import Any

import pytest

from borrowbay.domain import EquipmentId, Field, Instrument, OperationType, Passage
from borrowbay.llm.openrouter import HostedLlmClient
from borrowbay.llm.port import (
    ComposeRequest,
    ProposedOperation,
    ProposeRequest,
    Statement,
)
from borrowbay.llm.schema import (
    COMPOSE_SCHEMA,
    PLAN_SCHEMA,
    PROPOSE_SCHEMA,
    VERIFY_SCHEMA,
    parse_compose,
    parse_plan,
    parse_propose,
    parse_verify,
)
from borrowbay.session import Candidate, Context, Continuation
from borrowbay.settings import Settings
from tests.support.provider import completion, fake_provider, gives

pytestmark = pytest.mark.task("ENB-12")

CALLS = ("propose", "plan", "compose", "verify")
MOST_WORDS = {"propose": 1000, "plan": 500, "compose": 500, "verify": 900}
SCHEMAS = {
    "propose": PROPOSE_SCHEMA,
    "plan": PLAN_SCHEMA,
    "compose": COMPOSE_SCHEMA,
    "verify": VERIFY_SCHEMA,
}
PASSAGE_FIELDS = (
    *("id", "source_type", "title", "section", "scope", "effective_date", "text"),
)
INPUT_FIELDS = {
    "propose": (
        *("today", "booking_day", "instruments", "context", "continuation"),
        *("candidates", "message"),
    ),
    "compose": (
        *("message", "question", "passages"),
        *PASSAGE_FIELDS,
    ),
    "plan": ("question", "instruments", "id", "name"),
    "verify": ("statements", "index", "text", "passages", *PASSAGE_FIELDS),
}
PACKAGE = files("borrowbay")


def prompt(call: str) -> str:
    return (PACKAGE / "llm" / "prompts" / f"{call}.md").read_text("utf-8")


def rules(call: str) -> str:
    """The prompt without its examples."""
    return re.sub(r"(?m)^(Input|Output): .*$", "", prompt(call))


def examples(call: str) -> list[tuple[str, str]]:
    """Each example is a line `Input: <JSON>` and then a line `Output: <JSON>`."""
    text = prompt(call)
    found = re.findall(r"(?m)^Input: (.+)\nOutput: (.+)$", text)
    assert len(found) == text.count("Input: ") == text.count("Output: ")
    assert found, "The prompt has no example"
    return found


def named_values(schema: dict[str, Any]) -> Iterator[str]:
    """Each field of a schema and each value that it permits."""
    yield from schema.get("enum", ())
    for name, inner in schema.get("properties", {}).items():
        yield name
        yield from named_values(inner)
    if "items" in schema:
        yield from named_values(schema["items"])


def sentences(text: str) -> set[str]:
    """The sentences of a text with at least four words, in one form."""
    plain = (" ".join(part.casefold().split()) for part in re.split(r"[.!?:|\n]", text))
    return {part for part in plain if len(part.split()) >= 4}


def time_of(value: str | None) -> dt.time | None:
    return dt.time.fromisoformat(value) if value else None


def equipment_of(value: str | None) -> EquipmentId | None:
    return EquipmentId(value) if value else None


def instruments(sent: dict[str, Any]) -> tuple[Instrument, ...]:
    return tuple(
        Instrument(EquipmentId(item["id"]), item["name"])
        for item in sent["instruments"]
    )


def propose_request(sent: dict[str, Any]) -> ProposeRequest:
    context, continuation = sent["context"], sent["continuation"]
    return ProposeRequest(
        message=sent["message"],
        today=dt.date.fromisoformat(sent["today"]["date"]),
        booking_day=dt.date.fromisoformat(sent["booking_day"]["date"]),
        instruments=instruments(sent),
        context=Context(
            equipment_of(context["equipment_id"]),
            dt.date.fromisoformat(context["date"]) if context["date"] else None,
            time_of(context["start_time"]),
        ),
        continuation=continuation
        and Continuation(
            OperationType(continuation["type"]),
            equipment_of(continuation["equipment_id"]),
            time_of(continuation["start_time"]),
            tuple(Field(name) for name in continuation["missing"]),
            tuple(
                Candidate(
                    EquipmentId(item["equipment_id"]),
                    dt.time.fromisoformat(item["start_time"]),
                )
                for item in continuation["candidates"]
            ),
        ),
    )


def compose_request(sent: dict[str, Any]) -> ComposeRequest:
    return ComposeRequest(
        message=sent["message"],
        question=sent["question"],
        passages=tuple(map(passage, sent["passages"])),
    )


def passage(item: dict[str, Any]) -> Passage:
    return Passage(
        passage_id=item["id"],
        document_id=item["id"],
        source_type=item["source_type"],
        title=item["title"],
        section=item["section"],
        version="1",
        scope=tuple(item["scope"]),
        effective_date=dt.date.fromisoformat(item["effective_date"]),
        text=item["text"],
    )


def verify_input(sent: dict[str, Any]) -> tuple[list[Statement], list[Passage]]:
    """The statements and, one time each, the passages that they name."""
    statements = [
        Statement(item["text"], tuple(named["id"] for named in item["passages"]))
        for item in sent["statements"]
    ]
    named = {
        found["id"]: passage(found)
        for item in sent["statements"]
        for found in item["passages"]
    }
    return statements, list(named.values())


def call_of(client: HostedLlmClient, call: str, sent: dict[str, Any]) -> Any:
    match call:
        case "propose":
            return client.propose(propose_request(sent))
        case "plan":
            return client.plan(sent["question"], instruments(sent))
        case "compose":
            return client.compose(compose_request(sent))
        case _:
            return client.verify(*verify_input(sent))


def messages_of_the_client(call: str, sent: dict[str, Any], reply: str) -> Any:
    """What the client sends for the values of an example."""
    answer = gives(200, json.dumps(completion(reply)).encode())
    with fake_provider(answer) as provider:
        client = HostedLlmClient(
            Settings(
                llm_api_key="invented-key-0123456789",
                llm_base_url=provider.url,
                llm_model="invented/model",
            )
        )
        asyncio.run(call_of(client, call, sent))
    (request,) = provider.requests
    return json.loads(request.body)["messages"]


@pytest.mark.parametrize("call", CALLS)
def test_rules_name_every_field_and_value(call: str) -> None:
    expected = {*named_values(SCHEMAS[call]), *INPUT_FIELDS[call]}

    text = rules(call)

    assert {name for name in expected if f"`{name}`" not in text} == set()


@pytest.mark.parametrize("call", CALLS)
def test_prompt_is_short(call: str) -> None:
    assert len(prompt(call).split()) <= MOST_WORDS[call]


@pytest.mark.parametrize("call", CALLS)
def test_prompt_has_no_member_booking_instrument_or_date_of_the_lab(call: str) -> None:
    schedule = json.loads((PACKAGE / "content/starting_schedule.json").read_text())
    names = {
        value
        for member in schedule["members"]
        for value in (member["member_id"], member["display_name"])
    } | {
        value
        for instrument in schedule["instruments"]
        for value in (instrument["equipment_id"], instrument["name"])
    }
    forbidden = [*map(re.escape, sorted(names)), r"B\d{3}", "2027", "January"]

    found = re.findall(rf"(?i)\b(?:{'|'.join(forbidden)})\b", prompt(call))

    assert found == []


@pytest.mark.parametrize("call", CALLS)
def test_prompt_has_no_sentence_of_a_document(call: str) -> None:
    content = PACKAGE / "content"
    documents = json.loads((content / "documents.json").read_text("utf-8"))["documents"]
    texts = [document["text"] for document in documents]
    texts += [
        path.read_text("utf-8")
        for path in (content / "library").iterdir()
        if path.name.endswith(".md")
    ]
    one_line = " ".join(prompt(call).casefold().split())

    assert len(texts) > 5
    assert {
        sentence
        for text in texts
        for sentence in sentences(text)
        if sentence in one_line
    } == set()


@pytest.mark.parametrize("call", CALLS)
def test_example_input_is_what_the_client_sends(call: str) -> None:
    for sent, reply in examples(call):
        system, user = messages_of_the_client(call, json.loads(sent), reply)

        assert system == {"role": "system", "content": prompt(call)}
        assert user == {"role": "user", "content": sent}


def test_example_proposals_pass_the_parser() -> None:
    for sent, reply in examples("propose"):
        listed = {item["id"] for item in json.loads(sent)["instruments"]}
        proposal = parse_propose(reply)
        if not isinstance(proposal, ProposedOperation):
            continue
        empty = {field for field in Field if getattr(proposal, field.value) is None}
        needs_a_slot = proposal.type in (
            OperationType.CHECK_AVAILABILITY,
            OperationType.RESERVE,
        )
        assert proposal.missing == (empty if needs_a_slot else set()), reply
        assert (proposal.question is not None) == (
            proposal.type is OperationType.SEARCH_DOCUMENTS
        ), reply
        # An unknown instrument is in the words of the member.
        assert proposal.equipment in {None, *listed} or (
            str(proposal.equipment) in json.loads(sent)["message"]
        ), reply


def test_example_answers_pass_the_parser() -> None:
    found = set()
    for sent, reply in examples("compose"):
        passages = [item["id"] for item in json.loads(sent)["passages"]]
        found.add(parse_compose(reply, passages).status)

    assert found == {"answered", "partial", "not_found"}


def test_example_plans_pass_the_parser() -> None:
    numbers = {len(parse_plan(reply)) for _, reply in examples("plan")}

    assert 1 in numbers
    assert max(numbers) > 1


def test_example_checks_pass_the_parser() -> None:
    results = [
        result
        for sent, reply in examples("verify")
        for result in parse_verify(reply, len(json.loads(sent)["statements"]))
    ]

    assert set(results) == {True, False}
