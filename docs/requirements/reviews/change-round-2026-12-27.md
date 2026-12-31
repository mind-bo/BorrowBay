# Change round of 2026-12-27

Status: record of the changes after the user approved the fixes R-01 to R-38 of `docs/plan/02-review.md` on 2026-12-27. The contract `docs/contract.md` writes them out. The earlier reports in this folder are history and did not change. In this file, "R-nn" is an issue in `docs/plan/02-review.md`.

| File | Change |
|---|---|
| `open-questions.md` | New decisions Q-65 to Q-90. Q-01 to Q-64 did not change |
| `business-rules.md` | The approved fixes complete 24 rules. No new rule ID. BR-38 now agrees with AC-015-14 (R-26). BR-30 now names the two answers for a cancel request (R-27) |
| `non-functional-requirements.md` | Additions to NFR-02, NFR-03, NFR-07 to NFR-12, ARC-01, ARC-02, ARC-04 and ARC-05 |
| `source-analysis.md`, `source-register.md` | Session fields, page reload and restart, storage failure surfaces, documents for the build |
| `dependencies.md`, `backlog.md`, `README.md` | "Enabling work" points to `docs/plan/03-boilerplate-plan.md` section 7 (R-03) |
| Front matter of US-004, US-007, US-012, US-016, US-017, US-019, US-022 | The rules that the text cites and the header omitted (R-38) |
| `screens` in the front matter of 13 stories, and in the traceability file | The 14 new screens (R-08, R-19) |
| Text of US-001, US-003, US-015, US-016, US-019, US-022 to US-025 | Links to the changed rules, outside the criteria. US-019 now also has BR-34, and US-023 now also has BR-20 |
| `epics/` | Rules of the stories, and new rows under "Source points replaced or extended" |
| `traceability/requirements-traceability.yaml` | The same changes, and Q-65 to Q-90 with their fixes |
| `docs/prd/PRD-amendments.md` | New. SRC-01 and SRC-02 did not change |

No acceptance criterion changed: not the ID, the title, the class or the text. The totals stay 25 stories and 279 criteria, 241 DETERMINISTIC and 38 PROBABILISTIC.

A script compared the stories, the tables and the traceability file. This is a check by the author. A separate verifier must confirm the round.
