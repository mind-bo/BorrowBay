/* The review of a reservation or a cancellation and what becomes of it: one block in the
   conversation, and the alert that can follow it.

   Replies can arrive in any order. So a reply only changes two things, and the block and
   the alert are drawn again from them:
   - `#end`: how the review ended. What the server did replaces what the page assumed.
   - `#failure`: what the alert says. A lost answer to a Confirm stays until the server
     says what it did. */

import { input, show } from "./conversation.js";
import { element, splitLead } from "./dom.js";
import {
  alertBlock,
  bookedBlock,
  cancelledBlock,
  closedBlock,
  followUp,
  reviewBlock,
  waitingTurn,
} from "./draw.js";
import { NO_ANSWER_TO_CHANGE, postAction } from "./requests.js";

const NO_ANSWER = {
  confirm: NO_ANSWER_TO_CHANGE,
  back: "BorrowBay did not answer. Check your bookings, then send the message again.",
};
/* The end of a review at Send. The other ends are replies of the server. */
const BY_MESSAGE = { reason: "message" };
const ENDS = ["saved", "cancelled", "conflict", "review_closed"];

let latest = null;

export function openReview(reply, session) {
  latest = new Review(reply, session);
  return latest.turn;
}

export function closeReviewByMessage() {
  latest?.closeByMessage();
}

/* A cancelled booking stays cancelled, and an answer without "The slot is free again." is
   never wrong. So no other answer to a Confirm replaces it. */
function isFinal(end) {
  return end?.booking?.status === "Cancelled" && !end.slot_free_again;
}

class Review {
  #reply;
  #session;
  #end = null;
  #laterSentence = ""; // of a Confirm or Back after the end
  #failure = null;
  #confirmsOnTheWay = 0;
  #isMessageSent = false;
  #retryTurn = null; // the waiting line of a Retry
  #alert = null; // the failure on the page, and its turn

  constructor(reply, session) {
    this.#reply = reply;
    this.#session = session;
    this.turn = element("li");
    this.#draw();
  }

  closeByMessage() {
    this.#isMessageSent = true;
    this.#end ??= BY_MESSAGE;
    this.#draw();
  }

  /* The server said what it did, so no other answer can change the end. */
  #isDecided() {
    return this.#end !== null && !["message", "not_open"].includes(this.#end.reason);
  }

  #mayBeSaved() {
    return !this.#isDecided() && (this.#confirmsOnTheWay > 0 || this.#isAnswerLost());
  }

  #isAnswerLost() {
    return this.#failure?.isLost === true;
  }

  /* Requests */

  async #confirm() {
    this.#confirmsOnTheWay += 1;
    const result = await this.#post("confirm");
    this.#confirmsOnTheWay -= 1;
    return result;
  }

  async #retry() {
    input.focus();
    this.#retryTurn = waitingTurn("Trying again");
    show(this.#retryTurn);
    this.#drawAlert();
    const result = await this.#confirm();
    this.#retryTurn.remove();
    this.#retryTurn = null;
    this.#take(result, "confirm");
  }

  #post(action) {
    const fields = { pending_action_id: this.#reply.pending_action_id };
    return postAction(this.#session, action, fields);
  }

  /* Replies */

  #take(answer, action) {
    if (!this.turn.isConnected) return; // the conversation was cleared
    const result = this.#canUse(answer?.reply) ? answer : null;
    const canMoveFocus = this.#isFocusHereOrNowhere();
    const isFailure = !result || result.reply.kind === "error";
    if (isFailure) this.#takeFailure(result, action);
    else this.#takeAnswer(result);
    this.#draw();
    const target = (isFailure && this.#alert?.turn) || this.turn;
    if (canMoveFocus) target.querySelector("h2").focus();
  }

  /* An answer that cannot be drawn says nothing, so it counts as no answer. */
  #canUse(reply) {
    if (reply?.kind === "error") return true;
    if (!ENDS.includes(reply?.kind)) return false;
    try {
      this.#block(reply);
      return true;
    } catch (error) {
      console.error("The answer cannot be drawn", error);
      return false;
    }
  }

  /* The member did not go on to the input or to a newer review. */
  #isFocusHereOrNowhere() {
    const { activeElement, body } = document;
    const places = [this.turn, this.#alert?.turn];
    return activeElement === body || places.some((place) => place?.contains(activeElement));
  }

  #takeAnswer({ reply, turn_id }) {
    if (reply.reason === "not_open") {
      this.#end ??= reply;
      this.#laterSentence = reply.text;
      if (!this.#isAnswerLost()) this.#failure = null;
      return;
    }
    this.#failure = null;
    if (isFinal(this.#end)) return;
    this.#end = reply;
    this.turn.dataset.turnId = turn_id;
    if (!reply.repeated) return;
    // A repeated cancellation is the same block again, without a sentence.
    this.#laterSentence = reply.kind === "saved" ? splitLead(reply.text)[1].trim() : "";
  }

  #takeFailure(result, action) {
    const isUnread = result?.reply.review_open === false; // saved, but not read again
    if (this.#isDecided()) {
      if (isUnread) this.#failure = this.#failureOf(result, action);
      return;
    }
    // The text of a read failure says that nothing changed. Without the first answer, that
    // can be false, so the answer counts as lost.
    const isLost = isUnread || (action === "confirm" && !result);
    if (isLost) this.#failure = { ...this.#failureOf(null, action), isLost };
    else if (!this.#end && !this.#isAnswerLost()) {
      this.#failure = this.#failureOf(result, action);
    }
  }

  #failureOf(result, action) {
    return {
      title: result?.reply.title ?? "No answer",
      text: result?.reply.text ?? NO_ANSWER[action],
      hasRetry: action === "confirm",
      data: result ? { kind: result.reply.kind, turnId: result.turn_id } : {},
    };
  }

  /* Drawing */

  #draw() {
    const section = this.#block(this.#end);
    section.dataset.reviewId = this.#reply.pending_action_id;
    section.dataset.open = String(this.#end === null);
    if (this.#end?.booking) section.dataset.bookingId = this.#end.booking.booking_id;
    if (this.#laterSentence) section.append(followUp(this.#asKnown(this.#laterSentence)));
    this.turn.dataset.kind = this.#end?.kind ?? "review";
    this.turn.replaceChildren(section);
    this.#drawAlert();
  }

  /* A new message, or a Retry that waits, takes the alert away. */
  #drawAlert() {
    const failure = this.#isMessageSent || this.#retryTurn ? null : this.#failure;
    if (failure === (this.#alert?.failure ?? null)) return;
    this.#alert?.turn.remove();
    this.#alert = failure && { failure, turn: this.#alertTurn(failure) };
    if (failure) show(this.#alert.turn);
  }

  #alertTurn({ title, text, hasRetry, data }) {
    const id = `alert-${crypto.randomUUID()}`;
    const onRetry = hasRetry ? () => this.#retry() : null;
    const turn = element("li", {}, alertBlock(title, text, id, onRetry));
    Object.assign(turn.dataset, data);
    return turn;
  }

  #block(end) {
    const { slot, closed_by_message_text } = this.#reply;
    const id = `review-${this.#reply.pending_action_id}`;
    if (end === null) {
      return reviewBlock(this.#reply, id, {
        onBack: async () => this.#take(await this.#post("back"), "back"),
        onConfirm: async () => this.#take(await this.#confirm(), "confirm"),
      });
    }
    if (end === BY_MESSAGE) {
      return closedBlock(slot, this.#asKnown(closed_by_message_text), id);
    }
    if (end.reason === "not_open") return closedBlock(slot, "", id);
    if (end.kind === "cancelled") return cancelledBlock(end, id);
    if (end.kind === "saved") {
      const isActive = end.booking.status === "Active";
      return isActive ? bookedBlock(end, id) : closedBlock(slot, end.text, id);
    }
    const [lead, rest] = splitLead(end.text);
    return end.kind === "conflict"
      ? alertBlock(lead.slice(0, -1), rest.trim(), id)
      : closedBlock(slot, rest, id);
  }

  /* The texts say that nothing changed. The page may not know that yet. */
  #asKnown(text) {
    return this.#mayBeSaved() ? `${splitLead(text)[0]} The change may be saved.` : text;
  }
}
