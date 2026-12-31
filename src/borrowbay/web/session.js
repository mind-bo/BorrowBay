/* The session of this page, its member and the start content of an empty conversation. */

import { clearConversation, clearInput, showNotice, turns } from "./conversation.js";
import { dateOf, element, instrumentItems } from "./dom.js";
import { post, postAction } from "./requests.js";

const start = document.querySelector(".start");
const demoNote = document.querySelector(".demo-note");
const memberSelect = document.querySelector("#member");

let sessionRequest = null;
let startContent = null;
let memberId = null;
let change = null; // a member switch or a Reset without its answer

/* Start content, only in an empty conversation */

function showDate(time, date) {
  time.dateTime = date;
  time.textContent = dateOf(date);
}

function showStart({ today, booking_day, slot_rule, instruments, examples }) {
  showDate(demoNote.querySelector("time"), today);
  demoNote.hidden = false;
  if (turns.children.length > 0) return;
  showDate(start.querySelector("time"), booking_day);
  start.querySelector(".instruments").replaceChildren(...instrumentItems(instruments));
  start.querySelector(".slot-rule").textContent = slot_rule;
  const quoted = examples.map((text) => element("li", {}, `“${text}”`));
  start.querySelector(".examples").replaceChildren(...quoted);
  start.hidden = false;
}

function drawStart() {
  try {
    showStart(startContent);
  } catch (error) {
    console.error("The start content cannot be drawn", error); // Send works without it
  }
}

export function hideStart() {
  start.hidden = true;
}

/* Member */

/* The selector always names the member of the conversation on the page. */
export function showMember(id = memberId) {
  memberId = id;
  memberSelect.value = id;
}

function listMembers(members = []) {
  const options = members.map(({ member_id, display_name }) =>
    element("option", { value: member_id }, display_name),
  );
  memberSelect.replaceChildren(...options);
}

/* Session */

export function currentSession() {
  sessionRequest ??= startSession();
  return sessionRequest;
}

async function startSession() {
  try {
    const { session, start: content } = await post("/api/sessions", {});
    startContent = content;
    listMembers(content?.members);
    showMember(session.member_id);
    drawStart();
    return session;
  } catch (error) {
    sessionRequest = null;
    throw error;
  }
}

/* The server does not have this session any more. The next one starts with the first member.
   If it cannot start, the next Send tries again. */
export function endSession(text) {
  sessionRequest = null;
  clearConversation();
  showNotice(text);
  showMember(memberSelect.options[0]?.value);
  currentSession().catch(() => {});
}

function goOnWith(session, text) {
  sessionRequest = Promise.resolve(session);
  clearConversation();
  clearInput();
  showNotice(text);
  showMember(session.member_id);
  drawStart();
}

/* Member switch and Reset */

export function isChanging() {
  return change !== null;
}

/* A reply to a message can come before the answer to a change that was sent after it. */
export async function changeIsDone() {
  await change;
}

/* The reply is null if the application did not answer. Then the page stays as it is. */
export function changeSession(action, fields) {
  change = requestChange(action, fields).finally(() => {
    change = null;
  });
  return change;
}

async function requestChange(action, fields) {
  const reply = await sendChange(action, fields);
  const isEndedReset = action === "reset" && reply?.kind === "session_ended";
  return isEndedReset ? sendChange(action, fields) : reply; // a new session has started
}

async function sendChange(action, fields) {
  const session = await currentSession().catch(() => null);
  const result = session && (await postAction(session, action, fields));
  const reply = result?.reply ?? null;
  if (reply?.kind === "session_ended") {
    clearInput();
    endSession(reply.text);
  } else if (["member_switched", "demo_reset"].includes(reply?.kind)) {
    goOnWith(result.session, reply.text);
  }
  return reply;
}
