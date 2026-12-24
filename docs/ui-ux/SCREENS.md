# BorrowBay screen checklist

BorrowBay is a desktop web application with one chat pane. Each item below is one mockup of that pane. The order is by design priority: item 1 contains the components that the other items use again.

## Screens

[catalog.html](catalog.html) shows all screens in one file. The source files are in `screens/`. After you change a screen or this file, run `python docs/ui-ux/screens/build-catalog.py`.

- [x] **1. Reservation review.** Member selector, Reset, a cited answer, a free-slot answer, the reserve review card and the message input. (PRD example screen, U4) File: [01-reservation-review.html](screens/01-reservation-review.html).
- [x] **2. Start.** Empty conversation on first load and after Reset. Default member: Maya. File: [02-start.html](screens/02-start.html).
- [x] **3. Waiting.** The member's message is sent and the reply is not yet there. File: [03-waiting.html](screens/03-waiting.html).
- [x] **4. Citations.** One source expanded. Two sources on one answer. (P1, P2, P3, M1) File: [04-citations.html](screens/04-citations.html).
- [x] **5. Rule answers.** Cancellation terms, oscilloscope time limit, camera accessories, no approved answer. (U1, U13) File: [05-rule-answers.html](screens/05-rule-answers.html).
- [x] **6. Availability.** Free, occupied by another member, occupied by own booking, missing detail. (U6) File: [06-availability.html](screens/06-availability.html).
- [x] **7. Reservation result.** Saved booking ID, second Confirm with the same ID, Back. (U5, U7, U8) Files: [07-saved](screens/07-saved.html), [07b-confirm-again](screens/07b-confirm-again.html), [07c-back](screens/07c-back.html).
- [x] **8. My bookings.** List, lookup by ID, no match. (U2) Files: [08-my-bookings](screens/08-my-bookings.html).
- [x] **9. Cancellation.** "Which one, 10:00 or 15:00?", cancel review card, cancelled, Back. (U3) Files: [09-cancel-review](screens/09-cancel-review.html), [09b-cancelled](screens/09b-cancelled.html), [09c-cancel-back](screens/09c-cancel-back.html).
- [x] **10. Conflicts.** Slot taken before the review, slot taken at Confirm, booking no longer active, booking again after a cancellation. (U9, U10, U15) Files: [10-occupied](screens/10-occupied.html), [10b-taken-at-confirm](screens/10b-taken-at-confirm.html), [10c-no-longer-active](screens/10c-no-longer-active.html), [10d-rebooked](screens/10d-rebooked.html).
- [x] **11. Refusals.** 10:30, a start outside 08:00 to 17:00, another day, two hours. (U12) Files: [11-refusals](screens/11-refusals.html).
- [x] **12. Context changes.** Review replaced by a new request, member switch during a review, Reset. (U11) Files: [12-replaced-review](screens/12-replaced-review.html), [12b-member-switch](screens/12b-member-switch.html), [12c-reset-confirm](screens/12c-reset-confirm.html), [12d-after-reset](screens/12d-after-reset.html).
- [x] **13. Model failure.** Timeout, unavailable, invalid reply, retry. (U14) Files: [13-model-unavailable](screens/13-model-unavailable.html), [13b-invalid-reply](screens/13b-invalid-reply.html), [13c-retrying](screens/13c-retrying.html).

The design target is a desktop window. Each screen must also work at 200% text size and reflow at a width of 320 px, because WCAG 2.2 AA requires this for browser zoom.

## Design defaults for points that the sources leave open

The behavior in this table and on the screens is approved (2026-12-24). The wording on the screens is sample text, except the sentences that the PRD quotes.

Change a line here to change the design.

| Point | Default |
|---|---|
| Conversation on a member switch | Clear it. Otherwise the next member can read the bookings of the previous member. |
| A review that can no longer be confirmed | Keep it in the conversation as a record. Remove its buttons and state the reason. |
| Reset | Ask the user to confirm it before the application removes bookings. |
| Instrument names | Show the name and the ID together. |
| Availability answer | Start with the state: "Free.", "Occupied." or "Occupied by your booking B102." |
| Availability or reserve request without a date or duration | Use tomorrow and one hour. The answer and the review show the date. Ask only for a missing instrument or time. |
| Send while a reply is pending | Disabled. The member can continue to type. |
| Block color | Yellow: not confirmed. Blue: booked. White: a closed record. Red: a conflict at Confirm or a model failure. |
| Refusal before a review opens | A plain answer. No block. A request outside the booking rules starts with "Not booked." A request for a taken slot starts with "Occupied." |
| A second Confirm | The saved block has no buttons. A second press that arrives before the block changes shows "Already booked." with the same ID. |
| Lookup of an ID that is not the member's own | The same answer as for an ID that does not exist. |
| Model failure | State that the bookings did not change. Give a Retry button. |
| Long message in the input | The input grows to 8 lines, then it scrolls. |

## Requirements for the build

- Open the Reset dialog with `showModal()`. The mockup uses a static open dialog, which does not keep the focus inside.
- Test the focus states and the focus order. The mockups do not show them.
- Test Shift+Tab from a full 8-line input back to Confirm. The input area can hide the focused button (WCAG 2.4.11).
- Test acceptance case U8 with a second press before the block changes, or with a repeated request for the same review. The saved block has no buttons.

## Content that the sources do not give

- Passage text for P2 and P3.
- The wording of the start screen, the waiting state, an own-booking answer and the question for a missing time.
- Wording for the success states, the closed records, the refusals, the Reset dialog, the member switch and most error states.
- The demo clock date and the format of a new booking ID. The mockups use January 15 and `B103` as sample values.
- A control to export the request log. The mockups do not include one.
