"""The text of a passage in an open source (C-13, "Passage on the page")."""

import re

import pytest
from playwright.sync_api import Locator, Page, Request, expect

from borrowbay.documents.library import IndexedPassage
from tests.support.screen import Screen, expect_accessible, rule_answer, show_reply
from tests.support.views import P3

TABLE = """| What | Limit | Camera in use |
|---|:-:|---|
| High range | 100 to 600 °C | Standard lens of CAM-01 |
| Humidity | Below **95 %** | |"""
WIDE = """| Setting | Lowest | Highest | Uncertainty | Recommendation |
|---|---|---|---|---|
| Temperature | 5 °C | 40 °C | 2 °C | Air-conditioned laboratory |"""
WARNING = "> **Warning:** Do not touch the drum."
UNSAFE = (
    '<img src="/planted.png" onerror="window.planted = 1">'
    "<script>window.planted = 1</script> &lt;b&gt; "
    "[link](https://example.invalid/a) ![x](/planted.png) </td></li></p>"
)

# The tag of each block, and its words with the numbers of the list items.
DRAW = """async texts => {
  const { passageBlocks } = await import("/static/passage.js");
  const words = node => {
    const parts = [...node.querySelectorAll("th, td, li")];
    const text = parts.length === 0
      ? node.textContent
      : parts.map(part => {
          const mark = part.tagName !== "LI" ? ""
            : part.parentNode.tagName === "OL" ? `${part.value}. ` : "- ";
          return mark + part.textContent;
        }).join(" ");
    return text.split(/\\s+/).filter(Boolean);
  };
  return texts.map(text => passageBlocks(text).map(node => [
    (node.querySelector("table") ?? node).tagName, words(node),
  ]));
}"""


def expected_block(block: str) -> list[object]:
    """What the page shows of a block that has a form of the library."""
    lines = [line for line in block.split("\n") if not re.fullmatch(r"[|:\- ]+", line)]
    if block.startswith("|"):
        tag, text = "TABLE", " ".join(lines).replace("|", " ")
    elif re.match(r"\d+\. ", block):
        tag, text = "OL", block
    elif block.startswith("- "):
        tag, text = "UL", block
    else:
        tag, text = "P", block.removeprefix("> ")
    return [tag, text.replace("**", "").replace("`", "").split()]


@pytest.mark.ac("AC-002-01", "AC-026-02")
def test_each_passage_of_the_library_is_shown_with_all_its_words(
    screen: Screen, real_passages: tuple[IndexedPassage, ...]
) -> None:
    texts = [item.passage.text for item in real_passages]

    drawn = screen.page.evaluate(DRAW, texts)

    assert len(texts) > 1_000
    for text, blocks in zip(texts, drawn, strict=True):
        assert blocks == [expected_block(block) for block in text.split("\n\n")]


# The text of each passage without its commands and file names.
TEXT_OUTSIDE_CODE = """async texts => {
  const { passageBlocks } = await import("/static/passage.js");
  return texts.map(text => {
    const page = document.createElement("div");
    page.append(...passageBlocks(text));
    page.querySelectorAll("code").forEach(node => node.remove());
    return page.textContent;
  });
}"""


@pytest.mark.ac("AC-026-02")
def test_no_mark_of_the_library_is_left_on_the_page(
    screen: Screen, real_passages: tuple[IndexedPassage, ...]
) -> None:
    texts = [item.passage.text for item in real_passages]

    shown = screen.page.evaluate(TEXT_OUTSIDE_CODE, texts)

    assert len(shown) > 1_000
    assert [text for text in shown if "*" in text or "`" in text] == []


def open_passage(screen: Screen, text: str) -> Locator:
    show_reply(screen, rule_answer("So it is.", P3 | {"passage": text}))
    source = screen.log.locator("details.source")
    source.locator("summary").click()
    return source.locator("blockquote")


@pytest.mark.task("BR-17", "NFR-09")
def test_table_has_header_cells_and_rows(screen: Screen) -> None:
    passage = open_passage(screen, f"Limits:\n\n{TABLE}\n\nStep back.")
    table = passage.get_by_role("table")

    expect(table.get_by_role("columnheader")).to_have_text(
        ["What", "Limit", "Camera in use"]
    )
    for header in table.get_by_role("columnheader").all():
        expect(header).to_have_attribute("scope", "col")
    expect(table.get_by_role("row")).to_have_count(3)
    for row in table.get_by_role("row").all():
        expect(row).to_have_css("border-bottom", "2px solid rgb(245, 246, 248)")
    expect(table.get_by_role("cell")).to_have_text(
        [
            *("High range", "100 to 600 °C", "Standard lens of CAM-01"),
            *("Humidity", "Below 95 %", ""),
        ]
    )
    expect(table.locator(".nowrap")).to_have_text("CAM-01")
    expect(table.locator("strong")).to_have_text("95 %")
    expect(passage.locator("p")).to_have_text(["Limits:", "Step back."])
    expect(table.get_by_role("columnheader").first).to_have_css("font-weight", "400")
    expect(passage.locator("cite")).to_have_text("Policy P3, version 1")
    expect_accessible(screen.page)


def markers(page: Page) -> list[str]:
    """The marks of the list items that the browser shows."""
    cdp = page.context.new_cdp_session(page)
    nodes = cdp.send("Accessibility.getFullAXTree")["nodes"]
    return [
        node["name"]["value"].strip()
        for node in nodes
        if node.get("role", {}).get("value") == "ListMarker"
    ]


@pytest.mark.task("BR-17")
def test_list_has_its_own_numbers(screen: Screen) -> None:
    text = "4. **Open** it\n   slowly.\n5. Close it.\n7. Lock B101.\n\n- Red\n- Blue"
    passage = open_passage(screen, text)

    assert markers(screen.page) == ["4.", "5.", "7.", "•", "•"]
    expect(passage.locator("ol > li")).to_have_text(
        ["Open it slowly.", "Close it.", "Lock B101."]
    )
    assert passage.locator("ol > li").first.inner_text() == "Open it\nslowly."
    expect(passage.locator("ul > li")).to_have_text(["Red", "Blue"])
    expect(passage.locator("strong")).to_have_text("Open")
    expect_accessible(screen.page)


@pytest.mark.task("BR-17", "NFR-06")
def test_text_in_backquotes_is_code_in_the_font_of_the_page(screen: Screen) -> None:
    text = (
        "Send `*IDN?`, `a **b** c` or `<b>x</b>`. **Then `raw` too.** Not ` alone."
        "\n\n1. Open `setup`.\n\n| `work` |\n|---|\n| `*WAI` |"
    )
    passage = open_passage(screen, text)
    code = passage.locator("code")

    expect(code).to_have_text(
        ["*IDN?", "a **b** c", "<b>x</b>", "raw", "setup", "work", "*WAI"]
    )
    expect(passage.locator("p")).to_have_text(
        "Send *IDN?, a **b** c or <b>x</b>. Then raw too. Not ` alone."
    )
    expect(passage.locator("strong")).to_have_text("Then raw too.")
    fonts = "nodes => nodes.map(node => [getComputedStyle(node), getComputedStyle("
    fonts += "node.parentNode)].map(style => style.fontFamily + style.fontSize))"
    for own, around in code.evaluate_all(fonts):
        assert own == around
    expect_accessible(screen.page)


@pytest.mark.task("NFR-10")
def test_ids_are_kept_whole_around_and_in_a_mark(screen: Screen) -> None:
    text = "Take CAM-01 **or OSC-01** or `LCR-01` or ELD-01."

    passage = open_passage(screen, text)

    expect(passage.locator("p .nowrap")).to_have_text(
        ["CAM-01", "OSC-01", "LCR-01", "ELD-01"]
    )


@pytest.mark.task("BR-17")
def test_spaces_at_the_end_of_a_row_change_nothing(screen: Screen) -> None:
    passage = open_passage(screen, "| A | B |  \n|---|---| \n| 1 | 2 |\t")

    expect(passage.get_by_role("columnheader")).to_have_text(["A", "B"])
    expect(passage.get_by_role("cell")).to_have_text(["1", "2"])


@pytest.mark.task("BR-17")
def test_warning_is_a_paragraph_with_a_bold_word(screen: Screen) -> None:
    passage = open_passage(screen, f"{WARNING}\n\n1. Open the drum.")

    expect(passage.locator("p")).to_have_text("Warning: Do not touch the drum.")
    expect(passage.locator("strong")).to_have_text("Warning:")
    expect(passage.locator("strong")).to_have_css("font-weight", "700")
    expect(passage.locator("p")).to_have_css("background-color", "rgba(0, 0, 0, 0)")
    expect_accessible(screen.page)


@pytest.mark.task("BR-17")
def test_warning_with_several_lines_has_no_quote_mark(screen: Screen) -> None:
    passage = open_passage(screen, "> **Warning:** One.\n> Two > 1.\nThree.")

    shown = passage.locator("p").all_text_contents()
    assert shown == ["Warning: One.\nTwo > 1.\nThree."]


@pytest.mark.task("BR-17", "NFR-06")
@pytest.mark.parametrize(
    "text",
    [
        "The size |x| is less than 3 | 4.",
        "2**3 and 2**4 are 8 and 16.",
        "Write 2**3** or **2**3.",
        "Write 2**3** alone.",
        "Write **2**3 alone.",
        "2 ** 3 and 4 ** 5.",
        "Press the ` key.",
        "Press `\nthen ` again.",
        "Press `` or ``a``.",
        "** open** and **close ** and **alone",
        "***Both*** and ****",
        "| A | B |\n| 1 | 2 |",
        "| A | B |\n|---|---|",
        "| A | B |\n|---|\n| 1 | 2 |",
        "| A | B |\n|---|---|\n| 1 |",
        "| A | B |\n|---|---|\n| 1 | 2 | 3 |",
        "| A | B |\n|---|---|\n| 1 \\| 2 |",
        "| A | B |\n|---|---|\n| 1 | 2",
        "| A | B |\n|---|---|\nText.",
        "| A | B |\n| - - | --- |\n| 1 | 2 |",
        "|---|---|\n| 1 | 2 |",
        "1. One\n- Two",
        "- One\n2. Two",
        "01. One",
        "9999999999. One",
        "1) One",
        "-1 V",
        "Bring:\n- a badge\n- a cable",
        "> A quote.",
        "> A quote.",
        "## 1 Use",
        "~~Old~~ _new_ [P1](https://example.invalid/a)",
        "```\ncode\n```",
    ],
)
def test_other_form_is_shown_as_characters(screen: Screen, text: str) -> None:
    passage = open_passage(screen, text)

    expect(passage.locator("strong, table, ol, ul, a")).to_have_count(0)
    expect(passage.locator("code")).to_have_count(0)
    assert passage.locator("p").all_text_contents() == [text]


@pytest.mark.task("NFR-06")
def test_text_in_each_form_makes_no_element_and_no_request(screen: Screen) -> None:
    requested: list[Request] = []
    text = "\n\n".join(
        [
            f"> **Warning:** {UNSAFE}",
            f"1. {UNSAFE}",
            f"- **{UNSAFE}**",
            f"| {UNSAFE} |\n|---|\n| {UNSAFE} |",
            UNSAFE,
        ]
    )
    screen.page.on("request", requested.append)

    passage = open_passage(screen, text)

    for place in ("p >> nth=0", "ol > li", "ul strong", "th", "td", "p >> nth=1"):
        assert UNSAFE in (passage.locator(place).text_content() or "")
    expect(screen.log.locator("img, script, a, b")).to_have_count(0)
    assert screen.page.evaluate("window.planted") is None
    assert [request.url.rsplit("/", 1)[1] for request in requested] == ["messages"]


@pytest.mark.task("NFR-09", "NFR-10")
@pytest.mark.parametrize("text_size", ["100%", "200%"])
def test_wide_table_scrolls_in_its_area_with_the_keyboard(
    screen: Screen, text_size: str
) -> None:
    page = screen.page
    page.set_viewport_size({"width": 320, "height": 700})
    page.evaluate(
        "size => { document.documentElement.style.fontSize = size }", text_size
    )
    passage = open_passage(screen, f"{WARNING}\n\n{WIDE}\n\n12. Step back.")
    area = passage.get_by_role("group", name="Table")
    last = passage.get_by_role("columnheader").last

    page.keyboard.press("Tab")
    expect(area).to_be_focused()
    assert area.evaluate("node => node.scrollWidth > node.clientWidth")
    expect(last).not_to_be_in_viewport(ratio=1)
    for _ in range(40):
        page.keyboard.press("ArrowRight")
    page.wait_for_function(
        "node => node.scrollLeft + node.clientWidth >= node.scrollWidth - 1",
        arg=area.element_handle(),
    )

    outer, inner = passage.bounding_box(), area.bounding_box()
    assert outer is not None
    assert inner is not None
    assert outer["x"] <= inner["x"]
    assert inner["x"] + inner["width"] <= outer["x"] + outer["width"]
    assert page.evaluate("document.documentElement.scrollWidth") == 320
    expect_accessible(page)


@pytest.mark.task("NFR-10")
def test_columns_stay_wide_enough_to_read_on_a_small_window(screen: Screen) -> None:
    screen.page.set_viewport_size({"width": 320, "height": 700})
    row = "| as low as it is | as high as it is | as good as it is | as it is |"

    passage = open_passage(screen, f"| A | B | C | D |\n|---|---|---|---|\n{row}")

    for header in passage.get_by_role("columnheader").all():
        box = header.bounding_box()
        assert box is not None
        assert box["width"] >= 6 * 16


@pytest.mark.task("NFR-10")
def test_table_fits_on_a_large_window(screen: Screen) -> None:
    screen.page.set_viewport_size({"width": 1280, "height": 800})

    area = open_passage(screen, WIDE).get_by_role("group", name="Table")

    assert area.evaluate("node => node.scrollWidth === node.clientWidth")
