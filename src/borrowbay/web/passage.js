/* The text of a passage as elements, for the forms that a document of the library has.
   Every other form stays as its characters. */

import { element, withRole, withWholeNames } from "./dom.js";

const EMPTY_LINES = /\n(?:[ \t]*\n)+/;
/* Text in backquotes is one part, so that no star in it is a mark. */
const CODE_OR_BOLD = /(?<!`)`([^`\n]+)`(?!`)|(?<![^\s("'])\*\*(?=[^\s*])((?:(?!\*\*)[^\n])*[^\s*])\*\*(?![\w*])/g;
const WARNING = "> **Warning:**";
const QUOTE_MARK = /^> /gm;
const NUMBER = /^(0|[1-9]\d{0,8})\. /;
const BULLET = /^[-*+] /;
const NEXT_ITEM = /\n(?=(?:\d+\.|[-*+]) )/;
const TABLE_LINE = /^:?-+:?$/;

export function passageBlocks(text) {
  return text.split(EMPTY_LINES).map(
    (block) => warning(block) ?? list(block) ?? table(block) ?? paragraph(block),
  );
}

function withMarks(text) {
  const nodes = [];
  let end = 0;
  for (const { 0: whole, 1: code, 2: bold, index } of text.matchAll(CODE_OR_BOLD)) {
    nodes.push(...withWholeNames(text.slice(end, index)));
    nodes.push(
      code === undefined
        ? element("strong", {}, ...withMarks(bold))
        : element("code", {}, ...withWholeNames(code)),
    );
    end = index + whole.length;
  }
  return [...nodes, ...withWholeNames(text.slice(end))];
}

function paragraph(text) {
  return element("p", {}, ...withMarks(text));
}

function warning(block) {
  return block.startsWith(WARNING) ? paragraph(block.replace(QUOTE_MARK, "")) : null;
}

function list(block) {
  const items = block.split(NEXT_ITEM);
  if (items.every((item) => NUMBER.test(item))) {
    return element("ol", {}, ...items.map((item) => {
      const value = Number(NUMBER.exec(item)[1]);
      return element("li", { value }, ...withMarks(item.replace(NUMBER, "")));
    }));
  }
  if (items.every((item) => BULLET.test(item))) {
    const texts = items.map((item) => item.replace(BULLET, ""));
    return element("ul", {}, ...texts.map((text) => element("li", {}, ...withMarks(text))));
  }
  return null;
}

/* The cells of a row, or none if the line is no row. */
function cellsOf(line) {
  const row = line.trimEnd();
  const isRow = row.length > 1 && row.startsWith("|") && row.endsWith("|") && !row.includes("\\|");
  return isRow ? row.slice(1, -1).split("|").map((cell) => cell.trim()) : [];
}

function table(block) {
  const [labels, marks, ...rows] = block.split("\n").map(cellsOf);
  const hasForm =
    rows.length > 0 &&
    labels.length > 0 &&
    [marks, ...rows].every((cells) => cells.length === labels.length) &&
    marks.every((mark) => TABLE_LINE.test(mark));
  if (!hasForm) return null;
  const head = labels.map((label) => element("th", { scope: "col" }, ...withMarks(label)));
  const body = rows.map((cells) =>
    element("tr", {}, ...cells.map((cell) => element("td", {}, ...withMarks(cell)))),
  );
  const area = withRole(
    "group",
    "div",
    { className: "passage-table", tabIndex: 0 },
    element(
      "table",
      {},
      element("thead", {}, element("tr", {}, ...head)),
      element("tbody", {}, ...body),
    ),
  );
  area.setAttribute("aria-label", "Table");
  return area;
}
