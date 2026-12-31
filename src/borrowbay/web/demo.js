/* The controls of the demo operator: the member selector and the Reset dialog. */

import { input, showNotice } from "./conversation.js";
import { element } from "./dom.js";
import { NO_ANSWER_TO_CHANGE } from "./requests.js";
import { changeIsDone, changeSession, isChanging, showMember } from "./session.js";

const NOT_SWITCHED = "BorrowBay did not answer. Select the member again.";

const memberSelect = document.querySelector("#member");
const openButton = document.querySelector(".reset");
const dialog = document.querySelector(".dialog");
const [keepButton, resetButton] = dialog.querySelectorAll("button");

/* Member */

memberSelect.addEventListener("change", async () => {
  const member_id = memberSelect.value;
  showMember(); // the new name comes together with the empty conversation
  if (isChanging()) return;
  if (!(await changeSession("member", { member_id }))) showNotice(NOT_SWITCHED);
});

/* Reset */

let isConfirmed = false; // a Reset that waits for the answer to a switch
let isResetting = false;

function showFailure(text) {
  dialog.querySelector('[role="alert"]')?.remove();
  resetButton.textContent = text ? "Retry" : "Reset";
  if (!text) return;
  const alert = element("p", { className: "review is-alert" }, text);
  alert.setAttribute("role", "alert");
  dialog.querySelector(".actions").before(alert);
}

function keepBookings() {
  if (!isResetting) dialog.close(); // else it is too late to keep them
}

/* A Reset waits for the answer to a switch. Until then Keep bookings withdraws it. */
async function confirmReset() {
  if (isResetting) return;
  isConfirmed = true;
  await changeIsDone();
  if (!isConfirmed || !dialog.open) return;
  isConfirmed = false;
  isResetting = true;
  await reset();
  isResetting = false;
}

async function reset() {
  const reply = await changeSession("reset", {});
  if (reply?.kind === "demo_reset") {
    dialog.close();
    input.focus({ preventScroll: true }); // the notice stays in view
    return;
  }
  showFailure(reply?.kind === "error" ? reply.text : NO_ANSWER_TO_CHANGE);
  if (!dialog.open) dialog.showModal(); // a browser can close it without a question
  resetButton.focus();
  resetButton.scrollIntoView({ block: "nearest" }); // the alert moved it down
}

openButton.addEventListener("click", () => {
  isConfirmed = false;
  showFailure(null);
  dialog.showModal();
});
keepButton.addEventListener("click", keepBookings);
resetButton.addEventListener("click", confirmReset);
dialog.addEventListener("cancel", (event) => {
  event.preventDefault();
  keepBookings();
});
