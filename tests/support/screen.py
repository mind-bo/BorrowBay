"""The page as a member uses it, and the answers that a test puts in its way."""

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import APIResponse, Locator, Page, Route, expect

from borrowbay.session import Session, SessionStore

NO_ANSWER = (
    "BorrowBay did not answer. Check your bookings, then send the message again."
)
CHAT_ENDED = "This chat ended, because BorrowBay restarted or the demo was reset."

NO_ANSWER_TO_CONFIRM = (
    "BorrowBay did not answer. The change may be saved. Select Retry to check."
)

SCREENS = Path(__file__).parents[2] / "docs/ui-ux/screens"
# Compares a turn with a turn of an approved screen. The names of a turn, a row or a
# review differ, and the server writes a date with a usual space. The screens have only
# some of the booking IDs in a span that does not break. Most screens show an answer
# without its evidence, so another test compares that part.
IS_THE_SAME = """
(turn, [screen, number, source]) => {
  const parse = (html) => new DOMParser().parseFromString(html, "text/html");
  const approved = parse(screen).querySelectorAll(".turns > li")[number];
  const [first, second] = [approved, turn].map((whole) => {
    const node = source === null ? whole : whole.querySelectorAll("details")[source];
    const html = node.outerHTML
      .replace(/ data-(?!label)[a-z-]+="[^"]*"/g, "")
      .replace(/"[^"]*-(title|note)"/g, '"$1"')
      .replace(/ role="group"/g, "")
      .replace(/instrument-id/g, "nowrap")
      .replace(/\\(<span class="nowrap">([^<]+)<\\/span>\\)/g, "($1)")
      .replace(/<span class="nowrap">([BMP]\\d+)<\\/span>/g, "$1")
      .replace(/&nbsp;/g, " ")
      .replace(/>\\s+</g, "><");
    const { body } = parse(html);
    body.querySelectorAll(".evidence").forEach((part) => part.remove());
    body.normalize();
    return body;
  });
  return first.isEqualNode(second) ? "" : `${first.innerHTML}\\n${second.innerHTML}`;
}
"""


class RestartableSessions(SessionStore):
    """Forgets its sessions as a restart does."""

    def restart(self) -> None:
        self._sessions.clear()

    def all(self) -> list[Session]:
        return list(self._sessions.values())


@dataclass
class Screen:
    page: Page
    sessions: RestartableSessions
    address: str

    def open(self) -> None:
        self.page.goto(self.address)

    @property
    def log(self) -> Locator:
        return self.page.get_by_role("log", name="Conversation")

    @property
    def turns(self) -> Locator:
        return self.log.locator(".turns > li")

    @property
    def message(self) -> Locator:
        return self.page.get_by_role("textbox", name="Message")

    @property
    def send_button(self) -> Locator:
        return self.page.get_by_role("button", name="Send")

    @property
    def retry_button(self) -> Locator:
        return self.page.get_by_role("button", name="Retry")

    @property
    def member(self) -> Locator:
        return self.page.get_by_role("combobox", name="Demo member")

    @property
    def reset_button(self) -> Locator:
        return self.page.get_by_role("banner").get_by_role("button", name="Reset")

    @property
    def dialog(self) -> Locator:
        return self.page.get_by_role("dialog", name="Reset the demo?")

    @property
    def notice(self) -> Locator:
        return self.page.get_by_role("status")

    @property
    def confirm_button(self) -> Locator:
        return self.page.get_by_role("button", name="Confirm")

    @property
    def back_button(self) -> Locator:
        return self.page.get_by_role("button", name="Back")

    @property
    def review(self) -> Locator:
        """The block of the review, also after it ended."""
        return self.log.locator("[data-review-id]")

    @property
    def alert(self) -> Locator:
        return self.log.locator(".is-alert")

    @property
    def waiting(self) -> Locator:
        return self.log.locator('[data-kind="waiting"]')

    @property
    def start(self) -> Locator:
        """The start content. Its name is the booking date."""
        return self.page.locator("section.start")

    def send(self, text: str) -> None:
        self.message.fill(text)
        self.send_button.click()

    def confirm_reset(self) -> None:
        self.reset_button.click()
        self.dialog.get_by_role("button", name="Reset").click()

    def expect_ready(self) -> None:
        expect(self.waiting).to_have_count(0)
        expect(self.send_button).to_be_enabled()


def show_reply(screen: Screen, reply: dict[str, Any]) -> None:
    """Send a message that gets this reply."""
    result = {"session": None, "turn_id": "t-1", "reply": reply}
    screen.page.route("**/messages", lambda route: route.fulfill(json=result))
    screen.send("How do I use it?")
    screen.expect_ready()


def evidence(**changes: Any) -> dict[str, Any]:
    """The evidence of a checked answer without a candidate, with changes."""
    return {
        "mode": "hybrid_rerank",
        "fallbacks": [],
        "searches": ["badge"],
        "candidates": [],
        "statements": [],
        "removed_statements": 0,
        "milliseconds": {"plan": 0, "search": 0, "compose": 0, "verify": 0},
    } | changes


def rule_answer(
    text: str, *citations: dict[str, str], **changes: Any
) -> dict[str, Any]:
    """An answer. The changes are those of its evidence."""
    return {
        "kind": "answer",
        "text": text,
        "citations": list(citations),
        "evidence": evidence(**changes),
    }


def disclosures(page: Page) -> list[tuple[str, bool]]:
    """The name and the state that the browser gives to assistive technology."""
    cdp = page.context.new_cdp_session(page)
    nodes = cdp.send("Accessibility.getFullAXTree")["nodes"]
    return [
        (node["name"]["value"], item["value"]["value"])
        for node in nodes
        if node.get("role", {}).get("value") == "DisclosureTriangle"
        for item in node["properties"]
        if item["name"] == "expanded"
    ]


def expect_accessible(page: Page) -> None:
    results = Axe().run(page)
    assert results.violations_count == 0, results.generate_report()


def expect_no_answer(screen: Screen) -> None:
    alert = screen.log.get_by_role("group", name="No answer")
    expect(alert).to_contain_text(NO_ANSWER)
    expect(screen.retry_button).to_have_count(0)
    screen.expect_ready()


def refuse(route: Route) -> None:
    route.abort("connectionrefused")


def fail(route: Route) -> None:
    """A body that the page could draw, so only the status says that it failed."""
    reply = {"kind": "session_ended", "text": "planted"}
    route.fulfill(status=503, json={"turn_id": None, "reply": reply})


def refuse_after_handling(route: Route) -> None:
    """The server did what was asked, but the page gets no answer."""
    route.fetch()
    route.abort("connectionreset")


@dataclass
class HeldReplies:
    """The server handles each request at once. The test decides when the page knows."""

    page: Page
    pattern: str | re.Pattern[str]
    _held: list[tuple[Route, APIResponse]] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.page.route(self.pattern, self._hold)

    def _hold(self, route: Route) -> None:
        self._held.append((route, route.fetch()))

    def wait_for(self, number: int) -> None:
        for _ in range(200):
            if len(self._held) >= number:
                return
            self.page.wait_for_timeout(25)
        raise AssertionError(f"{len(self._held)} of {number} requests arrived")

    def release(self, index: int) -> None:
        route, response = self._held[index]
        with self.page.expect_event("requestfinished"):
            route.fulfill(response=response)
        self.page.wait_for_timeout(50)  # the page draws the reply

    def lose(self, index: int) -> None:
        """The server handled the request, but the page gets no answer."""
        route, _ = self._held[index]
        with self.page.expect_event("requestfailed"):
            route.abort("connectionreset")
        self.page.wait_for_timeout(50)  # the page draws the alert


def expect_approved_markup(
    turn: Locator, file: str, number: int, source: int | None = None
) -> None:
    """Compare the turn, or one of its sources, with the screen."""
    approved = (SCREENS / file).read_text(encoding="utf-8")
    assert turn.evaluate(IS_THE_SAME, [approved, number, source]) == ""


def expect_block(screen: Screen, text: str) -> None:
    """The one block of the review, without a button."""
    expect(screen.review).to_have_text(text)
    expect(screen.review.get_by_role("button")).to_have_count(0)
    expect(screen.review).to_have_attribute("data-open", "false")


def expect_no_alert(screen: Screen) -> None:
    expect(screen.alert).to_have_count(0)
    expect(screen.retry_button).to_have_count(0)


def heading(block: Locator) -> Locator:
    return block.get_by_role("heading", level=2)


def lose_the_answer(screen: Screen, *, was_handled: bool) -> None:
    lost = refuse_after_handling if was_handled else refuse
    screen.page.route("**/confirm", lost)
    screen.confirm_button.click()
    alert = screen.log.get_by_role("group", name="No answer")
    expect(alert.get_by_role("paragraph")).to_have_text(NO_ANSWER_TO_CONFIRM)
    expect(screen.review).to_have_attribute("data-open", "true")
    screen.page.unroute("**/confirm")


def expect_lost(screen: Screen) -> None:
    """The one alert of the page is "No answer", with Retry."""
    expect(screen.alert).to_have_count(1)
    alert = screen.log.get_by_role("group", name="No answer")
    expect(alert.get_by_role("paragraph")).to_have_text(NO_ANSWER_TO_CONFIRM)
    expect(alert.get_by_role("button")).to_have_text("Retry")
