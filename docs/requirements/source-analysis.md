# Source analysis and epics

Status: supporting record of the backlog. The user approved the answers to Q-01 to Q-64 on 2026-12-24 and the fixes R-01 to R-38 on 2026-12-27. Q-65 to Q-90 write out the fixes. On 2026-12-27 the user also approved the full RAG extension (Q-91), and Q-92 to Q-102 write it out. The "Question" references in the tables name the decision for the item. The user approved the structure of EPIC-01 to EPIC-07 on 2026-12-24.

Read this file with [source-register.md](source-register.md), [business-rules.md](business-rules.md), [non-functional-requirements.md](non-functional-requirements.md) and [open-questions.md](open-questions.md).

## 1. Product summary

BorrowBay is a local chat application for shared lab equipment. A lab member checks a rule, checks a free hour and manages reservations in one conversation. The lab has 12 instruments and a library of 42 documents. The LLM proposes one operation per turn and composes rule answers from approved passages. The application checks each statement before it shows the answer. The schedule changes only after the member selects Confirm and the application checks the change again.

## 2. Actors

| Actor | Responsibility | Source |
|---|---|---|
| Lab member (Maya, Leo) | Asks questions, reviews a change, selects Confirm or Back | SRC-01, SRC-02 |
| Demo operator | Selects the demo member, resets the demo, collects the release evidence | SRC-08 names the role. SRC-01 gives the tasks but no actor |
| Hosted LLM (external system) | Proposes one operation or names the missing details. Plans the searches, composes rule answers and checks their statements | SRC-01, SRC-03 §4, Q-97 |
| Hosted embedding and reranking (external system) | Give the vector of a search text and the order of the candidate passages | Q-95, Q-96 |
| BorrowBay application (system) | Checks each proposal, reads and changes the schedule, writes the log | SRC-01, D01 |

Lab staff are not an actor. Staff approvals are excluded.

## 3. Source requirements

Classes:

- **E**: explicit in an approved source. SRC-03 and the behavior in SRC-05 are approved (Q-01, Q-02).
- **E+Q**: explicit in an approved source, with a part that a decision of the user adds.
- **D**: derived. An explicit requirement needs it.
- **P**: proposed. It needs approval.
- **U**: unresolved. No requirement has this class now.

### Conversation

| ID | Requirement | Source | Class | Gate |
|---|---|---|---|---|
| SR-001 | One chat pane keeps the question, the evidence and the decision together. | SRC-01 "The member experience" | E | - |
| SR-002 | The conversation handles one operation per turn. | SRC-01 "Interaction requirements" | E | Q-15 |
| SR-003 | The conversation reuses only the last instrument, date and slot, when the reference is clear. | SRC-01 "Interaction requirements", changed by SRC-03 §3 | E | - |
| SR-004 | The application asks for a missing detail before it looks up the answer. BR-23 sets which details it asks for. | SRC-01 "Finding equipment and checking the rules", SRC-03 §5 | E | - |
| SR-005 | A member can name an instrument by its name or its ID. | SRC-01 "Finding equipment and checking the rules" | E | Q-16 |
| SR-006 | If the LLM API times out or is not available, the schedule stays the same and the member can retry. | SRC-01 "Interaction requirements" | E | Q-22 |
| SR-007 | If the LLM response is not valid, the member sees an error and can retry. The schedule stays the same. | SRC-03 §5, `13b-invalid-reply` | E | - |
| SR-008 | The LLM returns one of five operations or names the missing details. The application checks it before it acts. | SRC-01 "Simplified product architecture", SRC-03 §4 | E | - |
| SR-009 | The application supplies the member identity and ignores one from the LLM. | SRC-03 §4 | E | - |
| SR-010 | While a reply is pending, the pane shows a waiting state and Send is disabled. The member can continue to type. | SRC-05 defaults, `03-waiting` | E | - |

### Equipment rules

| ID | Requirement | Source | Class | Gate |
|---|---|---|---|---|
| SR-011 | The application searches the approved and current documents. | SRC-01 "Lab documents", changed by Q-92 and Q-95 | E+Q | Q-91 |
| SR-012 | The application ranks the matches and shows a maximum of four expandable citations below the answer. | SRC-01 "Lab documents", changed by Q-98 | E+Q | Q-91 |
| SR-013 | Each citation includes the source type, the source ID and the passage. | SRC-01 "Lab documents" | E | - |
| SR-014 | If no approved passage answers the question, the answer is "I couldn’t find that in the lab documents." | SRC-01 "Lab documents" | E | - |
| SR-015 | Member note N1 is outside the approved set. | SRC-01 "Lab documents" | E | Q-12 |
| SR-016 | A cancellation answer explains the terms in P1. | SRC-01 "Lab documents", text in SRC-03 §6 | E | - |
| SR-017 | An answer on the oscilloscope limit says two hours, and that the interface offers one hour only. It cites P2. | SRC-01 "Lab documents", U1 | E | Q-11 |
| SR-018 | A camera collection answer names the front desk and the lab badge. It cites P3. | SRC-01 "Lab documents", U4 | E | Q-11 |
| SR-019 | An accessory answer lists only the camera accessories that M1 identifies as supported. | SRC-01 "Lab documents", text in SRC-03 §6 | E | - |
| SR-020 | A question does not change the schedule. | SRC-01 "Finding equipment and checking the rules" | E | - |
| SR-074 | The LLM composes a rule answer only from the retrieved approved passages. | SRC-03 §4 | E | - |

### Schedule answers

| ID | Requirement | Source | Class | Gate |
|---|---|---|---|---|
| SR-021 | The application checks the schedule again for each request. | SRC-01 "Schedule answers" | E | - |
| SR-022 | An availability answer shows the instrument, the date, the time range and the lab time zone. | SRC-01 "Schedule answers" | E | Q-13, Q-14 |
| SR-023 | An answer about an occupied slot omits the details of the other member. | SRC-01 "Schedule answers", U6 | E | - |
| SR-024 | If the slot has the member's own booking, the answer shows that booking ID. | SRC-05 defaults, `06-availability` | E | - |
| SR-025 | The booking list shows only the active bookings of the selected member, with ID, instrument, date, start, end and status. | SRC-01 "Schedule answers" | E | - |
| SR-026 | A lookup by ID uses the same member filter. | SRC-01 "Schedule answers", U2 | E | Q-18 |
| SR-027 | The application tells the member when no booking matches. | SRC-01 "Schedule answers" | E | - |
| SR-076 | An answer, a review and a result show the name and the ID of an instrument together. | SRC-05 defaults | E | - |

### Reservation and review

| ID | Requirement | Source | Class | Gate |
|---|---|---|---|---|
| SR-028 | A member can reserve each of the 12 instruments for one hour tomorrow. | SRC-01 "What the first release covers", changed by Q-93 | E+Q | Q-09 |
| SR-029 | A reservation obeys the start hours in BR-04. | SRC-03 §1, U12 | E | - |
| SR-030 | For another date or duration, the application explains that only one-hour slots for tomorrow are available. | SRC-01 "Checks before review and at confirmation" | E | - |
| SR-031 | Before a reservation review, the application verifies the member and that the instrument is free for the full hour. | SRC-01 "Checks before review and at confirmation" | E | - |
| SR-032 | A review card shows the action, member, instrument name and ID, date, time range and lab time zone. | SRC-01 "Interaction requirements" | E | - |
| SR-033 | Other members can book the slot while the review is open. | SRC-01 "Reserving and cancelling a slot" | E | - |
| SR-034 | The schedule changes only after Confirm and a successful second check. | SRC-01 "Reserving and cancelling a slot" | E | - |
| SR-035 | An instrument has one active booking for each start time. | SRC-01 "Checks before review and at confirmation" | E | - |
| SR-036 | A repeated Confirm does not create a duplicate. | SRC-01 "Checks before review and at confirmation" | E | - |
| SR-037 | A repeated Confirm of the same review shows the same booking ID. | SRC-03 §3, U8 | E | - |
| SR-038 | A confirmed reservation creates one active booking, and the result shows the saved ID. | SRC-01 "Interaction requirements", U5 | E | Q-10 |
| SR-039 | If the slot is taken, the application explains what changed and asks for another time. | SRC-01 "Checks before review and at confirmation" | E | - |
| SR-040 | Back closes the review with no change. | SRC-01 "Reserving and cancelling a slot", SRC-03 U7 | E | - |
| SR-041 | Confirm applies only the action on the card. | SRC-01 "Reserving and cancelling a slot" | E | - |
| SR-042 | Confirm and Back do not need the LLM. | SRC-03 §3 | E | - |
| SR-043 | A new message closes an open review, and the old card can no longer be confirmed. | SRC-03 §5 | E | - |
| SR-044 | A closed review stays in the conversation with a reason and without buttons. | SRC-05 defaults | E | - |
| SR-045 | A pending review is temporary, and a session has a maximum of one. | SRC-02 "Supporting information" | E | - |
| SR-046 | A new booking of a released slot gets a new ID. The old booking stays cancelled. | SRC-02 "How availability works", SRC-03 U15 | E | - |

### Cancellation

| ID | Requirement | Source | Class | Gate |
|---|---|---|---|---|
| SR-047 | A cancel request must match one active booking of the selected member. | SRC-01 "Checks before review and at confirmation" | E | Q-17 |
| SR-048 | If two bookings match, the application asks which one and waits for the answer. | SRC-01 "Interaction requirements" | E | - |
| SR-049 | A cancellation review also shows the booking ID. | SRC-01 "Interaction requirements" | E | - |
| SR-050 | At Confirm, the application checks the owner and the status again. It cancels only that ID and keeps all others. | SRC-01 "Checks before review and at confirmation", SRC-02 "What changes the schedule", U3 | E | - |
| SR-051 | A cancelled booking leaves the active list, and its slot is free immediately. | SRC-01 "Checks before review and at confirmation" | E | - |
| SR-052 | If the booking is no longer active, the application explains what changed. Nothing else changes. | SRC-01 "Checks before review and at confirmation", SRC-03 U10 | E | Q-17 |
| SR-053 | A cancelled booking keeps its ID and history. | SRC-02 "How availability works" | E | - |
| SR-075 | The result of a confirmed cancellation shows the cancellation status. | SRC-01 "Interaction requirements" (Result) | E | Q-19 |

### Members and demo state

| ID | Requirement | Source | Class | Gate |
|---|---|---|---|---|
| SR-054 | The pane shows the current member. | SRC-01 "Interaction requirements" | E | - |
| SR-055 | A member switch clears the last instrument, date, slot and pending action, with any review card. | SRC-01 "Interaction requirements", SRC-03 U11 | E | Q-21 |
| SR-056 | A member switch clears the conversation. | SRC-05 defaults, `12b-member-switch` | E | - |
| SR-057 | Maya and Leo are fictional members with no real sign-in. | SRC-01 "Release scope and acceptance" | E | - |
| SR-058 | A fixed clock sets "tomorrow" in one lab time zone. | SRC-01 "Release scope and acceptance" | E | Q-09 |
| SR-059 | Reset restores B101, B102 and B201 as active bookings. | SRC-01 "Release scope and acceptance" | E | Q-20 |
| SR-060 | Reset removes all other bookings and clears the session. | SRC-03 §5 | E | - |
| SR-061 | Reset asks for a confirmation first. | SRC-05 defaults, `12c-reset-confirm` | E | - |
| SR-062 | The start screen shows the booking date, the instruments, the slot rule and example questions. The pane says that the data is sample data. | SRC-05 `02-start`, SRC-07 | E | - |

### Records and release

| ID | Requirement | Source | Class | Gate |
|---|---|---|---|---|
| SR-063 | A booking record has the booking ID, equipment ID, member ID, start, end and status. | SRC-01 "Records" | E | - |
| SR-064 | The request log has one entry per turn with request ID, source IDs, proposed operation, decision and affected record IDs. | SRC-01 "Records", SRC-02 "Supporting information", SRC-03 §5 | E | - |
| SR-065 | The request log can be exported. | SRC-01 "Records" | E | Q-23 |
| SR-066 | The export format is JSON. | SRC-03 §5, D04 | E | - |
| SR-067 | U1 to U6 pass, and one complete member journey passes without a reset. Each result is recorded. | SRC-01 "Acceptance criteria" | E | Q-26 |
| SR-068 | U7 to U15 are run in addition. They must pass before the release. | SRC-03 §7, Q-26 | E+Q | Q-26 |
| SR-069 | The release delivers the application, the architecture diagram, six results and a two-minute recording. It reports model and schedule errors separately, in the release results. | SRC-01 "Release checklist", Q-24 | E+Q | Q-24 |
| SR-070 | The release can be replayed as NFR-08 describes. | SRC-01 "Release checklist" | E | - |

SR-067 to SR-070 are verification or release obligations. They do not become user stories.

### Derived requirements

| ID | Requirement | Derived from | Class | Gate |
|---|---|---|---|---|
| SR-071 | A reply that arrives after a member switch does not show data of the previous member. | SR-055, BR-06 | D | Q-21 |
| SR-072 | A cancel request for the booking of another member reveals nothing about that booking. | BR-06, NFR-03 | D | Q-17 |
| SR-073 | A reservation request for a slot that the member already booked does not open a review. | SR-031, BR-01 | D | - |

No proposed (P) requirement is in this list. The recommendations in the open questions are the only proposals.

## 4. Domain entities

| Entity | Attributes | Persistence | Source |
|---|---|---|---|
| Member | Member ID, display name | Saved | SRC-02 image 1, D06 |
| Instrument | Equipment ID, name | Saved | SRC-02 image 1, D06 |
| Booking | Booking ID, member ID, equipment ID, start, end, status | Saved | SRC-02 image 1, D06 |
| Lab document | Document ID, type, title, text, approval status, version, status (current or replaced), effective date, scope | Local | SRC-02 "Supporting information", D06, Q-94 |
| Passage | Passage ID, document ID, title, section, version, text. It also has a stored vector | Local, in the search index | Q-94 |
| Answer evidence | Searches, candidate passages, statements with their sources, number of removed statements, fallbacks | Temporary, ends with the conversation | Q-99 |
| Request log entry | Request ID, source IDs, proposed operation, decision, affected record IDs | Saved | SRC-02 "Supporting information", D06 |
| Session | Session ID, counter for switches and Resets, selected member, last instrument, date, slot, pending action, last confirmed action, unfinished request, Retry data | Temporary | SRC-02 "Supporting information", D06, Q-68, Q-70, Q-71, Q-74 |
| Pending action | Pending action ID, action type, member, instrument and slot, or booking ID | Temporary | SRC-02 "Supporting information", SRC-03 §3 |

Relationships: a member owns zero or more bookings. A booking uses one instrument. A session selects one member and holds zero or one pending action. A lab document that is approved and current has one or more passages. Each rule answer has one answer evidence.

A slot is an instrument and a one-hour interval on the booking day. It is a value, not a saved record.

## 5. Lifecycle

| From | Event | To | Note |
|---|---|---|---|
| Free slot | Reserve request passes the checks | Reservation review | Nothing is saved |
| Reservation review | Confirm, and the second check passes | Active booking | New ID |
| Reservation review | Confirm, and the slot is taken | Review ends | Schedule unchanged |
| Reservation review | Back, member switch, new message or Reset | Review ends | Schedule unchanged, except the Reset itself |
| Active booking | Cancel request has one owned match | Cancellation review | The booking stays active |
| Cancellation review | Confirm, and the second check passes | Cancelled | Final. The slot is free |
| Cancellation review | Back, member switch, new message or Reset | Active booking | No change. A Reset restores the starting schedule |
| Cancellation review | Confirm, and the booking is not active | Review ends | No change |
| Any saved state | Reset | Starting schedule | Exception to BR-13. The reviews of all sessions end |
| Any review | Page reload or restart of the application | Review ends | Schedule and log unchanged (BR-20) |

Not permitted: Cancelled to Active outside Reset, any saved change without Confirm, and a Confirm of a closed review.

A review does not expire (Q-05).

## 6. User journeys

| ID | Journey | Screens | Source |
|---|---|---|---|
| UJ-01 | Main journey: collection rule, availability, reserve, list, cancel only the 10:00 slot, check again | `01-reservation-review`, `07-saved`, `08-my-bookings`, `09-cancel-review`, `09b-cancelled` | SRC-01 page 1, D03 |
| UJ-02 | Check a rule and open its source | `04-citations`, `04b-library-citations`, `05-rule-answers`, `05b-checked-answer`, `15-answer-evidence`, `15b-answer-evidence-fallback` | SRC-01, Q-91 |
| UJ-03 | Check one slot, with a missing time or an occupied slot | `06-availability`, `06b-missing-details` | SRC-01 |
| UJ-04 | Leave a review: Back, new message or member switch | `07c-back`, `07d-already-closed`, `09c-cancel-back`, `12-replaced-review`, `12b-member-switch` | SRC-01, SRC-03 |
| UJ-05 | Recover from a conflict or a refusal | `10-occupied`, `10b-taken-at-confirm`, `10c-no-longer-active`, `10e-no-active-match`, `11-refusals`, `11b-slot-rules` | SRC-01, SRC-03 |
| UJ-06 | Book a released slot again | `10d-rebooked` | SRC-02, SRC-03 U15 |
| UJ-07 | Retry after an LLM failure | `13-model-unavailable`, `13b-invalid-reply`, `13c-retrying` | SRC-01, SRC-03 |
| UJ-08 | Start or reset the demo | `02-start`, `12c-reset-confirm`, `12d-after-reset`, `12e-chat-ended`, `14c-reset-failure`, `14f-no-answer-reset` | SRC-01, SRC-05 |

The 25 approved screens do not show the log export, a cancel request with no match, an empty booking list, a storage failure or an availability question outside the slot rules. The UI documents of 2026-12-27 add screens for these cases, except for the log export, which has no screen (BR-33). `docs/ui-ux/SCREENS.md` lists them. The other seven of the 14 new screens belong to stories and to no journey: `08b-no-bookings`, `09d-which-instrument`, `11c-not-run`, `14-read-failure`, `14b-save-failure`, `14d-no-answer-message` and `14e-no-answer-confirm`. `traceability/requirements-traceability.yaml` gives the stories of each screen. The extension adds four more screens, and they belong to UJ-02. BR-34 and C-06 of the contract give the place of a storage failure, and C-12 gives the texts.

## 7. Authorization and ownership

- The release has no sign-in. The member selector is the only identity control (SR-057, BR-19).
- Read and cancel rights cover only the bookings of the selected member (BR-06).
- An occupied slot reveals only its state (BR-07).
- The application checks the owner again at Confirm (SR-050).

## 8. Boundaries and dependencies

- One external host: OpenRouter. It runs the LLM (ARC-01), the embedding and the reranking (ARC-02). Only these parts leave the local application.
- Data that leaves the application: the inputs of the LLM calls, the search texts, the question and approved passages (NFR-03).
- Content dependency: the text of P1, P2, P3, M1 and N1, and the text of the 37 long documents of the library.
- Configuration dependency: the demo clock date and the lab time zone.
- Excluded: staff approvals, live calendars, payments, maintenance, uploads, cloud hosting of the application, on-device inference, MCP integrations and additional agents (SRC-01 "Release checklist"). The extension does not change this list. The number of LLM calls for a rule question is fixed, and no agent searches in a loop.
- Outside the product: physical pickup and return (SRC-01 "What the first release covers").

## 9. AI capabilities

| ID | Capability | Verification class | Application constraint that stays deterministic |
|---|---|---|---|
| AI-01 | Select one of five operations for a message | PROBABILISTIC | A maximum of one checked operation runs in each turn |
| AI-02 | Find the instrument, the date and the time, also from a reference such as "it" | PROBABILISTIC | The application checks each value. The review card shows the exact values |
| AI-03 | Name the missing details | PROBABILISTIC | No lookup and no review while a required detail is missing |
| AI-04 | Compose a rule answer from the passages, or find that they do not answer the question | PROBABILISTIC | A maximum of four citations, approved and current sources only |
| AI-05 | Plan searches: split a rule question into one to three searches | PROBABILISTIC | A maximum of three searches. If the plan fails, one search with the question |
| AI-06 | Check statements: say if the named passages support each statement of an answer | PROBABILISTIC | The application removes a statement without support. Without a check, it shows no answer |

A wrong proposal can open a wrong review. It cannot change the schedule without Confirm (BR-08).

## 10. Contradictions

The first analysis found seven contradictions. The decisions Q-01 and Q-03 to Q-08 close all of them. [open-questions.md](open-questions.md) gives each decision and the document that records it.

One textual difference stays on purpose. SRC-01 lists the pending action as reusable context. SRC-03 has precedence and removes it.

The decisions Q-09 to Q-64 close the omissions and ambiguities. The review of 2026-12-27 found 38 more issues between the sources, and Q-65 to Q-90 close them. The extension of the same day changes some points of the sources and of earlier decisions. `open-questions.md` lists them after Q-102.

## 11. Approved epics

The epics follow member outcomes, not technical layers. Each file in `epics/` holds the scope and the story list.

| ID | Epic | Outcome | Source requirements | Stories |
|---|---|---|---|---|
| EPIC-01 | Equipment rules | A member gets a rule answer with its approved source, or learns that no approved source answers | SR-011 to SR-020, SR-074 | 3 |
| EPIC-02 | Schedule answers | A member learns if a slot is free and sees only the member's own bookings | SR-021 to SR-027, SR-076 | 3 |
| EPIC-03 | Reservations | A member reviews and confirms one slot, with no duplicate and no silent change | SR-028 to SR-041, SR-046, SR-063, SR-073 | 5 |
| EPIC-04 | Cancellations | A member cancels exactly one own booking and releases its slot | SR-047 to SR-053, SR-072, SR-075 | 3 |
| EPIC-05 | Conversation continuity | A member continues one conversation through references, missing details, replaced reviews and LLM failures | SR-001 to SR-010, SR-042 to SR-045 | 6 |
| EPIC-06 | Demo members and state | A demo operator changes the member and restores the starting schedule, with no data left from the earlier state | SR-054 to SR-062, SR-071 | 3 |
| EPIC-07 | Request evidence | A demo operator can trace each turn and export the record | SR-064 to SR-066 | 2 |
| EPIC-08 | Document library, retrieval and evidence | A member gets a checked answer from a large document library, also when it needs several documents, and can see how the application found it | None of its own. The source is Q-91. The stories extend SR-001, SR-011 to SR-015 and SR-074 | 3 |

Total: 28 stories. EPIC-01 to EPIC-07 have 25 stories. The estimate for them was 24. EPIC-05 has one more story, because the check of each operation needs its own acceptance criteria.

### Boundary decisions in this structure

- The review card belongs to EPIC-03 and EPIC-04, because each action has its own checks. The events that end a review for both actions belong to EPIC-05.
- Availability and own bookings share EPIC-02. SRC-01 and D08 group both under schedule answers.
- EPIC-01 has the answer to a rule question for each document. EPIC-08 has what the large library adds: the search, the plan, the check and the evidence (Q-91).
- Release obligations SR-067 to SR-070 stay outside the epics as verification obligations.
- Accessibility and visual consistency stay cross-cutting (NFR-09, NFR-10).

## 12. Next stages

The user approved Stage B and the first 25 stories on 2026-12-24.

The first independent verification had the result FAIL. The author corrected the backlog. `reviews/resolution-log.md` gives each correction. The independent re-verification had the result PASS_WITH_MINOR_FINDINGS, and the author corrected those findings also. The user then approved these 25 stories. On 2026-12-27, the user approved the fixes R-01 to R-38 of the review in `docs/plan/02-review.md`. The contract writes them out. On the same day the user approved the full RAG extension, which adds EPIC-08 with three stories. `docs/plan/` has the plans for the build, the tests and the evaluation.
