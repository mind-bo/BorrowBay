"""The evidence of an answer on the page (US-028, screens 15 and 15b)."""

from typing import Any

import pytest
from playwright.sync_api import Locator, Page, expect

from borrowbay.llm.port import LlmFailureKind
from borrowbay.settings import Settings
from tests.support.llm import ScriptedLlm
from tests.support.proposals import (
    answer,
    availability,
    booking_list,
    checked,
    reservation,
    rule_question,
)
from tests.support.screen import (
    CHAT_ENDED,
    SCREENS,
    Screen,
    disclosures,
    expect_accessible,
    rule_answer,
    show_reply,
)
from tests.support.views import NOT_FOUND, P3

TITLE = "How this answer was found"
MESSAGE = "What do I bring?"
CHECKED = "BorrowBay checked each statement against its sources."
NOTHING_WRITTEN = "No statement was written, because no passage answers the question."
NOTES = {
    "no_vectors": "Search by meaning was not available. BorrowBay searched by words "
    "only.",
    "no_reranking": "The final ranking was not available. The passages are in the "
    "order of the search.",
    "no_plan": "The question was not split into parts. BorrowBay searched with the "
    "whole question.",
}
STATEMENT = {"text": "Bring CAM-01.", "source_ids": ["P3", "MAN-DRUM-01#002"]}


def candidate(name: str = "P3", **changes: Any) -> dict[str, Any]:
    return {
        "passage_id": name,
        "title": "Camera collection",
        "section": "",
        "fulltext_rank": 1,
        "vector_rank": 2,
        "rerank_score": 0.456,
        "sent": True,
    } | changes


def evidence_of(turn: Locator) -> Locator:
    return turn.locator("details.evidence")


def content(evidence: Locator) -> Locator:
    return evidence.locator(".passage")


def open_evidence(screen: Screen) -> Locator:
    evidence = evidence_of(screen.turns.last)
    evidence.locator("summary").click()
    expect(content(evidence)).to_be_visible()
    return evidence


def lines(evidence: Locator) -> list[str]:
    """The text of each paragraph and item, with a usual space in a time."""
    texts = content(evidence).locator("p, li").all_text_contents()
    return [text.replace("\N{NO-BREAK SPACE}", " ") for text in texts]


def shown(screen: Screen, **changes: Any) -> list[str]:
    show_reply(screen, rule_answer("Bring CAM-01.", P3, **changes))
    return lines(open_evidence(screen))


def ask(screen: Screen, llm: ScriptedLlm, raw: str, *supported: bool) -> None:
    llm.will_give(rule_question())
    llm.will_plan(("badge", "tripod"))
    llm.will_compose(raw)
    llm.will_verify(checked(*supported))
    screen.send(MESSAGE)
    screen.expect_ready()


BADGE = answer("answered", ("Bring your badge.", ["P3"]), ("A planted-claim.", ["M1"]))


# Open and close


@pytest.mark.ac("AC-028-01")
@pytest.mark.parametrize("key", [None, "Enter", "Space"])
def test_evidence_opens_and_closes(
    screen: Screen, llm: ScriptedLlm, key: str | None
) -> None:
    ask(screen, llm, BADGE, True, False)
    evidence = evidence_of(screen.turns.last)
    control = evidence.locator("summary")
    if key:
        screen.page.keyboard.press("Shift+Tab")
        expect(control).to_be_focused()

    for state in ("closed", "open", "closed"):
        expect(evidence).to_have_attribute("data-evidence", state)
        expect(content(evidence)).to_be_visible(visible=state == "open")
        assert disclosures(screen.page) == [
            ("P3 Camera collection", False),
            (TITLE, state == "open"),
        ]
        expect_accessible(screen.page)
        if key:
            screen.page.keyboard.press(key)
        else:
            control.click()
        expect(control).to_be_focused()


@pytest.mark.task("NFR-09")
def test_open_evidence_is_not_read_aloud(screen: Screen) -> None:
    show_reply(screen, rule_answer("Bring it."))
    evidence = open_evidence(screen)
    region = "part => part.closest('[aria-live], [role=log]').ariaLive"

    assert content(evidence).evaluate(region) == "off"
    assert evidence.locator("summary").evaluate(region) is None


# What it shows


@pytest.mark.ac("AC-028-02", "AC-028-03")
def test_evidence_of_a_real_answer(screen: Screen, llm: ScriptedLlm) -> None:
    ask(screen, llm, BADGE, True, False)

    texts = lines(open_evidence(screen))

    assert texts[-1].startswith("Plan 0.")
    assert texts[:-1] == [
        NOTES["no_vectors"],
        NOTES["no_reranking"],
        "Searches",
        "“badge”",
        "“tripod”",
        "Passages found, best first",
        "Each place is the best one of the two searches.",
        "P3 Camera collection Sent. By words: 1.",
        "M1 Equipment manual Sent. By words: 1.",
        "Statements and their sources",
        "Bring your badge. P3",
        "Check",
        f"{CHECKED} 1 statement was removed.",
        "Time",
    ]
    expect(screen.log).not_to_contain_text("planted")


@pytest.mark.ac("AC-028-02", "AC-028-03")
def test_each_value_has_its_place(screen: Screen) -> None:
    long = candidate(
        "MAN-DRUM-01#002",
        title="Drum manual",
        section="1.2 Use",
        fulltext_rank=None,
        vector_rank=11,
        rerank_score=-1.5,
        sent=False,
    )
    texts = shown(
        screen,
        searches=["badge", "drum", "SIG-01"],
        candidates=[candidate(), long, candidate("P1", rerank_score=0)],
        statements=[STATEMENT, {"text": "Go.", "source_ids": ["P3"]}],
        removed_statements=2,
        milliseconds={"plan": 940, "search": 12345, "compose": 49, "verify": 1000},
    )

    assert texts == [
        *("Searches", "“badge”", "“drum”", "“SIG-01”"),
        "Passages found, best first",
        "Each place is the best one of the three searches.",
        "P3 Camera collection Sent. By words: 1. By meaning: 2. Score: 0.46.",
        "MAN-DRUM-01#002 Drum manual, 1.2 Use Not sent. By words: not found. "
        "By meaning: 11. Score: -1.50.",
        "P1 Camera collection Sent. By words: 1. By meaning: 2. Score: 0.00.",
        "Statements and their sources",
        "Bring CAM-01. P3, MAN-DRUM-01#002",
        "Go. P3",
        *("Check", f"{CHECKED} 2 statements were removed."),
        *("Time", "Plan 0.9 s, search 12.3 s, answer 0.0 s, check 1.0 s"),
    ]


@pytest.mark.ac("AC-028-02")
@pytest.mark.parametrize(
    ("mode", "fallbacks", "line"),
    [
        ("keyword", [], "Sent."),
        ("fulltext", [], "Sent. By words: not found."),
        ("vector", [], "Sent. By meaning: not found."),
        ("vector", ["no_vectors"], "Sent. By words: not found."),
        ("hybrid", [], "Sent. By words: not found. By meaning: not found."),
        ("hybrid", ["no_vectors"], "Sent. By words: not found."),
        ("hybrid_rerank", [], "Sent. By words: not found. By meaning: not found."),
    ],
)
def test_value_of_a_step_that_did_not_run_is_left_out(
    screen: Screen, mode: str, fallbacks: list[str], line: str
) -> None:
    empty = candidate(fulltext_rank=None, vector_rank=None, rerank_score=None)

    texts = shown(
        screen,
        mode=mode,
        fallbacks=fallbacks,
        searches=["a", "b"],
        candidates=[empty],
    )

    assert f"P3 Camera collection {line}" in texts
    has_places = "Each place is the best one of the two searches." in texts
    assert has_places == (mode != "keyword")


@pytest.mark.ac("AC-028-03")
@pytest.mark.parametrize(
    ("verify", "line"),
    [
        (1, f"{CHECKED} No statement was removed."),
        (None, "BorrowBay did not check the statements."),
    ],
)
def test_result_of_the_check(screen: Screen, verify: int | None, line: str) -> None:
    texts = shown(
        screen,
        statements=[STATEMENT],
        milliseconds={"plan": None, "search": 100, "compose": 200, "verify": verify},
    )

    assert texts[texts.index("Check") + 1] == line
    assert texts[-1].startswith("Search 0.1 s, answer 0.2 s")
    assert ("check" in texts[-1]) == (verify is not None)


# The fixed sentence


@pytest.mark.ac("AC-028-06")
def test_fixed_sentence_without_a_passage(screen: Screen, llm: ScriptedLlm) -> None:
    llm.will_give(rule_question())
    llm.will_plan(("cafeteria",))
    screen.send("Is there a cafeteria?")
    screen.expect_ready()

    expect(screen.turns.last.locator("p").first).to_have_text(
        f"BorrowBay: {NOT_FOUND['text']}"
    )
    texts = lines(open_evidence(screen))
    assert texts[:-1] == [
        NOTES["no_vectors"],
        *("Search", "“cafeteria”"),
        *("Passages found", "No passage was found."),
        *("Check", NOTHING_WRITTEN),
        "Time",
    ]
    assert "answer" not in texts[-1]


@pytest.mark.ac("AC-028-06", "AC-028-03")
def test_fixed_sentence_after_all_statements_were_removed(
    screen: Screen, llm: ScriptedLlm
) -> None:
    ask(screen, llm, BADGE, False, False)

    texts = lines(open_evidence(screen))

    assert "Statements and their sources" not in texts
    assert texts[texts.index("Check") + 1] == f"{CHECKED} 2 statements were removed."


# Without a step


@pytest.mark.ac("AC-028-04", "AC-026-06", "AC-026-07")
@pytest.mark.parametrize(
    "fallbacks",
    [[], *([name] for name in NOTES), ["no_vectors", "no_reranking"], [*NOTES]],
)
def test_each_fallback_has_a_line_in_plain_words(
    screen: Screen, fallbacks: list[str]
) -> None:
    texts = shown(screen, fallbacks=fallbacks)

    assert texts[: len(fallbacks) + 1] == [
        *(NOTES[name] for name in fallbacks),
        "Search",
    ]
    for code in (*NOTES, "hybrid_rerank"):
        expect(screen.log).not_to_contain_text(code)
    expect_accessible(screen.page)


@pytest.mark.ac("AC-028-04", "AC-026-07")
@pytest.mark.parametrize(
    ("scores", "is_partly_ranked"),
    [((0, None), True), ((None, 0.5), True), ((None, None), False)],
)
def test_ranking_that_failed_for_one_search_only(
    screen: Screen, scores: tuple[float | None, ...], is_partly_ranked: bool
) -> None:
    partly = (
        "The final ranking was not available for each search. Some passages are in "
        "the order of the search."
    )
    candidates = [
        candidate(f"P{number}", rerank_score=score)
        for number, score in enumerate(scores, start=1)
    ]

    texts = shown(
        screen,
        fallbacks=["no_reranking"],
        searches=["badge", "drum"],
        candidates=candidates,
    )

    assert texts[0] == (partly if is_partly_ranked else NOTES["no_reranking"])
    assert texts[1] == "Searches"


# Which replies have it


@pytest.mark.ac("AC-028-06")
def test_only_rule_answers_have_the_control(screen: Screen, llm: ScriptedLlm) -> None:
    llm.will_give(
        availability(),
        booking_list(),
        reservation(),
        reservation(start_time=None),
        rule_question(),
        LlmFailureKind.TIMEOUT,
    )
    llm.will_compose(answer("not_found"))

    for _ in range(6):
        screen.send(MESSAGE)
        screen.expect_ready()

    kinds = screen.log.locator("li:has(.evidence)")
    expect(kinds).to_have_count(1)
    expect(kinds).to_have_attribute("data-kind", "answer")
    expect(screen.turns).to_have_count(12)
    expect(screen.log.get_by_text(TITLE)).to_have_count(1)


@pytest.mark.ac("AC-028-06")
def test_each_answer_keeps_its_own_evidence(screen: Screen, llm: ScriptedLlm) -> None:
    ask(screen, llm, BADGE, True, True)
    before = lines(open_evidence(screen))

    llm.will_give(rule_question())
    llm.will_plan(("penalty",))
    llm.will_compose(answer("answered", ("None.", ["P1"])))
    screen.send("And a penalty?")
    screen.expect_ready()

    earlier = evidence_of(screen.turns.nth(1))
    expect(earlier).to_have_attribute("data-evidence", "open")
    assert lines(earlier) == before
    expect(evidence_of(screen.turns.nth(3))).to_have_attribute(
        "data-evidence", "closed"
    )
    assert "“penalty”" in lines(open_evidence(screen))


# The end of the conversation


@pytest.mark.task("BR-50")
@pytest.mark.parametrize("change", ["reload", "member", "reset"])
def test_evidence_ends_with_the_conversation(
    screen: Screen, llm: ScriptedLlm, settings: Settings, change: str
) -> None:
    with screen.page.expect_request("**/messages") as sent:
        ask(screen, llm, BADGE, True, False)
    open_evidence(screen)
    logged = settings.log_path.read_bytes()

    if change == "reload":
        screen.page.reload()
        expect(screen.start).to_be_visible()
    else:
        response = screen.page.request.post(
            sent.value.url.replace("messages", change),
            data={"epoch": 1} | ({"member_id": "leo"} if change == "member" else {}),
        )
        assert response.ok
        screen.send("Is it free?")
        expect(screen.page.get_by_role("status")).to_have_text(CHAT_ENDED)

    expect(screen.log.locator(".evidence")).to_have_count(0)
    expect(screen.turns).to_have_count(0)
    assert settings.log_path.read_bytes() == logged


# The markup, the window and the characters

OUTLINE = """
evidence => {
  return [...evidence.querySelectorAll(":not(.nowrap)")].map((part) => {
    const isFixed = part.matches(".evidence-label, .evidence-note, .source-title");
    const text = isFixed ? part.textContent : "";
    const className = part.getAttribute("class");
    return [part.parentElement.localName, part.localName, className, text];
  });
}
"""


def approved_outline(page: Page, file: str, number: int) -> Any:
    """The elements, classes and labels of the evidence on a screen."""
    markup = (SCREENS / file).read_text(encoding="utf-8")
    return page.evaluate(
        f"""([markup, number]) => {{
          const screen = new DOMParser().parseFromString(markup, "text/html");
          return ({OUTLINE.strip()})(screen.querySelectorAll(".evidence")[number]);
        }}""",
        [markup, number],
    )


@pytest.mark.ac("AC-028-02", "AC-028-03", "AC-028-04")
@pytest.mark.parametrize(
    ("file", "number", "changes"),
    [
        (
            "15-answer-evidence.html",
            0,
            {"candidates": 8, "milliseconds": {"verify": None}},
        ),
        (
            "15-answer-evidence.html",
            1,
            {
                "candidates": 12,
                "searches": ["a", "b"],
                "statements": 1,
                "removed_statements": 1,
            },
        ),
        (
            "15b-answer-evidence-fallback.html",
            0,
            {
                "candidates": 10,
                "statements": 2,
                "fallbacks": ["no_vectors", "no_reranking"],
            },
        ),
    ],
)
def test_evidence_has_the_markup_of_the_approved_screens(
    screen: Screen, file: str, number: int, changes: dict[str, Any]
) -> None:
    score = None if "fallbacks" in changes else 0.5
    values = changes | {
        "candidates": [
            candidate(f"P{index}", rerank_score=score)
            for index in range(changes["candidates"])
        ],
        "statements": [{"text": "Go.", "source_ids": ["P1"]}]
        * changes.get("statements", 0),
        "milliseconds": {"plan": 1, "search": 1, "compose": 1, "verify": 1}
        | changes.get("milliseconds", {}),
    }
    show_reply(screen, rule_answer("Go.", **values))

    evidence = evidence_of(screen.turns.last)

    assert evidence.evaluate(OUTLINE) == approved_outline(screen.page, file, number)
    follows = "part => part === part.parentElement.lastElementChild"
    assert evidence.evaluate(follows)


@pytest.mark.task("NFR-09", "NFR-10")
@pytest.mark.parametrize("text_size", ["100%", "200%"])
@pytest.mark.parametrize("width", [320, 1280])
def test_open_evidence_fits_the_window(
    screen: Screen, width: int, text_size: str
) -> None:
    page = screen.page
    page.set_viewport_size({"width": width, "height": 700})
    page.evaluate(
        "size => { document.documentElement.style.fontSize = size }", text_size
    )
    long = candidate(
        "MAN-CENTRIFUGE-01#012",
        title="Preparation, calibration and storage of the instruments",
        section=f"12.4 Measurements close to an open part {'z' * 60}",
    )
    source = {"text": "y" * 300, "source_ids": ["MAN-CENTRIFUGE-01#012"] * 4}

    show_reply(
        screen,
        rule_answer(
            "Go.",
            P3,
            fallbacks=[*NOTES],
            searches=["x" * 200, "drum"],
            candidates=[long | {"sent": index < 8} for index in range(12)],
            statements=[source],
        ),
    )
    evidence = open_evidence(screen)

    assert page.evaluate("document.documentElement.scrollWidth") == width
    area = content(evidence).evaluate("part => [part.scrollWidth, part.clientWidth]")
    assert area[0] == area[1]
    expect_accessible(page)


BROKEN_SOURCES = """
(evidence, ids) => {
  const texts = document.createTreeWalker(evidence, NodeFilter.SHOW_TEXT);
  const broken = [];
  let found = 0;
  while (texts.nextNode()) {
    const text = texts.currentNode;
    for (const id of ids) {
      const start = text.data.indexOf(id);
      if (start < 0) continue;
      found += 1;
      const range = document.createRange();
      range.setStart(text, start);
      range.setEnd(text, start + id.length);
      const tops = [...range.getClientRects()].map((box) => Math.round(box.top));
      if (new Set(tops).size > 1) broken.push(id);
    }
  }
  return [found, broken];
}
"""


@pytest.mark.task("NFR-10")
def test_source_of_a_statement_stays_whole(screen: Screen) -> None:
    ids = ["MAN-CAM-01#012", "MAN-SPA-01#031", "MAN-VNA-01#021"]
    show_reply(
        screen, rule_answer("Go.", statements=[{"text": "Go.", "source_ids": ids}])
    )
    evidence = open_evidence(screen)

    broken = {}
    for width in range(320, 481, 4):
        screen.page.set_viewport_size({"width": width, "height": 700})
        found, names = evidence.evaluate(BROKEN_SOURCES, ids)
        assert found == 3
        if names:
            broken[width] = names

    assert broken == {}


COMMAS_ALONE = """
evidence => {
  const top = (text, index) => {
    const range = document.createRange();
    range.setStart(text, index);
    range.setEnd(text, index + 1);
    return Math.round(range.getBoundingClientRect().top);
  };
  const texts = document.createTreeWalker(evidence, NodeFilter.SHOW_TEXT);
  const letters = [];
  while (texts.nextNode()) {
    const text = texts.currentNode;
    [...text.data].forEach((letter, index) => letters.push([letter, top(text, index)]));
  }
  const commas = letters.flatMap(([letter], index) => (letter === "," ? [index] : []));
  const alone = commas.filter((index) => letters[index][1] !== letters[index - 1][1]);
  return [commas.length, alone.length];
}
"""


@pytest.mark.task("NFR-10")
@pytest.mark.parametrize("text_size", ["100%", "200%"])
def test_comma_after_a_source_stays_with_it(screen: Screen, text_size: str) -> None:
    screen.page.evaluate(
        "size => { document.documentElement.style.fontSize = size }", text_size
    )
    ids = ["MAN-CAM-01#012", "MAN-CENTRIFUGE-01#031", "SOP-04#008", "P1"]
    statement = {"text": "Go.", "source_ids": ids}
    show_reply(screen, rule_answer("Go.", statements=[statement]))
    line = open_evidence(screen).locator(".candidate-rank")
    expect(line).to_have_text(", ".join(ids))

    alone = {}
    for width in range(320, 481, 4):
        screen.page.set_viewport_size({"width": width, "height": 700})
        commas, number = line.evaluate(COMMAS_ALONE)
        assert commas == 3
        if number:
            alone[width] = number

    assert alone == {}


UNSAFE = '<img src="/planted.png" onerror="window.planted = 1"> &lt;b&gt; **bold**'


@pytest.mark.task("NFR-06")
def test_words_in_the_evidence_are_characters(screen: Screen) -> None:
    texts = shown(
        screen,
        searches=[UNSAFE],
        candidates=[candidate(UNSAFE, title=UNSAFE, section=UNSAFE)],
        statements=[{"text": UNSAFE, "source_ids": [UNSAFE]}],
    )

    assert f"“{UNSAFE}”" in texts
    assert any(text.startswith(f"{UNSAFE} {UNSAFE}, {UNSAFE} Sent.") for text in texts)
    assert f"{UNSAFE} {UNSAFE}" in texts
    expect(screen.log.locator("img, strong")).to_have_count(0)
    assert screen.page.evaluate("window.planted") is None
