# Results of A5: Answer evidence

**PASS at `27a104a`.** The evidence agrees with the evaluator's own search and, for nine real questions, with the real requests. The three findings of the first round are fixed. No finding of A5 is open.

## Identity

| Item | Value |
|---|---|
| Branch | `a5-answer-evidence` |
| Commit checked | `27a104a18f4960ad99efbe5f9632d6f68da325a6`. The full suites and the live runs: `f2f22f4`; since then the line with the sources of a statement, two tests and texts changed |
| Release hash (M10 only) | not applicable |
| Date (UTC) | 2026-12-29 |
| Environment | Ubuntu 24.04, Python 3.13.18, Google Chrome |
| Batch | 2 of 2; round 2 without a live call |

| Round | Commit | Verdict | Reason |
|---|---|---|---|
| 1 | `f2f22f4`, before the history was rewritten `19bfa47` | PASS for all criteria, gate open | F-A5-62 |
| 2 | `27a104a` | **PASS** | F-A5-60, F-A5-61 and F-A5-62 fixed |

## Builder tests

Source: `builder-check.txt`, run by the evaluator on a clean clone.

| Command | Exit code | Passed | Failed | Skipped |
|---|---|---|---|---|
| `scripts/check.py`, without a browser | `0` | `2237` | `0` | `0` |
| `scripts/check.py`, browser | `0` | `409` | `0` | `0` |
| `pytest tests/meta` | `0` | `2` | `0` | `0` |

## Results of the evaluator

| Criterion | Class | Result | Live runs |
|---|---|---|---|
| AC-028-01 to AC-028-06 | DETERMINISTIC | pass | - |
| AC-026-06, AC-026-07, with the evidence | DETERMINISTIC | pass | - |

| Count | Pass | Fail | Not run |
|---|---|---|---|
| Closing in this milestone | 6 | 0 | 0 |
| Earlier milestones, checked again | all DETERMINISTIC | 0 | the PROBABILISTIC ones: no prompt and no model call changed |

| Suite of the evaluator, round 1 | Without search service | With the fake service |
|---|---|---|
| Server | 1209 passed, imports included | 1196 passed |
| Browser | 328 passed, 1 expected failure (F-A5-60, passes in round 2) | the same |
| Own runner, clean checkout | 2048 passed | not needed |

Round 2: the suites of the evidence and of the rule answers again, 139 passed on the server and 149 in the browser. 0 tests were skipped; 17 tests of behaviour that only M0 had were left out. Older checks that expected no evidence were adapted; no check was made weaker.

| Other check | Result |
|---|---|
| Places "by words" and "by meaning", score, order, "sent" | Equal to the evaluator's own search: one, two and three searches; four modes; all eight combinations of fallbacks; one failed ranking of three |
| Planted faults: found by the builder tests / by the evaluator / planted | Round 1: 40 / 41 / 41; the missed one is F-A5-61. Round 2, on what changed: 4 / 4 / 4 |
| Accessibility | axe without a finding, open and closed, at 320 and 1280 px, with 100% and 200% text; state in the accessibility tree |
| Protected content | No old version, note, member, booking, prompt, reasoning text or key in the evidence |
| Isolation check | Files: only 6 places with common words, no evaluation content. History: each version of each text file and all commit messages of the branch, no evaluation content. The reports of A2 and A3 were read: they hold no question and no answer |
| Prompt check | The 3 known lines, all coincidence; no prompt changed |

| Exit gate, point under "In addition" | Result | Evidence |
|---|---|---|
| The report agrees with the raw results, also where a step did not help | pass | `report.md` |

## Live runs

Nine rule questions in a real browser: three with several parts, one without an answer, and some whose value stands in a table. The page was compared with the requests at a relay: searches, passages sent, scores, statements, number of removed ones, check, times.

| Item | Value |
|---|---|
| Evidence equal to the real requests | 9 of 9 |
| Answers right | 9 of 9, read by the evaluator alone |
| Model, embedding, reranking | `deepseek/deepseek-v4.1-flash-1214`, `qwen/qwen3-embedding-8b`, `nvidia/nemotron-3.5-rerank-8b` |
| Provider | `primeintellect`; `primeintellect/bf16`, `deepinfra/fp16` |
| Refusals, fallbacks, removed statements | 0, 0, 0 |
| Cost | 0.014 USD, limit 0.03 |

Three questions were asked two times, because the first comparison had an error of the evaluator's script. No result was chosen by its content. A fallback and a removed statement were seen only with scripted services.

## Failures and open defects

| ID | Severity | Criterion | Observed, in general words | Rule | State |
|---|---|---|---|---|---|
| F-A5-62 | gate | - | The report of A4 in this repository held questions of the development part with answers. The held-out part was not concerned, and no prompt changed since then | `05`, section 4 | fixed: numbers only, and the history was rewritten |
| F-A5-60 | minor | NFR-10 | In the line with the sources of a statement, an instrument ID could break at the end of a line on a narrow page | `DESIGN.md`, Aligned Numbers Rule | fixed |
| F-A5-61 | minor: the application was right | AC-028-02 | No builder test noticed a planned text that the evidence names two times | C-16 | fixed |

The old commit with the report is in no branch or tag, but Git still keeps it in the local object store until the reflogs expire and `git gc` runs.

Observation, no defect: the label "Passages found, best first" is not always the order of the scores. With several searches, the list takes one passage of each search in turn, and with one search two places belong to the search by words. The page does not say this.

## Raw results

| Item | Value |
|---|---|
| Commit of the evaluation repository | the commit that adds `results/a5-answer-evidence/batch-02` |
| Archive | `batch-01/` and `batch-02/`, not packed yet |

## Not checked

- AC-028-07 on the page with the member selector and Reset: M9. A reload was checked.
- A real screen reader: only the accessibility tree. Windows, macOS, other browsers than Chrome.
- The planted faults of earlier milestones.
- The questions kept for M10: not opened.

## Verdicts

| Role | Verdict | Date | Source |
|---|---|---|---|
| External evaluator, round 1 | PASS for all criteria; gate open, F-A5-62 | 2026-12-29 | This file |
| External evaluator, round 2 | **PASS** | 2026-12-29 | This file |
| User | open | - | `report.md`, in the evaluation repository |
