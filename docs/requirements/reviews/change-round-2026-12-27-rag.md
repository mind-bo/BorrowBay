# Change round of 2026-12-27: the RAG extension

Status: record of the changes after the user approved the full RAG extension on 2026-12-27 (Q-91). The other files in this folder are history and did not change. The exact names, sizes, limits and criterion texts are working choices under this approval.

| File | Change |
|---|---|
| `open-questions.md` | New decisions Q-91 to Q-102. 18 earlier rows say which later decision changes them. Their original words stay |
| `business-rules.md` | New BR-47 to BR-51 and the list of the 12 instruments. Changed: BR-16, BR-17, BR-24, BR-25, BR-29, BR-32, BR-39, BR-41, BR-45 |
| `non-functional-requirements.md` | New NFR-13 and NFR-14. Changed: NFR-03, NFR-08, NFR-12, ARC-02, ARC-03, ARC-05 |
| `epics/` | New EPIC-08. New rows for the replaced source points in EPIC-01, EPIC-03, EPIC-05, EPIC-06 and EPIC-07 |
| `user-stories/` | New US-026, US-027 and US-028 with 27 criteria. Changed criteria: see the next table |
| `source-analysis.md` | SR-011, SR-012 and SR-028 changed. New entities Passage and Answer evidence. New AI-05 and AI-06. Changed boundaries and UJ-02 |
| `source-register.md` | More documents for the build, four new screens, GAP-05 |
| `README.md`, `backlog.md`, `dependencies.md` | New stories, totals, dependencies, external items and the exception for pass rates |
| `traceability/requirements-traceability.yaml` | The same changes, and a list of the totals |
| `docs/prd/PRD-amendments.md` | The statements of SRC-01 and SRC-02 that the extension replaces or completes. SRC-01 and SRC-02 did not change |

## Changed criteria

No ID and no class changed.

| Criterion | Change |
|---|---|
| AC-001-07 | Approved and current documents. The line about keywords is removed |
| AC-001-08 | New title. A maximum of four citations, in the order of the search |
| AC-001-12 | The line about a maximum of two documents is removed |
| AC-001-13 | New title. The answer gives all three parts with three citations |
| AC-001-14 | New title. The LLM receives the eight passages with the highest rank |
| AC-001-16 | New title. The condition no longer names keywords or more documents |
| AC-003-02, AC-003-03 | The condition is the result of the search, not a keyword. AC-003-02 also excludes the compose call |
| AC-007-02, AC-020-04, AC-020-11, AC-023-02 | 12 instruments |
| AC-016-08, AC-016-09, AC-016-13 | The question also gives the list of the 12 instruments |
| AC-018-04, AC-024-08 | A rule question can have more than two LLM calls |
| AC-019-04, AC-019-11 | New titles. "Compose call" replaces "second call" |
| AC-019-15, AC-019-16, AC-019-17 | "Compose call" replaces "second LLM call" |
| AC-024-19 | New title. A later LLM call |

## Totals

| Item | Before | After |
|---|---|---|
| Epics | 7 | 8 |
| Stories | 25 | 28 |
| Criteria | 279 | 306 |
| DETERMINISTIC | 241 | 263 |
| PROBABILISTIC | 38 | 43 |

A script compared the stories, the tables and the traceability file. This is a check by the author. A separate verifier must confirm the round.
