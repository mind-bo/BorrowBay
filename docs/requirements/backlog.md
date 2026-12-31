# Backlog index

Status: the user approved the first 25 stories on 2026-12-24. The last independent re-verification had the result PASS_WITH_MINOR_FINDINGS, and the author corrected its findings. The decisions Q-65 to Q-90 of 2026-12-27 changed rules and the front matter of eight stories. They changed no criterion. On the same day the user approved the full RAG extension (Q-91). It adds EPIC-08 with three stories and 27 criteria, and it changes some earlier criteria. The text of these criteria is a working choice under that approval.

This file is the index of the 28 stories in `user-stories/`. `README.md` defines the statuses and the verification classes. `dependencies.md` gives the reason for each dependency.

- Priority is UNASSIGNED for each story, because no source sets a priority.
- "Verification" gives the number of acceptance criteria in each class.
- "Blocking questions" prevent a check of the main outcome. "Other open questions" leave a secondary scenario without a criterion.

## Stories

| ID | Title | Epic | Actor | Source requirements | Depends on | Verification | Priority | Status | Blocking questions | Other open questions |
|---|---|---|---|---|---|---|---|---|---|---|
| [US-001](user-stories/US-001-cited-rule-answer.md) | Get a cited answer to a rule question | EPIC-01 | Lab member | SR-011, SR-012, SR-013, SR-014, SR-016, SR-017, SR-018, SR-019, SR-020, SR-074 | - | DETERMINISTIC 6, PROBABILISTIC 10 | UNASSIGNED | APPROVED | - | - |
| [US-002](user-stories/US-002-open-source-passage.md) | Open the source passage of an answer | EPIC-01 | Lab member | SR-012, SR-013 | US-001 | DETERMINISTIC 4 | UNASSIGNED | APPROVED | - | - |
| [US-003](user-stories/US-003-no-approved-answer.md) | Learn that no approved document answers | EPIC-01 | Lab member | SR-014, SR-015 | US-001 | DETERMINISTIC 3, PROBABILISTIC 1 | UNASSIGNED | APPROVED | - | - |
| [US-004](user-stories/US-004-check-slot.md) | Check if a slot is free | EPIC-02 | Lab member | SR-005, SR-020, SR-021, SR-022, SR-023, SR-024, SR-076 | - | DETERMINISTIC 11, PROBABILISTIC 3 | UNASSIGNED | APPROVED | - | - |
| [US-005](user-stories/US-005-list-active-bookings.md) | List my active bookings | EPIC-02 | Lab member | SR-020, SR-021, SR-025, SR-027, SR-076 | - | DETERMINISTIC 9, PROBABILISTIC 2 | UNASSIGNED | APPROVED | - | - |
| [US-006](user-stories/US-006-look-up-booking-by-id.md) | Look up one of my bookings by ID | EPIC-02 | Lab member | SR-020, SR-021, SR-026, SR-027, SR-076 | - | DETERMINISTIC 8, PROBABILISTIC 1 | UNASSIGNED | APPROVED | - | - |
| [US-007](user-stories/US-007-review-reservation.md) | Review a reservation before it is saved | EPIC-03 | Lab member | SR-005, SR-028, SR-031, SR-032, SR-033, SR-076 | - | DETERMINISTIC 8, PROBABILISTIC 1 | UNASSIGNED | APPROVED | - | - |
| [US-008](user-stories/US-008-refused-reservation-request.md) | Learn why a reservation request cannot continue | EPIC-03 | Lab member | SR-029, SR-030, SR-031, SR-039, SR-073, SR-076 | US-007 | DETERMINISTIC 13, PROBABILISTIC 1 | UNASSIGNED | APPROVED | - | - |
| [US-009](user-stories/US-009-confirm-reservation.md) | Confirm a reservation one time | EPIC-03 | Lab member | SR-034, SR-036, SR-037, SR-038, SR-041, SR-046, SR-063, SR-076 | US-007 | DETERMINISTIC 11 | UNASSIGNED | APPROVED | - | - |
| [US-010](user-stories/US-010-slot-taken-at-confirm.md) | Learn at Confirm that the slot is taken | EPIC-03 | Lab member | SR-034, SR-035, SR-039, SR-076 | US-007, US-009 | DETERMINISTIC 6 | UNASSIGNED | APPROVED | - | - |
| [US-011](user-stories/US-011-back-on-reservation-review.md) | Leave a reservation review with Back | EPIC-03 | Lab member | SR-040, SR-076 | US-007 | DETERMINISTIC 4 | UNASSIGNED | APPROVED | - | - |
| [US-012](user-stories/US-012-review-cancellation.md) | Review the cancellation of one own booking | EPIC-04 | Lab member | SR-003, SR-032, SR-040, SR-047, SR-048, SR-049, SR-052, SR-072, SR-076 | - | DETERMINISTIC 16, PROBABILISTIC 3 | UNASSIGNED | APPROVED | - | - |
| [US-013](user-stories/US-013-confirm-cancellation.md) | Confirm a cancellation and release the slot | EPIC-04 | Lab member | SR-041, SR-050, SR-051, SR-053, SR-075, SR-076 | US-012 | DETERMINISTIC 13 | UNASSIGNED | APPROVED | - | - |
| [US-014](user-stories/US-014-booking-no-longer-active.md) | Learn at Confirm that the booking is no longer active | EPIC-04 | Lab member | SR-050, SR-052 | US-012, US-013 | DETERMINISTIC 5 | UNASSIGNED | APPROVED | - | - |
| [US-015](user-stories/US-015-refer-to-last-slot.md) | Refer to the last instrument, date and slot | EPIC-05 | Lab member | SR-001, SR-003 | US-004, US-007 | DETERMINISTIC 9, PROBABILISTIC 7 | UNASSIGNED | APPROVED | - | - |
| [US-016](user-stories/US-016-supply-missing-detail.md) | Supply a missing instrument or time | EPIC-05 | Lab member | SR-004 | US-004, US-007 | DETERMINISTIC 8, PROBABILISTIC 5 | UNASSIGNED | APPROVED | - | - |
| [US-017](user-stories/US-017-new-message-during-review.md) | Send a new message while a review is open | EPIC-05 | Lab member | SR-043, SR-044, SR-045 | US-007, US-012 | DETERMINISTIC 12 | UNASSIGNED | APPROVED | - | - |
| [US-018](user-stories/US-018-request-in-progress.md) | See that a request is in progress | EPIC-05 | Lab member | SR-010 | - | DETERMINISTIC 6 | UNASSIGNED | APPROVED | - | - |
| [US-019](user-stories/US-019-retry-after-llm-failure.md) | Retry after an LLM failure | EPIC-05 | Lab member | SR-006, SR-007, SR-014, SR-042 | US-018 | DETERMINISTIC 17 | UNASSIGNED | APPROVED | - | - |
| [US-020](user-stories/US-020-one-checked-operation.md) | Run only one checked operation for each message | EPIC-05 | Lab member | SR-002, SR-008, SR-009 | US-001, US-004, US-005, US-006, US-007, US-012 | DETERMINISTIC 7, PROBABILISTIC 4 | UNASSIGNED | APPROVED | - | - |
| [US-021](user-stories/US-021-change-demo-member.md) | Change the demo member | EPIC-06 | Demo operator | SR-054, SR-055, SR-056, SR-057, SR-071 | US-007, US-012 | DETERMINISTIC 15 | UNASSIGNED | APPROVED | - | - |
| [US-022](user-stories/US-022-reset-demo.md) | Reset the demo | EPIC-06 | Demo operator | SR-059, SR-060, SR-061 | US-009, US-013 | DETERMINISTIC 14 | UNASSIGNED | APPROVED | - | - |
| [US-023](user-stories/US-023-start-screen-and-booking-day.md) | See the booking day and the bookable instruments | EPIC-06 | Lab member | SR-058, SR-062, SR-076 | - | DETERMINISTIC 8 | UNASSIGNED | APPROVED | - | - |
| [US-024](user-stories/US-024-record-turn-in-request-log.md) | Record each turn in the request log | EPIC-07 | Demo operator | SR-064 | US-009, US-011, US-012, US-013, US-020 | DETERMINISTIC 22 | UNASSIGNED | APPROVED | - | - |
| [US-025](user-stories/US-025-export-request-log.md) | Export the request log | EPIC-07 | Demo operator | SR-065, SR-066 | US-024 | DETERMINISTIC 6 | UNASSIGNED | APPROVED | - | - |
| [US-026](user-stories/US-026-find-passage-in-library.md) | Find the right passage in the document library | EPIC-08 | Lab member | SR-011, SR-015, SR-074 | US-001 | DETERMINISTIC 9, PROBABILISTIC 1 | UNASSIGNED | APPROVED | - | - |
| [US-027](user-stories/US-027-checked-answer-from-several-sources.md) | Get a checked answer from several sources | EPIC-08 | Lab member | SR-012, SR-013, SR-014, SR-074 | US-001, US-002, US-026 | DETERMINISTIC 6, PROBABILISTIC 4 | UNASSIGNED | APPROVED | - | - |
| [US-028](user-stories/US-028-see-how-answer-was-found.md) | See how an answer was found | EPIC-08 | Lab member | SR-001, SR-013, SR-015 | US-026, US-027 | DETERMINISTIC 7 | UNASSIGNED | APPROVED | - | - |

## Totals

| Item | Number |
|---|---|
| Epics | 8 |
| Stories | 28 |
| Stories with status APPROVED | 28 |
| Stories with status READY_FOR_REVIEW | 0 |
| Stories with status DRAFT | 0 |
| Stories with status BLOCKED | 0 |
| Acceptance criteria | 306 |
| Criteria with class DETERMINISTIC | 263 |
| Criteria with class PROBABILISTIC | 43 |
| Criteria with class HUMAN_REVIEW | 0 |

No acceptance criterion has the class HUMAN_REVIEW. NFR-08, NFR-09 and NFR-10 need a human review, and they apply to the release or to each screen.

## Acceptance cases

| Case | Stories | Criteria |
|---|---|---|
| U1 | US-001 | AC-001-02 |
| U2 | US-006 | AC-006-01, AC-006-02 |
| U3 | US-012, US-013 | AC-012-01, AC-013-01 |
| U4 | US-001 | AC-001-03, AC-001-10 |
| U5 | US-007, US-009 | AC-007-01, AC-009-01, AC-009-02 |
| U6 | US-004 | AC-004-03, AC-004-12 |
| U7 | US-011 | AC-011-01 |
| U8 | US-009 | AC-009-06, AC-009-07 |
| U9 | US-010 | AC-010-04 |
| U10 | US-012, US-014 | AC-012-01, AC-012-12, AC-014-01, AC-014-02 |
| U11 | US-021 | AC-021-06, AC-021-07 |
| U12 | US-008 | AC-008-01, AC-008-02 |
| U13 | US-003 | AC-003-01 |
| U14 | US-019 | AC-019-01, AC-019-05 |
| U15 | US-009 | AC-009-08 |

## Requirements without a story

| ID | Requirement | Reason |
|---|---|---|
| SR-067 | U1 to U6 pass, and one complete member journey passes without a reset. Each result is recorded. | An obligation of the release or of the verification, not a product behavior. One end-to-end test checks the journey UJ-01 (Q-87) |
| SR-068 | U7 to U15 are run in addition. They must pass before the release. | An obligation of the release or of the verification, not a product behavior |
| SR-069 | The release delivers the application, the architecture diagram, six results and a two-minute recording. It reports model and schedule errors separately, in the release results. | An obligation of the release or of the verification, not a product behavior. The codes of the request log give the two numbers (Q-77) |
| SR-070 | The release can be replayed as NFR-08 describes. | An obligation of the release or of the verification, not a product behavior |

## Enabling work without a story

The project base, the settings, the database, the LLM client, the test doubles, the fault switches, the evaluation runner, the model trial, the text of the library and the comparison of the search steps have no story, because they are not product behavior. `docs/plan/03-boilerplate-plan.md` section 7 lists these tasks. `dependencies.md` "Enabling work" gives the reason (Q-65).

## Requirements that apply to all stories

NFR-09 (accessibility) and NFR-10 (visual consistency) apply to each screen. NFR-08 (repeatability) applies to the release. The stories link to them, but no story criterion checks them. The verification design must include them. Q-82 adds automated checks for the focus, the 320 px width, the 200% text size and the Reset dialog.

A check of a PROBABILISTIC criterion runs five times, and all five runs must pass. U1 to U15 must all pass before the release (Q-26). The five criteria of NFR-13 have pass rates on the large question set instead (Q-100). Q-86 gives the rules for new batches, and the rule for provider errors and timeouts, which the user confirmed on 2026-12-28.

AC-027-09 checks the limit of a message turn (NFR-14).

AC-010-04 checks NFR-01 for two Confirms at the same time. AC-009-09 and AC-013-11 check that a storage failure saves nothing.

The constraints ARC-01, ARC-02, ARC-04 and ARC-06 limit the solution. No criterion checks them, because a criterion states behavior and not implementation.

## Items that no source states directly

### Derived requirements

- SR-071: A reply that arrives after a member switch does not show data of the previous member. Basis: SR-055, BR-06.
- SR-072: A cancel request for the booking of another member reveals nothing about that booking. Basis: BR-06, NFR-03.
- SR-073: A reservation request for a slot that the member already booked does not open a review. Basis: SR-031, BR-01.

### Criteria that interpret a source

A reviewer must compare each criterion in this table with its source.

| Criterion | Interpretation | Basis |
|---|---|---|
| AC-001-01 | The answer gives all four terms of P1 | SRC-01 "Explain the cancellation terms stated in the policy", SRC-03 §6 |
| AC-001-05 | One message with two rule topics is one document search | `04-citations` |
| AC-001-07 | The search returns only passages of approved and current documents | SRC-01 "Lab documents", Q-94 |
| AC-001-08, AC-001-14 | A maximum of four citations and eight passages | Q-95, Q-98. SRC-01 says two citations |
| AC-007-02, AC-016-08, AC-020-04, AC-023-02 | The criterion applies to all 12 instruments | Q-93. SRC-01 names three |
| AC-002-03, AC-002-04 | Each source opens and closes independently | SRC-07 |
| AC-003-03 | The fixed not-found sentence has no citation | `05-rule-answers`, SRC-07 |
| AC-008-01 | The LLM keeps a requested value that breaks a rule | NFR-11, U12 |
| AC-008-03 | The answer for 07:00 names the first start | BR-04 and the 18:00 example on `11-refusals` |
| AC-008-08 | The answer for an own slot starts with "occupied" | SRC-06 design default for a taken slot |
| AC-004-13 | The reason for the slot rule comes first also for an availability question | Q-46, `11-refusals` shows a reservation request |
| AC-004-10 | A request for all free hours leads to the question for the time | BR-27, `06-availability` |
| AC-009-10, AC-013-12 | Retry after a storage failure does the same Confirm again | BR-34 |
| AC-012-09 | A cancel request without an instrument leads to a question | BR-15 |
| AC-012-11 | The answer does not say that the booking belongs to another member | SR-072 |
| AC-012-18 | A cancel request can use a clear reference to the last booking | SR-003, SRC-03 §3 |
| AC-013-07 | The owner check at Confirm refuses the booking of another member | SRC-03 §2 |
| AC-014-01 | The message tells the member how to see the active bookings | `10c-no-longer-active` |
| AC-015-06 | The last time is not used again without a reference | `06-availability` |
| AC-015-09 | The context stays after Back and Confirm | SRC-03 §3 states it for a new message only |
| AC-016-03 | "A different instrument" is an unclear reference | SRC-03 §5 |
| AC-015-15 | After a refused request, "it" is not a clear reference to an earlier slot | BR-38, Q-54 |
| AC-015-14 | A booking list and a lookup by ID do not change the context | BR-38 |
| AC-017-01, AC-017-02 | The review closes while the reply is still pending | SRC-03 §3 |
| AC-017-09 | A Confirm of a closed review does not end the open review | BR-11 |
| AC-018-04 | The waiting state continues until the last LLM call ends | SR-010, SRC-03 §4 |
| AC-018-06, AC-019-06 | Send is available after an error. Retry shows the message one time | `13-model-unavailable`, `13c-retrying` |
| AC-019-04 | A failed compose call does not show the not-found sentence | SR-014 |
| AC-019-07 | The review stays closed when the new message fails | SRC-03 §3 and §5 |
| AC-020-06 | A message that asks to skip Confirm saves nothing | BR-08, SRC-03 §4 |
| AC-021-08, AC-022-08 | A repeated Confirm after a switch or a Reset saves nothing | BR-12, SRC-03 §3 |
| AC-021-12 | A selection of the same member keeps the review open | SRC-03 §3 "a different member" |
| AC-022-02 | The control to keep the bookings also keeps the session | `12c-reset-confirm` |
| AC-022-05 | A Reset removes a booking that has the slot of a starting booking | BR-01, BR-20 |
| AC-022-10 | Maya is the selected member after a Reset | SRC-06 screen 2, `12d-after-reset` |
| AC-023-07, AC-023-08 | The date and the time zone of the computer have no effect | SR-058 |
| AC-019-02 | The 30 seconds apply to each LLM call and not to the turn. AC-027-09 has the limit of the turn | Q-22, Q-102 |
| AC-026-01 to AC-028-07 | No source states these 27 criteria. The user approved the scope, and each criterion text is a working choice | Q-91 to Q-102 |
| AC-024-18 | A Retry of a Confirm creates its own entry | BR-25 "Each Retry" |
| AC-024-05 | A repeated Confirm gets its own log entry | BR-25 "each Confirm" |
| AC-024-07 | Each request ID is unique | D06 |
| AC-024-09, AC-024-10, AC-024-11 | The decision says if the application refused, saved or did not save | NFR-07. No source gives the values |
