# 02. Review of the sources

This review compares the PRD, the domain model, the architecture, the UI and the requirements. It gives the verdict, the issues with their resolution, and the coverage of the PRD. The resolved rules are in `contract.md`; "C-nn" is one of its entries. "DEC" is `arch/00-implementation-decisions.md`. BR, AC, Q, SR, NFR and ARC are in `requirements/`. D01 to D10 are `arch/source/*.json`. A screen number is a file in `ui-ux/screens/`. "R-nn" in this file is not the "R-nn" of `requirements/reviews/`.

Labels: **FACT** is cited. **PROPOSAL** is a choice, because the sources are silent or conflict.

**Status:** the user approved all 38 resolutions on 2026-12-27: "i approve all the issues's mentioned fixes - apply them to the doc and context". The issue texts below describe the sources as they were received (Git tag `docs-original`).

## 1. Verdict

The sources agree on what the product does. Q-01 to Q-64 closed most of what the PRD left open. **The build can start from `contract.md` and these plans.** It cannot start safely from the sources alone, for four reasons, which the contract and the plans resolve:

1. The contract between the LLM and the application cannot express cases that approved criteria require (R-01, R-05).
2. The application must finish an earlier request after it asks a question, but no state holds that request (R-02).
3. No source gives the project base, test doubles or fault switches that the 241 deterministic criteria need (R-03).
4. Member switch and Reset must work while an LLM call is pending. The locking that the architecture review proposed would block them (R-04).

The comparison also found: approved screens whose text fails approved criteria (R-13), storage failures with no screen (R-08), a stored Confirm reply that must not be replayed as it is (R-06), and a Retry that can produce a different request (R-11).

An independent audit then corrected the contract. Its results are part of these files.

### Triage of the 142 findings

| Source | CONFIRMED | CLOSED | DUPLICATE | REJECTED | Total |
|---|---|---|---|---|---|
| F-PRD | 4 | 37 | 3 | 0 | 44 |
| F-ARCH | 12 | 14 | 8 | 0 | 34 |
| F-UX | 15 | 6 | 0 | 2 | 23 |
| F-REQ | 30 | 7 | 4 | 0 | 41 |
| All | 61 | 64 | 15 | 2 | 142 |

Appendix A has every ID. The IDs come from four separate first readings of the sources, which are not part of this set. Five of their proposed fixes are wrong because a decision says otherwise. **Do not use them:**

| Proposed fix | Decision that applies |
|---|---|
| Clock 2026-01-14 (F-PRD-02) | January 14, **2027** (BR-03) |
| Inquiries keep an open review (F-PRD-09) | Every message closes it (BR-11) |
| Lookup shows an own cancelled booking (F-PRD-14) | "No active booking has this ID" (BR-30, Q-18) |
| Straight apostrophe in the U13 sentence (F-ARCH-27) | Curved apostrophe, U+2019 (Q-31) |
| Remove "three" from the Reset notice (F-UX-11) | AC-022-09 requires it |

## 2. Issue register

Severity: **blocker** = the main outcome cannot be built or verified. **Major** = wrong behaviour or a failed criterion is likely. **Minor** = a default is enough. "C-nn" is an entry of `contract.md`.

### Blockers

| ID | Issue and evidence | If built as is | Resolution |
|---|---|---|---|
| R-01 | **The first LLM reply cannot carry required cases.** D07 `Operation` has one operation and an undefined `Slot`. AC-008-01 needs the raw invalid date, time and duration. AC-020-02 needs two operations, AC-020-10 none, AC-020-11 an unknown instrument, AC-020-07 an ignored member ID. (F-ARCH-02, -04, F-REQ-08, -09) | "Two hours" becomes a one-hour review. "Tell me a joke" is forced into an operation. | Use the `propose` schema and the check order in C-01. |
| R-02 | **No state holds an unfinished request.** AC-016-10, -11 and AC-012-02, -10 require "10 am" and "10:00" to complete it. DEC §5 and US-015 list the whole context, and it is not there. Screen 11 ("Make it 6 pm.") and AC-017-05 ("Make it 11 am.") need it also after a refusal or a closed review. (F-ARCH-03, F-PRD-10, F-REQ-01, -10) | "10:00" after "Which one?" cannot be tied to the cancellation. | Add one session field `continuation` with the lifetime in C-03. After a new message closes a reservation review, it lets "Make it 11 am." work. It never restores the review. A typed "yes" or "confirm" must still give `none` (AC-017-04). |
| R-03 | **No enabling work exists.** No source has a skeleton, configuration, LLM client, scripted LLM, fault switches or evaluation runner. DEC §8 starts at domain entities and reaches the LLM at step 6. (F-REQ-02, -31, -32, F-ARCH-20) | Deterministic criteria run against a live model and are unstable. Model limits appear late. | Build the base first and run a short trial of candidate models (tasks ENB in `03-boilerplate-plan.md`, section 7). Then follow the order of DEC §8. |
| R-04 | **Session identity and concurrency are undefined.** D07 methods take no session. U9 needs two. AC-021-13 and AC-022-11 require Send to work before the old reply arrives, so a lock held for the whole turn is wrong. (F-ARCH-06, -07, -10, -33, F-REQ-11, -18, -23) | A late reply opens Maya's review for Leo, or a switch hangs for up to 60 seconds. | `session_id` + `epoch` + `turn_id`, and one lock that is never held during an LLM call (C-04). |

### Major

| ID | Issue and evidence | If built as is | Resolution |
|---|---|---|---|
| R-05 | **`compose` returns plain text** (D07). The application cannot tell "not found" from an answer, or which passages were used (BR-17, BR-41). A straight apostrophe makes a correct "not found" invalid (AC-019-15). (F-ARCH-05, F-REQ-04) | U13 shows an error instead of the fixed sentence. | Structured result with `not_found`. The application prints all fixed text (C-02). |
| R-06 | **"Show the same result" has two traps.** DEC §3 stores the result, but AC-013-10 forbids "the slot is free" in a repeat if the slot is taken again. One proposal disabled Confirm on the first press, but AC-009-06 requires a second press to show "already booked". US-018 excludes a waiting state for Confirm. (F-ARCH-08, F-UX-03) | A repeat states something false, or U8 cannot be run in the interface. | Store the action and booking ID, not the text. Build the reply again from the schedule. Do not disable Confirm or Back (C-05). |
| R-07 | **The schedule and the log must fail separately.** AC-024-16 saves with an unwritable log. AC-024-20 logs with an unwritable schedule. One proposal used one file for both. (F-REQ-03, F-ARCH-12) | One locked or full file breaks both, and one of the two criteria fails. | Schedule in the one SQLite file. Log in an append-only JSON Lines file, written after the schedule transaction (C-07). |
| R-08 | **Storage failures have rules and no design.** BR-34 and AC-009-09 need a review that stays open with Back, Confirm **and** Retry. AC-004-11 and AC-022-13 also need Retry. No screen exists (`source-analysis.md` §6), and `DESIGN.md` gives red only to conflicts and model failures. BR-40 does not remove Retry after Back. (F-REQ-21, -22) | Each developer invents a layout. An old Retry can repeat a Confirm after Back. | Three surfaces in C-06. Retry disappears when its review ends for any reason. |
| R-09 | **A rule question must set the instrument, but the search operation has no instrument.** DEC §4 gives only "Question". AC-015-01 and the PRD journey ask where to collect the camera and then "Is it free tomorrow at 10?". (F-REQ-07) | The second step of the release recording asks "Which instrument?" | `SEARCH_DOCUMENTS` has an optional `equipment`. A valid value sets the context (C-01, C-03). |
| R-10 | **Search is undefined, and the LLM's wording would change what it finds.** No source defines keyword, stop words, word forms, rank or ties. (F-REQ-05, -06, F-ARCH-18, F-PRD-20, -21) | A question about cancelling that also names the camera can lose P1 to two camera documents (seen in the first test here), and the member gets "not found". | The fixed rule in C-08. It searches the member's own words. In the test of the rule, 51 of 52 questions found the needed documents. C-08 states the known limit. |
| R-11 | **Retry can handle a different request.** BR-34 repeats "the same message", but BR-38 may already have changed the context before the schedule read failed. | The last slot is 10:00. A question about the next hour fails at the read. Retry then checks 12:00. | Keep a snapshot of context and `continuation`, taken after the open review is closed and before the LLM is called. Retry restores it first (C-03). |
| R-12 | **Client library defaults break BR-32.** A read timeout is not a limit on the whole call, and common SDKs retry automatically, which US-019 excludes. OpenRouter can also send a request to another provider, which weakens NFR-08. | A slow stream runs past 30 seconds, one turn makes several calls, or the served model changes without notice. | 30 seconds of wall-clock time for each call, zero automatic retries, one pinned provider without fallback, and the served model recorded for each evaluation run. Check the exact OpenRouter options in the trial. |
| R-13 | **Approved sample text fails approved criteria** (Q-02 makes the text sample only). Screens 04 and 05 omit P1's fourth term (AC-001-01). Screen 11 gives half of the reason for another day or two hours (AC-008-05, -06). Screen 12 says "new request" (AC-017-03: "new message"). (F-UX-15) | A developer copies the screens, and the deterministic checks fail. | Use the text in C-12. Screens are the reference for layout only. |
| R-14 | **The log cannot trace a failed Confirm.** Its operation is empty, and after a conflict its affected records are also empty (BR-25). Several turns have no decision value. (F-REQ-14, -15) | NFR-07 is not met for conflicts and storage failures. PRD's separate model and schedule errors (P-60) cannot be counted. | Keep the five items. The decision is `code: detail`, from the list in C-07. |
| R-15 | **`BookingService` cannot do three required jobs, and the schema has a hole.** It has no lookup of an own booking in any status (AC-012-12), no match by details (AC-012-03 to -05), and no list by ID. `TEXT PRIMARY KEY` accepts NULL (I repeated the test). (F-ARCH-01, -09) | "Already cancelled" cannot be told from "unknown". A bug can store a booking that no one can cancel. | Add `find_owned(member_id, booking_id)` for any status and `match_active(member_id, equipment_id?, start?)`. Declare the three keys `TEXT PRIMARY KEY NOT NULL`. |
| R-16 | **Not every failed insert means "taken".** DEC §2 step 5 reports any index rejection as taken. ID collisions, foreign key errors and "database is locked" also fail. (F-ARCH-14) | The member is told that a free slot is taken. | Only `SQLITE_CONSTRAINT_UNIQUE` on `one_active_booking_per_slot`, or a failed availability check, means taken. Every other database error is a BR-34 save failure. Set `busy_timeout` to 5000 ms. |
| R-17 | **A booking ID can return after a Reset** (BR-13, Q-10). A test showed an old cancel card cancelling a newer booking with the same ID. (F-ARCH-15) | A second browser tab cancels the wrong booking after a Reset. | A Reset ends the reviews of **all** sessions (C-04). IDs follow C-09. |
| R-18 | **Page reload and restart have no rule.** (F-REQ-19, F-ARCH-34) | A restart may load the starting schedule again and lose bookings. | C-10. |
| R-19 | **A lost connection to the local application has no state.** US-019 covers the LLM only. For Confirm the result is then unknown. (F-UX-03) | The page hangs, or says "Nothing changed" after a saved booking. | Browser alert. For Confirm and Reset, Retry sends the same request, which is safe. For a message there is no Retry, because the server can already have handled it; the member checks the bookings and sends the message again (C-06). |
| R-20 | **The evaluation gate has no failure rule.** I counted 56 distinct cases in 37 probabilistic criteria, plus AC-001-06. At 5 of 5 this is 280 runs. With 99% success for each independent run, all pass 6% of the time; for the 65 runs of U-cases, 52%. AC-001-06 also has no scoring method. (F-REQ-12, -13) | Release by luck, or silent reruns until all pass. | Temperature 0 and structured output. A failure needs a recorded cause and a change before a new batch. No run is deleted. All 38 criteria block the release (Q-26). Score known questions with fact checklists, and AC-001-06 by a person with a checklist. |
| R-21 | **The keyboard focus can be hidden, and accessibility has no criterion.** `borrowbay.css` line 42 fixes the scroll padding at 7rem, but the 8-line composer is 279 px. NFR-09 requires a visible Confirm. (F-UX-01, F-REQ-20) | NFR-09 fails, and no test reports it. | Set the scroll padding from the measured composer height plus 1rem. Add automated checks: focus at 1, 3 and 8 lines, 320 px, 200% text, dialog focus, axe on each state. |
| R-22 | **The Reset dialog is a mockup.** `SCREENS.md` requires `showModal()`, but the CSS has no `::backdrop` rule. (F-UX-02) | Focus leaves the dialog, or the page behind it is not dimmed. | Move the `.scrim` colour to `.dialog::backdrop`, remove `.scrim`, use `showModal()`. Initial focus on Keep bookings; Escape equals Keep bookings. |
| R-23 | **Element IDs repeat.** 13 screens use `id="block-title"`. (F-UX-04) | In one conversation, blocks get the name of the first block. | Build element IDs from the turn ID or review ID. |
| R-24 | **What goes to the hosted API is not stated.** (F-PRD-23, F-ARCH-31) | A member's data leaves the machine without need, and Leo's data could reach Maya's answer. | Send only the fields in C-01 and C-02. Never send a member ID or name from the application, a booking list, booking IDs of candidates, N1 or earlier messages. |
| R-25 | **No model is selected** (Q-64), and "open-source" has no test. (F-PRD-24) | Prompts are tuned for a model that is then replaced. | Two candidates run a trial, and the user approves one (section 4, decision 4). The model ID is configuration, frozen at the tag. |

### Minor

| ID | Issue | Resolution |
|---|---|---|
| R-26 | BR-38 sets the context for "a request that names an instrument", but AC-015-14 says that a list does not (F-REQ-16) | AC-015-14 applies. BR-38 covers search, availability, reserve and cancel only |
| R-27 | Overlapping rules without an order: unknown instrument with a broken slot rule, cancel details that disagree, "at 4", other-date cancel, BR-30 text for a cancel without an ID (F-REQ-24, -27, -33) | The order and rules in C-01 |
| R-28 | The application can write the "none", "multiple" and "unknown instrument" replies itself, but only a probabilistic criterion covers the first (F-REQ-30) | Fixed text in C-12 and one more deterministic test |
| R-29 | Input limits, blanks, a bad key and rate limits have no rule (F-REQ-37) | Blank text is empty (BR-42). Maximum 2,000 characters, limited in the input and checked by the server. Every provider error gets the AC-019-01 result, with the cause on the server console only |
| R-30 | Enter key, input growth without `field-sizing`, and supported browsers are undefined (F-UX-05, -07) | Enter sends, Shift+Enter adds a line, no send during IME composition. Script fallback for growth. Acceptance runs in current Chrome |
| R-31 | Small layout and markup defects (F-UX-08, -09, -10, -12, -13, -17, -18) | Apply the table in `03-boilerplate-plan.md`, section 3.3 |
| R-32 | Two components write one log entry (D01, D04, D07) (F-ARCH-11) | Only the orchestrator writes. `BookingService` returns the affected IDs |
| R-33 | `propose` and `compose` need different instructions, but D01 shows one prompt (F-ARCH-30) | Two prompt files, both frozen |
| R-34 | Member IDs have no values, and "slot" means two things (F-PRD-37, F-REQ-36) | `maya`, `leo`. In code, `start_time` is the hour and `Slot` is instrument + start + end |
| R-35 | The full journey has no criterion, and no source gives a response time for the two-minute recording (F-REQ-41, F-PRD-43) | One end-to-end test of the journey without a Reset (Appendix B, P-57). Record the time of each call in evaluation runs and rehearse |
| R-36 | The diagrams are a release deliverable (SR-069) and still contradict decisions: D04 "citations are the ranked passages", D07 types, D05 exits | Update D04, D05 and D07 from this contract before the tag. Done on 2026-12-27, for all diagrams that the contract changes. If a diagram and the contract differ, the contract applies |
| R-37 | Export file name and overwrite are open (F-REQ-38) | `request-log.json` in the project root, overwritten |
| R-38 | Seven story headers omit rules that their text uses (F-REQ-39). `fonts/` has no licence file (F-UX-23) | The story text applies. Add the font licence after a check of its origin |

## 3. Coverage of PRD obligations

All 63 obligations have a requirement, a criterion or a release task (Appendix B). Gaps that need action:

| Obligation | Gap | Action |
|---|---|---|
| P-57 Full journey | Required by SR-067, no criterion | One end-to-end test (R-35) |
| P-59 Recording, diagram | Release tasks only. The diagrams as received were out of date; they were updated on 2026-12-27 | Release checklist; R-36 |
| P-60 Separate error report | Q-24 puts it in the results and gives no method | Count `failed_llm` against `failed_read` and `not_saved_storage` (R-14) |
| P-61, P-62 Tag and freeze | NFR-08, checked by a person | `release-manifest.json` with model, provider and hashes of prompts, documents, configuration and starting data |
| P-44, P-47 Hosted API, layering | Constraints without a criterion | Code review and the import contract, which shows that no LLM-facing module imports the write functions |

No requirement was found that contradicts the PRD without a recorded decision.

## 4. Decisions of the user

Nothing here reopens Q-01 to Q-64. Q-26 stays as approved: five of five for every probabilistic criterion, without an exception.

| # | Decision | Result or recommendation | State |
|---|---|---|---|
| 1 | Language and framework (`PRODUCT.md`: not decided) | Python 3.13, FastAPI, SQLite, one static page without a build step | Recommended in the plan of 2026-12-27; the user approved the fixes and told us to go on plan by plan |
| 2 | Where the code lives | A local Git repository, one branch with an own folder for each milestone (`06`, section 2). GitHub follows when the user gives access. `main` belongs to the user | Decided, 2026-12-27 |
| 3 | Where the live LLM calls run, and the key | The user holds a temporary sandbox key and gives it at M1b. Store it as a secret of the environment, with a credit limit, and allow the host `openrouter.ai` there; it was refused (HTTP 403). Otherwise the live commands run on the user's computer | Key promised; host open, before M1b |
| 4 | The model, after the trial | Decide on the trial report. Accept only a model with published weights and a checked licence | **Open**, end of M1b |

These points have a default and need no answer: a page reload starts a new chat and keeps the bookings (C-10); an open question waits for the next message only (C-03); the document texts stay as approved.

## 5. Not verified

- No hosted model, OpenRouter option, SDK default or response time was tested. The trial at M1b checks them.
- The search rule was tested on questions from the criteria and from an LLM, not on real wording of lab members.
- The review read the data of the diagrams (`arch/source/`) and the single screens, not the generated `arch/*.html` files and `catalog.html`. The approved fixes were applied afterwards: all diagrams were built again, and `ui-ux/screens/` now has 39 screens, with the storage and connection failures that R-08 and R-19 miss.
- The browser measurements of the approved screens were made one time and not repeated.

## Appendix A. Triage of all findings

CONFIRMED = real, handled by the named R item. CLOSED = a source or decision settles it. DUPLICATE = same issue as the named finding, which is confirmed. F-PRD is a finding on the PRD, F-ARCH on the architecture, F-UX on the UI and F-REQ on the requirements. Each of the 142 IDs appears once.

| ID | Result | Reference or reason |
|---|---|---|
| F-PRD-01 | CLOSED | DEC §6 has P1 and M1; `business-rules.md` has P2, P3 and N1 (Q-11, Q-12) |
| F-PRD-02 | CLOSED | BR-03 (2027) and DEC §1 (zone). The 2026 proposal is wrong |
| F-PRD-03 | CLOSED | DEC §1, BR-04 |
| F-PRD-04 | CLOSED | DEC §2 CHECK constraints |
| F-PRD-05 | CLOSED | DEC §3, BR-12. Detail in R-06 |
| F-PRD-06 | CLOSED | DEC §3: no LLM call |
| F-PRD-07 | CLOSED | DEC §5, BR-25. Single writer: F-ARCH-11 |
| F-PRD-08 | CLOSED | DEC §3, AC-017-04 |
| F-PRD-09 | CLOSED | BR-11: every message closes the review. The proposal is the opposite |
| F-PRD-10 | DUPLICATE | F-REQ-01 |
| F-PRD-11 | CLOSED | `SCREENS.md` defaults, AC-021-04 |
| F-PRD-12 | CLOSED | BR-20, US-022 |
| F-PRD-13 | CLOSED | BR-13, Q-10. Generation: F-ARCH-15 |
| F-PRD-14 | CLOSED | BR-30, Q-18, AC-006-08. The proposal is the opposite |
| F-PRD-15 | CLOSED | BR-30, AC-006-04, AC-012-11 |
| F-PRD-16 | CLOSED | AC-015-03: "now" is a new check of the last slot; US-016 without one |
| F-PRD-17 | CLOSED | BR-23, Q-06 |
| F-PRD-18 | CLOSED | D03 m28 ("List of 3 bookings"), AC-005-05 |
| F-PRD-19 | CLOSED | P1 text in DEC §6; BR-21: no time check |
| F-PRD-20 | DUPLICATE | F-REQ-05. P3 text is approved, so "pick up" must be a search synonym |
| F-PRD-21 | DUPLICATE | F-REQ-05 for ranking. Citation check closed by BR-41 |
| F-PRD-22 | CLOSED | DEC §4, BR-24: two calls for a rule question |
| F-PRD-23 | CONFIRMED | R-24 |
| F-PRD-24 | CONFIRMED | R-25. Provider closed by ARC-01; model open |
| F-PRD-25 | CLOSED | BR-32, BR-40; BR-11 closes the review before the call |
| F-PRD-26 | CLOSED | DEC §7 note, Q-27. Session identity: F-ARCH-06 |
| F-PRD-27 | CLOSED | U7 to U15 and the 279 criteria |
| F-PRD-28 | CLOSED | Q-26 (5 of 5); the criteria fix the wording |
| F-PRD-29 | CLOSED | Q-24: reported in the release results, not in the log |
| F-PRD-30 | CLOSED | SR-032, SR-049, DEC §3 |
| F-PRD-31 | CLOSED | AC-004-02 |
| F-PRD-32 | CLOSED | AC-001-09, AC-002-02, screen 04 ("Policy P3") |
| F-PRD-33 | CLOSED | D02 has these branches; BR-15, BR-30 |
| F-PRD-34 | CLOSED | D07 card: `BookingService` covers tools and functions |
| F-PRD-35 | CLOSED | M1 text in DEC §6; BR-24 for other instruments |
| F-PRD-36 | CLOSED | AC-001-02 |
| F-PRD-37 | CONFIRMED | R-34 (ID values). Names: SR-005 needs name or ID only |
| F-PRD-38 | CLOSED | DEC §2 status CHECK, BR-13 |
| F-PRD-39 | CLOSED | AC-004-04, AC-008-08 |
| F-PRD-40 | CLOSED | `business-rules.md` "Points": no such rule |
| F-PRD-41 | CLOSED | BR-33 |
| F-PRD-42 | CLOSED | BR-28, BR-29 |
| F-PRD-43 | CONFIRMED | R-35 |
| F-PRD-44 | CLOSED | GAP-01, Q-28: the current PRD is approved |
| F-ARCH-01 | CONFIRMED | R-15. Test repeated |
| F-ARCH-02 | CONFIRMED | R-01 (AC-008-01) |
| F-ARCH-03 | DUPLICATE | F-REQ-01 |
| F-ARCH-04 | DUPLICATE | F-REQ-08. Behaviour closed by BR-28, BR-29; shape open |
| F-ARCH-05 | DUPLICATE | F-REQ-04. Naming of passages closed by Q-44 |
| F-ARCH-06 | CONFIRMED | R-04 |
| F-ARCH-07 | CONFIRMED | R-04. Rule closed by BR-31; the proposed lock would break AC-021-13 |
| F-ARCH-08 | CONFIRMED | R-06. Storing the reply text would break AC-013-10 |
| F-ARCH-09 | CONFIRMED | R-15 |
| F-ARCH-10 | CONFIRMED | R-04, C-11 |
| F-ARCH-11 | CONFIRMED | R-32 |
| F-ARCH-12 | DUPLICATE | F-REQ-03 (storage) and F-REQ-15 (values). The same-file proposal is not used |
| F-ARCH-13 | CLOSED | BR-34 covers it as "cannot save"; the review stays open. Mapping in R-16 |
| F-ARCH-14 | CONFIRMED | R-16 |
| F-ARCH-15 | CONFIRMED | R-17. Q-10 permits reuse, so sessions must end |
| F-ARCH-16 | CLOSED | BR-03. Component in C-09 |
| F-ARCH-17 | CLOSED | US-015 step 2: the LLM resolves from the context. Input in C-01 |
| F-ARCH-18 | DUPLICATE | F-REQ-05 |
| F-ARCH-19 | CLOSED | AC-001-02, AC-008-06 |
| F-ARCH-20 | DUPLICATE | F-REQ-02 |
| F-ARCH-21 | CLOSED | BR-11, Q-55 |
| F-ARCH-22 | CLOSED | BR-11, `source-analysis.md` §5. Diagram: R-36 |
| F-ARCH-23 | CLOSED | BR-26, AC-004-09, AC-016-07 |
| F-ARCH-24 | CLOSED | AC-012-16, BR-30 |
| F-ARCH-25 | CLOSED | AC-021-05 |
| F-ARCH-26 | CLOSED | BR-13 forbids it; no operation does it |
| F-ARCH-27 | CLOSED | Q-31: curved character. The proposal is wrong |
| F-ARCH-28 | CLOSED | "Occupied" before a review (AC-008-07), "taken" at Confirm (AC-010-01) |
| F-ARCH-29 | CLOSED | BR-36, AC-010-06 |
| F-ARCH-30 | CONFIRMED | R-33 |
| F-ARCH-31 | DUPLICATE | F-PRD-23 |
| F-ARCH-32 | CLOSED | BR-25, AC-024-06 |
| F-ARCH-33 | CONFIRMED | R-04, C-04 (all sessions) |
| F-ARCH-34 | DUPLICATE | F-REQ-19 |
| F-UX-01 | CONFIRMED | R-21. CSS line 42 checked |
| F-UX-02 | CONFIRMED | R-22. No `::backdrop` in the CSS |
| F-UX-03 | CONFIRMED | R-06, R-19. Unknown result is real; the disabled style is not used (AC-009-06, US-018 exclusions) |
| F-UX-04 | CONFIRMED | R-23. 13 uses counted |
| F-UX-05 | CONFIRMED | R-30. Lowered to minor: Send works with mouse and keyboard |
| F-UX-06 | CLOSED | AC-017-01: closed while the reply is pending |
| F-UX-07 | CONFIRMED | R-30. Lowered to minor: browser support has no source |
| F-UX-08 | CONFIRMED | R-31 |
| F-UX-09 | CONFIRMED | R-31 (NFR-10: 8 lines) |
| F-UX-10 | CONFIRMED | R-31 |
| F-UX-11 | REJECTED | AC-022-09 requires "the three starting bookings are active" |
| F-UX-12 | CONFIRMED | R-31 (`DESIGN.md` "Blocks") |
| F-UX-13 | CONFIRMED | R-31 |
| F-UX-14 | CLOSED | AC-019-02 has the same content as AC-019-01; screen 13 serves both |
| F-UX-15 | CONFIRMED | R-13 (AC-012-09 text in C-12) |
| F-UX-16 | CLOSED | BR-03, BR-13; `SCREENS.md` calls them sample values |
| F-UX-17 | CONFIRMED | R-31 |
| F-UX-18 | CONFIRMED | R-31 |
| F-UX-19 | CLOSED | AC-004-09. Text in C-12 |
| F-UX-20 | CLOSED | AC-019-01 for messages; BR-34 for storage |
| F-UX-21 | REJECTED | NFR-10 and `SCREENS.md` fix growth to 8 lines. R-21 solves the hidden focus |
| F-UX-22 | CLOSED | BR-33 (no control), ARC-01 (provider). Stack: decision 1 |
| F-UX-23 | CONFIRMED | R-38 |
| F-REQ-01 | CONFIRMED | R-02 |
| F-REQ-02 | CONFIRMED | R-03 |
| F-REQ-03 | CONFIRMED | R-07 |
| F-REQ-04 | CONFIRMED | R-05 |
| F-REQ-05 | CONFIRMED | R-10 |
| F-REQ-06 | CONFIRMED | R-10 |
| F-REQ-07 | CONFIRMED | R-09 |
| F-REQ-08 | CONFIRMED | R-01 |
| F-REQ-09 | CONFIRMED | R-01 |
| F-REQ-10 | DUPLICATE | F-REQ-01 (same state; extra cases in C-03) |
| F-REQ-11 | DUPLICATE | F-ARCH-06 |
| F-REQ-12 | CONFIRMED | R-20. Counts repeated |
| F-REQ-13 | CONFIRMED | R-20 |
| F-REQ-14 | CONFIRMED | R-14 |
| F-REQ-15 | CONFIRMED | R-14 |
| F-REQ-16 | CONFIRMED | R-26 |
| F-REQ-17 | CLOSED | AC-015-14 and Q-35 decide it. Keep; add an evaluation case |
| F-REQ-18 | DUPLICATE | F-ARCH-07 |
| F-REQ-19 | CONFIRMED | R-18 |
| F-REQ-20 | CONFIRMED | R-21 |
| F-REQ-21 | CONFIRMED | R-08 |
| F-REQ-22 | CONFIRMED | R-08 |
| F-REQ-23 | DUPLICATE | F-ARCH-07 |
| F-REQ-24 | CONFIRMED | R-27 |
| F-REQ-25 | CLOSED | DEC §1 and `PRODUCT.md` give America/New_York. 09:00 in C-09 |
| F-REQ-26 | CLOSED | Q-35, AC-015-12 decide it. Keep; add an evaluation case |
| F-REQ-27 | CONFIRMED | R-27 |
| F-REQ-28 | CLOSED | Screen 07b shows the same block and ID with the extra line; AC-009-06 |
| F-REQ-29 | CONFIRMED | R-17, C-09 |
| F-REQ-30 | CONFIRMED | R-28 |
| F-REQ-31 | CONFIRMED | R-03 |
| F-REQ-32 | CONFIRMED | R-03 |
| F-REQ-33 | CONFIRMED | R-27 |
| F-REQ-34 | CLOSED | Screen 08 caption: "Your active bookings, Eastern time" |
| F-REQ-35 | CLOSED | Screen 04: "Policy P2", "Policy P3"; PRD source table |
| F-REQ-36 | CONFIRMED | R-34 |
| F-REQ-37 | CONFIRMED | R-29 |
| F-REQ-38 | CONFIRMED | R-37 |
| F-REQ-39 | CONFIRMED | R-38 |
| F-REQ-40 | CLOSED | DEC §8 gives the build order; priority is unset on purpose (`backlog.md`) |
| F-REQ-41 | CONFIRMED | R-35 |

## Appendix B. PRD obligations against requirements

P-01 to P-63 are the obligations of the PRD and the domain model. If an approved decision changed one, the last column shows the rule that applies.

| ID | Obligation in the PRD | Covered by |
|---|---|---|
| P-01 | One chat pane holds the question, evidence and decision. | SR-001, AC-015-11 |
| P-02 | Show the current member in a selector. | SR-054, AC-021-01, -02 |
| P-03 | Switching members clears the last instrument, date, slot and pending action, including any review card. | AC-021-05, -06 |
| P-04 | Handle one operation per turn. | BR-28, US-020 |
| P-05 | Reuse only the last instrument, date, slot and pending action, and only when the reference is clear. "It" may refer to an instrument. | SR-003, US-015. Reuse of the pending action is replaced by DEC §3 |
| P-06 | If two bookings match a cancellation, ask which one ("Which one, 10:00 or 15:00?") and wait for the answer. | BR-15, AC-012-08, -10. State: R-02 |
| P-07 | Accept an instrument's name or ID. | SR-005, AC-004-01, AC-007-01 |
| P-08 | Ask for missing details before looking up an answer. | BR-23, BR-39, US-016. Date and duration have defaults |
| P-09 | A Reset control sits in the header beside the selector. Placement is image only; the text only says that Reset restores bookings. | Screens; SR-061. Placement only on the screens |
| P-10 | The selector is labelled "Demo member"; the composer has the placeholder "Ask about equipment or manage a booking" and a Send control. Image only, on a screen captioned "Example screen". | Screens (sample text, Q-02) |
| P-11 | Search exactly the four approved sources P1, P2, P3 and M1 by keyword. | SR-011, BR-16, AC-001-07. Rule: C-08 |
| P-12 | Rank the matches and show up to two expandable citations below the answer. | SR-012, AC-001-08, US-002 |
| P-13 | Each citation has the source type, ID and supporting passage. Keep type and ID on all excerpts. | SR-013, AC-001-09, AC-002-02 |
| P-14 | P1 questions: explain the cancellation terms stated in the policy. | AC-001-01 |
| P-15 | P2 questions: the oscilloscope limit is two hours; the interface offers one-hour reservations only. | AC-001-02, BR-18 |
| P-16 | P3 questions: "At the front desk. Bring your lab badge." | AC-001-03. The words are checked by content, not as an exact quote |
| P-17 | M1 questions: list only the camera accessories that the manual identifies as supported. | AC-001-04 |
| P-18 | If no approved passage answers, say "I couldn’t find that in the lab documents." | SR-014, US-003 |
| P-19 | Never use member note N1 as a source. | BR-16, AC-003-04 |
| P-20 | A collapsed citation shows a disclosure arrow, the ID and the document title ("P3 Camera collection policy"). Image only. | Screens 04 and 05; AC-002-01 to -04 |
| P-21 | Read the schedule again for every availability request, including "Is it free now?". | SR-021, AC-004-07 |
| P-22 | Show the instrument, date, time range and lab time zone in the answer. | SR-022, AC-004-02 |
| P-23 | For an occupied slot, omit the other member's details (name and booking ID). | BR-07, AC-004-03, AC-008-07 |
| P-24 | List only the selected member's active bookings with ID, instrument, date, start, end and status. | SR-025, US-005 |
| P-25 | Apply the same member filter to an ID lookup. | SR-026, AC-006-04, -05 |
| P-26 | Say when no bookings match. | SR-027, AC-005-06, AC-006-03 |
| P-27 | Inquiries never change the schedule. | SR-020, AC-001-10, AC-004-08, AC-005-07, AC-006-07 |
| P-28 | The review card shows the action, member, instrument name and ID, date, time range and lab time zone, plus the booking ID for a cancellation. | SR-032, SR-049, AC-007-03, AC-012-06 |
| P-29 | The card offers Confirm and Back. | AC-007-06, AC-012-07 |
| P-30 | A reservation card says "This slot is still available to other members." The sentence is image only; the rule behind it is in the text. | AC-007-06 |
| P-31 | An open review does not hold the slot. | BR-09, AC-007-08, -09 |
| P-32 | The schedule changes only when the member selects Confirm and a fresh check passes. | BR-08, SR-034, AC-010-02 |
| P-33 | Confirm applies only the action shown on the card. | SR-041, AC-009-04, AC-013-01 |
| P-34 | Back closes the review and changes nothing. | SR-040, AC-011-01, AC-012-13 |
| P-35 | Reserve: verify the member and that the instrument is free for the full hour, before review and again at Confirm. | SR-031, ARC-04, NFR-01 |
| P-36 | Allow only one active booking per instrument and start time. | BR-01, SR-035, AC-010-04 |
| P-37 | A repeated Confirm never creates a duplicate. | BR-12, AC-009-06, -07 |
| P-38 | Cancel: match one active booking owned by the selected member; recheck ownership and status at Confirm. | SR-047, SR-050, AC-013-07, AC-014-02 |
| P-39 | Cancel only that ID, remove it from the active list, release the slot immediately and keep every other booking. | BR-14, AC-013-01 to -05 |
| P-40 | After success, show the saved booking ID or the cancellation status. | SR-038, SR-075, AC-009-02, AC-013-03 |
| P-41 | If the slot is taken or the booking is no longer active, explain what changed, leave records as they are, and ask for another time or ID when needed. | SR-039, SR-052, US-008, US-010, US-014 |
| P-42 | For other dates or durations, explain that only one-hour slots for tomorrow are available. | SR-030, AC-008-05, -06. Screen text corrected in C-12 |
| P-43 | If the API times out or is unavailable, leave the schedule unchanged and offer a retry. | SR-006, AC-019-01, -02, -05 |
| P-44 | Use a hosted API for an open-source LLM; the provider runs the model. | ARC-01. No criterion; release record |
| P-45 | Keep document search, booking functions, request log and SQLite schedule local. | ARC-02 |
| P-46 | The LLM only proposes; the app checks the proposal before acting and requires confirmation before saving. | ARC-03, NFR-06, US-020 |
| P-47 | The orchestrator reaches the schedule only through booking tools, then booking functions. The layering is image only. | D07 `BookingService`. No criterion; code review |
| P-48 | A system prompt feeds the orchestrator. Image only as a component; the text mentions only frozen "prompts". | D01, DEC §4. Two prompts: R-33 |
| P-49 | Documents are loaded into a document index that search queries. | D04, C-08 |
| P-50 | The orchestrator and the booking tools both write to the request log. Which components write is image only. | BR-25. One writer: R-32 |
| P-51 | Store the booking ID, equipment ID, member ID, start, end and status for each booking. | SR-063, AC-009-03 |
| P-52 | Write one log entry per turn and export the request ID, source IDs, proposed operation, decision and affected record IDs. | SR-064 to SR-066, US-024, US-025 |
| P-53 | Store booking status and derive availability from it. | ARC-06, BR-05 |
| P-54 | A fixed clock sets "tomorrow" in one lab time zone. | SR-058, BR-03, AC-023-07, -08 |
| P-55 | Reset restores B101, B102 and B201 as active. | SR-059, AC-022-03 |
| P-56 | Reset before each independent acceptance case; record the actual outcome and pass or fail. | DEC §7. Release task: results record |
| P-57 | Achieve six passes and one complete member journey without a reset. | SR-067, UJ-01. **Gap:** no criterion (R-35) |
| P-58 | Supply the P1 cancellation terms and the M1 supported accessory list. | DEC §6 |
| P-59 | Deliver the app, architecture diagram, six results and a two-minute recording of the page 1 journey. | SR-069. Release task (R-36) |
| P-60 | Report model errors and schedule errors separately. | SR-069, Q-24. **Gap:** no method (R-14) |
| P-61 | Tag `v1.0-baseline`; record the API provider and model ID. | NFR-08, SR-070. Release task |
| P-62 | Freeze the prompts, documents, clock, configuration and starting records. | NFR-08, SR-070. Release task |
| P-63 | Build none of the excluded items in section 1. | `source-analysis.md` §8 |

## Appendix C. Resolved contract

See `contract.md`. It replaces every earlier version of the contract.
