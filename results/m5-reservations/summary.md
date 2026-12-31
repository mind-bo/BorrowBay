# Results of M5: Reservations

## Identity

| Item | Value |
|---|---|
| Branch | `m5-reservations` |
| Commit checked | `125a50625d141aae8b4427ba7690c1b073755a0d` |
| Release hash (M10 only) | not applicable |
| Date (UTC) | 2026-12-28 |
| Environment | Ubuntu 24.04, Python 3.13.18, Google Chrome for Testing |
| Batch | 2 of 2 |

Since `m4-accepted`, only `web/` changed in `src/`. The server, prompts, settings, lock file and content are the same.

| Round | Commit | Verdict | Reason |
|---|---|---|---|
| 1, batch 1 | `b7aed08` | **FAIL** | The builder tests missed 3 of 59 planted faults (F-M5-01 to F-M5-03). No defect in the behaviour |
| 2, batch 2 | `125a506` | PASS | The page state has a new structure, the tests were added, and C-06 has three more rules for a lost answer |

Between the rounds, only three scripts of the page changed in `src/`, checked by diff. So batch 2 ran the builder tests, the full browser suite, all page faults and the isolation check. The server tests, the runner tests, the 23 server faults and the live runs are from batch 1 and still count.

## Builder tests

Source: `builder-check.txt`, run by the evaluator on a clean clone of the commit.

| Command | Exit code | Passed | Failed | Skipped |
|---|---|---|---|---|
| `scripts/check.py`, without a browser | `0` | `1227` | `0` | `0` |
| `scripts/check.py`, browser | `0` | `201` | `0` | `0` |
| `pytest tests/meta` | `0` | `2` | `0` | `0` |

## Results of the evaluator

| Criterion | Class | Result | Live runs |
|---|---|---|---|
| AC-004-07 | DETERMINISTIC | pass | - |
| AC-005-05 | DETERMINISTIC | pass | - |
| AC-005-08 | DETERMINISTIC | pass | - |
| AC-005-11 | DETERMINISTIC | pass | - |
| AC-006-06 | DETERMINISTIC | pass | - |
| AC-007-01 | PROBABILISTIC | pass | 2 of 2 |
| AC-007-02 | DETERMINISTIC | pass | - |
| AC-007-03 | DETERMINISTIC | pass | - |
| AC-007-04 | DETERMINISTIC | pass | - |
| AC-007-05 | DETERMINISTIC | pass | - |
| AC-007-06 | DETERMINISTIC | pass | - |
| AC-007-07 | DETERMINISTIC | pass | - |
| AC-007-08 | DETERMINISTIC | pass | - |
| AC-007-09 | DETERMINISTIC | pass | - |
| AC-008-01 | PROBABILISTIC | pass | 4 of 4 |
| AC-008-02 | DETERMINISTIC | pass | - |
| AC-008-03 | DETERMINISTIC | pass | - |
| AC-008-04 | DETERMINISTIC | pass | - |
| AC-008-05 | DETERMINISTIC | pass | - |
| AC-008-06 | DETERMINISTIC | pass | - |
| AC-008-07 | DETERMINISTIC | pass | - |
| AC-008-08 | DETERMINISTIC | pass | - |
| AC-008-09 | DETERMINISTIC | pass | - |
| AC-008-10 | DETERMINISTIC | pass | - |
| AC-008-11 | DETERMINISTIC | pass | - |
| AC-008-12 | DETERMINISTIC | pass | - |
| AC-008-13 | DETERMINISTIC | pass | - |
| AC-008-14 | DETERMINISTIC | pass | - |
| AC-009-01 | DETERMINISTIC | pass | - |
| AC-009-02 | DETERMINISTIC | pass | - |
| AC-009-03 | DETERMINISTIC | pass | - |
| AC-009-04 | DETERMINISTIC | pass | - |
| AC-009-05 | DETERMINISTIC | pass | - |
| AC-009-06 | DETERMINISTIC | pass | - |
| AC-009-07 | DETERMINISTIC | pass | - |
| AC-009-09 | DETERMINISTIC | pass | - |
| AC-009-10 | DETERMINISTIC | pass | - |
| AC-009-11 | DETERMINISTIC | pass | - |
| AC-010-01 | DETERMINISTIC | pass | - |
| AC-010-02 | DETERMINISTIC | pass | - |
| AC-010-03 | DETERMINISTIC | pass | - |
| AC-010-04 | DETERMINISTIC | pass | - |
| AC-010-05 | DETERMINISTIC | pass | - |
| AC-010-06 | DETERMINISTIC | pass | - |
| AC-011-01 | DETERMINISTIC | pass | - |
| AC-011-02 | DETERMINISTIC | pass | - |
| AC-011-03 | DETERMINISTIC | pass | - |
| AC-011-04 | DETERMINISTIC | pass | - |
| AC-023-07 | DETERMINISTIC | pass | - |

| Count | Pass | Fail | Not run |
|---|---|---|---|
| Closing in this milestone | 49 | 0 | 0 |
| Earlier milestones, checked again | 36 | 0 | 5 |

The two probabilistic criteria had the early run of this milestone, once for each case. They run again five times at M10. The 5 criteria that were not run are the probabilistic criteria of M4: their live run was not repeated, because the server, the prompts and the default pair did not change.

The evaluator's suite for the application: 798 tests, 798 passed, 0 failed, 0 skipped; 101 more than at M4. The 134 browser tests ran on this commit, the other 664 in batch 1. 17 tests of behaviour that only M0 had were left out. The tests of the evaluator's own runner: 1704 passed.

| Other check | Result |
|---|---|
| Planted faults: found by the builder tests / by the evaluator / planted | 69 / 69 / 69, missed rules: none. 23 on the server (batch 1), 46 in the page (batch 2; 36 adapted to the new code, 10 new). In batch 2 the evaluator's suite first missed one, a message after the end of a review; a test was added and then found it. One planted change had no effect and was corrected |
| Accessibility of the new states | 12 states, each at 1280 and 320 px and at 100% and 200% text: 0 violations of WCAG 2.0 to 2.2 A and AA in axe, no sideways scroll, no cut text, each control visible with the focus. The states of M4 passed again |
| Isolation check | 0 leaks. The held-out files were not opened, so their texts were not compared |
| Prompt check; data check; checks of the library (A1) | 0 errors; 0 errors; 0 errors |
| Writes without Confirm; data of the other member | 0; 0 |

| Exit gate, point under "In addition" | Result | Evidence |
|---|---|---|
| No write without Confirm in any test or live run | pass | All rows compared after messages, Back, a member switch and a review without Confirm, and after each of the 6 live cases |
| Every planted fault is found by both suites | pass | 69 of 69. In round 1: fail, 56 of 59 for the builder tests |

The rules of the planted faults: on the server, one active booking for a slot, the check at Confirm and its lock, the number and the epoch of a review, the repeated Confirm, the review after a failure, a conflict, a booking, Back, a message and a switch, the rollback, the member and ID of the booking, the slot rules, and no data of the other member. In the page, the buttons and texts of each block, a message during a Confirm and after a lost one, replies in any order and in a new chat, the doubt after a lost answer and what ends it, Retry, no answer, the focus, and text as characters.

## Live runs

| Item | Value |
|---|---|
| Model, as requested and as served | `deepseek/deepseek-v4.1-flash-1214`, the same in the reply |
| Embedding model, reranking model, from A3 | not applicable |
| Provider | `primeintellect` |
| LLM calls, repeats after a provider error (each one with its cause) | 6, 0 |
| LLM failures, schedule failures (P-60) | 0, 0 |
| Cost | 0.00098 USD of the limit of 1 USD |
| Time of a call: median, 95th percentile | 0.47 s, 0.66 s (6 calls only) |

The turns went through the HTTP interface of the application with the approved default pair, with a recording relay of the evaluator before the provider.

## Question set, A2 to A4 and M10

Not applicable at M5.

## Failures and open defects

Open: none. The three points of round 1 were absent builder tests; the behaviour was correct. The builder tests now find these faults.

| ID | Severity | Criterion | Observed, in general words | Rule | State |
|---|---|---|---|---|---|
| F-M5-01 | minor | - | No builder test fails if two alerts, each with a Retry, are in the conversation at the same time | C-06, "At most one Retry" | fixed at `125a506` |
| F-M5-02 | minor | - | No builder test fails if the alert and its Retry stay while a Retry of Confirm waits for its answer | C-06, screen 13c | fixed at `125a506` |
| F-M5-03 | minor | - | No builder test fails if the answer to the Confirm of an earlier review is used for a newer review | C-06, late answer | fixed at `125a506` |

Earlier open points were not checked again: F-M0-06 and F-M3-07 (M8), F1 of A1 (A2).

## Raw results

| Item | Value |
|---|---|
| Commit of the evaluation repository | `10e09d7` |
| Archive | `results/m5-reservations/batch-02.tar.gz` |
| SHA-256 | `c0a82fdc4ac6d7ff9c322c91bbbb46558c817f164c5ca184faa9a6e7efe33401` |
| Archive of batch 1, with the live runs | `results/m5-reservations/batch-01.tar.gz` |
| SHA-256 | `3ecb6a2a59ac8a50f96fbaf36ae403fc5aabc3369a7b3098d646a9a2cbc7a026` |

## Not checked

- Commits after `125a506`.
- The criterion of US-009 that closes at M6, and the member selector and Reset in the page (M8).
- Other wordings with the real model: only the 6 cases ran, once each.
- A real screen reader, and other browsers than Chrome. 200% text was set as the font size of the page.
- The planted faults of earlier milestones, except the protections of Confirm that are planted again here.
- A second live run: the server, prompts and settings did not change.

## Verdicts

| Role | Verdict | Date | Source |
|---|---|---|---|
| Reviewer | FAIL in the first round, PASS in the second; one minor point accepted in C-06 | 2026-12-28 | `verify/review-m5-reservations.md` |
| External evaluator, round 1 | FAIL | 2026-12-28 | This file, `b7aed08` |
| External evaluator, round 2 | PASS | 2026-12-28 | This file |
| User, only at M0, M1b, M6, A3, A4 and M10 | not applicable | - | - |
