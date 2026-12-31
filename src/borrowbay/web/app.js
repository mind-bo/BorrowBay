/* The page: the messages and the input. */

import {
  clearInput,
  fitInput,
  input,
  isPending,
  removeNotice,
  setPending,
  show,
  turns,
} from "./conversation.js";
import "./demo.js";
import { element } from "./dom.js";
import {
  alertBlock,
  answerTurn,
  availabilityTurn,
  bookingsTurn,
  memberTurn,
  textTurn,
  waitingTurn,
} from "./draw.js";
import { postAction } from "./requests.js";
import { closeReviewByMessage, openReview } from "./reviews.js";
import {
  changeIsDone,
  currentSession,
  endSession,
  hideStart,
  isChanging,
} from "./session.js";

const NO_ANSWER = "BorrowBay did not answer. Check your bookings, then send the message again.";
const CHAT_ENDED = "This chat ended, because BorrowBay restarted or the demo was reset.";
const STILL_WORKING =
  "BorrowBay is still working on an earlier message. This message was not handled.";

const composer = document.querySelector(".composer");

/* Messages */

function failedTurn({ title, text }, session, turnId) {
  const onRetry = (event) => runAgain(event, "retry", {});
  return element("li", {}, alertBlock(title, text, `turn-${turnId}`, onRetry));
}

const drawReply = {
  answer: answerTurn,
  availability: availabilityTurn,
  bookings: bookingsTurn,
  text: textTurn,
  review: openReview,
  error: failedTurn,
};

function drawResult({ session, turn_id, reply }) {
  const turn = drawReply[reply.kind](reply, session, turn_id);
  turn.dataset.kind = reply.kind;
  turn.dataset.turnId = turn_id;
  return turn;
}

/* No answer, or one that cannot be drawn. */
function noAnswerTurn() {
  const block = alertBlock("No answer", NO_ANSWER, `alert-${crypto.randomUUID()}`);
  return element("li", {}, block);
}

/* The answer to an earlier message was lost, and the server still works on it. */
function notHandledTurn(action, fields) {
  const id = `alert-${crypto.randomUUID()}`;
  const onRetry = (event) => runAgain(event, action, fields);
  const block = alertBlock("No answer", STILL_WORKING, id, onRetry);
  return element("li", {}, block);
}

function resultTurn(result) {
  try {
    return drawResult(result);
  } catch (error) {
    console.error("No reply can be drawn", error);
    return noAnswerTurn();
  }
}

async function runTurn(waitingLine, action, fields) {
  setPending(true);
  const waiting = waitingTurn(waitingLine);
  show(waiting);
  const session = await currentSession().catch(() => null);
  const result = session && (await postAction(session, action, fields));
  await changeIsDone();
  if (!waiting.isConnected) return; // the conversation of this turn was cleared
  waiting.remove();
  const kind = result?.reply?.kind;
  const isDiscarded = kind === "discarded";
  // Without a member, the session went on without this turn: another page made a Reset.
  if (kind === "session_ended" || (isDiscarded && result.session?.member_id === null)) {
    endSession(result.reply.text ?? CHAT_ENDED);
  } else if (kind === "turn_active") {
    show(notHandledTurn(action, fields));
  } else if (!isDiscarded) {
    show(resultTurn(result));
  }
  setPending(false);
}

/* Only the last failed message can have a Retry. A review takes its own alert away. */
function removeRetry() {
  turns.querySelector(".is-alert button")?.remove();
}

function sendMessage() {
  const text = input.value;
  if (isPending() || isChanging() || !text.trim()) return;
  clearInput();
  removeNotice();
  hideStart();
  closeReviewByMessage();
  removeRetry();
  show(memberTurn(text));
  runTurn("Working on your request", "messages", { text });
}

function runAgain(event, action, fields) {
  if (isPending() || isChanging()) return;
  event.currentTarget.closest("li").remove();
  input.focus();
  runTurn("Trying again", action, fields);
}

/* Input */

composer.addEventListener("submit", (event) => {
  event.preventDefault();
  sendMessage();
  input.focus();
});

input.addEventListener("input", fitInput);
input.addEventListener("keydown", (event) => {
  if (event.key !== "Enter" || event.shiftKey || event.isComposing) return;
  event.preventDefault();
  composer.requestSubmit();
});

new ResizeObserver(() => {
  const height = `${composer.offsetHeight}px`;
  document.documentElement.style.setProperty("--composer-height", height);
}).observe(composer);

currentSession().catch(() => {});
