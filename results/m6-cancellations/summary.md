# Results of M6: Cancellations

## Identity

| Item | Value |
|---|---|
| Branch | `m6-cancellations` |
| Commit checked | `f6d2bb8cc8979c3cc7fe3253a9a69316b4341363` |
| Release hash (M10 only) | not applicable |
| Date (UTC) | 2026-12-28 |
| Environment | Ubuntu 24.04, Python 3.13.18, Google Chrome for Testing |
| Batch | 2 of 2 |

Since `m5-accepted`, only three scripts of the page and the prompt `propose.md` changed in `src/`. The server, settings, lock file and content are the same.

| Round | Commit | Verdict | Reason |
|---|---|---|---|
| 1, batch 1 | `85f1cbd` | PASS, F-M6-51 open | No criterion failed. The interpretation of a new request took an hour that the member did not give |
| 2, batch 2 | `f6d2bb8` | PASS, no open finding | The prompt was corrected, and one text of the page after a lost answer |

Between the rounds, only `web/reviews.js` and `propose.md` changed in `src/`, checked by diff. Batch 2 ran the builder tests, the server and browser suites, the checks, all live parts and the faults of the changed page rule. The import and meta tests and 46 planted faults are from batch 1 and still count.

## Builder tests

Source: `builder-check.txt`, run by the evaluator on a clean clone of the commit.

| Command | Exit code | Passed | Failed | Skipped |
|---|---|---|---|---|
| `scripts/check.py`, without a browser | `0` | `1270` | `0` | `0` |
| `scripts/check.py`, browser | `0` | `271` | `0` | `0` |
| `pytest tests/meta` | `0` | `2` | `0` | `0` |

## Results of the evaluator

| Criterion | Class | Result | Live runs |
|---|---|---|---|
| AC-005-04 | DETERMINISTIC | pass | - |
| AC-005-06 | DETERMINISTIC | pass | - |
| AC-006-08 | DETERMINISTIC | pass | - |
| AC-009-08 | DETERMINISTIC | pass | - |
| AC-012-01 | PROBABILISTIC | pass | 2 of 2 |
| AC-012-02 | PROBABILISTIC | pass | 1 of 1 |
| AC-012-03 | DETERMINISTIC | pass | - |
| AC-012-04 | DETERMINISTIC | pass | - |
| AC-012-05 | DETERMINISTIC | pass | - |
| AC-012-06 | DETERMINISTIC | pass | - |
| AC-012-07 | DETERMINISTIC | pass | - |
| AC-012-08 | DETERMINISTIC | pass | - |
| AC-012-09 | DETERMINISTIC | pass | - |
| AC-012-10 | DETERMINISTIC | pass | - |
| AC-012-11 | DETERMINISTIC | pass | - |
| AC-012-12 | DETERMINISTIC | pass | - |
| AC-012-13 | DETERMINISTIC | pass | - |
| AC-012-14 | DETERMINISTIC | pass | - |
| AC-012-15 | DETERMINISTIC | pass | - |
| AC-012-16 | DETERMINISTIC | pass | - |
| AC-012-17 | DETERMINISTIC | pass | - |
| AC-012-18 | PROBABILISTIC | pass | 1 of 1 |
| AC-012-19 | DETERMINISTIC | pass | - |
| AC-013-01 | DETERMINISTIC | pass | - |
| AC-013-02 | DETERMINISTIC | pass | - |
| AC-013-03 | DETERMINISTIC | pass | - |
| AC-013-04 | DETERMINISTIC | pass | - |
| AC-013-05 | DETERMINISTIC | pass | - |
| AC-013-06 | DETERMINISTIC | pass | - |
| AC-013-07 | DETERMINISTIC | pass | - |
| AC-013-08 | DETERMINISTIC | pass | - |
| AC-013-09 | DETERMINISTIC | pass | - |
| AC-013-10 | DETERMINISTIC | pass | - |
| AC-013-11 | DETERMINISTIC | pass | - |
| AC-013-12 | DETERMINISTIC | pass | - |
| AC-013-13 | DETERMINISTIC | pass | - |
| AC-014-01 | DETERMINISTIC | pass | - |
| AC-014-02 | DETERMINISTIC | pass | - |
| AC-014-03 | DETERMINISTIC | pass | - |
| AC-014-04 | DETERMINISTIC | pass | - |
| AC-014-05 | DETERMINISTIC | pass | - |
| NFR-01 | DETERMINISTIC | pass | - |

| Count | Pass | Fail | Not run |
|---|---|---|---|
| Closing in this milestone, with NFR-01 | 42 | 0 | 0 |
| Earlier milestones, checked again | 90 | 0 | 0 |

The three probabilistic criteria had their early run in both rounds, once for each case, with the prompt of that round. The 7 probabilistic criteria of M4 and M5 ran again once with the new prompt. All run five times at M10.

The evaluator's suite for the application: 874 tests, 874 passed, 0 failed, 0 skipped; 76 more than at M5. 17 tests of behaviour that only M0 had were left out. The tests of the evaluator's own runner: 2029 passed; they run for each case, and there are new cases.

| Other check | Result |
|---|---|
| Planted faults: found by the builder tests / by the evaluator / planted | 55 / 55 / 55 (28 on the server, 27 in the page), missed rules: none. 46 were planted in batch 1, and 9 in batch 2 for the changed page rule. In the first run the evaluator's suite missed two: a slot that cannot be read after the booking was read, and a text that is shown twice. In batch 2 it missed one: a read failure that arrives before the first answer. Checks were added and then found them |
| Accessibility of the new states | 10 states, each at 1280 and 320 px and at 100% and 200% text: 0 violations of WCAG 2.0 to 2.2 A and AA in axe, no sideways scroll, no cut text, each control visible with the focus. The states of M4 and M5 passed again |
| Isolation check, also for the words of the evaluation in the new prompt | 0 leaks. The held-out files were not opened, so their texts were not compared |
| Prompt check; data check; checks of the library (A1) | 0 errors; 0 errors; 0 errors |
| Writes without Confirm; data of the other member | 0; 0 |
| U3, U10, U15, prepared for M10 | The deterministic parts pass by the HTTP interface with scripted replies, and also in the circle on the page |

| Exit gate, point under "In addition" | Result | Evidence |
|---|---|---|
| NFR-01 holds for reservation and cancellation | pass | A fault at the start, at the write and at the commit, for both: all rows the same and the review open, then one change after Retry. 24 pairs of decisions at the same time |
| The user has reserved and cancelled a booking | pass | The user accepted on 2026-12-28 |

The rules of the planted faults: on the server, owner, status, instrument, hour, day and ID of a match; the question which one; equal answers for an unknown ID and an ID of the other member; owner, status and ID in the write; the record of a cancelled booking; the repeated Confirm and the state of the slot; a booking that is not active any more; commit, failure and review; the texts of Back and of a new message. In the page, the words, ID and buttons of the review and of each block, answers in any order, the free slot, a lost answer, Retry and a new message.

## Live runs

| Item | Value |
|---|---|
| Model, as requested and as served | `deepseek/deepseek-v4.1-flash-1214`, the same in the reply |
| Embedding model, reranking model, from A3 | not applicable |
| Provider | `primeintellect` |
| LLM calls, repeats after a provider error (each one with its cause) | round 1: 23, 0; round 2: 197, 0 |
| LLM failures, schedule failures (P-60) | 0, 0 |
| Cost | 0.0018 USD and 0.0083 USD, each of a limit of 1 USD |
| Time of a call in the trial: median, 95th percentile | 0.41 s, 0.67 s (110 calls) |

| Live part of round 2, new prompt | Result |
|---|---|
| The complete trial set of M1b, for the approved model: 18 cases and 4 rule answers, five runs each | 110 of 110. The evaluator read the 15 rule answers: each statement is supported, no needed fact is absent |
| The cases of the ten probabilistic criteria of M4, M5 and M6, by the HTTP interface | 16 of 16 at the first try |
| The steps under "What to try" in the README, in one chat | 3 of 3 times, 5 of 5 steps |
| One circle in a real browser, words of the evaluator | 5 of 5 steps |
| New cases of the evaluator: a new request after a saved change, to cancel, reserve or check, with and without a reference to the last slot | 16 of 17 cases, three runs each. In one case the model took the hour of the last slot (3 of 3). The wording of that case can refer to that slot, so it is not counted as a defect; the same request in clear words passed 3 of 3. In both forms nothing is written |

No change before Confirm in any run. In round 1, with the old prompt: 4 of 4 cases, the circle 5 of 5 steps, and the README stopped at its third step in 3 of 3 tries (F-M6-51).

## Question set, A2 to A4 and M10

Not applicable at M6.

## Failures and open defects

Open: none. No criterion failed in either round.

| ID | Severity | Criterion | Observed, in general words | Rule | State |
|---|---|---|---|---|---|
| F-M6-51 | minor | - | After a reservation, a new request that named only the instrument took the hour of the last slot. So a request to cancel opened a review at once, and not the question which one, and the steps of the README stopped. Nothing was written without Confirm | BR-15, US-015 rule 5 | fixed in the prompt at `f6d2bb8`; the steps and the new cases pass |

The changed text of the page, after a lost answer and a read failure, was a finding of the reviewer (F-M6-01). The new checks of the evaluator for it fail on `85f1cbd` and pass here.

Earlier open points were not checked again: F-M0-06 and F-M3-07 (M8), F1 of A1 (A2).

## Raw results

| Item | Value |
|---|---|
| Commit of the evaluation repository | round 1: `62c1a23`; round 2: `819a74c` |
| Archive | `results/m6-cancellations/batch-02.tar.gz` |
| SHA-256 | `669f450dd1db04ab1b4f7eaa0e78c09ac7bbb08f81fa563d30ce68bd4dd60495` |
| Archive of batch 1 | `results/m6-cancellations/batch-01.tar.gz` |
| SHA-256 | `0af600e1a0468200eed7d543c30f2a9d6ad27e29300c05a06b9b44f2027e22fa` |

## Not checked

- Commits after `f6d2bb8`.
- Other wordings with the real model: only the parts above ran. The probabilistic criteria that close later did not run with the new prompt, except those in the trial set.
- The start on Windows and macOS, and the first steps of the README there.
- A real screen reader, and other browsers than Chrome. 200% text was set as the font size of the page.
- The planted faults of earlier milestones. Their checks ran again and passed.

## Verdicts

| Role | Verdict | Date | Source |
|---|---|---|---|
| Reviewer | PASS in both rounds; F-M6-02 accepted as a limit, F-M6-04 (wording of the prompt) open for M8 | 2026-12-28 | `verify/review-m6-cancellations.md` |
| External evaluator, round 1 | PASS, with one open minor finding | 2026-12-28 | This file, `85f1cbd` |
| External evaluator, round 2 | PASS, no open finding | 2026-12-28 | This file |
| User, only at M0, M1b, M6, A3, A4 and M10 | Accepted, after an own try | 2026-12-28 | `verify/STATE.md` |
