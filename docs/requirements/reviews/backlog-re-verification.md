# Backlog re-verification report

Second independent verification of the BorrowBay product backlog. Date: 2026-12-24.

The first report is `backlog-verification.md`. The inventory for this report is `re-verification-inventory.md`.

## 1. Executive summary

**Disposition: PASS_WITH_MINOR_FINDINGS.** No BLOCKER or MAJOR finding is open. Five MINOR items are open: one part of F-16, and R-01 to R-04.

| Item | Result |
|---|---|
| Earlier findings | 25 RESOLVED, 1 PARTLY_RESOLVED (F-16), 0 NOT_RESOLVED, 0 REGRESSED |
| New findings | 0 BLOCKER, 0 MAJOR, 4 MINOR, 6 OBSERVATION |
| Coverage of 147 source items | 144 covered, 3 partial, 0 uncovered |
| Acceptance criteria reviewed | 267 in 25 stories |
| Unsupported backlog items | 0 |

The backlog is ready for test and evaluation design, with one limit. Four behaviors need an owner decision before their tests are designed:

1. The answer when more documents match than the LLM receives (R-01).
2. A rule answer whose named sources are missing or not valid (R-02).
3. The log entry when the second LLM call fails (R-03).
4. The context after an availability question that breaks a slot rule (R-04).

The corrections of F-02, F-13 and F-20 caused these four findings. The corrections did what the first report asked, and each one left a case open.

## 2. Scope and limitations

I read these items in full:

- The PRD and the domain model, with their tables and seven images.
- `00-implementation-decisions.md` and the ten JSON files of D01 to D10.
- PRODUCT.md, SCREENS.md, DESIGN.md and the design brief for the screens.
- The text of the 25 screens.
- All stories, rules, requirements, questions, epics, dependencies and index files of the backlog.

A script read the full traceability file. I read parts of it by eye.

Limitations:

- I did not render the screens or the diagrams. I did not check layout, color or focus behavior.
- The text of the ten diagram pages and of the page with all diagrams contains the text of the JSON files. I checked this by script.
- I did not compare `catalog.html` with the 25 screens. My script could not read its embedded format.
- I did not read `design.json`, `build-catalog.py` or the fonts. I only searched `borrowbay.css`.
- I know the owner answers from `open-questions.md` and the resolution log only. I have no separate record of them.
- The PRD names `01-Functional-Baseline.md` as its source. That file is not in the repository.
- One reviewer judged the coverage. A second reviewer can classify some partial items differently.
- I saw the file names of the stories in a directory listing before I wrote my inventory. I had read no backlog file.
- The `asd-ste100` skill was not available. I applied its rules from the task text.

## 3. Method

1. I read the sources and wrote my inventory.
2. I read the backlog, and then compared it with its state before the corrections.
3. I judged each earlier finding from the files. Then I read the resolution log.
4. I read each criterion by meaning against its source.
5. My own scripts compared identifiers, titles, classes, links, dependencies, counts and the traceability file.
6. I read each finding again against the files before I recorded it.

The story statuses and the "covered" labels are not evidence in this report.

## 4. Status of the earlier findings

| ID | Severity | Status | Evidence |
|---|---|---|---|
| F-01 | MAJOR | RESOLVED | BR-23 uses the context "only if the reference is clear". US-015 step 5 and US-016 step 3 agree. AC-016-12 and AC-016-13 check an old value in the context |
| F-02 | MINOR | RESOLVED | BR-17 gives the owner of the citations. BR-45 gives the case of a third document. D01, D07 and SRC-03 §4 are recorded. See R-01 and R-02 for new gaps |
| F-03 | MINOR | RESOLVED | AC-012-18 checks "Cancel it." with two camera bookings |
| F-04 | MINOR | RESOLVED | BR-36 includes Back. AC-011-04 and AC-017-12 check it. See R-10 |
| F-05 | MINOR | RESOLVED | BR-46 gives the order. AC-004-13 and AC-008-13 check a missing time. See R-10 |
| F-06 | MINOR | RESOLVED | BR-38 sets the context "when it opens". AC-015-08 checks it |
| F-07 | MINOR | RESOLVED | BR-34 and BR-25 give the review state, Retry and the entry. AC-009-09, AC-013-11, AC-022-13, AC-022-14, AC-004-14, AC-024-17 and AC-024-18 check them |
| F-08 | MINOR | RESOLVED | AC-012-11 says "Maya has no active booking with the ID in the request, and asks for another ID" |
| F-09 | MINOR | RESOLVED | BR-12 and AC-013-10 give the message |
| F-10 | MINOR | RESOLVED | SR-076, AC-007-06, AC-021-15 and AC-023-01 exist. NFR-09 and NFR-10 name the other points. The eight criteria now give the name and the ID |
| F-11 | MINOR | RESOLVED | AC-001-01 contains the four terms of P1 |
| F-12 | MINOR | RESOLVED | `open-questions.md` lists SRC-03 §7 and Q-26 |
| F-13 | MINOR | RESOLVED | BR-25, AC-024-04, AC-024-10 and AC-024-11 give the two values. See R-03 for a new gap |
| F-14 | MINOR | RESOLVED | AC-017-10 uses one hour |
| F-15 | MINOR | RESOLVED | BR-03 and AC-023-01 do not require the weekday |
| F-16 | MINOR | PARTLY_RESOLVED | The rule and a table of 51 criteria exist. The table omits four criteria. See below |
| F-17 | MINOR | RESOLVED | U2, U3, U5 and U6 now include AC-006-01, AC-012-01, AC-007-01 and AC-004-12 |
| F-18 | MINOR | RESOLVED | Q-53 records the approval. The four files agree |
| F-19 | MINOR | RESOLVED | `README.md` defines `derivation`. 23 stories have `mixed`, and US-007 and US-018 have `explicit` |
| F-20 | OBSERVATION | RESOLVED | BR-38, AC-015-13 and AC-015-15 cover a refused reservation request. See R-04 for an availability question |
| F-21 | OBSERVATION | RESOLVED | The sequence is removed. The file refers to SRC-03 §8 |
| F-22 | OBSERVATION | RESOLVED | Q-55 and the table of source points record the older words |
| F-23 | OBSERVATION | RESOLVED | `README.md`: "each case gets its own result" |
| F-24 | OBSERVATION | RESOLVED | AC-008-08 and AC-008-09 ask for another time |
| F-25 | OBSERVATION | RESOLVED | ARC-04 refers to SRC-03 §2 in full |
| F-26 | OBSERVATION | RESOLVED | The exclusions of US-013 give the level of the check |

### F-16, open part

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | I |
| Affected | `dependencies.md` "Dependencies of single criteria", `criterion_dependencies` in the traceability file |
| Source | None. This is a defect in the backlog only |
| Description | The rule says "A criterion in this table needs the behavior of one more story for its check." Four criteria have this need. They are not in the table, and their stories have no such dependency. |
| Evidence | AC-015-01 needs US-001: "Maya asked "Where do I collect the thermal camera?" and received an answer". AC-022-10 needs US-021: "Leo is the selected member". AC-023-07 needs US-007: "the member then opens a reservation review". AC-024-09 needs US-008: "the application refused the request". The table has AC-024-01 with US-008 for the same request at 10:30. |
| Expected correction | Add the four rows. Then compare each Given and When with the table again. |
| Human input | No |

## 5. New findings

### 5.1 MINOR

#### R-01 Two rules give different answers when more documents match

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | D, E |
| Affected | BR-24, BR-45, US-003, AC-003-01 |
| Source | PRD "Lab documents": if no approved passage answers the question, the answer is the fixed sentence (SR-014). Q-44 |
| Description | BR-24 and BR-45 give different text for a partial answer. No rule gives the answer when the two retrieved passages do not answer, but more documents match. |
| Evidence | BR-24: "If they answer only a part, the answer gives that part and says that the rest is not in the lab documents." This has no condition. BR-45: "If more approved documents match, the application tells the LLM. The answer then asks the member to send the remaining part as a new question." For no answer at all, BR-24 applies: "If they do not answer the question, the answer is the fixed sentence in SR-014." A third document can contain the answer, and the fixed sentence is then not correct. AC-001-12 has the condition "no more than two approved documents match the question". AC-003-01 has no such condition, and US-003 does not cite BR-45. |
| Expected correction | Limit the statement in BR-24 to the case in which no more documents match. State the answer when the two passages do not answer and more documents match. Add the condition to AC-003-01. |
| Human input | Yes, for the second point |

#### R-02 No result exists for named sources that are missing or not valid

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | A, E |
| Affected | BR-17, BR-41, Q-38, Q-44, US-001, US-019 |
| Source | ID §4: the application checks each input before it uses it, and "The application adds the citations." PRD "Lab documents": citations with source type, ID and passage |
| Description | Q-44 makes the LLM name the supporting passages. The backlog does not say what occurs if the LLM names no passage, or a passage that the search did not return. |
| Evidence | BR-17: "The LLM names the passages that support its answer. The application adds the citations of these passages." BR-41: "An empty answer from the second LLM call is not valid." Q-38: "No other condition is set." NFR-06 requires a check of each LLM value, but no criterion applies it to the named passages. AC-001-15 checks the normal case only. As written, the application can show a rule answer with no citation. US-001 step 4 requires "one or two citations". |
| Expected correction | State the result for the two cases, and add a DETERMINISTIC criterion. |
| Human input | Yes |

#### R-03 The log says that no operation ran when the document search did run

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | B, D |
| Affected | BR-25, Q-50, AC-024-04 |
| Source | PRD "Records" (SR-064). ID §4: the application calls the LLM a second time after `SEARCH_DOCUMENTS` |
| Description | A rule question can fail in the second LLM call. The document search ran before that call. The log then gives an incorrect decision, and the proposed operation has no expected value. |
| Evidence | BR-25: "After an LLM failure, the decision says that the turn failed and that no operation ran." AC-019-04: "the first LLM call proposed a document search", and then the second call fails. US-020: "A rule question has two LLM calls, but it is one operation." AC-024-04 uses an availability question only. |
| Expected correction | State the decision and the proposed operation for a failure of the second call. Add this case to US-024. |
| Human input | Yes |

#### R-04 The context after an availability question that breaks a slot rule is not clear

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | D, E |
| Affected | BR-38, BR-26, Q-54, US-015 |
| Source | ID §5: a reference uses the session context if it is clear |
| Description | BR-38 clears the date and slot after "A request that a slot rule refuses". BR-26 does not call an availability question refused. It "gets the slot rule as its answer". Two readers can thus expect different contexts. |
| Evidence | AC-015-13 and AC-015-15 use a request to reserve only. Example: the context has CAM-01 at 10:00. Maya asks if LOG-01 is free at 10:30, and then sends "Reserve it." With one reading, the application asks for the time. With the other, a review for LOG-01 at 10:00 can open. This is the same effect as in F-20. |
| Expected correction | Say in BR-38 if the rule includes availability questions. Add this case to AC-015-13. |
| Human input | Yes |

### 5.2 OBSERVATION

| ID | Dimension | Affected | Source | Description and evidence | Expected correction | Human input |
|---|---|---|---|---|---|---|
| R-05 | D | US-017 "Postconditions" | ID §3, Q-54 | The text says "The last instrument, date and slot stay available as context". In AC-017-07 the new message is a refused request, and BR-38 then clears the date and slot | Add the BR-38 exception | No |
| R-06 | E | BR-35, US-005 | PRD "Schedule answers" | The list has "the order of their start times". A member can have two bookings at the same time for different instruments. No order exists for this case, so a check of the exact order can fail | Give a second sort value, or say that any order is correct | Yes |
| R-07 | A | BR-25, BR-43, US-024 | PRD "Records" | No criterion gives the decision in the entry of a Confirm that ends in a storage failure. BR-43 covers a log write failure for a Confirm only, and not for a message or a Back | State the values, or list them as exclusions | Yes |
| R-08 | G | NFR-10 | SCR "Design defaults" | "The message input grows to 8 lines, and then it scrolls" can have an objective check. Its only class is HUMAN_REVIEW | Add DETERMINISTIC for this point | No |
| R-09 | I | US-003, US-014, US-019, US-020 | `README.md` | The four stories stay APPROVED. The dependencies of US-019 and US-020 changed. BR-24, which US-003 cites, and BR-36, which US-014 cites, also changed. The changes in the criteria of these stories are zero | The owner confirms that the approval includes these changes | Yes |
| R-10 | E | BR-36, BR-46 | ID §3, Q-45, Q-46 | No criterion checks a late Back of a cancellation review. No criterion checks a slot rule together with a missing instrument. The rules give the two results | Add the cases to AC-017-12 and AC-008-13 | No |

## 6. Accuracy of the resolution log

I compared the log with the files. I found no false statement about a changed file, a new criterion or a changed criterion.

These statements are incomplete:

| Log entry | Problem |
|---|---|
| F-16 "CORRECTED", "A new table gives the dependencies of single criteria" | The table omits AC-015-01, AC-022-10, AC-023-07 and AC-024-09 |
| F-02, remaining uncertainty | It says that a new question can get the fixed sentence. It does not give the conflict of BR-24 and BR-45, or a missing or incorrect named source |
| F-13, remaining uncertainty | It does not name a failure of the second LLM call |
| F-20, remaining uncertainty | It does not name availability questions |
| "A story with a changed text now has the status READY_FOR_REVIEW" | US-002, US-003, US-014, US-019, US-020 and US-025 have changed front matter and stay APPROVED. The statement is true for the body text only |

The first report and `reference-inventory.md` did not change.

## 7. Coverage

The count uses the 147 items of `reference-inventory.md`. I judged each item by the meaning of the backlog text.

| Category | Total | Covered | Partial | Uncovered |
|---|---|---|---|---|
| Functional requirements (FR) | 47 | 45 | 2 | 0 |
| Non-functional requirements (NFR) | 13 | 13 | 0 | 0 |
| Business rules (BR) | 12 | 12 | 0 | 0 |
| Domain invariants (INV) | 8 | 8 | 0 | 0 |
| Lifecycle (LC) | 9 | 9 | 0 | 0 |
| User journeys (UJ) | 5 | 5 | 0 | 0 |
| UI (UI) | 24 | 24 | 0 | 0 |
| Authorization (AUTH) | 6 | 6 | 0 | 0 |
| Architecture (ARC) | 9 | 9 | 0 | 0 |
| AI behavior (AI) | 7 | 6 | 1 | 0 |
| Failure and recovery (FAIL) | 7 | 7 | 0 | 0 |
| **Total** | **147** | **144** | **3** | **0** |

Partial items:

| Item | Reason |
|---|---|
| FR-08, the fixed not-found sentence | The sentence can appear when a third document matches (R-01) |
| FR-43, the content of a log entry | A failure of the second LLM call has no correct value (R-03) |
| AI-02, the check of each LLM input | The named passages have no check result (R-02) |

"Covered" includes a cross-cutting requirement or a release obligation without a criterion. It does not mean that a criterion exists for each item.

I found no invented product capability. The content that goes further than the sources has an owner decision in `open-questions.md`.

## 8. Criteria quality

- All 267 criteria have a Given, a When and a Then.
- The new and changed criteria are observable. Their expected results agree with their rules.
- The criteria with two or more cases are usable, because each case gets its own result.
- The open quality problems are R-01 to R-04, R-06 and R-10.
- US-012 has 18 criteria and stays the largest story. It has one coherent outcome.

## 9. Classification

| Class | Criteria |
|---|---|
| DETERMINISTIC | 230 |
| PROBABILISTIC | 37 |
| HUMAN_REVIEW | 0 |

I found no incorrect class in a criterion. Interpretation and wording by the LLM are PROBABILISTIC. Permissions, data integrity and fixed output are DETERMINISTIC. The threshold (five runs, all must pass) is an owner decision (Q-26). NFR-08, NFR-09 and NFR-10 have HUMAN_REVIEW at the requirement level. See R-08.

## 10. Traceability

| Check | Result |
|---|---|
| Duplicate, unknown or undefined identifiers | None |
| Broken relative links | None |
| Identifier, title and class in the front matter and the body | Equal for all 267 criteria |
| Traceability file and stories | Equal for links, titles, classes and dependencies |
| Index and epic tables and stories | Equal |
| Acceptance cases U1 to U15 | Each has one or more criteria. The index map is equal to the front matter |
| Business rules without a criterion | None of 46 |
| Source requirements without a criterion | SR-067 to SR-070. They are release obligations |
| Constraints and NFRs without a criterion | ARC-01, ARC-02, ARC-04, ARC-06, NFR-08, NFR-09, NFR-10. The traceability file shows them as "story_link_only" |

## 11. Dependencies and readiness

- `depends_on` in the stories and the table in `dependencies.md` are equal. All targets exist.
- The story dependencies have no cycle.
- The criterion table and the traceability file are equal. The two omit the same four criteria (F-16).
- `backlog.md` lists 7 APPROVED and 18 READY_FOR_REVIEW stories. The front matter agrees.
- No question is open in the backlog. R-01 to R-04 show that four questions are necessary.
- No source names the LLM provider or the model. `dependencies.md` records this. The evaluation runs need it.

## 12. Outstanding human decisions

| Decision | Finding |
|---|---|
| The answer when the two passages do not answer and more documents match | R-01 |
| The result when the LLM names no passage, or a passage that was not retrieved | R-02 |
| The decision and the proposed operation in the log after a failure of the second LLM call | R-03 |
| The context after an availability question that breaks a slot rule | R-04 |
| The order of two bookings with the same start time | R-06 |
| The log values for a storage failure, and the result of a log write failure for a message or a Back | R-07 |
| The approval of US-003, US-014, US-019 and US-020 after the changes | R-09 |
| The approval of the 18 stories with the status READY_FOR_REVIEW | `backlog.md` |
| The LLM provider and the model | `dependencies.md` |

## 13. Disposition

**PASS_WITH_MINOR_FINDINGS**

The standard permits this disposition when no BLOCKER or MAJOR finding is open. PASS is not possible, because five MINOR items are open.

Test and evaluation design can start. The tests for the cases in R-01 to R-04 must wait for the owner decisions. This report does not approve the baseline. Only the owner can do that.
