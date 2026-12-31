/* The turns of the conversation and the blocks. Nothing here has a state. */

import {
  chevron,
  dateOf,
  element,
  hourOf,
  instrumentItems,
  placeOf,
  speaker,
  splitLead,
  whole,
  withLead,
  withRole,
  withWholeNames,
} from "./dom.js";
import { evidencePart } from "./evidence.js";
import { passageBlocks } from "./passage.js";

/* The first sentence of these texts says what happened, so it is bold. */
const PURPOSES_WITH_LEAD = ["refusal", "one_request"];
const REVIEW_WORDS = {
  Reserve: {
    name: "reservation",
    note: "Not booked yet. This slot is still available to other members.",
  },
  Cancel: {
    name: "cancellation",
    note: "Not cancelled yet. The booking stays active until you confirm.",
  },
};

export function memberTurn(text) {
  return element("li", { className: "from-member" }, speaker("You"), text);
}

function appTurn(...children) {
  return element("li", { className: "from-app" }, ...children);
}

export function waitingTurn(line) {
  const pulse = element("span", { className: "pulse" });
  pulse.setAttribute("aria-hidden", "true");
  pulse.append(element("i"), element("i"), element("i"));
  const text = element("p", { className: "waiting" }, speaker("BorrowBay"), pulse, line);
  const turn = appTurn(text);
  turn.dataset.kind = "waiting";
  return turn;
}

function paragraph(...content) {
  return element("p", {}, speaker("BorrowBay"), ...content);
}

export function availabilityTurn({ text, state }) {
  const turn = appTurn(paragraph(...withLead(text)));
  turn.dataset.state = state;
  return turn;
}

export function textTurn({ purpose, text, instruments }) {
  const hasLead = PURPOSES_WITH_LEAD.includes(purpose);
  const turn = appTurn(paragraph(...(hasLead ? withLead(text) : withWholeNames(text))));
  if (instruments) {
    const list = element("ul", { className: "instruments" }, ...instrumentItems(instruments));
    list.setAttribute("aria-label", "Instruments");
    turn.append(list);
  }
  return turn;
}

function sourceItem({ source_type, id, title, section, version, passage }) {
  const [documentId] = id.split("#"); // the rest is the number of the passage
  // The space keeps the words apart in the name of the source.
  const part = (name, text) => [element("span", { className: `source-${name}` }, text), " "];
  const summary = element(
    "summary",
    {},
    ...part("id", documentId),
    ...part("title", title),
    ...(section ? part("section", section) : []),
    chevron(),
  );
  const type = source_type[0].toUpperCase() + source_type.slice(1);
  const place = section ? `, section ${section}` : "";
  const quote = element(
    "blockquote",
    { className: "passage" },
    ...passageBlocks(passage),
    element("cite", {}, `${type} `, whole(documentId), `${place}, version ${version}`),
  );
  const source = element("details", { className: "source" }, summary, quote);
  source.dataset.sourceId = id;
  return source;
}

export function answerTurn({ text, citations, evidence }) {
  return appTurn(
    paragraph(...withWholeNames(text)),
    ...citations.map(sourceItem),
    evidencePart(evidence),
  );
}

function bookingRow({ booking_id, slot, status }) {
  const cells = {
    Instrument: [`${slot.name} `, whole(`(${slot.equipment_id})`)],
    Date: [dateOf(slot.start_at).replace(" ", "\u00a0")],
    Start: [hourOf(slot.start_at)],
    End: [hourOf(slot.end_at)],
    Status: [status],
  };
  const header = withRole("rowheader", "th", { scope: "row" }, whole(booking_id));
  header.dataset.label = "Booking";
  const row = withRole("row", "tr", {}, header);
  for (const [label, content] of Object.entries(cells)) {
    const cell = withRole("cell", "td", {}, ...content);
    cell.dataset.label = label;
    row.append(cell);
  }
  row.dataset.bookingId = booking_id;
  return row;
}

export function bookingsTurn({ title, bookings }) {
  const headers = ["Booking", "Instrument", "Date", "Start", "End", "Status"].map((label) =>
    withRole("columnheader", "th", { scope: "col" }, label),
  );
  const table = withRole(
    "table",
    "table",
    { className: "bookings" },
    element("caption", {}, speaker("BorrowBay"), title),
    withRole("rowgroup", "thead", {}, withRole("row", "tr", {}, ...headers)),
    withRole("rowgroup", "tbody", {}, ...bookings.map(bookingRow)),
  );
  return element("li", { className: "from-table" }, table);
}

/* Blocks. `id` is the start of the element IDs. */

function block(className, id, title, ...children) {
  const heading = element("h2", { id: `${id}-title`, tabIndex: -1 }, speaker("BorrowBay"), title);
  const section = element("section", { className }, heading, ...children);
  section.setAttribute("aria-labelledby", heading.id);
  // Not a landmark: a conversation can have equal blocks.
  section.setAttribute("role", "group");
  return section;
}

function button(label, isPrimary, onPress) {
  const className = isPrimary ? "button button-primary" : "button";
  const node = element("button", { className, type: "button" }, label);
  node.addEventListener("click", onPress);
  return node;
}

function hourRange({ start_at, end_at }) {
  const dash = element("span", {}, "–");
  dash.setAttribute("aria-hidden", "true");
  return element(
    "p",
    { className: "time" },
    element("time", { dateTime: start_at }, hourOf(start_at)),
    dash,
    element("span", { className: "visually-hidden" }, " to "),
    element("wbr"),
    element("time", { dateTime: end_at }, hourOf(end_at)),
  );
}

function instrumentLine({ name, equipment_id }) {
  const id = whole(`(${equipment_id})`);
  return element("p", { className: "what" }, `${name} `, id, ", Eastern time");
}

function bookingLine(bookingId) {
  return element("p", { className: "what" }, "Booking ID ", whole(bookingId));
}

export function reviewBlock(review, id, { onBack, onConfirm }) {
  const { member_name, slot, booking_id } = review;
  const words = REVIEW_WORDS[review.action_type];
  const note = element("p", { id: `${id}-note` }, ...withLead(words.note));
  const choices = element(
    "div",
    { className: "choices" },
    button("Back", false, onBack),
    button("Confirm", true, onConfirm),
  );
  const section = block(
    "review",
    id,
    `Review ${words.name} for ${member_name} on ${dateOf(slot.start_at)}`,
    hourRange(slot),
    instrumentLine(slot),
    ...(booking_id ? [bookingLine(booking_id)] : []),
    element("div", { className: "actions" }, note, choices),
  );
  section.setAttribute("aria-describedby", note.id);
  return section;
}

export function bookedBlock({ text, booking }, id) {
  const [lead] = splitLead(text);
  return block(
    "review is-booked",
    id,
    lead.slice(0, -1),
    hourRange(booking.slot),
    instrumentLine(booking.slot),
    bookingLine(booking.booking_id),
  );
}

function recordBlock(title, lines, id) {
  const paragraphs = lines.map((line) => element("p", {}, ...withWholeNames(line)));
  return block("review is-record", id, title, ...paragraphs);
}

/* A review that ended without a change, or whose change is not known. */
export function closedBlock(slot, text, id) {
  const place = placeOf(slot);
  const lines = [text.replace(place, "").trim(), place].filter(Boolean);
  return recordBlock("Review closed", lines, id);
}

export function cancelledBlock({ text }, id) {
  const [lead, rest] = splitLead(text);
  return recordBlock(lead.slice(0, -1), [rest.trim()], id);
}

export function alertBlock(title, text, id, onRetry = null) {
  const note = element("p", { id: `${id}-note` }, ...withWholeNames(text));
  const content = onRetry
    ? element("div", { className: "actions" }, note, button("Retry", true, onRetry))
    : note;
  const section = block("review is-alert", id, title, content);
  section.querySelector("h2").setAttribute("aria-describedby", note.id);
  return section;
}

export function followUp(text) {
  return element("p", { className: "follow-up" }, ...withLead(text));
}
