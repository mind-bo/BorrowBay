# Backlog re-verification report, second pass

Independent verification of the second correction pass. Date: 2026-12-24.

The earlier reports are `backlog-verification.md` and `backlog-re-verification.md`. The inventory is `re-verification-inventory.md`.

## 1. Executive summary

**Disposition: PASS_WITH_MINOR_FINDINGS.** No BLOCKER or MAJOR finding is open. Two MINOR items are open: a part of F-16, and S-01.

| Item | Result |
|---|---|
| Findings in this pass | 10 RESOLVED (R-01 to R-10), 1 PARTLY_RESOLVED (F-16), 0 NOT_RESOLVED, 0 REGRESSED |
| New findings | 0 BLOCKER, 0 MAJOR, 1 MINOR, 3 OBSERVATION |
| Coverage of 147 source items | 147 covered, 0 partial, 0 uncovered |
| New criteria | 11. The total is 278 in 25 stories |

The backlog is ready for test and evaluation design. No behavior needs an owner decision before its tests are designed. The two MINOR items are errors in mapping and dependency data. They do not change the behavior of the product.

## 2. Scope and limitations

- This report covers only the difference between the backlog of the last report and the current backlog.
- I read each changed line in the rules, requirements, questions, epics, index, dependencies and stories.
- I read the changed rules against all other rules and the stories that use them.
- I read only parts of the changed traceability file by eye. A script compared the full file with the stories.
- I did not verify the unchanged parts again, except where a changed rule or F-16 applies to them.
- I know the owner decisions Q-56 to Q-62 from the files of the author and from the task only.
- One reviewer judged the results. The limitations of the last report also apply.

## 3. Method

1. I compared the two states by diff.
2. I decided the result of the 11 findings from the files and the sources.
3. I then read the "Second pass" section of the resolution log.
4. I read each new and changed criterion for source, expected result, class, mapping and dependencies.
5. I ran my own scripts for identifiers, links, counts, dependencies and the traceability file.

## 4. Status of the 11 findings

| ID | Severity | Status | Evidence |
|---|---|---|---|
| F-16 | MINOR | PARTLY_RESOLVED | The four named rows are in the table. Four more criteria with the same need are not. See below |
| R-01 | MINOR | RESOLVED | BR-24 gives the fixed sentence "also if more approved documents match". BR-45 alone sets the text for the rest of a partial answer. See S-02 |
| R-02 | MINOR | RESOLVED | BR-41 makes the two cases not valid. AC-019-15 and AC-019-16 check them. AC-019-17 checks the exception for the fixed sentence |
| R-03 | MINOR | RESOLVED | BR-25 separates the first and the second call. AC-024-04 and AC-024-19 check the two results. The text "no operation ran" is removed |
| R-04 | MINOR | RESOLVED | BR-38 includes an availability question that gets the slot rule. AC-015-16 checks it |
| R-05 | OBSERVATION | RESOLVED | The postcondition of US-017 says "until the new message changes them" and cites BR-38 |
| R-06 | OBSERVATION | RESOLVED | BR-35 uses the instrument ID as the second sort value. AC-005-11 checks it |
| R-07 | OBSERVATION | RESOLVED | BR-25 and BR-43 give the values. AC-024-20, AC-024-21 and AC-024-22 check them |
| R-08 | OBSERVATION | RESOLVED | NFR-10 has the classes DETERMINISTIC and HUMAN_REVIEW |
| R-09 | OBSERVATION | RESOLVED | Q-62 records the approval. US-019 has the status READY_FOR_REVIEW. See S-03 |
| R-10 | OBSERVATION | RESOLVED | AC-012-19 checks a late Back of a cancellation review. AC-008-14 checks a missing instrument. See S-01 |

### F-16, open part

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | I |
| Affected | `dependencies.md` "Dependencies of single criteria", `criterion_dependencies` in the traceability file |
| Source | None. This is a defect in the backlog only |
| Description | The table now has AC-022-10 with US-021, because its Given is "Leo is the selected member". Four other criteria have the same Given. They are not in the table, and their stories do not depend on US-021. |
| Evidence | AC-005-03: "Leo is the selected member". AC-005-06: "Leo is the selected member and has no active booking". AC-006-05 and AC-007-04: "Leo is the selected member". AC-005-06 also needs a cancellation of B201 (US-013), as AC-005-04 does for its cancelled booking. |
| Expected correction | Add the four rows. As an alternative, state that the selected member is test data, and then remove the row for AC-022-10. |
| Human input | No |

My last report did not name these four criteria. It named four others and asked for a full comparison of each Given and When.

## 5. New findings

### 5.1 MINOR

#### S-01 AC-008-14 cites the incorrect source requirement

| Field | Content |
|---|---|
| Severity | MINOR |
| Dimension | H |
| Affected | US-008, AC-008-14, SR-030 in the traceability file |
| Source | ID §1 and U12, a start on the hour (SR-029). PRD "Checks before review and at confirmation", another date or duration (SR-030) |
| Description | The criterion checks a start at 10:30. It cites SR-030, which is about another date or duration. The rule for the start hour is SR-029. |
| Evidence | AC-008-14: "a request to reserve a slot tomorrow at 10:30, with the instrument named as missing", with `covers: [SR-030, BR-46]`. SR-029: "A reservation obeys the start hours in BR-04." SR-030: "For another date or duration, the application explains that only one-hour slots for tomorrow are available." AC-008-02 checks the same start and cites SR-029 and BR-04. |
| Expected correction | Replace SR-030 with SR-029 and BR-04 in AC-008-14. Build the traceability file again. |
| Human input | No |

### 5.2 OBSERVATION

| ID | Dimension | Affected | Source | Description and evidence | Expected correction | Human input |
|---|---|---|---|---|---|---|
| S-02 | E | BR-24, US-003, AC-003-01 | ID §4, Q-56 | BR-24 adds "also if more approved documents match". No criterion has this condition. ID §4 supports the rule, because "they" are the retrieved passages. The sentence can be untrue if a third document has the answer. The log says that the owner accepted this | Add a criterion or a case for this condition | No |
| S-03 | I | US-002, US-025, Q-62 | `README.md` | Q-62 confirms the approval of US-003, US-014 and US-020 only. US-025 cites BR-25, which changed in the two passes. US-002 cites BR-17, which changed in the first pass. The two stories stay APPROVED. Their criteria did not change and still agree with the rules. My finding R-09 did not name them | The owner confirms these two stories | Yes |
| S-04 | D | US-024 "Postconditions" | Q-41, Q-61 | The text says "The log contains one more entry than before the turn". BR-43, AC-024-16, AC-024-21 and AC-024-22 cover a turn without an entry | Add the BR-43 exception | No |

## 6. New and changed criteria

| Criterion | Support | Expected result | Class | Mapping | Dependencies |
|---|---|---|---|---|---|
| AC-005-11 | Q-60 | Clear | Correct | Correct | Correct |
| AC-008-14 | Q-46, `11-refusals` | Clear | Correct | Incorrect (S-01) | Correct |
| AC-012-19 | Q-45 | Clear | Correct | Correct | Correct |
| AC-015-16 | Q-59 | Clear | Correct | Correct | Correct |
| AC-019-15, AC-019-16 | Q-57, ID §4 | Clear | Correct | Correct | Correct |
| AC-019-17 | Q-57, SR-014 | Clear | Correct | Correct | Correct |
| AC-024-04 (changed), AC-024-19 | Q-58 | Clear | Correct | Correct | Correct |
| AC-024-20 to AC-024-22 | Q-61 | Clear | Correct | Correct | Correct |

I found no conflict between a changed rule and another rule. These pairs needed a check:

- **BR-41 and BR-17:** the fixed sentence can come with a named passage. AC-003-03 then gives the result, which is no citation.
- **BR-41 and SR-014:** AC-019-15 excludes the fixed sentence. AC-019-04 still prevents that sentence after a failed call.
- **BR-38 and BR-46:** a question that breaks a slot rule and has a missing detail also gets the slot rule. The context then loses its date and slot.
- **BR-25 and AC-024-11:** a conflict at Confirm and a storage failure have the same decision by meaning.

The decisions Q-56 to Q-62 cause no material problem. Q-56 has the accepted effect in S-02.

## 7. Accuracy of the "Second pass" section

I found no false statement about a file or a criterion. These statements are incomplete:

| Log entry | Problem |
|---|---|
| F-16, remaining uncertainty "None" | The table omits AC-005-03, AC-005-06, AC-006-05 and AC-007-04 |
| R-09, remaining uncertainty "None" | US-002 and US-025 also cite changed rules and stay APPROVED |
| R-10, remaining uncertainty "None" | AC-008-14 has an incorrect mapping |
| Files modified | The section does not name the changed status text in `README.md` and `source-analysis.md` |

The first two reports did not change.

## 8. Coverage

FR-08, FR-43 and AI-02 were partial in the last report. BR-24, BR-25 and BR-41 now cover them. The result is 147 covered, 0 partial and 0 uncovered.

"Covered" includes a requirement or a release obligation without a criterion.

## 9. Consistency checks

| Check | Result |
|---|---|
| Criteria | 278: 241 DETERMINISTIC, 37 PROBABILISTIC, 0 HUMAN_REVIEW |
| Story statuses | 6 APPROVED, 19 READY_FOR_REVIEW. The index and the front matter agree |
| Duplicate or undefined identifiers, broken links | None |
| Front matter, body, index, epic tables and traceability file | Equal |
| `depends_on` and `dependencies.md` | Equal, with no cycle |
| Criterion table and traceability file | Equal, with 60 criteria |
| Business rules without a criterion | None of 46 |
| Source requirements without a criterion | SR-067 to SR-070, which are release obligations |

## 10. Outstanding human decisions

| Decision | Reference |
|---|---|
| The approval of US-002 and US-025 after the changes to BR-17 and BR-25 | S-03 |
| The approval of the 19 stories with the status READY_FOR_REVIEW | `backlog.md` |
| The LLM provider and the model | `dependencies.md` |

## 11. Disposition

**PASS_WITH_MINOR_FINDINGS**

PASS is not possible, because two MINOR items are open. Test and evaluation design can start for all stories. This report does not approve the baseline. Only the owner can do that.
