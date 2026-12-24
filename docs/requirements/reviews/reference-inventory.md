# Independent reference inventory

I derived this inventory from the original sources only. I wrote it before I opened any other file in `docs/requirements/`.

## Source abbreviations

| Code | Source |
|---|---|
| PRD | `docs/prd/BorrowBay-Functional-Baseline-PRD.docx`, with section or table row. PRD-F1 to PRD-F5 are its five figures. |
| DM | `docs/prd/BorrowBay-Domain-Model.docx`, with section. DM-F1 and DM-F2 are its two figures. |
| ID | `docs/arch/00-implementation-decisions.md`, with section |
| D01 to D10 | `docs/arch/source/01-*.json` to `10-*.json` |
| SCR | `docs/ui-ux/SCREENS.md` |
| DES | `docs/ui-ux/DESIGN.md` |
| PROD | `docs/ui-ux/PRODUCT.md` |
| S01 to S13c | `docs/ui-ux/screens/*.html` |

Precedence rule in the sources: "If this file and the PRD differ on a point below, use this file. The PRD applies to everything else." (ID, introduction)

## 1. Product actors

| ID | Actor | Source |
|---|---|---|
| ACT-01 | Lab member. The release has two fictional members, Maya and Leo, with no sign-in. | PRD "Release scope"; PROD "Users" |
| ACT-02 | Demo operator. This person uses the member selector and Reset. | PROD "Operating Context"; surface brief "Audience" |
| ACT-03 | Release evaluator. This person resets, runs the cases, records pass or fail and exports the log. The PRD gives the duties but no role name. | PRD "Acceptance criteria", "Release checklist" |
| ACT-04 | Hosted LLM (external system). It proposes one operation and composes rule answers. | PRD "Simplified product architecture"; ID §4 |

## 2. Product capabilities

| ID | Capability | Source |
|---|---|---|
| CAP-01 | Answer an equipment rule question with citations | PRD "Lab documents" |
| CAP-02 | Check the availability of a slot | PRD "Schedule answers" |
| CAP-03 | List own active bookings and look up one by ID | PRD "Schedule answers" |
| CAP-04 | Reserve a slot with review and Confirm | PRD "Reserving and cancelling" |
| CAP-05 | Cancel a booking with review and Confirm | PRD "Reserving and cancelling" |
| CAP-06 | Keep conversation context and ask for clarification | PRD "Interaction requirements" |
| CAP-07 | Select the demo member | PRD "Interaction requirements" |
| CAP-08 | Reset the demo | PRD "Release scope"; ID §5 |
| CAP-09 | Record each turn and export the request log | PRD "Records"; ID §5 |

## 3. Functional requirements

| ID | Requirement | Source |
|---|---|---|
| FR-01 | Search the four approved sources by keyword and rank the matches. | PRD "Lab documents" |
| FR-02 | Show a maximum of two expandable citations below the answer. | PRD "Lab documents" |
| FR-03 | Each citation includes the source type, the ID and the supporting passage. | PRD "Lab documents" |
| FR-04 | Answer P1 questions with the cancellation terms in the policy. | PRD source table P1; ID §6 |
| FR-05 | Answer the oscilloscope limit: two hours, cites P2, and the interface offers one hour only. | PRD source table P2; U1 |
| FR-06 | Answer camera collection: front desk, lab badge, cites P3, changes nothing. | PRD source table P3; U4 |
| FR-07 | List only the camera accessories that M1 identifies as supported. | PRD source table M1; ID §6 |
| FR-08 | If no approved passage answers, say "I couldn't find that in the lab documents." | PRD "Lab documents"; U13 |
| FR-09 | Accept an instrument name or an instrument ID. | PRD "Finding equipment" |
| FR-10 | No inquiry changes the schedule. | PRD "Finding equipment"; ID §4 |
| FR-11 | Read the schedule again for each availability request, including "Is it free now?" | PRD "Schedule answers"; DM "Availability" |
| FR-12 | An availability answer shows instrument, date, time range and lab time zone. | PRD "Schedule answers" |
| FR-13 | List only the active bookings of the selected member. | PRD "Schedule answers" |
| FR-14 | The list shows ID, instrument, date, start, end and status. | PRD "Schedule answers" |
| FR-15 | Look up a booking by ID with the same member filter. | PRD "Schedule answers"; U2 |
| FR-16 | Say when no bookings match. | PRD "Schedule answers"; PRD-F3 |
| FR-17 | A valid reserve request opens a review. It does not save. | PRD "Reserving"; ID §4 |
| FR-18 | The review shows action, member, instrument name and ID, date, time range and lab time zone. | PRD "Review card" |
| FR-19 | A cancellation review also shows the booking ID. | PRD "Review card" |
| FR-20 | Confirm rechecks and then creates one active booking with a new ID. | PRD "Checks"; DM "Reserve"; U5 |
| FR-21 | The result shows the saved booking ID. | PRD "Result"; U5 |
| FR-22 | A repeated Confirm shows the same result and creates no second booking. | PRD "Reserve"; ID §3; U8 |
| FR-23 | A cancel request matches one active booking of the selected member. | PRD "Cancel" |
| FR-24 | If two or more bookings match, ask which one, for example "Which one, 10:00 or 15:00?" Open no review. Wait for the answer. | PRD "Clarification"; ID §5 |
| FR-25 | Confirm of a cancellation changes only that ID to Cancelled and removes it from the active list. | PRD "Cancel"; U3 |
| FR-26 | The cancelled slot is free immediately. All other bookings stay unchanged. | PRD "Cancel"; U3 |
| FR-27 | Back closes the review without a change. | PRD-F4; DM "No change"; U7 |
| FR-28 | If the slot is taken or the booking is not active, explain what changed. Ask for another time or ID when needed. | PRD "No match or conflict" |
| FR-29 | For another date or duration, explain that only one-hour slots for tomorrow are available. | PRD "No match or conflict" |
| FR-30 | Handle one operation per turn. | PRD "Conversation" |
| FR-31 | Reuse the last instrument, date and slot when the reference is clear. | PRD "Conversation"; ID §3, §5 |
| FR-32 | An availability or reserve request without a date or duration uses tomorrow and one hour. The app does not ask. | ID §5 |
| FR-33 | An availability or reserve request without an instrument or time uses a clear context reference. If there is none, the app asks for that detail. | PRD "Finding equipment"; ID §5 |
| FR-34 | An answer to a clarification question continues the same request. | ID §3 |
| FR-35 | Show the current member in the selector. | PRD "Member selector" |
| FR-36 | A member switch clears the last instrument, date, slot, pending action and review card. | PRD "Member selector"; U11 |
| FR-37 | A member switch or Reset also clears the kept result of the last Confirm. | ID §3 |
| FR-38 | Reset restores B101, B102 and B201 as active, removes all other bookings and clears the session. | PRD "Release scope"; ID §5 |
| FR-39 | A fixed clock sets "tomorrow" in one lab time zone. | PRD "Release scope" |
| FR-40 | Each new message closes an open review before the app handles the message. | ID §3, §5 |
| FR-41 | Typed text cannot confirm or change a review. If the member types "confirm", nothing is saved. | ID §3 |
| FR-42 | Write one log entry per turn. A turn is one member message, one Confirm or one Back. | ID §5; DM "Request log" |
| FR-43 | Each entry holds request ID, source IDs, proposed operation, decision and affected record IDs. | PRD "Records"; DM "Request log" |
| FR-44 | A turn that ends in an LLM failure also gets a log entry. | ID §5 |
| FR-45 | Export the log as JSON. | PRD "Records"; ID §5 |
| FR-46 | A booking record holds booking ID, equipment ID, member ID, start, end and status. | PRD "Records" |
| FR-47 | After a cancellation, the same slot can be booked again with a new ID. | DM "Uniqueness"; U15 |

## 4. Non-functional and release requirements

| ID | Requirement | Source |
|---|---|---|
| NFR-01 | WCAG 2.2 level AA. | PROD "Accessibility" |
| NFR-02 | Each screen works at 200% text size and reflows at a width of 320 px. | SCR "Screens" |
| NFR-03 | The design target is a desktop window with one chat pane. | SCR introduction |
| NFR-04 | The Reset dialog keeps the focus inside (`showModal()`). Test the focus states and the focus order. The input must not hide the focused button (2.4.11). | SCR "Requirements for the build" |
| NFR-05 | Motion ends within 5 seconds. Reduced motion makes the marks static. | DES "Waiting Indicator" |
| NFR-06 | The release target is six passes (U1 to U6) and one complete member journey without a reset. | PRD "Acceptance criteria" |
| NFR-07 | Run U7 to U15 in addition. | ID §7 |
| NFR-08 | Reset before each independent case. Record the actual outcome and pass or fail. | PRD "Acceptance criteria" |
| NFR-09 | Report model errors and schedule errors separately. | PRD "Release checklist" |
| NFR-10 | Tag v1.0-baseline. Record the API provider and the model ID. | PRD "Replay" |
| NFR-11 | Freeze the prompts, documents, clock, configuration and starting records. | PRD "Replay" |
| NFR-12 | Deliver the app, the architecture diagram, six results and a two-minute recording of the journey. | PRD "Evidence" |
| NFR-13 | The sources set no latency target. | D10 card "No measured data exists" |

## 5. Business rules

| ID | Rule | Source |
|---|---|---|
| BR-01 | A booking lasts 60 minutes. | ID §1; DM "Slot" |
| BR-02 | A slot starts on the hour. | ID §1; U12 |
| BR-03 | The first start is 08:00 and the last start is 17:00. | ID §1 |
| BR-04 | The booking day is tomorrow from the fixed clock. | ID §1; DM "Slot" |
| BR-05 | The lab time zone is America/New_York. | ID §1 |
| BR-06 | P2 permits two hours for the oscilloscope, but the app offers one hour only. | PRD P2; DM "Slot"; ID §1 |
| BR-07 | P1: cancel at any time before the slot starts, with no penalty. Only the owner can cancel. The time limit needs no check. | ID §6 |
| BR-08 | Only P1, P2, P3 and M1 are approved. N1 is excluded. | PRD "Lab documents"; DM "Lab document" |
| BR-09 | Three instruments can be booked: OSC-01, CAM-01 and LOG-01. | PRD "What the first release covers" |
| BR-10 | An open review does not hold the slot. | PRD "Reserving"; DM "Booking lifecycle" |
| BR-11 | A review does not expire. | ID §3; D05 |
| BR-12 | Reserve needs no active booking in the slot. Cancel needs exactly one owned active match. | D02 "lookup" |

## 6. Domain invariants

| ID | Invariant | Source |
|---|---|---|
| INV-01 | A maximum of one active booking exists for each instrument and start time. | PRD "Reserve"; DM "Uniqueness"; ID §2 |
| INV-02 | Each booking has exactly one member and one instrument. | DM-F1; D06 |
| INV-03 | A booking status is Active or Cancelled only. | DM "Booking lifecycle"; ID §2 |
| INV-04 | A cancelled booking keeps its ID and stays in the history. | DM "Uniqueness"; D05 |
| INV-05 | Availability is derived from active bookings and is not stored. | DM "Availability"; D01 "schedule" |
| INV-06 | A session holds a maximum of one pending action. | DM "Session"; ID §3 |
| INV-07 | A pending action is temporary and is not a stored booking status. | ID §3; D05 |
| INV-08 | Each pending action has its own ID and carries the required fields for its type. | ID §3 |

## 7. Lifecycle states and transitions

| ID | Transition | Source |
|---|---|---|
| LC-01 | Free slot to reserve review, if the slot is free | D05 |
| LC-02 | Reserve review to Active, if Confirm passes the recheck | D05; DM-F2 |
| LC-03 | Reserve review to not reserved, after Back or a conflict | D05 |
| LC-04 | Active to cancel review, with one owned match | D05 |
| LC-05 | Cancel review to Cancelled, if Confirm passes the recheck | D05; DM-F2 |
| LC-06 | Cancel review to Active, after Back | D05 |
| LC-07 | A member switch, Reset or a new message closes an open review | D05; ID §3 |
| LC-08 | Cancelled is final. A new reservation gets a new ID. | D05 |
| LC-09 | The app clears the pending action after a completed confirmation or a conflict | ID §3 |

## 8. User journeys

| ID | Journey | Source |
|---|---|---|
| UJ-01 | Maya: pickup rule, availability, reserve, confirm, list, cancel the 10:00 slot, confirm, check again. No reset. | PRD-F1; D03 |
| UJ-02 | Ambiguous cancellation: ask, answer, review, confirm | PRD "Clarification"; S09 |
| UJ-03 | Conflict: another member takes the slot during the review | PRD "Reserving"; U9; S10b |
| UJ-04 | Model failure and retry | U14; S13, S13b, S13c |
| UJ-05 | Member switch and Reset | U11; S12b, S12c, S12d |

## 9. UI screens and interactions

| ID | Requirement | Source |
|---|---|---|
| UI-01 | One chat pane holds the question, the evidence and the decision. | PRD "The member experience" |
| UI-02 | The start screen shows the booking date, the three instruments, the slot rule and three example questions as plain text. The default member is Maya. | SCR item 2; DES "Start Screen"; S02 |
| UI-03 | While a reply is pending, show a waiting state. Send is disabled and the member can type. | SCR "defaults"; S03 |
| UI-04 | Citations open and close independently. | PRD "Lab documents"; DES "Citation"; S04 |
| UI-05 | The availability answer starts with "Free.", "Occupied." or "Occupied by your booking B102." | SCR "defaults"; S06 |
| UI-06 | Show the instrument name and ID together. | SCR "defaults" |
| UI-07 | The reservation review states that the slot is not booked and is available to other members. It has Back and Confirm. | PRD-F2; S01 |
| UI-08 | The cancellation review states that the booking stays active until Confirm. | S09; DES "Blocks" |
| UI-09 | The saved block has no buttons. | ID §3; SCR "defaults"; S07 |
| UI-10 | A second Confirm shows "Already booked." with the same ID. | SCR "defaults"; S07b |
| UI-11 | A closed review stays in the conversation as a record, with no buttons and with the reason. | SCR "defaults"; S07c, S09c, S12 |
| UI-12 | Block colors: yellow for pending, blue for booked, white for a record, red for a conflict or model failure. | SCR "defaults"; DES |
| UI-13 | A refusal before a review is plain text with no block. It starts with "Not booked." or "Occupied." | SCR "defaults"; S10, S11 |
| UI-14 | A cancel request for an inactive own booking gets "Already cancelled." and nothing changes. | S10; DES "Refusal Answer"; U10 |
| UI-15 | A lookup of another member's ID gets the same answer as an unknown ID. | SCR "defaults"; S08 |
| UI-16 | A conflict at Confirm shows an alert that states the reason and that nothing changed. | S10b, S10c |
| UI-17 | A model failure block states that the bookings did not change and has a Retry button. An invalid reply has a different text. | SCR "defaults"; S13, S13b |
| UI-18 | Retry shows "Trying again" and disables Send. | S13c; DES "Waiting Indicator" |
| UI-19 | A member switch clears the conversation. A notice tells the user. | SCR "defaults"; S12b |
| UI-20 | Reset asks for confirmation first. "Keep bookings" closes the dialog. | SCR "defaults"; S12c |
| UI-21 | After Reset, show the start screen with a notice. | S12d; DES "Notice" |
| UI-22 | The help text "Switching clears the chat" is visible. | DES "Member Selector"; S01 |
| UI-23 | The message input grows to 8 lines and then scrolls. | SCR "defaults"; DES "Composer" |
| UI-24 | Do not add a calendar or a slot picker. | DES "Don't" |

## 10. Authorization and ownership

| ID | Requirement | Source |
|---|---|---|
| AUTH-01 | A member sees only the member's own bookings, in lists and in ID lookups. | PRD "Schedule answers"; DM "Member view" |
| AUTH-02 | An occupied slot shows no name, booking ID or other data about the other member. | PRD "Schedule answers"; U6; DM "Member view" |
| AUTH-03 | A member can cancel only an own booking. Ownership is checked again at Confirm. | PRD "Cancel"; DM "Cancel"; ID §2, §6 |
| AUTH-04 | The app adds the member ID from the selector and ignores a member ID from the LLM. | ID §4 |
| AUTH-05 | Confirm and Back must carry the ID of the open review. The app accepts no other ID. | ID §3; D04 |
| AUTH-06 | There is no real sign-in. | PRD "Release scope" |

## 11. Architectural constraints

| ID | Constraint | Source |
|---|---|---|
| ARC-01 | The LLM is an open-source model behind a hosted API. | PRD "Simplified product architecture" |
| ARC-02 | Document search, booking functions, schedule and log are local. | PRD "Simplified product architecture"; D01 |
| ARC-03 | The schedule is one SQLite file, with the constraints and the partial unique index in ID §2. | ID introduction, §2 |
| ARC-04 | The recheck and the write use one transaction. | ID §2; D02 |
| ARC-05 | Confirm and Back do not call the LLM. They operate when the LLM is not available. | ID §3; D03 |
| ARC-06 | Only Confirm changes the schedule. (Reset restores it.) | ID §4 |
| ARC-07 | Use keyword search. The release needs no embeddings. | ID §5 |
| ARC-08 | Excluded: staff approvals, live calendars, payments, maintenance, uploads, cloud hosting, on-device inference, MCP integrations, more agents. | PRD "Excluded" |
| ARC-09 | Foreign keys are enforced on each connection. | ID §2 |

## 12. AI-powered behaviors

| ID | Behavior | Expected verification type | Source |
|---|---|---|---|
| AI-01 | The LLM maps the message to one of five operations, or names the missing details. | Probabilistic for the interpretation. Deterministic for the shape. | ID §4; D07 |
| AI-02 | The app checks each input from the LLM before it uses it. | Deterministic | ID §4; DM "Request log" |
| AI-03 | For a rule question, a second call in the same turn composes the answer from the retrieved passages only. | Probabilistic for faithfulness. Deterministic for the call input. | ID §4; D03 |
| AI-04 | The app, not the LLM, adds the citations. | Deterministic | ID §4; D04 |
| AI-05 | If the passages do not answer, the answer is the U13 sentence. | Probabilistic for the detection. Deterministic for the text. | ID §4; U13 |
| AI-06 | The LLM resolves "it" and similar references from the session context. | Probabilistic | PRD "The member experience"; ID §5 |
| AI-07 | The sources give no evaluation threshold for any probabilistic behavior. | Open point | All sources |

## 13. Failure and recovery

| ID | Requirement | Source |
|---|---|---|
| FAIL-01 | An LLM timeout or outage shows an error, leaves the schedule unchanged and offers a retry. | PRD "Result"; ID §5; U14 |
| FAIL-02 | An invalid LLM response does the same. | ID §5; S13b |
| FAIL-03 | If a check fails or the index rejects the insert, roll back and tell the member. | ID §2 |
| FAIL-04 | If the cancel statement changes no row, tell the member that the booking is no longer active. | ID §2; U10 |
| FAIL-05 | With two confirmations of the same slot, exactly one succeeds. The other member sees that the slot is taken. | U9; D02 |
| FAIL-06 | A failure of the second LLM call for a rule question is also an LLM failure. (Derived from ID §4 and §5.) | ID §4, §5 |
| FAIL-07 | The sources define no behavior for a schedule (SQLite) error. NFR-09 needs it to be reported separately. | PRD "Release checklist"; open point |

## 14. Source conflicts and open points found before the backlog review

| ID | Point | Sources |
|---|---|---|
| SC-01 | The PRD permits reuse of the pending action. ID §3 replaces this rule. The precedence rule resolves the conflict. | PRD "Conversation"; ID §3 |
| SC-02 | The PRD asks for missing details. ID §5 uses defaults for date and duration. The precedence rule resolves the conflict. | PRD "Finding equipment"; ID §5 |
| SC-03 | D04 says that the pending action clears "after a confirmed change, Back, a member switch, Reset or a new request". It omits the conflict event in ID §3. | D04 card; ID §3 |
| SC-04 | S12 says "You sent a new request." ID §3 closes the review for each new message. | S12; ID §3 |
| SC-05 | D07 gives `list(id: MemberId)` only. ID §4 gives an optional booking ID. | D07; ID §4 |
| SC-06 | ID §4: "The application adds the citations." D04: "The citations are the ranked passages." The sources do not say which citations appear when an unrelated passage ranks second, or when the answer is the U13 sentence. S05 shows no citation there. | ID §4; D04; S05; DES "Not-found Answer" |
| SC-07 | The sources do not say if Reset clears the request log. ID §5 names bookings and session only. | ID §5; D08 |
| SC-08 | The sources do not say who exports the log or how. SCR records that no control exists. | SCR "Content that the sources do not give" |
| SC-09 | A lookup by ID of an own cancelled booking has no defined answer. ID §4 reads active bookings only. S10 gives "Already cancelled." for a cancel request only. | ID §4; S10 |
| SC-10 | A second Confirm of a cancellation has two candidate results: the same result (ID §3) or "no longer active" (ID §2). ID §3 covers "the last confirmed action", thus also a cancellation. | ID §2, §3 |
| SC-11 | The sources do not define what Retry is for the log: a new turn or the same turn. | ID §5; S13c |
| SC-12 | The surface brief gives vermilion `#e0401c`. DESIGN.md gives `#b8300f`. | surface brief; DES |
| SC-13 | The PRD leaves P2 and P3 passage text open. The screens show sample text. | SCR "Content that the sources do not give" |
| SC-14 | The sources do not give the demo date or the format of a new booking ID. | SCR; D09 |
