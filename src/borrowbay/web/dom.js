/* Elements, and values as the page writes them. */

const MONTHS = [
  "January", "February", "March", "April", "May", "June",
  "July", "August", "September", "October", "November", "December",
];
/* The ID of an instrument, also in brackets, the ID of a booking, and USB-C. */
const WHOLE_NAME = /(\([A-Z]{3}-\d{2}\)|\b(?:[A-Z]{3}-\d{2}|B\d{1,6}|USB-C)\b)/;

export function element(tag, properties = {}, ...children) {
  const node = Object.assign(document.createElement(tag), properties);
  node.append(...children);
  return node;
}

/* The roles stay when the style stacks the rows on a small window. */
export function withRole(role, tag, properties, ...children) {
  const node = element(tag, properties, ...children);
  node.setAttribute("role", role);
  return node;
}

export function speaker(name) {
  return element("span", { className: "visually-hidden" }, `${name}: `);
}

/* The mark of a part that opens and closes. */
export function chevron() {
  const svg = (tag, attributes) => {
    const node = document.createElementNS("http://www.w3.org/2000/svg", tag);
    for (const [name, value] of Object.entries(attributes)) node.setAttribute(name, value);
    return node;
  };
  const icon = svg("svg", { viewBox: "0 0 16 16", "aria-hidden": "true", focusable: "false" });
  const line = { d: "M3 6l5 5 5-5", fill: "none", stroke: "currentColor", "stroke-width": "2" };
  icon.append(svg("path", line));
  return icon;
}

/* A date and an hour are parts of a text such as 2027-01-15T14:00, so the clock and the
   time zone of the computer have no effect. */

export function dateOf(text) {
  const [, month, day] = text.slice(0, 10).split("-").map(Number);
  return `${MONTHS[month - 1]} ${day}`;
}

export function hourOf(text) {
  return text.slice(11, 16);
}

export function whole(text) {
  return element("span", { className: "nowrap" }, text);
}

export function withWholeNames(text) {
  // With a group in the pattern, `split` puts each name at an odd place.
  return text.split(WHOLE_NAME).map((part, index) => (index % 2 ? whole(part) : part));
}

export function instrumentItems(instruments) {
  return instruments.map(({ equipment_id, name }) =>
    element("li", {}, `${name} `, whole(`(${equipment_id})`)),
  );
}

export function placeOf({ name, equipment_id, start_at, end_at }) {
  const hours = `from ${hourOf(start_at)} to ${hourOf(end_at)}`;
  return `${name} (${equipment_id}), ${dateOf(start_at)}, ${hours} Eastern time.`;
}

/* The first sentence of a text and the rest. No name, ID or hour has a full stop. */
export function splitLead(text) {
  const end = text.indexOf(".") + 1;
  return [text.slice(0, end), text.slice(end)];
}

export function withLead(text) {
  const [lead, rest] = splitLead(text);
  return [element("strong", {}, lead), ...withWholeNames(rest)];
}
