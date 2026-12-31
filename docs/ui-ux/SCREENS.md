# BorrowBay screen checklist

BorrowBay is a desktop web application with one chat pane. Each item below is one mockup of that pane. The order is by design priority: item 1 contains the components that the other items use again.

## Screens

[catalog.html](catalog.html) shows all screens in one file. The source files are in `screens/`. After you change a screen or this file, run `python docs/ui-ux/screens/build-catalog.py`. `mockup.js` has the behavior that the mockups need: focus above the input area, input growth, the Enter key and the Reset dialog.

- [x] **1. Reservation review.** Member selector, Reset, a cited answer, a free-slot answer, the reserve review card and the message input. (PRD example screen, U4) File: [01-reservation-review.html](screens/01-reservation-review.html).
- [x] **2. Start.** Empty conversation on first load and after Reset. Default member: Maya. File: [02-start.html](screens/02-start.html).
- [x] **3. Waiting.** The member's message is sent and the reply is not yet there. File: [03-waiting.html](screens/03-waiting.html).
- [x] **4. Citations.** One source expanded. Two sources on one answer. Four sources from the library with type, title, section and version. (P1, P2, P3, M1, library) Files: [04-citations](screens/04-citations.html), [04b-library-citations](screens/04b-library-citations.html).
- [x] **5. Rule answers.** Cancellation terms, oscilloscope time limit, camera accessories, no approved answer. An instrument rule before a general rule, an answer with a removed statement, an answer to one part only. (U1, U13) Files: [05-rule-answers](screens/05-rule-answers.html), [05b-checked-answer](screens/05b-checked-answer.html).
- [x] **6. Availability.** Free, occupied by another member, occupied by own booking, missing details. (U6) Files: [06-availability](screens/06-availability.html), [06b-missing-details](screens/06b-missing-details.html).
- [x] **7. Reservation result.** Saved booking ID, second Confirm with the same ID, Back, an action on a closed review. (U5, U7, U8) Files: [07-saved](screens/07-saved.html), [07b-confirm-again](screens/07b-confirm-again.html), [07c-back](screens/07c-back.html), [07d-already-closed](screens/07d-already-closed.html).
- [x] **8. My bookings.** List, lookup by ID, no match, no active booking. (U2) Files: [08-my-bookings](screens/08-my-bookings.html), [08b-no-bookings](screens/08b-no-bookings.html).
- [x] **9. Cancellation.** "Which one, 10:00 or 15:00?", the same question for different instruments, cancel review card, cancelled, Back. (U3) Files: [09-cancel-review](screens/09-cancel-review.html), [09b-cancelled](screens/09b-cancelled.html), [09c-cancel-back](screens/09c-cancel-back.html), [09d-which-instrument](screens/09d-which-instrument.html).
- [x] **10. Conflicts.** Slot taken before the review, slot taken at Confirm, booking no longer active, booking again after a cancellation, no active booking to cancel. (U9, U10, U15) Files: [10-occupied](screens/10-occupied.html), [10b-taken-at-confirm](screens/10b-taken-at-confirm.html), [10c-no-longer-active](screens/10c-no-longer-active.html), [10d-rebooked](screens/10d-rebooked.html), [10e-no-active-match](screens/10e-no-active-match.html).
- [x] **11. Refusals.** 10:30, a start outside 08:00 to 17:00, another day, two hours, an availability question outside the rules, two reasons, a request that is not run. (U12) Files: [11-refusals](screens/11-refusals.html), [11b-slot-rules](screens/11b-slot-rules.html), [11c-not-run](screens/11c-not-run.html).
- [x] **12. Context changes.** Review closed by a new message, member switch during a review, Reset, chat ended after a restart. (U11) Files: [12-replaced-review](screens/12-replaced-review.html), [12b-member-switch](screens/12b-member-switch.html), [12c-reset-confirm](screens/12c-reset-confirm.html), [12d-after-reset](screens/12d-after-reset.html), [12e-chat-ended](screens/12e-chat-ended.html).
- [x] **13. Model failure.** Timeout, unavailable, invalid reply, retry. (U14) Files: [13-model-unavailable](screens/13-model-unavailable.html), [13b-invalid-reply](screens/13b-invalid-reply.html), [13c-retrying](screens/13c-retrying.html).
- [x] **14. Storage and connection failure.** The schedule cannot be read, Confirm or Reset cannot be saved, no answer from the local application. Files: [14-read-failure](screens/14-read-failure.html), [14b-save-failure](screens/14b-save-failure.html), [14c-reset-failure](screens/14c-reset-failure.html), [14d-no-answer-message](screens/14d-no-answer-message.html), [14e-no-answer-confirm](screens/14e-no-answer-confirm.html), [14f-no-answer-reset](screens/14f-no-answer-reset.html).
- [x] **15. Answer evidence.** How an answer was found: closed below the fixed sentence, open below an answer with a removed statement, open with a fallback. Files: [15-answer-evidence](screens/15-answer-evidence.html), [15b-answer-evidence-fallback](screens/15b-answer-evidence-fallback.html).

The design target is a desktop window. Each screen must also work at 200% text size and reflow at a width of 320 px, because WCAG 2.2 AA requires this for browser zoom.

## Design defaults for points that the sources leave open

The behavior in this table and on the screens is approved (2026-12-24). The fixes R-01 to R-38 and the screens for them were added on 2026-12-27. The RAG extension was approved on the same day (Q-91). Its screens are 4b, 5b, 15 and 15b, and their layout is a working choice. If `docs/contract.md`, C-12, has a text for a case, the application and the screens use it. A text with † must be exact. The other wording on the screens is sample text.

Change a line here to change the design.

| Point | Default |
|---|---|
| Conversation on a member switch | Clear it. Otherwise the next member can read the bookings of the previous member. |
| A review that can no longer be confirmed | Keep it in the conversation as a record. Remove its buttons and state the reason. |
| Reset | Ask the user to confirm it before the application removes bookings. |
| Instrument names | Show the name and the ID together. |
| List of instruments | All 12, one on each line, in the order of the data. On the start screen, and below the question or sentence when the instrument is missing or unknown. |
| Citation | The closed line shows the document ID, title and section. The open passage also shows type and version. Four or fewer. |
| Answer evidence | Closed at first, below the citations. The fixed sentence has it too. No other reply has it. It goes away with the conversation. |
| Removed statement | Show only the number, in the evidence. The answer ends with "I couldn’t confirm the rest in the lab documents." |
| Fallback of the search | Name it in the evidence in plain words. The answer has no warning. |
| Availability answer | Start with the state: "Free.", "Occupied." or "Occupied by your booking B102." |
| Availability or reserve request without a date or duration | Use tomorrow and one hour. The answer and the review show the date. Ask only for a missing instrument or time. |
| Send while a reply is pending | Disabled. The member can continue to type. |
| Block color | Yellow: not confirmed. Blue: booked. White: a closed record. Red: a conflict at Confirm, a model failure, a storage failure or no answer. |
| Refusal before a review opens | A plain answer. No block. A request outside the booking rules starts with "Not booked." A request for a taken slot starts with "Occupied." |
| A second Confirm | The saved block has no buttons. A second press that arrives before the block changes shows "Already booked." with the same ID. The page does not disable Confirm and Back after the first press. A second Confirm of a cancellation shows the same record, without "The slot is free again." if the slot is occupied or cannot be read. |
| Confirm or Back on a closed review | The record stays and adds "This review is closed. This action changed nothing." |
| Lookup of an ID that is not the member's own | The same answer as for an ID that does not exist. |
| Model failure | State that the bookings did not change. Give a Retry button. |
| The schedule cannot be read | A red block in the reply position, with Retry of the same message. |
| Confirm cannot save | The yellow review stays with Back and Confirm. A red block follows it, with Retry of the same Confirm. |
| Reset cannot save | The dialog stays open with the error. The buttons are Keep bookings and Retry. |
| No answer from the local application | A red block made by the page. After Confirm or Reset, Retry sends the same request. After a message there is no Retry, because the message can be complete already. |
| Number of Retry buttons | One in the conversation at most. A new message, or the end of the review that it belongs to, removes it. The dialog has its own. |
| Page reload and restart | A reload starts a new chat with Maya. After a restart, the next message starts a new chat with a notice. The bookings stay. |
| Long message in the input | The input grows to 8 lines, then it scrolls. The limit is 2,000 characters. Blank text is not sent. |
| Keyboard in the input | Enter sends. Shift+Enter adds a line. Enter during IME composition does not send. |

## Requirements for the build

- Open the Reset dialog with `showModal()`. The focus starts on Keep bookings. Escape does the same as Keep bookings. The focus then returns to Reset. After a failed Reset, the focus stays on the button that is now Retry.
- Set `--composer-height` from the measured input area with a `ResizeObserver`. Without it, the input area hides the focused button (WCAG 2.4.11). Test Shift+Tab to Confirm with 1, 3 and 8 lines.
- Move the focus as follows. After Send: it stays in the input. After Confirm or Back: the heading of the new block. After Retry and a confirmed Reset: the input. After a member switch: it stays on the selector.
- Test the focus states and the focus order.
- Use native `details` and `summary` for a citation and for the evidence. The keyboard and the open or closed state then work without a script.
- Each rule answer has the evidence line from milestone A5. Screens 1, 3, 4, 4b, 5, 5b and 12 show answers without it, as they are before A5. Screen 15 shows its place.
- Make the lists of instruments from the data. Do not write the names or the number into the page.
- Give each element a different ID, made from the turn ID or the review ID. The mockups use `turn-1-title` and `turn-1-note`.
- Refer from the heading of a red block to its explanation with `aria-describedby`.
- Keep one `role="log"` and add whole turns to it. Keep one empty `role="status"` element for the notices.
- Set the height of the input with a script where the browser has no `field-sizing`.
- Copy `fonts/OFL.txt` with the font files.
- Test acceptance case U8 with a second press before the block changes, or with a repeated request for the same review. The saved block has no buttons.

## Content that the sources do not give

The approved decisions and `docs/contract.md` now give some of these points: the text of P2 and P3 (`business-rules.md`), the clock date and the booking ID format (C-09), and the texts in C-12.

- The wording of the start screen, the waiting state and an own-booking answer.
- Wording for the success states, the closed records, the refusals, the Reset dialog, the member switch and most error states.
- The library documents do not exist yet (milestone A1 writes them). On screens 4b, 5b, 15 and 15b, all text, titles, sections, versions, passage IDs, places, scores and times of library documents are samples. They are not lab rules. Do not copy them into the library, a prompt or a test. The text of P1, P2, P3 and M1 is the approved text.
- The words of the evidence, except its title. The sample texts for a fallback are: "Search by meaning was not available. BorrowBay searched by words only." (`no_vectors`), "The final ranking was not available. The passages are in the order of the search." (`no_reranking`; if some of the shown passages still have a score, because only one of several searches had no ranking: "The final ranking was not available for each search. Some passages are in the order of the search.") and "The question was not split into parts. BorrowBay searched with the whole question." (`no_plan`, not on a screen).
- The mockups use `B103` and `B104` as sample IDs. In the application, the first new ID after a Reset is `B202` (C-09).
- A control to export the request log. The mockups do not include one.
