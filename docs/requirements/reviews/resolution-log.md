# Resolution log

This log gives the response of the backlog author to each finding in `backlog-verification.md`. The author does not verify or close a finding. The sections from "MAJOR" to "Totals" give the first pass. "Second pass" gives the response to `backlog-re-verification.md`.

- The author did not change the verification report, `reference-inventory.md` or the source documents.
- "Human decision" gives the Q identifier in `open-questions.md`. On 2026-12-24 the user accepted the recommendation for each finding that needs human input.
- A story with a changed body text or changed criteria now has the status READY_FOR_REVIEW. The user must approve it again. A story with a change in the other front matter only stays APPROVED.
- The author examined the evidence of all 26 findings. The evidence supports each finding. No finding has the status DISPUTED, HUMAN_DECISION_REQUIRED or NOT_ADDRESSED.
- `backlog.md`, `dependencies.md`, the epic story tables and `traceability/requirements-traceability.yaml` were built again after the corrections. The tables below do not repeat these files, unless a finding is about them.

## MAJOR

| ID | Status | Files modified | Correction | Source references | Remaining uncertainty | Human decision |
|---|---|---|---|---|---|---|
| F-01 | CORRECTED | `business-rules.md`, US-004, US-007, US-008, US-015, US-016 | BR-23 now uses the context only if the reference is clear. The preconditions of US-004, US-007 and US-008 agree. US-015 step 5 and US-016 step 3 say the same. AC-016-12 and AC-016-13 check a missing detail while the context has an old value. AC-015-06 now links to BR-23 | SRC-03 §5, `06-availability` | The LLM decides if a reference is clear. The PROBABILISTIC criteria check this with examples | None necessary |

## MINOR

| ID | Status | Files modified | Correction | Source references | Remaining uncertainty | Human decision |
|---|---|---|---|---|---|---|
| F-02 | CORRECTED | `business-rules.md`, `open-questions.md`, EPIC-01, US-001 | The limit of two passages stays. BR-45: the application tells the LLM if more documents match. BR-17: the LLM names the supporting passages, and the application adds their citations. New AC-001-14 and AC-001-15. The tables of source points now name D01, D07 and SRC-03 §4 | D01, D07, SRC-03 §4 | A keyword match does not show that the third document has the answer. The new question can then get the fixed not-found sentence | Q-44 |
| F-03 | CORRECTED | US-012 | New AC-012-18 for "Cancel it." after a saved booking, with two camera bookings | SRC-01 "Conversation", SRC-03 §3 | None | None necessary |
| F-04 | CORRECTED | `business-rules.md`, EPIC-03, US-011, US-017 | BR-36 now covers Confirm and Back. New AC-011-04 and AC-017-12 | SRC-03 §3 | None | Q-45 |
| F-05 | CORRECTED | `business-rules.md`, EPIC-03, US-004, US-008, US-016 | BR-46: the reason for the slot rule comes first. New AC-004-13 and AC-008-13. The preconditions of US-008 permit a missing detail | `11-refusals` | The screen shows a reservation request. The author applied the same order to an availability question | Q-46 |
| F-06 | CORRECTED | `business-rules.md`, EPIC-05, US-015 | BR-38 now names the cancellation review. AC-015-08 checks the context when the review opens | `10d-rebooked`, SRC-03 §3 | None | Q-47 |
| F-07 | CORRECTED | `business-rules.md`, EPIC-06, US-004, US-009, US-013, US-022, US-024 | BR-34 gives the state of the review and the action of Retry. BR-25 gives the log entry. Changed AC-009-09, AC-013-11 and AC-022-13. New AC-004-14, AC-022-14, AC-024-17 and AC-024-18 | SRC-03 §3 and §5 | AC-004-14 covers Retry after a read failure one time for all types of request | Q-48 |
| F-08 | CORRECTED | US-012 | AC-012-11 now states the answer: no active booking with this ID, and a request for another ID | SRC-01 "No match or conflict" | None | None necessary |
| F-09 | CORRECTED | `business-rules.md`, EPIC-04, US-013 | BR-12 and AC-013-10: if another booking has the slot, the repeated result does not give the state of the slot | SRC-02 "How availability works" | If the slot is still free, the result stays the same as before (AC-013-09) | Q-49 |
| F-10 | CORRECTED | `source-analysis.md`, `non-functional-requirements.md`, US-004 to US-013, US-021, US-023 | See the table "Points of F-10" | See the table | None | None necessary |
| F-11 | CORRECTED | US-001 | AC-001-01 and the topic table now contain all four terms of P1 | SRC-01 "Lab documents", SRC-03 §6 | The sample answers on `04-citations` and `05-rule-answers` do not contain all four terms. The wording on the screens is sample text (Q-02) | None necessary |
| F-12 | CORRECTED | `open-questions.md` | The table of source points now names the release target in SRC-03 §7 | SRC-03 §7 | None | None necessary |
| F-13 | CORRECTED | `business-rules.md`, EPIC-07, US-024 | BR-25 gives the decision for an LLM failure and the empty proposed operation for a Confirm. Changed AC-024-04, AC-024-10 and AC-024-11 | SRC-01 "Records" | The criteria give the meaning of the decision and not its exact words | Q-50 |
| F-14 | CORRECTED | US-017 | AC-017-10 uses one hour without activity | SRC-03 §3 | None | Q-51 |
| F-15 | CORRECTED | `business-rules.md`, US-023 | AC-023-01 asks for the dates only. BR-03 says that the pane does not have to show the weekday | `02-start` | None | Q-52 |
| F-16 | CORRECTED | `dependencies.md`, US-009, US-015, US-019, US-020, US-021, US-022, US-024 | A story dependency now applies to the main outcome only. A new table gives the dependencies of single criteria | None. This is a rule of the backlog | The selection of the main outcome is a judgment. The re-verification found that the first table omitted four criteria. The second pass adds them | None necessary |
| F-17 | CORRECTED | US-004, US-006, US-007, US-012, `backlog.md` | AC-006-01 now maps to U2, AC-012-01 to U3 and U10, and AC-007-01 to U5. New AC-004-12 maps to U6 | SRC-01 "Acceptance criteria" | None | None necessary |
| F-18 | CORRECTED | `business-rules.md`, `non-functional-requirements.md`, `source-analysis.md`, `source-register.md`, `README.md` | The files give the approval of the rules, the non-functional requirements and SRC-07. The two source files are supporting records | None | SRC-08 (PRODUCT.md) has no recorded approval. Only NFR-03 and NFR-09 cite it, together with other sources | Q-53 |
| F-19 | CORRECTED | `README.md`, `source-analysis.md`, front matter of 23 stories | `README.md` defines `derivation`. 23 stories have the new value `mixed`. SR-068 and SR-069 have the new class E+Q | None | None | None necessary |

### Points of F-10

| Point | Correction |
|---|---|
| "This slot is still available to other members." | AC-007-06 now checks this statement |
| Name and ID of an instrument together | New SR-076. The eight criteria in the finding now name both values. AC-004-02, AC-007-03, AC-012-06 and AC-023-02 also link to SR-076 |
| "Switching clears the chat" | New AC-021-15 |
| The input grows to 8 lines | NFR-10 names it |
| Focus requirements for the build | NFR-09 names them |
| Text that the data is sample data | SR-062 and AC-023-01 name it |

## OBSERVATION

| ID | Status | Files modified | Correction | Source references | Remaining uncertainty | Human decision |
|---|---|---|---|---|---|---|
| F-20 | CORRECTED | `business-rules.md`, `open-questions.md`, EPIC-05, US-015 | A request that a slot rule refuses clears the last date and slot. Changed AC-015-13. New AC-015-15 | SRC-03 §5 | AC-015-12 is unchanged. A new instrument without a time keeps the earlier slot in the context, as Q-35 says. BR-23 prevents its use without a clear reference | Q-54, which changes Q-35 |
| F-21 | CORRECTED | `dependencies.md` | The proposed sequence is removed. The file refers to SRC-03 §8 | SRC-03 §8 | None | None necessary |
| F-22 | CORRECTED | `open-questions.md`, EPIC-05, US-017 | The sources do not change. The table of source points names D04, D05, SRC-06, SRC-07 and `12-replaced-review`. AC-017-03 now says "a new message" | SRC-03 §3 | The older words stay in the sources | Q-55 |
| F-23 | CORRECTED | `README.md` | Each case of a criterion gets its own result. The author did not split US-012, US-019, US-021 or US-024, because each one has one coherent outcome | None | The four stories stay large | None necessary |
| F-24 | CORRECTED | US-008 | AC-008-08 and AC-008-09 now ask for another time | SRC-01 "No match or conflict", `10-occupied` | None | None necessary |
| F-25 | CORRECTED | `non-functional-requirements.md` | ARC-04 now applies SRC-03 §2 in full, with foreign key enforcement and the second check at Confirm | SRC-03 §2 | No criterion checks this constraint, because a criterion states behavior | None necessary |
| F-26 | CORRECTED | US-013 | The exclusions say that AC-013-07 checks the booking operation without the interface | SRC-03 §2 and §3 | AC-013-07 gives no expected reply, because the interface cannot cause this case | None necessary |

## Corrections without a finding identifier

| Report section | Files modified | Correction |
|---|---|---|
| 10.1, SC-05 and SC-12 | `open-questions.md` | The table of source points names D07 `list` and the vermilion value in the design brief |
| 13, buttons of a saved card | `business-rules.md`, US-009, US-013 | BR-12 says that a saved block has no buttons. AC-009-05 and AC-013-08 link to it |

## Totals

| Status | Number |
|---|---|
| CORRECTED | 26 |
| HUMAN_DECISION_REQUIRED | 0 |
| DISPUTED | 0 |
| NOT_ADDRESSED | 0 |

## Second pass

The re-verification had the result PASS_WITH_MINOR_FINDINGS. It gave F-16 the result PARTLY_RESOLVED and added R-01 to R-10. The corrections of F-02, F-13 and F-20 in the first pass caused R-01 to R-04.

The user accepted the recommendations for R-01 to R-04, R-06, R-07 and R-09 on 2026-12-24. This pass also changed the status text in `README.md` and `source-analysis.md`.

| ID | Status | Files modified | Correction | Source references | Remaining uncertainty | Human decision |
|---|---|---|---|---|---|---|
| F-16 | CORRECTED | `dependencies.md` | The table of single criteria now has AC-015-01, AC-022-10, AC-023-07 and AC-024-09. It also has the new criteria of this pass | None. This is a rule of the backlog | Four more criteria start with Leo as the selected member. The third pass changes this | None necessary |
| R-01 | CORRECTED | `business-rules.md`, `open-questions.md`, EPIC-01 | BR-24 keeps the fixed sentence if the two passages do not answer. BR-45 sets the text for the rest of a partial answer | SRC-01 "Lab documents", U13 | The fixed sentence can appear although a third document has the answer. The user accepted this | Q-56 |
| R-02 | CORRECTED | `business-rules.md`, `open-questions.md`, EPIC-01, EPIC-05, US-019 | BR-41 names the three cases of an answer that is not valid. New AC-019-15, AC-019-16 and AC-019-17 | SRC-03 §4 | None | Q-57, which changes Q-38 |
| R-03 | CORRECTED | `business-rules.md`, `open-questions.md`, EPIC-07, US-024 | BR-25 gives the decision and the proposed operation for a failure of each LLM call. Changed AC-024-04. New AC-024-19 | SRC-01 "Records", SRC-03 §4 | None | Q-58, which changes Q-50 |
| R-04 | CORRECTED | `business-rules.md`, `open-questions.md`, EPIC-05, US-015 | BR-38 now names availability questions. New AC-015-16 | SRC-03 §5 | None | Q-59 |
| R-05 | CORRECTED | US-017 | The postcondition now says that the new message can change the context | SRC-03 §3 | None | None necessary |
| R-06 | CORRECTED | `business-rules.md`, `open-questions.md`, EPIC-02, US-005 | BR-35 gives the second sort value. New AC-005-11 | SRC-01 "Schedule answers" | None | Q-60 |
| R-07 | CORRECTED | `business-rules.md`, `open-questions.md`, EPIC-07, US-024 | BR-25 gives the decision for a Confirm that cannot save. BR-43 covers each type of turn. New AC-024-20, AC-024-21 and AC-024-22 | SRC-01 "Records" | The decision in the entry of a message is not defined if the application cannot read the schedule. US-024 lists this as an exclusion | Q-61 |
| R-08 | CORRECTED | `non-functional-requirements.md` | NFR-10 now has the classes DETERMINISTIC (input height) and HUMAN_REVIEW (other points) | SRC-06 "Design defaults" | No criterion checks the input height | None necessary |
| R-09 | CORRECTED | `open-questions.md`, US-019 | US-003, US-014 and US-020 stay APPROVED. US-019 has the status READY_FOR_REVIEW | None | US-002 and US-025 also cite a changed rule. See S-03 | Q-62 |
| R-10 | CORRECTED | US-008, US-012 | New AC-008-14 for a missing instrument and AC-012-19 for a late Back of a cancellation review | SRC-03 §3, `11-refusals` | AC-008-14 had an incorrect mapping. See S-01 | None necessary |

## Third pass

`backlog-re-verification-2.md` had the result PASS_WITH_MINOR_FINDINGS. It gave F-16 the result PARTLY_RESOLVED and added S-01 to S-04. No independent verification covers the corrections of this pass.

| ID | Status | Files modified | Correction | Source references | Remaining uncertainty | Human decision |
|---|---|---|---|---|---|---|
| F-16 | CORRECTED | `dependencies.md` | The file now says that the selected member at the start of a check is test data. The row of AC-022-10 is removed for this reason. AC-005-06 now lists US-013 | None. This is a rule of the backlog | None | None necessary |
| S-01 | CORRECTED | US-008 | AC-008-14 now links to SR-029, BR-04 and BR-46 | SRC-03 §1 | None | None necessary |
| S-02 | CORRECTED | US-001 | New AC-001-16 checks the fixed sentence if more documents match. It is in US-001, because US-003 stays APPROVED (Q-62) | SRC-01 "Lab documents" | The author wrote the example question | None necessary |
| S-03 | CORRECTED | `open-questions.md` | US-002 and US-025 stay APPROVED. BR-17 and BR-25, which they cite, changed. The text of the two stories did not change | None | None | Q-63 |
| S-04 | CORRECTED | US-024 | The postcondition now has the exception in BR-43 | SRC-01 "Records" | None | None necessary |

After the third pass, the user approved the 19 changed stories (Q-63).
