/* How an answer was found (C-16): a closed part below the answer. */

import { chevron, element, whole, withWholeNames } from "./dom.js";

const FALLBACKS = {
  no_vectors: "Search by meaning was not available. BorrowBay searched by words only.",
  no_reranking:
    "The final ranking was not available. The passages are in the order of the search.",
  no_plan:
    "The question was not split into parts. BorrowBay searched with the whole question.",
};
const PARTLY_RANKED =
  "The final ranking was not available for each search. Some passages are in the order of the search.";
const NUMBERS = { 2: "two", 3: "three" };

export function evidencePart(evidence) {
  const title = element("span", { className: "source-title" }, "How this answer was found");
  const content = element(
    "div",
    { className: "passage" },
    ...evidence.fallbacks.map((name) =>
      element("p", { className: "evidence-note" }, fallbackNote(name, evidence)),
    ),
    ...searchPart(evidence),
    ...candidatePart(evidence),
    ...statementPart(evidence),
    label("Check"),
    element("p", {}, checkResult(evidence)),
    label("Time"),
    element("p", {}, times(evidence)),
  );
  // The conversation is a live region, which would read all of this aloud.
  content.setAttribute("aria-live", "off");
  const summary = element("summary", {}, title, chevron());
  const part = element("details", { className: "evidence" }, summary, content);
  const showState = () => {
    part.dataset.evidence = part.open ? "open" : "closed";
  };
  showState();
  part.addEventListener("toggle", showState);
  return part;
}

function fallbackNote(name, { candidates }) {
  const hasScore = candidates.some(({ rerank_score }) => rerank_score !== null);
  return name === "no_reranking" && hasScore ? PARTLY_RANKED : FALLBACKS[name];
}

function label(text) {
  return element("p", { className: "evidence-label" }, text);
}

function searchPart({ searches }) {
  const items = searches.map((text) => element("li", {}, ...withWholeNames(`“${text}”`)));
  return [label(searches.length > 1 ? "Searches" : "Search"), element("ul", {}, ...items)];
}

function candidatePart(evidence) {
  const { searches, candidates } = evidence;
  if (!candidates.length) {
    return [label("Passages found"), element("p", {}, "No passage was found.")];
  }
  const ranks = ranksOf(evidence);
  const places = `Each place is the best one of the ${NUMBERS[searches.length]} searches.`;
  return [
    label("Passages found, best first"),
    ...(searches.length > 1 && ranks.length ? [element("p", {}, places)] : []),
    element(
      "ol",
      { className: "candidates" },
      ...candidates.map((candidate) => candidateItem(candidate, ranks)),
    ),
  ];
}

/* The names of the ranks that the search made, and their fields. */
function ranksOf({ mode, fallbacks }) {
  const hasVectors = !["keyword", "fulltext"].includes(mode) && !fallbacks.includes("no_vectors");
  const hasFullText = mode !== "keyword" && !(mode === "vector" && hasVectors);
  return [
    ...(hasFullText ? [["By words", "fulltext_rank"]] : []),
    ...(hasVectors ? [["By meaning", "vector_rank"]] : []),
  ];
}

function candidateItem(candidate, ranks) {
  const { passage_id, title, section, rerank_score, sent } = candidate;
  const line = [
    sent ? "Sent." : "Not sent.",
    ...ranks.map(([name, field]) => `${name}: ${candidate[field] ?? "not found"}.`),
    ...(rerank_score === null ? [] : [`Score: ${rerank_score.toFixed(2)}.`]),
  ];
  return element(
    "li",
    {},
    element("span", { className: "candidate-id" }, passage_id),
    section ? ` ${title}, ${section} ` : ` ${title} `,
    softLine(line.join(" ")),
  );
}

function softLine(...content) {
  return element("span", { className: "candidate-rank" }, ...content);
}

function sourceLine(ids) {
  const last = ids.length - 1;
  const names = ids.map((id, index) => whole(index < last ? `${id},` : id));
  return softLine(...names.flatMap((name, index) => (index ? [" ", name] : [name])));
}

function statementPart({ statements }) {
  if (!statements.length) return [];
  const items = statements.map(({ text, source_ids }) =>
    element("li", {}, ...withWholeNames(text), " ", sourceLine(source_ids)),
  );
  return [label("Statements and their sources"), element("ul", {}, ...items)];
}

function checkResult({ statements, removed_statements, milliseconds }) {
  if (!statements.length && !removed_statements) {
    return "No statement was written, because no passage answers the question.";
  }
  if (milliseconds.verify === null) return "BorrowBay did not check the statements.";
  const few = ["No statement was", "1 statement was"];
  const removed = few[removed_statements] ?? `${removed_statements} statements were`;
  return `BorrowBay checked each statement against its sources. ${removed} removed.`;
}

function times({ milliseconds }) {
  const names = { plan: "plan", search: "search", compose: "answer", verify: "check" };
  const text = Object.entries(names)
    .filter(([step]) => milliseconds[step] !== null)
    .map(([step, name]) => `${name} ${(milliseconds[step] / 1000).toFixed(1)}\u00a0s`)
    .join(", ");
  return text[0].toUpperCase() + text.slice(1);
}
