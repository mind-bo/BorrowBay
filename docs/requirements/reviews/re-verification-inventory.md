# Re-verification inventory

The second auditor wrote this list from the original sources only. The auditor had opened no file in `docs/requirements` at that time.
The last section, "Notes after comparison", was added later.

Source short names:

- PRD: `docs/prd/BorrowBay-Functional-Baseline-PRD.docx`. The name after the short name is the heading.
- DM: `docs/prd/BorrowBay-Domain-Model.docx`.
- ID: `docs/arch/00-implementation-decisions.md`.
- D01 to D10: `docs/arch/source/NN-*.json`.
- SCR: `docs/ui-ux/SCREENS.md`. DES: `docs/ui-ux/DESIGN.md`. PROD: `docs/ui-ux/PRODUCT.md`. S01 to S13c: `docs/ui-ux/screens`.

## 1. Actors

| ID | Actor | Source |
|---|---|---|
| V-A1 | Lab member. Maya and Leo are fictional, with no real sign-in. | PRD "Release scope and acceptance" |
| V-A2 | Demo operator | PROD "Operating Context" |
| V-A3 | Hosted LLM. It proposes and composes. It never saves. | PRD "Simplified product architecture"; ID 4; D07 |

## 2. Rules that matter most or are easy to misstate

| ID | Rule | Source | Why it is easy to misstate |
|---|---|---|---|
| V-01 | ID has priority over the PRD on a point where they differ. | ID introduction | The PRD permits reuse of the pending action. ID 3 does not. |
| V-02 | A slot is 60 minutes, on the hour, start 08:00 to 17:00, tomorrow, America/New_York. | ID 1 | 17:00 is a valid start. 18:00 is not. |
| V-03 | A missing date or duration uses tomorrow and one hour. The application does not ask. | ID 5; SCR defaults | The PRD says that the application asks for missing details. |
| V-04 | A missing instrument or time comes from the context if the reference is clear. If not, the application asks. | ID 5 | It applies to availability and reserve requests. |
| V-05 | An explicit other date or duration gets a refusal. The refusal says that only one-hour slots for tomorrow are available. | PRD "No match or conflict"; S11 | |
| V-06 | At most one active booking exists for an instrument and start time. | DM "Uniqueness"; ID 2 | The unique index is on active rows only. |
| V-07 | The recheck and the write are one transaction. | ID 2; D01; D02 | |
| V-08 | A cancelled booking keeps its ID. A later booking of the slot gets a new ID. | DM "Uniqueness"; ID 2; U15 | |
| V-09 | The application checks before the review and again at Confirm. | PRD "Checks before review and at confirmation"; DM "What changes the schedule" | |
| V-10 | A review does not hold the slot and does not expire. | DM lifecycle; ID 3 | |
| V-11 | Confirm and Back carry the review ID. They do not call the LLM. They work when the LLM is not available. | ID 3; D03 | |
| V-12 | Each new message closes an open review. A typed "confirm" saves nothing. | ID 3 | It also applies when the LLM call for that message fails. |
| V-13 | After a new message, the last instrument, date and slot stay as context. | ID 3 | A member switch and Reset clear them. |
| V-14 | A second Confirm shows the same result. It creates no second booking. | PRD "Reserve"; ID 3; U8; S07b | It applies to a cancellation also ("the last confirmed action"). |
| V-15 | A member switch or Reset clears the result of the last confirmed action. | ID 3 | After this, a repeated Confirm has no effect. |
| V-16 | Only an active booking of the selected member can be cancelled. Only that ID changes. | PRD "Cancel"; ID 2 | |
| V-17 | Two or more matches for a cancellation: ask which one, open no review, wait. | PRD "Clarification"; ID 5 | The answer continues the same request. |
| V-18 | An already cancelled booking of the member gets "Already cancelled." before a review. | S10; DES "Refusal Answer"; U10 | A lookup of the same ID has a different answer (V-20). |
| V-19 | The list shows active bookings of the selected member only: ID, instrument, date, start, end, status. | PRD "Schedule answers"; ID 4 | |
| V-20 | A lookup by ID has the same member filter and reads active bookings only. | PRD "Schedule answers"; ID 4 `LIST_BOOKINGS` | A cancelled own booking is not in the result. |
| V-21 | An ID of a different member gets the same answer as an ID that does not exist. | SCR defaults; S08 | It must apply to a cancel request also, or the answer shows that the booking exists. |
| V-22 | An occupied slot shows no data about the other member. | PRD "Schedule answers"; DM "Member view"; U6 | |
| V-23 | A slot of the member's own booking shows "Occupied by your booking" and the ID. | SCR defaults; S06 | |
| V-24 | Each availability request reads the schedule again. | PRD "Schedule answers"; DM "Availability" | |
| V-25 | Search uses P1, P2, P3 and M1 only. N1 is excluded. | PRD "Lab documents"; DM table; ID 5 | |
| V-26 | An answer has up to two citations. Each has the source type, ID and passage. | PRD "Lab documents" | |
| V-27 | No approved passage answers: "I couldn't find that in the lab documents." There is no source line. | PRD "Lab documents"; ID 4; DES "Not-found Answer" | |
| V-28 | The LLM composes a rule answer in a second call, from the passages only. The application adds the citations. | ID 4; D03 | Either call can fail. |
| V-29 | The LLM returns one of five operations or names the missing details. | ID 4; D07 | |
| V-30 | The application adds the member ID and ignores a member ID from the LLM. It checks each input. | ID 4 | |
| V-31 | Timeout, not available and an invalid reply: error, unchanged schedule, retry. | ID 5; U14; S13, S13b | |
| V-32 | A member switch clears the last instrument, date, slot, pending action and conversation. | PRD "Member selector"; SCR defaults | |
| V-33 | Reset restores B101, B102 and B201, removes all other bookings and clears the session. It has a confirmation dialog. | ID 5; SCR defaults; S12c | |
| V-34 | The start screen after first load and Reset shows Maya as the default member. | SCR item 2 | |
| V-35 | The log has one entry per turn. A turn is one member message, one Confirm or one Back. | ID 5 | A member switch and Reset are not turns. |
| V-36 | A turn that ends in an LLM failure gets a log entry. | ID 5 | |
| V-37 | A log entry has the request ID, source IDs, proposed operation, decision and affected record IDs. | PRD "Records"; DM table | |
| V-38 | The log export is JSON. No screen has a control for it. | ID 5; SCR "Content that the sources do not give" | |
| V-39 | Send is disabled while a reply is pending. The member can type. | SCR defaults; S03 | |
| V-40 | A closed review stays as a record with no buttons and with the reason. | SCR defaults; S07c, S09c, S12 | |
| V-41 | A refusal before a review is a plain answer. A conflict at Confirm is an alert block with no button. | SCR defaults; DES "Blocks" | |
| V-42 | WCAG 2.2 AA, 200% text size, reflow at 320 px, focus order, `showModal()`, reduced motion. | PROD; SCR; DES | |
| V-43 | Input grows to 8 lines, then it scrolls. | SCR defaults | |
| V-44 | P1 and M1 text is fixed and fictional. | ID 6 | |
| V-45 | P2 permits two hours for an oscilloscope. The application offers one hour only. | PRD "Lab documents"; DM "Slot" | |
| V-46 | Release evidence: U1 to U6, one member journey without Reset, recording, diagram, separate model and schedule errors. | PRD "Release checklist" | These are release obligations, not product functions. |
| V-47 | Freeze prompts, documents, clock, configuration and starting records. Record the API provider and model ID. | PRD "Replay" | |
| V-48 | Exclusions: approvals, live calendars, payments, maintenance, uploads, cloud hosting, on-device inference, MCP, more agents. | PRD "Excluded" | |
| V-49 | No latency target exists. | D10 card | A backlog must not invent one. |

## 3. Lifecycle

| ID | Transition | Source |
|---|---|---|
| V-L1 | Free, to reserve review, to Active | D05; DM figure 2 |
| V-L2 | Reserve review, to not reserved: Back, conflict, switch, Reset, new message | D05; ID 3 |
| V-L3 | Active, to cancel review, to Cancelled (final) | D05 |
| V-L4 | Cancel review, back to Active: Back, switch, new message | D05; ID 3 |

## 4. Source conflicts and gaps that I found before the comparison

| ID | Conflict or gap | Location |
|---|---|---|
| V-C1 | D07 `BookingService.list` has no booking ID parameter. ID 4 gives `LIST_BOOKINGS` an optional booking ID. | D07; ID 4 |
| V-C2 | DM says that an invalid time "leaves bookings unchanged". It does not separate this case from a refusal before a review. No conflict in effect. | DM "What changes the schedule" |
| V-C3 | The sources do not say if Retry is a new turn for the log. | ID 5 |
| V-C4 | The sources do not say which text goes to the LLM in Retry, or how many retries are permitted. | S13, S13c |
| V-C5 | The answer to a cancel request for the booking of a different member is not in the sources. | S10; SCR defaults |
| V-C6 | The PRD says "Search the four approved sources by keyword". A follow-up question with "it" has no instrument name. The rule for this case is not given. | PRD; S12 "Where do I collect it?" |
| V-C7 | The surface brief gives vermilion `#e0401c`. DES gives `#b8300f`. | `.impeccable/surfaces/01-reservation-review-html.md`; DES |

## 5. Notes after comparison

I wrote this section after I read the backlog, `reference-inventory.md` and the first report.

- `reference-inventory.md` has 147 items. I found no item with an incorrect source statement.
- Each item in section 2 and section 3 of this file has an equivalent item in that inventory. Thus I use its 147 items for the coverage count.
- V-C1 and V-C7 are now in the table of source points in `open-questions.md`.
- V-C3 has an owner decision (Q-22). V-C4 has owner decisions for the message text and the number of retries (Q-22, BR-32, BR-34).
- V-C5 has an owner decision (Q-18, BR-30).
- V-C6 has a criterion (AC-015-05). The LLM puts the instrument in the question for the document search.
- V-C2 has no effect on the backlog.
