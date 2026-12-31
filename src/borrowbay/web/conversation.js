/* The list of turns, the notice above it, and the input with Send. */

import { element } from "./dom.js";

export const turns = document.querySelector(".turns");
export const input = document.querySelector("#message");
const notices = document.querySelector('[role="status"]');
const sendButton = document.querySelector(".send");

let pending = false;

export function show(turn) {
  turns.append(turn);
  turn.scrollIntoView({ block: "nearest" });
}

export function showNotice(text) {
  notices.replaceChildren(element("p", { className: "notice" }, text));
}

export function removeNotice() {
  notices.replaceChildren();
}

export function isPending() {
  return pending;
}

export function setPending(value) {
  pending = value;
  sendButton.setAttribute("aria-disabled", String(value));
}

/* A turn that waits for its reply is then not on the page any more. That is how its reply
   knows that it is late. */
export function clearConversation() {
  turns.replaceChildren();
  setPending(false);
}

export function clearInput() {
  input.value = "";
  fitInput();
}

export function fitInput() {
  if (CSS.supports("field-sizing", "content")) return;
  input.style.height = "auto";
  input.style.height = `${input.scrollHeight}px`;
}
