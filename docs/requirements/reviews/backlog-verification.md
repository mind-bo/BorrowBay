# Independent backlog verification: BorrowBay v1.0

Date: 2026-12-24. Reviewer: independent verification agent. The reviewer did not write the backlog.

## 1. Executive summary

**Disposition: FAIL.** One MAJOR finding is open. The backlog is not ready for test and evaluation design until F-01 is corrected.

| Item | Result |
|---|---|
| Source requirements identified independently | 147 |
| Covered | 133 |
| Partially covered | 13 |
| Uncovered | 1 |
| Unsupported backlog items | 2 (one criterion statement, one proposed sequence) |
| Acceptance criteria reviewed | 251 of 251, in 25 stories |
| BLOCKER | 0 |
| MAJOR | 1 |
| MINOR | 18 |
| OBSERVATION | 7 |

Main results:

- The backlog covers all actors, all nine capabilities, all lifecycle transitions and all cases U1 to U15.
- No invented product capability was found. Behavior that no source gives comes from a recorded owner decision.
- Identifiers, links and counts are consistent across the stories, the index and the traceability file.
- BR-23 omits a condition that the source and an approved screen require. A literal implementation can answer for a time that the member did not give (F-01).
- The MINOR findings are local. Many of them are points where two approved statements meet and the backlog does not say which one applies.

The owner status APPROVED did not affect these results.

## 2. Source documents reviewed

| Source | How it was read |
|---|---|
| `docs/prd/BorrowBay-Functional-Baseline-PRD.docx` | Full text, all tables, header, footer and five images |
| `docs/prd/BorrowBay-Domain-Model.docx` | Full text, all tables, header, footer and two images |
| `docs/arch/00-implementation-decisions.md` | Full text |
| `docs/arch/source/01` to `10` (`.json`) | All nodes, edges, details and cards |
| `docs/arch/00-all-diagrams.html`, `01` to `10` (`.html`) | Compared by script with the JSON files. Every label, sublabel, detail and title is present |
| `docs/ui-ux/SCREENS.md`, `DESIGN.md`, `PRODUCT.md`, surface brief, `borrowbay.css` | Full text |
| `docs/ui-ux/.impeccable/design.json` | Long text fields only |
| `docs/ui-ux/screens/*.html` (25 files), `build-catalog.py` | Full markup text |
| `docs/ui-ux/catalog.html` | Compared by script. All 25 screen bodies are identical to the screen files |
| Copy of the originals from before the Q-01 to Q-08 edits | Compared with the current files. Section 10.3 gives the result |

Backlog files reviewed: `README.md`, `backlog.md`, `business-rules.md`, `dependencies.md`, `non-functional-requirements.md`, `open-questions.md`, `source-analysis.md`, `source-register.md`, seven epic files and 25 story files in full. The traceability file was checked by script and read in part.

## 3. Review limitations

- The diagrams and the screens were read as data and markup. They were not rendered. Visual layout, contrast and focus order were not checked.
- `docs/` has no version history. The earlier state of the sources is known only from the backup copy.
- The owner answers Q-01 to Q-43 are known only from the log that the backlog author wrote. The original answers were not available.
- The PRD names `01-Functional-Baseline.md` as its source. That file is not in the repository.
- The traceability file has about 6,000 lines. The scripts compared its criterion links and requirement links with the story files. Other parts were read as samples.
- One reviewer did the coverage judgment. A second reviewer can classify some partial items differently.
- The project instructions name a writing skill (`asd-ste100`). It was not available in this session. The report follows the given style rules without it.

## 4. Independent reference inventory

This inventory was written to `reference-inventory.md` before any other file in `docs/requirements/` was opened. It is repeated here with punctuation changes only.

I derived this inventory from the original sources only. I wrote it before I opened any other file in `docs/requirements/`.

### Source abbreviations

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

### 4.1 Product actors

| ID | Actor | Source |
|---|---|---|
| ACT-01 | Lab member. The release has two fictional members, Maya and Leo, with no sign-in. | PRD "Release scope", PROD "Users" |
| ACT-02 | Demo operator. This person uses the member selector and Reset. | PROD "Operating Context", surface brief "Audience" |
| ACT-03 | Release evaluator. This person resets, runs the cases, records pass or fail and exports the log. The PRD gives the duties but no role name. | PRD "Acceptance criteria", "Release checklist" |
| ACT-04 | Hosted LLM (external system). It proposes one operation and composes rule answers. | PRD "Simplified product architecture", ID §4 |

### 4.2 Product capabilities

| ID | Capability | Source |
|---|---|---|
| CAP-01 | Answer an equipment rule question with citations | PRD "Lab documents" |
| CAP-02 | Check the availability of a slot | PRD "Schedule answers" |
| CAP-03 | List own active bookings and look up one by ID | PRD "Schedule answers" |
| CAP-04 | Reserve a slot with review and Confirm | PRD "Reserving and cancelling" |
| CAP-05 | Cancel a booking with review and Confirm | PRD "Reserving and cancelling" |
| CAP-06 | Keep conversation context and ask for clarification | PRD "Interaction requirements" |
| CAP-07 | Select the demo member | PRD "Interaction requirements" |
| CAP-08 | Reset the demo | PRD "Release scope", ID §5 |
| CAP-09 | Record each turn and export the request log | PRD "Records", ID §5 |

### 4.3 Functional requirements

| ID | Requirement | Source |
|---|---|---|
| FR-01 | Search the four approved sources by keyword and rank the matches. | PRD "Lab documents" |
| FR-02 | Show a maximum of two expandable citations below the answer. | PRD "Lab documents" |
| FR-03 | Each citation includes the source type, the ID and the supporting passage. | PRD "Lab documents" |
| FR-04 | Answer P1 questions with the cancellation terms in the policy. | PRD source table P1, ID §6 |
| FR-05 | Answer the oscilloscope limit: two hours, cites P2, and the interface offers one hour only. | PRD source table P2, U1 |
| FR-06 | Answer camera collection: front desk, lab badge, cites P3, changes nothing. | PRD source table P3, U4 |
| FR-07 | List only the camera accessories that M1 identifies as supported. | PRD source table M1, ID §6 |
| FR-08 | If no approved passage answers, say "I couldn't find that in the lab documents." | PRD "Lab documents", U13 |
| FR-09 | Accept an instrument name or an instrument ID. | PRD "Finding equipment" |
| FR-10 | No inquiry changes the schedule. | PRD "Finding equipment", ID §4 |
| FR-11 | Read the schedule again for each availability request, including "Is it free now?" | PRD "Schedule answers", DM "Availability" |
| FR-12 | An availability answer shows instrument, date, time range and lab time zone. | PRD "Schedule answers" |
| FR-13 | List only the active bookings of the selected member. | PRD "Schedule answers" |
| FR-14 | The list shows ID, instrument, date, start, end and status. | PRD "Schedule answers" |
| FR-15 | Look up a booking by ID with the same member filter. | PRD "Schedule answers", U2 |
| FR-16 | Say when no bookings match. | PRD "Schedule answers", PRD-F3 |
| FR-17 | A valid reserve request opens a review. It does not save. | PRD "Reserving", ID §4 |
| FR-18 | The review shows action, member, instrument name and ID, date, time range and lab time zone. | PRD "Review card" |
| FR-19 | A cancellation review also shows the booking ID. | PRD "Review card" |
| FR-20 | Confirm rechecks and then creates one active booking with a new ID. | PRD "Checks", DM "Reserve", U5 |
| FR-21 | The result shows the saved booking ID. | PRD "Result", U5 |
| FR-22 | A repeated Confirm shows the same result and creates no second booking. | PRD "Reserve", ID §3, U8 |
| FR-23 | A cancel request matches one active booking of the selected member. | PRD "Cancel" |
| FR-24 | If two or more bookings match, ask which one, for example "Which one, 10:00 or 15:00?" Open no review. Wait for the answer. | PRD "Clarification", ID §5 |
| FR-25 | Confirm of a cancellation changes only that ID to Cancelled and removes it from the active list. | PRD "Cancel", U3 |
| FR-26 | The cancelled slot is free immediately. All other bookings stay unchanged. | PRD "Cancel", U3 |
| FR-27 | Back closes the review without a change. | PRD-F4, DM "No change", U7 |
| FR-28 | If the slot is taken or the booking is not active, explain what changed. Ask for another time or ID when needed. | PRD "No match or conflict" |
| FR-29 | For another date or duration, explain that only one-hour slots for tomorrow are available. | PRD "No match or conflict" |
| FR-30 | Handle one operation per turn. | PRD "Conversation" |
| FR-31 | Reuse the last instrument, date and slot when the reference is clear. | PRD "Conversation", ID §3, §5 |
| FR-32 | An availability or reserve request without a date or duration uses tomorrow and one hour. The app does not ask. | ID §5 |
| FR-33 | An availability or reserve request without an instrument or time uses a clear context reference. If there is none, the app asks for that detail. | PRD "Finding equipment", ID §5 |
| FR-34 | An answer to a clarification question continues the same request. | ID §3 |
| FR-35 | Show the current member in the selector. | PRD "Member selector" |
| FR-36 | A member switch clears the last instrument, date, slot, pending action and review card. | PRD "Member selector", U11 |
| FR-37 | A member switch or Reset also clears the kept result of the last Confirm. | ID §3 |
| FR-38 | Reset restores B101, B102 and B201 as active, removes all other bookings and clears the session. | PRD "Release scope", ID §5 |
| FR-39 | A fixed clock sets "tomorrow" in one lab time zone. | PRD "Release scope" |
| FR-40 | Each new message closes an open review before the app handles the message. | ID §3, §5 |
| FR-41 | Typed text cannot confirm or change a review. If the member types "confirm", nothing is saved. | ID §3 |
| FR-42 | Write one log entry per turn. A turn is one member message, one Confirm or one Back. | ID §5, DM "Request log" |
| FR-43 | Each entry holds request ID, source IDs, proposed operation, decision and affected record IDs. | PRD "Records", DM "Request log" |
| FR-44 | A turn that ends in an LLM failure also gets a log entry. | ID §5 |
| FR-45 | Export the log as JSON. | PRD "Records", ID §5 |
| FR-46 | A booking record holds booking ID, equipment ID, member ID, start, end and status. | PRD "Records" |
| FR-47 | After a cancellation, the same slot can be booked again with a new ID. | DM "Uniqueness", U15 |

### 4.4 Non-functional and release requirements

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

### 4.5 Business rules

| ID | Rule | Source |
|---|---|---|
| BR-01 | A booking lasts 60 minutes. | ID §1, DM "Slot" |
| BR-02 | A slot starts on the hour. | ID §1, U12 |
| BR-03 | The first start is 08:00 and the last start is 17:00. | ID §1 |
| BR-04 | The booking day is tomorrow from the fixed clock. | ID §1, DM "Slot" |
| BR-05 | The lab time zone is America/New_York. | ID §1 |
| BR-06 | P2 permits two hours for the oscilloscope, but the app offers one hour only. | PRD P2, DM "Slot", ID §1 |
| BR-07 | P1: cancel at any time before the slot starts, with no penalty. Only the owner can cancel. The time limit needs no check. | ID §6 |
| BR-08 | Only P1, P2, P3 and M1 are approved. N1 is excluded. | PRD "Lab documents", DM "Lab document" |
| BR-09 | Three instruments can be booked: OSC-01, CAM-01 and LOG-01. | PRD "What the first release covers" |
| BR-10 | An open review does not hold the slot. | PRD "Reserving", DM "Booking lifecycle" |
| BR-11 | A review does not expire. | ID §3, D05 |
| BR-12 | Reserve needs no active booking in the slot. Cancel needs exactly one owned active match. | D02 "lookup" |

### 4.6 Domain invariants

| ID | Invariant | Source |
|---|---|---|
| INV-01 | A maximum of one active booking exists for each instrument and start time. | PRD "Reserve", DM "Uniqueness", ID §2 |
| INV-02 | Each booking has exactly one member and one instrument. | DM-F1, D06 |
| INV-03 | A booking status is Active or Cancelled only. | DM "Booking lifecycle", ID §2 |
| INV-04 | A cancelled booking keeps its ID and stays in the history. | DM "Uniqueness", D05 |
| INV-05 | Availability is derived from active bookings and is not stored. | DM "Availability", D01 "schedule" |
| INV-06 | A session holds a maximum of one pending action. | DM "Session", ID §3 |
| INV-07 | A pending action is temporary and is not a stored booking status. | ID §3, D05 |
| INV-08 | Each pending action has its own ID and carries the required fields for its type. | ID §3 |

### 4.7 Lifecycle states and transitions

| ID | Transition | Source |
|---|---|---|
| LC-01 | Free slot to reserve review, if the slot is free | D05 |
| LC-02 | Reserve review to Active, if Confirm passes the recheck | D05, DM-F2 |
| LC-03 | Reserve review to not reserved, after Back or a conflict | D05 |
| LC-04 | Active to cancel review, with one owned match | D05 |
| LC-05 | Cancel review to Cancelled, if Confirm passes the recheck | D05, DM-F2 |
| LC-06 | Cancel review to Active, after Back | D05 |
| LC-07 | A member switch, Reset or a new message closes an open review | D05, ID §3 |
| LC-08 | Cancelled is final. A new reservation gets a new ID. | D05 |
| LC-09 | The app clears the pending action after a completed confirmation or a conflict | ID §3 |

### 4.8 User journeys

| ID | Journey | Source |
|---|---|---|
| UJ-01 | Maya: pickup rule, availability, reserve, confirm, list, cancel the 10:00 slot, confirm, check again. No reset. | PRD-F1, D03 |
| UJ-02 | Ambiguous cancellation: ask, answer, review, confirm | PRD "Clarification", S09 |
| UJ-03 | Conflict: another member takes the slot during the review | PRD "Reserving", U9, S10b |
| UJ-04 | Model failure and retry | U14, S13, S13b, S13c |
| UJ-05 | Member switch and Reset | U11, S12b, S12c, S12d |

### 4.9 UI screens and interactions

| ID | Requirement | Source |
|---|---|---|
| UI-01 | One chat pane holds the question, the evidence and the decision. | PRD "The member experience" |
| UI-02 | The start screen shows the booking date, the three instruments, the slot rule and three example questions as plain text. The default member is Maya. | SCR item 2, DES "Start Screen", S02 |
| UI-03 | While a reply is pending, show a waiting state. Send is disabled and the member can type. | SCR "defaults", S03 |
| UI-04 | Citations open and close independently. | PRD "Lab documents", DES "Citation", S04 |
| UI-05 | The availability answer starts with "Free.", "Occupied." or "Occupied by your booking B102." | SCR "defaults", S06 |
| UI-06 | Show the instrument name and ID together. | SCR "defaults" |
| UI-07 | The reservation review states that the slot is not booked and is available to other members. It has Back and Confirm. | PRD-F2, S01 |
| UI-08 | The cancellation review states that the booking stays active until Confirm. | S09, DES "Blocks" |
| UI-09 | The saved block has no buttons. | ID §3, SCR "defaults", S07 |
| UI-10 | A second Confirm shows "Already booked." with the same ID. | SCR "defaults", S07b |
| UI-11 | A closed review stays in the conversation as a record, with no buttons and with the reason. | SCR "defaults", S07c, S09c, S12 |
| UI-12 | Block colors: yellow for pending, blue for booked, white for a record, red for a conflict or model failure. | SCR "defaults", DES |
| UI-13 | A refusal before a review is plain text with no block. It starts with "Not booked." or "Occupied." | SCR "defaults", S10, S11 |
| UI-14 | A cancel request for an inactive own booking gets "Already cancelled." and nothing changes. | S10, DES "Refusal Answer", U10 |
| UI-15 | A lookup of another member's ID gets the same answer as an unknown ID. | SCR "defaults", S08 |
| UI-16 | A conflict at Confirm shows an alert that states the reason and that nothing changed. | S10b, S10c |
| UI-17 | A model failure block states that the bookings did not change and has a Retry button. An invalid reply has a different text. | SCR "defaults", S13, S13b |
| UI-18 | Retry shows "Trying again" and disables Send. | S13c, DES "Waiting Indicator" |
| UI-19 | A member switch clears the conversation. A notice tells the user. | SCR "defaults", S12b |
| UI-20 | Reset asks for confirmation first. "Keep bookings" closes the dialog. | SCR "defaults", S12c |
| UI-21 | After Reset, show the start screen with a notice. | S12d, DES "Notice" |
| UI-22 | The help text "Switching clears the chat" is visible. | DES "Member Selector", S01 |
| UI-23 | The message input grows to 8 lines and then scrolls. | SCR "defaults", DES "Composer" |
| UI-24 | Do not add a calendar or a slot picker. | DES "Don't" |

### 4.10 Authorization and ownership

| ID | Requirement | Source |
|---|---|---|
| AUTH-01 | A member sees only the member's own bookings, in lists and in ID lookups. | PRD "Schedule answers", DM "Member view" |
| AUTH-02 | An occupied slot shows no name, booking ID or other data about the other member. | PRD "Schedule answers", U6, DM "Member view" |
| AUTH-03 | A member can cancel only an own booking. Ownership is checked again at Confirm. | PRD "Cancel", DM "Cancel", ID §2, §6 |
| AUTH-04 | The app adds the member ID from the selector and ignores a member ID from the LLM. | ID §4 |
| AUTH-05 | Confirm and Back must carry the ID of the open review. The app accepts no other ID. | ID §3, D04 |
| AUTH-06 | There is no real sign-in. | PRD "Release scope" |

### 4.11 Architectural constraints

| ID | Constraint | Source |
|---|---|---|
| ARC-01 | The LLM is an open-source model behind a hosted API. | PRD "Simplified product architecture" |
| ARC-02 | Document search, booking functions, schedule and log are local. | PRD "Simplified product architecture", D01 |
| ARC-03 | The schedule is one SQLite file, with the constraints and the partial unique index in ID §2. | ID introduction, §2 |
| ARC-04 | The recheck and the write use one transaction. | ID §2, D02 |
| ARC-05 | Confirm and Back do not call the LLM. They operate when the LLM is not available. | ID §3, D03 |
| ARC-06 | Only Confirm changes the schedule. (Reset restores it.) | ID §4 |
| ARC-07 | Use keyword search. The release needs no embeddings. | ID §5 |
| ARC-08 | Excluded: staff approvals, live calendars, payments, maintenance, uploads, cloud hosting, on-device inference, MCP integrations, more agents. | PRD "Excluded" |
| ARC-09 | Foreign keys are enforced on each connection. | ID §2 |

### 4.12 AI-powered behaviors

| ID | Behavior | Expected verification type | Source |
|---|---|---|---|
| AI-01 | The LLM maps the message to one of five operations, or names the missing details. | Probabilistic for the interpretation. Deterministic for the shape. | ID §4, D07 |
| AI-02 | The app checks each input from the LLM before it uses it. | Deterministic | ID §4, DM "Request log" |
| AI-03 | For a rule question, a second call in the same turn composes the answer from the retrieved passages only. | Probabilistic for faithfulness. Deterministic for the call input. | ID §4, D03 |
| AI-04 | The app, not the LLM, adds the citations. | Deterministic | ID §4, D04 |
| AI-05 | If the passages do not answer, the answer is the U13 sentence. | Probabilistic for the detection. Deterministic for the text. | ID §4, U13 |
| AI-06 | The LLM resolves "it" and similar references from the session context. | Probabilistic | PRD "The member experience", ID §5 |
| AI-07 | The sources give no evaluation threshold for any probabilistic behavior. | Open point | All sources |

### 4.13 Failure and recovery

| ID | Requirement | Source |
|---|---|---|
| FAIL-01 | An LLM timeout or outage shows an error, leaves the schedule unchanged and offers a retry. | PRD "Result", ID §5, U14 |
| FAIL-02 | An invalid LLM response does the same. | ID §5, S13b |
| FAIL-03 | If a check fails or the index rejects the insert, roll back and tell the member. | ID §2 |
| FAIL-04 | If the cancel statement changes no row, tell the member that the booking is no longer active. | ID §2, U10 |
| FAIL-05 | With two confirmations of the same slot, exactly one succeeds. The other member sees that the slot is taken. | U9, D02 |
| FAIL-06 | A failure of the second LLM call for a rule question is also an LLM failure. (Derived from ID §4 and §5.) | ID §4, §5 |
| FAIL-07 | The sources define no behavior for a schedule (SQLite) error. NFR-09 needs it to be reported separately. | PRD "Release checklist", open point |

### 4.14 Source conflicts and open points found before the backlog review

| ID | Point | Sources |
|---|---|---|
| SC-01 | The PRD permits reuse of the pending action. ID §3 replaces this rule. The precedence rule resolves the conflict. | PRD "Conversation", ID §3 |
| SC-02 | The PRD asks for missing details. ID §5 uses defaults for date and duration. The precedence rule resolves the conflict. | PRD "Finding equipment", ID §5 |
| SC-03 | D04 says that the pending action clears "after a confirmed change, Back, a member switch, Reset or a new request". It omits the conflict event in ID §3. | D04 card, ID §3 |
| SC-04 | S12 says "You sent a new request." ID §3 closes the review for each new message. | S12, ID §3 |
| SC-05 | D07 gives `list(id: MemberId)` only. ID §4 gives an optional booking ID. | D07, ID §4 |
| SC-06 | ID §4: "The application adds the citations." D04: "The citations are the ranked passages." The sources do not say which citations appear when an unrelated passage ranks second, or when the answer is the U13 sentence. S05 shows no citation there. | ID §4, D04, S05, DES "Not-found Answer" |
| SC-07 | The sources do not say if Reset clears the request log. ID §5 names bookings and session only. | ID §5, D08 |
| SC-08 | The sources do not say who exports the log or how. SCR records that no control exists. | SCR "Content that the sources do not give" |
| SC-09 | A lookup by ID of an own cancelled booking has no defined answer. ID §4 reads active bookings only. S10 gives "Already cancelled." for a cancel request only. | ID §4, S10 |
| SC-10 | A second Confirm of a cancellation has two candidate results: the same result (ID §3) or "no longer active" (ID §2). ID §3 covers "the last confirmed action", thus also a cancellation. | ID §2, §3 |
| SC-11 | The sources do not define what Retry is for the log: a new turn or the same turn. | ID §5, S13c |
| SC-12 | The surface brief gives vermilion `#e0401c`. DESIGN.md gives `#b8300f`. | surface brief, DES |
| SC-13 | The PRD leaves P2 and P3 passage text open. The screens show sample text. | SCR "Content that the sources do not give" |
| SC-14 | The sources do not give the demo date or the format of a new booking ID. | SCR, D09 |

## 5. Verification methodology

1. Read all original sources and images. Write the reference inventory.
2. Compare the current sources with the copy from before the Q-01 to Q-08 edits.
3. Read all backlog files and all 251 criteria in full.
4. Map each inventory item to the backlog by meaning. Open the source passage for each item with a possible difference.
5. Check each owner decision for correct application, a decision label and conflicts with the sources.
6. Run new scripts for identifiers, links, counts, dependencies, cycles and traceability links. No author script was used.
7. Check each finding again against the files. Remove findings without support.

Coverage values:

- **Covered**: a criterion, a rule, a cross-cutting requirement or a verification obligation states the full requirement.
- **Partial**: the backlog states a part, or a statement in the backlog weakens the requirement.
- **Uncovered**: no backlog item states the requirement.

## 6. Coverage analysis

### 6.1 Totals

| Category | Total | Covered | Partial | Uncovered |
|---|---|---|---|---|
| Functional requirements | 47 | 43 | 4 | 0 |
| Non-functional and release requirements | 13 | 12 | 1 | 0 |
| Business rules | 12 | 12 | 0 | 0 |
| Domain invariants | 8 | 8 | 0 | 0 |
| Lifecycle transitions | 9 | 9 | 0 | 0 |
| User journeys | 5 | 5 | 0 | 0 |
| UI screens and interactions | 24 | 20 | 4 | 0 |
| Authorization and ownership | 6 | 5 | 1 | 0 |
| Architectural constraints | 9 | 8 | 0 | 1 |
| AI-powered behaviors | 7 | 5 | 2 | 0 |
| Failure and recovery | 7 | 6 | 1 | 0 |
| **Total** | **147** | **133** | **13** | **1** |

Actors (4) and capabilities (9) are not in these totals. All 13 are represented.

### 6.2 Coverage matrix

| Reference ID | Result | Backlog evidence |
|---|---|---|
| FR-01 | Covered | SR-011, SR-012. AC-001-07, AC-001-08 |
| FR-02 | Covered | SR-012. AC-001-08, AC-002-01 to AC-002-04 |
| FR-03 | Covered | SR-013. AC-001-09, AC-002-02 |
| FR-04 | Partial | SR-016. AC-001-01 checks two of the four P1 terms (F-11) |
| FR-05 | Covered | SR-017. AC-001-02 |
| FR-06 | Covered | SR-018. AC-001-03, AC-001-10 |
| FR-07 | Covered | SR-019. AC-001-04 |
| FR-08 | Covered | SR-014. AC-003-01 to AC-003-03 |
| FR-09 | Covered | SR-005. AC-004-01, AC-007-01 |
| FR-10 | Covered | SR-020. AC-001-10, AC-004-08, AC-005-07, AC-006-07 |
| FR-11 | Covered | SR-021. AC-004-07 |
| FR-12 | Covered | SR-022. AC-004-02 to AC-004-04 |
| FR-13 | Covered | SR-025. AC-005-02 to AC-005-04 |
| FR-14 | Covered | SR-025. AC-005-02 |
| FR-15 | Covered | SR-026. AC-006-02, AC-006-05 |
| FR-16 | Covered | SR-027. AC-005-06, AC-006-03 |
| FR-17 | Covered | SR-031. AC-007-02, AC-007-07 |
| FR-18 | Covered | SR-032. AC-007-03, AC-012-06 |
| FR-19 | Covered | SR-049. AC-012-06 |
| FR-20 | Covered | SR-034, SR-038. AC-009-01 |
| FR-21 | Covered | SR-038. AC-009-02 |
| FR-22 | Covered | SR-036, SR-037. AC-009-06, AC-009-07 |
| FR-23 | Covered | SR-047. AC-012-03 to AC-012-05 |
| FR-24 | Covered | SR-048. AC-012-08 to AC-012-10 |
| FR-25 | Covered | SR-050, SR-051, SR-075. AC-013-01, AC-013-03, AC-013-05 |
| FR-26 | Covered | SR-050, SR-051. AC-013-02, AC-013-04 |
| FR-27 | Covered | SR-040. AC-011-01, AC-011-02, AC-012-13, AC-012-14 |
| FR-28 | Covered | SR-039, SR-052. AC-010-01, AC-012-12, AC-014-01. See F-08 and F-24 for small gaps |
| FR-29 | Covered | SR-030. AC-008-05, AC-008-06 |
| FR-30 | Covered | SR-002. AC-020-02, AC-020-09 |
| FR-31 | Partial | SR-003. AC-015-01 to AC-015-05. No criterion for a cancel request (F-03) |
| FR-32 | Covered | BR-23. AC-016-04 to AC-016-06 |
| FR-33 | Partial | SR-004, BR-23. The rule omits the "clear reference" condition (F-01) |
| FR-34 | Covered | AC-012-10, AC-016-10, AC-016-11 |
| FR-35 | Covered | SR-054. AC-021-01, AC-021-02 |
| FR-36 | Covered | SR-055. AC-021-05, AC-021-06 |
| FR-37 | Covered | AC-021-08, AC-022-08 |
| FR-38 | Covered | SR-059, SR-060. AC-022-03 to AC-022-06 |
| FR-39 | Covered | SR-058. AC-023-01, AC-023-07, AC-023-08 |
| FR-40 | Covered | SR-043. AC-017-01, AC-017-02 |
| FR-41 | Covered | AC-017-04, AC-017-05 |
| FR-42 | Covered | SR-064, BR-25. AC-024-01 to AC-024-03 |
| FR-43 | Partial | SR-064. Two entry types have no expected value for one item (F-13) |
| FR-44 | Covered | AC-024-04 |
| FR-45 | Covered | SR-065, SR-066. AC-025-01, AC-025-05 |
| FR-46 | Covered | SR-063. AC-009-03 |
| FR-47 | Covered | SR-046. AC-009-08 |
| NFR-01 | Covered | NFR-09, cross-cutting |
| NFR-02 | Covered | NFR-09, cross-cutting |
| NFR-03 | Covered | SR-001. AC-015-11 |
| NFR-04 | Partial | NFR-09 in general form. The three build requirements have no trace (F-10) |
| NFR-05 | Covered | NFR-10 through SRC-07, cross-cutting |
| NFR-06 | Covered | SR-067, verification obligation |
| NFR-07 | Covered | SR-068, verification obligation |
| NFR-08 | Covered | SR-067, verification obligation. US-022 value statement |
| NFR-09 | Covered | SR-069, verification obligation |
| NFR-10 | Covered | NFR-08, SR-070 |
| NFR-11 | Covered | NFR-08, SR-070 |
| NFR-12 | Covered | SR-069, verification obligation |
| NFR-13 | Covered | "Values that the first sources did not set". No latency requirement was invented |
| BR-01 | Covered | BR-02. AC-007-02, AC-008-06 |
| BR-02 | Covered | BR-04. AC-008-02 |
| BR-03 | Covered | BR-04. AC-008-03, AC-008-04, AC-004-05 |
| BR-04 | Covered | BR-03. AC-008-05 |
| BR-05 | Covered | AC-023-08 |
| BR-06 | Covered | BR-18. AC-001-02, AC-008-06 |
| BR-07 | Covered | BR-21, BR-06. AC-013-07. See F-11 for the answer text |
| BR-08 | Covered | BR-16. AC-001-07, AC-003-04 |
| BR-09 | Covered | SR-028. AC-007-02, AC-023-02 |
| BR-10 | Covered | BR-09. AC-007-08, AC-007-09 |
| BR-11 | Covered | BR-11. AC-017-10. See F-14 |
| BR-12 | Covered | AC-008-07, AC-008-08, AC-012-05, AC-012-08 |
| INV-01 | Covered | BR-01. AC-010-02, AC-010-04 |
| INV-02 | Covered | BR-02. AC-009-03 |
| INV-03 | Covered | BR-13. AC-009-01, AC-013-06 |
| INV-04 | Covered | BR-13. AC-013-06 |
| INV-05 | Covered | ARC-06, BR-05 |
| INV-06 | Covered | BR-10. AC-017-06 |
| INV-07 | Covered | SR-045. AC-007-07 |
| INV-08 | Covered | Entity table in source-analysis.md. AC-017-09 |
| LC-01 | Covered | AC-007-02 |
| LC-02 | Covered | AC-009-01 |
| LC-03 | Covered | AC-010-02, AC-011-01 |
| LC-04 | Covered | AC-012-03 |
| LC-05 | Covered | AC-013-01 |
| LC-06 | Covered | AC-012-13 |
| LC-07 | Covered | AC-017-01, AC-017-02, AC-021-06, AC-022-06 |
| LC-08 | Covered | AC-009-08 |
| LC-09 | Covered | AC-010-05, AC-010-06, AC-014-04, AC-013-08 |
| UJ-01 | Covered | SR-067, verification obligation. Each step has criteria |
| UJ-02 | Covered | AC-012-08, AC-012-02, AC-012-10 |
| UJ-03 | Covered | AC-010-01, AC-010-04 |
| UJ-04 | Covered | AC-019-01, AC-019-06 |
| UJ-05 | Covered | US-021, US-022 |
| UI-01 | Covered | AC-015-11 |
| UI-02 | Covered | AC-023-01 to AC-023-05, AC-021-01 |
| UI-03 | Covered | AC-018-01 to AC-018-03 |
| UI-04 | Covered | AC-002-03, AC-002-04 |
| UI-05 | Covered | AC-004-02 to AC-004-04 |
| UI-06 | Partial | Checked in three answer criteria only (F-10) |
| UI-07 | Partial | AC-007-06. The statement about other members has no criterion (F-10) |
| UI-08 | Covered | AC-012-07 |
| UI-09 | Covered | AC-009-05, AC-013-08 |
| UI-10 | Covered | AC-009-06 |
| UI-11 | Covered | AC-011-02, AC-012-14, AC-017-03 |
| UI-12 | Covered | NFR-10, cross-cutting |
| UI-13 | Covered | AC-008-02, AC-008-07. The absence of a block is in NFR-10 only |
| UI-14 | Covered | AC-012-12 |
| UI-15 | Covered | AC-006-04 |
| UI-16 | Covered | AC-010-01, AC-014-01 |
| UI-17 | Covered | AC-019-01, AC-019-03 |
| UI-18 | Covered | AC-019-06 |
| UI-19 | Covered | AC-021-02, AC-021-04 |
| UI-20 | Covered | AC-022-01, AC-022-02 |
| UI-21 | Covered | AC-022-09, AC-023-05 |
| UI-22 | Partial | US-021 "Expected behavior" only. No criterion (F-10) |
| UI-23 | Partial | NFR-10 through SRC-07 only (F-10) |
| UI-24 | Covered | EPIC-02 "Out of scope", US-004 "Exclusions" |
| AUTH-01 | Covered | BR-06. AC-005-03, AC-006-04 |
| AUTH-02 | Covered | BR-07. AC-004-03, AC-008-07, AC-010-03 |
| AUTH-03 | Covered | AC-012-11, AC-013-07 |
| AUTH-04 | Covered | BR-19. AC-020-07, AC-020-08 |
| AUTH-05 | Partial | Confirm: AC-017-08, AC-017-09. Back has no criterion (F-04) |
| AUTH-06 | Covered | SR-057. AC-021-03 |
| ARC-01 | Covered | ARC-01 |
| ARC-02 | Covered | ARC-02 |
| ARC-03 | Covered | ARC-04, BR-01, BR-04 |
| ARC-04 | Covered | NFR-01. AC-010-04 |
| ARC-05 | Covered | NFR-04. AC-019-08 to AC-019-10 |
| ARC-06 | Covered | BR-08. AC-020-05 |
| ARC-07 | Covered | ARC-05 |
| ARC-08 | Covered | source-analysis.md section 8 |
| ARC-09 | Uncovered | No item (F-25) |
| AI-01 | Covered | SR-008, NFR-11. AC-020-01, AC-020-03 |
| AI-02 | Covered | NFR-06. AC-020-03, AC-020-04 |
| AI-03 | Covered | SR-074. AC-001-06, AC-001-07 |
| AI-04 | Partial | No item says that the application adds the citations (F-02) |
| AI-05 | Covered | AC-003-01 to AC-003-03 |
| AI-06 | Partial | AC-015-01 to AC-015-05. No criterion for a cancel request (F-03) |
| AI-07 | Covered | Closed by Q-26: five runs, all five must pass |
| FAIL-01 | Covered | SR-006. AC-019-01, AC-019-02 |
| FAIL-02 | Covered | SR-007. AC-019-03 |
| FAIL-03 | Covered | AC-010-02, AC-010-04 |
| FAIL-04 | Covered | AC-014-01, AC-014-02 |
| FAIL-05 | Covered | AC-010-04 |
| FAIL-06 | Covered | AC-019-04 |
| FAIL-07 | Partial | BR-34. AC-009-09, AC-013-11. The review state is open (F-07) |

## 7. Detailed findings

Verification dimensions: A completeness, B correctness, C scope, D cross-document consistency, E criteria quality, F story quality, G classification, H traceability, I dependencies and readiness.

### 7.1 MAJOR

#### F-01 BR-23 omits the "clear reference" condition

| Field | Content |
|---|---|
| Severity | MAJOR |
| Dimension | B, D |
| Affected | BR-23. US-016 "Expected behavior" step 3. US-015 step 4. AC-015-06, AC-016-07, AC-016-08, AC-016-09 |
| Source | ID §5: "Use the session context if the reference is clear. If not, ask for that detail." Screen `06-availability` |
| Backlog text | BR-23: "The application asks only for a missing instrument or time that the context does not give." US-016: "It does this only if the context does not give the detail (US-015)." |
| Description | The rule tests if the context has a value. The source tests if the member referred to that value. These tests give different results when the context has a value and the message has no reference to it. |
| Evidence | On `06-availability`, Maya asks about the thermal camera at 3 pm. She then asks "Is the oscilloscope free tomorrow?" The answer is "What time?" The context contains 15:00, so BR-23 says that the application does not ask. AC-015-06 requires the LLM to name the time as missing in this case. No criterion says what the application then does. AC-016-07 to AC-016-09 apply only if "the session context contains no slot" or no instrument. `business-rules.md` says that it is "the only place that states a rule in full". |
| Effect | An application that obeys BR-23 fills in 15:00. It answers for, or opens a review for, a time that the member did not give. |
| Expected correction | Add the condition "when the reference is clear" to BR-23 and US-016. Add a deterministic criterion: the LLM names a detail as missing while the context holds an old value, and the application asks. |
| Human input | No. The source and the approved screen agree. |

### 7.2 MINOR

#### F-02 Two decisions on citations need more than D01 gives, and the backlog does not say so

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | D, H |
| Affected | BR-17, BR-24, AC-001-11, AC-001-12, AC-001-13, EPIC-01 "Source points replaced or extended" |
| Source | D01, node "Document search": "Ranks matches and returns up to two passages." ID §4: "The application adds the citations." D07: `compose` returns `string` |
| Description | AC-001-12 and AC-001-13 require different replies for a part that the documents do not cover and a part that a third document covers. With two returned passages, the LLM cannot see that a third document has the answer. Q-29 also needs a statement of which passages support the answer. ID §4 gives the citations to the application, but the backlog does not say how the two statements fit. |
| Evidence | AC-001-13: "the answer does not say that the remaining part is not in the lab documents". The EPIC-01 table lists D04 and ID §4, but not D01. `README.md` says that these tables list the points where the backlog applies. No backlog file quotes the two-passage limit of D01. |
| Expected correction | Record D01 as a replaced point, or limit AC-001-13. State who decides which retrieved passages are cited. |
| Human input | Yes |

#### F-03 No criterion for a cancel request that refers to the context

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | A |
| Affected | US-012, US-015, SR-003 |
| Source | PRD "Interaction requirements", Conversation: reuse the last instrument, date and slot "when the reference is clear". ID §3: "The last instrument, date and slot stay available as context." |
| Description | The source rule applies to the full conversation. US-015 checks references for rule questions, availability and reservations. No story checks a cancel request such as "Cancel it" after a saved booking. |
| Evidence | US-016 excludes cancel requests: "A cancel request does not use these defaults or these questions. US-012 gives its behavior." US-012 has no criterion with a context reference. AC-012-09 covers only a request "without other details". With two camera bookings, the difference is a direct review or the question "Which one, 10:00 or 15:00?" |
| Expected correction | Add one PROBABILISTIC criterion for the interpretation and state the expected match. |
| Human input | No |

#### F-04 A Back for a review that is not open has no requirement

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | A |
| Affected | BR-36, US-011, US-012, US-017 |
| Source | ID §3: "Confirm and Back send the `PendingActionID`. The application accepts only the ID of the open review." |
| Description | The source rule covers the two buttons. The backlog applies it to Confirm only. |
| Evidence | BR-36: "A Confirm of a review that is not open saves nothing." AC-017-09 checks that a late Confirm does not affect the open review. No criterion checks a late Back. A late Back can close the wrong review. It cannot change the schedule. |
| Expected correction | Extend BR-36 to Back. Add a criterion that a Back for an earlier review leaves the open review open. |
| Human input | Yes, for the reply to the member |

#### F-05 A request with a missing time and a rule violation has no defined result

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | D, E |
| Affected | AC-016-07, US-008 "Preconditions", BR-37, BR-38 |
| Source | Screen `11-refusals`, fourth message: "Reserve it for two hours." Answer: "Not booked. BorrowBay books one-hour slots only. Ask for one hour." |
| Description | On this screen, the three earlier requests were refused. Under BR-38, no valid slot is in the context, so the time is missing. AC-016-07 then requires the question for the time. The approved screen shows the refusal. |
| Evidence | US-008 applies only if "the request gives an instrument and a start time, or the conversation context gives them". US-016 sends "another date or duration" to US-008. Thus no story defines this case. |
| Expected correction | State which check comes first: the slot rules or the missing detail. |
| Human input | Yes |

#### F-06 BR-38 and AC-015-08 disagree on what sets the context

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | D, E |
| Affected | BR-38, AC-015-08, AC-015-14 |
| Source | Screen `10d-rebooked`: "Cancel booking B103.", then "Reserve it again." Decision Q-35 |
| Description | AC-015-08 sets the context from a booking ID. BR-38 permits only a request that "names an instrument or a valid slot". The request "Cancel B101" names neither. |
| Evidence | AC-015-08 is correct against the screen. It covers SR-003 only and has no link to BR-38. The rule file is the only full statement of a rule, so the rule is incomplete. The time of the change is also open: AC-015-08 checks it after Confirm only. US-012 implies it after Back. |
| Expected correction | Add the booking of a cancellation review to BR-38 and state when it sets the context. |
| Human input | Yes, because BR-38 records an owner decision |

#### F-07 The state after a storage failure is not complete

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | A, E |
| Affected | BR-11, BR-25, BR-34, AC-009-09, AC-013-11, AC-022-13, AC-004-11 and the equal read-failure criteria |
| Source | Decision Q-25. ID §3, list of events that clear the pending action. ID §5, one entry per turn |
| Description | Three points are open. (1) The criteria do not say if the review stays open with Back and Confirm after a failed save. (2) BR-25 says "Each Retry creates its own entry", but a Reset creates no entry. The result for a Retry of a Reset is not clear. (3) No criterion says what Retry repeats after a read failure. |
| Evidence | BR-11 does not list a storage failure. AC-009-09 checks the message, the schedule and Retry only. AC-024-12 checks Retry after an LLM failure only. |
| Expected correction | State the review state, the log entry and the action of Retry for each storage failure. |
| Human input | Yes |

#### F-08 AC-012-11 does not state the expected answer

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | E |
| Affected | AC-012-11, BR-30 |
| Source | PRD "No match or conflict": "Ask for another time or ID when needed." Decision Q-17 |
| Description | The criterion compares the answer for B201 with the answer for B999. It lists what the answer must not contain. No criterion says what a cancel request with an unknown ID gets. |
| Evidence | AC-012-16 covers a request by instrument only. AC-006-03 covers a lookup only. An answer without useful content passes AC-012-11. |
| Expected correction | State that the answer says that the member has no active booking with that ID. State if it asks for another ID. |
| Human input | No |

#### F-09 A repeated cancellation Confirm can show an incorrect slot state

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | D, E |
| Affected | BR-12, AC-013-09, AC-013-10 |
| Source | Decision Q-19. BR-05 and DM "Availability": check the schedule for each availability query |
| Description | AC-013-03 requires a result that says "the slot is free". Q-19 requires the same result for a repeated Confirm. In AC-013-10, Leo booked the slot between the two Confirms. The same result is then incorrect. |
| Evidence | AC-013-10 checks the bookings only. It does not state the message. |
| Expected correction | State the message for AC-013-10. |
| Human input | Yes |

#### F-10 Approved screen behavior has no requirement or no criterion

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | A, H |
| Affected | `source-analysis.md` section 3, US-007, US-009 to US-014, US-018, US-021, US-022, US-023 |
| Source | See the table below. Q-02 approves the behavior on the screens and in the SCR defaults |
| Description | Six source points have no source requirement (SR) or no criterion. |
| Evidence | See the table below. |
| Expected correction | Add each point to an SR and a criterion, or name it below NFR-09 or NFR-10. |
| Human input | No |

| Source point | State in the backlog |
|---|---|
| Review text "This slot is still available to other members." (PRD-F2, S01) | AC-007-06 checks only that the slot is not booked yet |
| "Instrument names: Show the name and the ID together." (SCR defaults) | No SR. Only AC-004-02, AC-007-03 and AC-012-06 check the two values in an answer. AC-005-02, AC-006-02, AC-008-07, AC-009-02, AC-010-01, AC-011-02, AC-012-14 and AC-013-03 check the ID only |
| Help text "Switching clears the chat" (DES, S01) | US-021 "Expected behavior" only |
| "The input grows to 8 lines, then it scrolls." (SCR defaults) | No SR and no criterion |
| "Requirements for the build": focus stays in the Reset dialog, focus order, Shift+Tab to Confirm (SCR) | Not named. NFR-09 is general |
| Text that the data is sample data (all screens) | US-023 step 5. AC-023-01 checks the date only |

#### F-11 AC-001-01 checks two of the four P1 terms

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | E |
| Affected | AC-001-01, SR-016 |
| Source | PRD source table P1: "Explain the cancellation terms stated in the policy." ID §6, P1: four sentences |
| Description | P1 also says that the slot becomes available immediately and that only the owner can cancel. An answer without these terms passes. |
| Evidence | Screen `05-rule-answers` includes the immediate release. The US-001 topic table lists only "Any time before the slot starts, no penalty". |
| Expected correction | List the P1 terms that a correct answer must contain. |
| Human input | No |

#### F-12 The change of the release gate has no note against ID §7

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | D, H |
| Affected | Q-26, SR-068, `open-questions.md` "Source points that this backlog replaces or extends" |
| Source | ID §7: "U1 to U6 in the PRD stay the release target. Run U7 to U15 in addition." |
| Description | Q-26 makes U7 to U15 a release gate. This changes ID §7. The table of replaced points names ID §7 only for the apostrophe in U13. |
| Evidence | `README.md`: "U1 to U15 must all pass before the release (Q-26)." No table shows the difference from the source. |
| Expected correction | Add ID §7 to the table. |
| Human input | No |

#### F-13 Two log values have no expected result

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | E |
| Affected | AC-024-04, AC-024-10, AC-024-11, BR-25 |
| Source | PRD "Records": export "proposed operation, decision" for each turn. DM "Request log" |
| Description | (1) No criterion gives the decision for a turn that ends in an LLM failure. (2) No criterion gives the proposed operation in the entry of a Confirm. |
| Evidence | AC-024-04 checks only that "the entry has a request ID". AC-024-13 says that the proposed operation is empty for a Back. AC-024-10 and AC-024-11 say nothing about it for a Confirm. |
| Expected correction | State the two values by meaning. |
| Human input | Yes |

#### F-14 AC-017-10 has no measurable period

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | E |
| Affected | AC-017-10 |
| Source | ID §3: "A review does not expire." |
| Description | The criterion says "after a period without a message". It gives no length, so a test cannot give a repeatable pass or fail. |
| Evidence | Text of AC-017-10. |
| Expected correction | Set a representative period, or state a different observable check. |
| Human input | Yes, for the period |

#### F-15 AC-023-01 can require a weekday that no screen shows

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | C, E |
| Affected | AC-023-01 |
| Source | Screens `02-start`, `12b-member-switch` and `12d-after-reset` show "January 15". DES "Start Screen" names the booking date only |
| Description | The last line says "the booking day is Friday, January 15". It is not clear if the pane must show "Friday". |
| Evidence | Q-09 sets the weekday as a fact. It does not ask for a display of the weekday. |
| Expected correction | Say if the weekday is test data or displayed text. |
| Human input | Yes |

#### F-16 The dependency rule is not applied in the same way to all stories

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | I |
| Affected | `dependencies.md`, US-005, US-006, US-007, US-024 |
| Source | None. This is a defect in the backlog only |
| Description | US-009 depends on US-013 because one criterion needs a cancelled booking. Other stories have the same need and no dependency. |
| Evidence | AC-005-05, AC-005-08 and AC-006-06 need a confirmed reservation (US-009). AC-005-04 and AC-006-08 need a cancelled booking (US-013). AC-024-06 and AC-024-15 need a switch or a Reset (US-021, US-022). AC-007-09 needs Confirm (US-009), and US-009 depends on US-007. The statement "The dependencies contain no cycle" is correct only because this need is not recorded. |
| Expected correction | Define if a dependency applies to a story or to one criterion. Then apply the rule to all stories. |
| Human input | No |

#### F-17 The acceptance case map omits the interpretation half

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | H |
| Affected | `backlog.md` "Acceptance cases", traceability file `acceptance_cases` |
| Source | PRD U2, U3, U5 and U6. Each case starts with a member action in the chat |
| Description | The backlog splits each LLM behavior into an interpretation criterion and an application criterion. U12 maps to the two halves. U2, U3, U5 and U6 map to the application half only. |
| Evidence | U2 is "As Maya, look up B101." AC-006-01 checks exactly this message, but U2 maps to AC-006-02 only. AC-007-01 is the same case for U5. AC-012-01 is the same case for U3. |
| Expected correction | Add the interpretation criteria to the map. Q-26 makes these cases a release gate, so the map must be complete. |
| Human input | No |

#### F-18 The approval state of the supporting files is not clear

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | I |
| Affected | `business-rules.md`, `non-functional-requirements.md`, `source-analysis.md`, `source-register.md`, NFR-10 |
| Source | `source-register.md`: SRC-07 (DESIGN.md) has the approval evidence "None" |
| Description | Four files say "Status: DRAFT". The approved stories cite their rules. NFR-10 has SRC-07 as its only source, and its gate column shows no open point. |
| Evidence | `business-rules.md` line 3: "Stage A output. Status: DRAFT". `README.md` records the approval of the stories only. `backlog.md` notes the missing approval of SRC-07 for AC-002-03 and AC-002-04, but not for NFR-10. |
| Expected correction | The owner states the approval of the rules, the NFRs and DESIGN.md. |
| Human input | Yes |

#### F-19 Some labels present decisions as explicit source statements

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | H |
| Affected | `derivation: explicit` in all 25 stories. SR-068, SR-069 |
| Source | ID §7 and PRD "Release checklist" do not contain the added parts |
| Description | Class E means "explicit in an approved source". SR-068 says "They must pass before the release". SR-069 says "in the release results". These parts come from Q-26 and Q-24. All stories have the value "explicit", but many criteria come only from decisions or from derived requirements. |
| Evidence | US-008, US-012 and US-021 include SR-073, SR-072 and SR-071, which have class D. `README.md` does not define `derivation`. The rule files do show the Q identifiers, so the decisions remain traceable. |
| Expected correction | Define `derivation` and use a value for decisions and derived content. |
| Human input | No |

### 7.3 OBSERVATION

| ID | Dimension | Affected | Source | Description and evidence | Expected correction | Human input |
|---|---|---|---|---|---|---|
| F-20 | D | Q-35, BR-38, AC-015-12, AC-015-13 | ID §5 | After a refused request for LOG-01 at 10:30, the context holds LOG-01 and the older 10:00. The member never requested this combination. "Reserve it" can then open a review for LOG-01 at 10:00. The review protects the schedule. The effect is larger while F-01 is open | The owner confirms that this combination is acceptable | Yes |
| F-21 | C, I | `dependencies.md` "Proposed sequence" | ID §8 "Implementation order" | The section says "No source sets it". ID §8 gives an approved order of components, and the backlog does not mention it. `README.md` says that the backlog is not an implementation plan. The sequence itself has no error and has the label "proposal" | Refer to ID §8 or remove the section | No |
| F-22 | D | D04, D05, `12-replaced-review`, DES, AC-017-03 | ID §3, Q-04 | The edit for Q-04 changed "new request" to "new message" in ID only. D04, D05, SCR, DES and S12 still say "new request". BR-11 cites D04 and D05. AC-017-03 requires the reason "Maya sent a new request", also for "yes". The D04 card also omits a conflict as an event that clears the pending action. The edit for Q-03 added the text "The citations are the ranked passages" to D04. Q-29 now replaces that text | The owner decides if the sources get a correction | Yes |
| F-23 | E, F | US-012, US-019, US-021, US-024 and about 35 criteria | None | US-012 has 17 criteria. It includes interpretation, match, question, review, refusal and Back. The reservation side uses four stories for the same content. About 35 criteria hold two or more cases, for example AC-004-09 and AC-020-10. Each case can be checked, but one result for the criterion hides a single failure | Report a result for each case | No |
| F-24 | A | AC-008-08, AC-008-09 | PRD "No match or conflict", S10 | The source asks for another time when the slot is taken. AC-008-07 checks this. AC-008-08 and AC-008-09 check only the state "occupied" | Use the same expected answer | No |
| F-25 | A | ARC-04, BR-02 | ID §2: "Run `PRAGMA foreign_keys = ON` on each connection." | No backlog item names this constraint. It is an implementation detail, and ID stays an approved input. The recheck of the member and of the slot rules at Confirm (ID §2, step 2) is in US-009 "Expected behavior" but has no criterion | Refer to ID §2 as a whole in ARC-04 | No |
| F-26 | E | AC-013-07 | ID §2, §3 | A Confirm carries the ID of a pending action, not a booking ID. The interface cannot create a cancellation of B201 for Maya. The criterion is useful for the booking service only. It gives no expected reply | State that the check is at service level | No |

## 8. Missing requirements

| Reference | Missing content | Finding |
|---|---|---|
| ID §5, S06 | The "clear reference" condition for context values | F-01 |
| PRD "Conversation", ID §3 | A context reference in a cancel request | F-03 |
| ID §3 | The review ID check for Back | F-04 |
| S01, SCR, DES | Six screen points | F-10 |
| ID §6, P1 | Two P1 terms in the expected answer | F-11 |
| PRD "Records" | Two log values | F-13 |
| ID §2 | Foreign key enforcement | F-25 |

No actor, capability, journey, lifecycle transition or acceptance case is missing.

## 9. Unsupported requirements

| Item | Assessment |
|---|---|
| AC-023-01, "Friday" as displayed text | No source and no decision asks for it. The text is ambiguous (F-15) |
| `dependencies.md` "Proposed sequence" | No source or decision asks for it. It has the label "proposal" (F-21) |

No other item without support was found. These items have no source statement but have a recorded decision: BR-26 to BR-44, NFR-11 and NFR-12 thresholds, the 30-second timeout, the export command and the demo date. The thresholds are not arbitrary, because Q-22 and Q-26 record them.

## 10. Source-document conflicts

### 10.1 Conflicts between the sources

| Point | Handling in the backlog |
|---|---|
| SC-01, reuse of the pending action | Correct. ID §3 applies, and the difference is recorded |
| SC-02, questions for missing details | The default is correct. The context condition is not (F-01) |
| SC-03 and SC-04, words for the events that close a review | Not recorded (F-22) |
| SC-05, `list(id: MemberId)` in D07 without a booking ID | Not recorded. No effect on behavior, because ID says that method names are design choices |
| SC-06, which passages are cited | Closed by Q-29. D01 is not recorded (F-02) |
| SC-07 to SC-11 | Closed by Q-20, Q-23, Q-18, Q-19 and Q-22 |
| SC-12, two values for vermilion | Not recorded. The brief is a supporting file. DESIGN.md and the CSS agree |
| SC-13 and SC-14 | Closed by Q-11, Q-09 and Q-10 |

### 10.2 Conflicts between a decision and a source

| Decision | Source | Recorded in the backlog |
|---|---|---|
| Q-26 | ID §7 | No (F-12) |
| Q-29, Q-43 | D01, ID §4 | In part (F-02) |
| Q-35 with AC-016-07 | S11 | No (F-05) |
| Q-19 | BR-05 | No (F-09) |
| Q-15, Q-16, Q-21, Q-23, Q-25, Q-30, Q-31, Q-33 | ID, D04, SCR | Yes |

### 10.3 Source edits for Q-01 to Q-08

- The two Word files are identical to the backup.
- D06, D08, D09, D10 and the 25 screen files did not change.
- The edits in ID, D01 to D05, D07, SCREENS.md, DESIGN.md, PRODUCT.md and the catalog agree with the recorded decisions.
- No edit adds a product capability. The remaining inconsistencies are in F-22.
- The bundled HTML files contain the edited text of the JSON files.

## 11. Acceptance criteria quality assessment

All 251 criteria were read. Each criterion has Given, When and Then parts. The front matter and the body agree for all identifiers, titles and classes.

| Quality | Result |
|---|---|
| Observable and verifiable | Sufficient for most criteria. Exceptions: AC-017-10 (F-14), AC-012-11 (F-08) |
| Unambiguous | Exception: AC-023-01 (F-15) |
| Complete expected result | Exceptions: AC-001-01 (F-11), AC-013-10 (F-09), AC-024-04, AC-024-10 and AC-024-11 (F-13), AC-009-09, AC-013-11 and AC-022-13 (F-07), AC-008-08 and AC-008-09 (F-24) |
| Boundary conditions | Good for the slot rules: AC-004-05, AC-004-06, AC-008-02 to AC-008-04. The gap is a missing detail with a context value (F-01) |
| Consistent with the rules | Exceptions: AC-015-06 against BR-23 (F-01), AC-015-08 against BR-38 (F-06), AC-016-07 against S11 (F-05) |
| Free from implementation detail | Sufficient. The criteria avoid SQL, method names and exact wording |
| Compound criteria | About 35 criteria have two or more cases (F-23) |

The criteria with exact text use only the sentences that the PRD quotes.

## 12. Verification classification assessment

| Class | Count (own script) | Result |
|---|---|---|
| DETERMINISTIC | 217 | No incorrect class found |
| PROBABILISTIC | 34 | No incorrect class found |
| HUMAN_REVIEW | 0 | NFR-08, NFR-09 and NFR-10 hold these obligations outside the stories |

- Business rules, permissions, data integrity and output contracts are DETERMINISTIC. This is correct.
- Interpretation, answer composition and the choice of supporting passages are PROBABILISTIC. This is correct.
- AC-003-01 combines a probabilistic detection with a fixed sentence. AC-003-02 and AC-003-03 check the fixed output separately, so the class is acceptable.
- Q-26 sets the threshold: five runs, and all five must pass. The sources set no threshold. No other threshold was invented.
- No HUMAN_REVIEW procedure exists for NFR-09 and NFR-10. The verification design must supply it.

## 13. Traceability assessment

| Check | Result |
|---|---|
| Duplicate identifiers | None |
| Undefined identifiers in links | None |
| Broken file links | None |
| Source requirements (75) without a criterion | SR-067 to SR-070 only. The backlog records them as release obligations |
| Business rules (44) without a criterion | None |
| Cross-cutting items without a criterion | NFR-08, NFR-09, NFR-10, ARC-01, ARC-02, ARC-04, ARC-06. The backlog gives the reason |
| Traceability file against the stories | The links of all 251 criteria and all SR items agree |
| Screens without a story | None of 25 |
| Forward traceability from the sources | Gaps in F-03, F-04, F-10 and F-25 |
| Backward traceability | Decisions are visible through the rules. The labels are not exact (F-19) |
| Acceptance cases | All 15 are mapped. The map is incomplete for four cases (F-17) |

The buttons of a saved card (ID §3, "A saved card has no buttons") map to BR-11. BR-11 is about the pending action and does not mention buttons. The criteria AC-009-05 and AC-013-08 are correct.

## 14. Dependency assessment

- All dependencies refer to existing stories. The front matter and `dependencies.md` are identical.
- The recorded graph has no cycle.
- The rule for a dependency is not applied equally (F-16).
- The external dependencies are recorded. No source names the LLM provider or the model. This is a release input, not a gap in the backlog.
- No question has the state "open" in the backlog. This review found new questions, listed below.

Outstanding human decisions:

1. Search result size and the owner of the citation choice (F-02).
2. Reply to a late Back (F-04).
3. Order of the slot rule check and the missing-detail question (F-05).
4. Context from a booking ID (F-06).
5. Review state, log entry and Retry action after a storage failure (F-07).
6. Message for a repeated cancellation Confirm after another booking (F-09).
7. Log values for an LLM failure and for a Confirm (F-13).
8. Period for the check of no expiry (F-14).
9. Display of the weekday (F-15).
10. Approval of the rules, the NFRs and DESIGN.md (F-18).
11. Context that combines values from two requests (F-20).
12. Correction of the remaining source text (F-22).

## 15. Recommended disposition

**FAIL**

- One MAJOR finding (F-01) is open. The disposition rules do not permit a pass with an open MAJOR finding.
- BLOCKED does not apply. The sources are sufficient to complete the verification.
- The defect is small in extent. BR-23, US-016 and one new criterion need a change.
- After the correction of F-01, the MINOR findings permit PASS_WITH_MINOR_FINDINGS at most.
- The backlog is not ready for test and evaluation design. F-02, F-05, F-06, F-07, F-09 and F-13 change expected results. Close them before the design of the related tests.

This report does not approve the baseline. That decision belongs to the owner.
