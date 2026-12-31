# Results of M8: Conversation

**PASS at `77d20a5`.** All 76 criteria of M8, NFR-04, NFR-05 and all earlier live criteria pass. F-M8-01, which stopped round 1, is fixed by the fifth version of the prompt `propose`. One minor finding is new and blocks nothing.

## Identity

| Item | Value |
|---|---|
| Branch | `m8-conversation` |
| Commit checked | `77d20a5`. Since `f26bbd8` only `propose.md` and `verify/STATE.md` changed |
| Release hash (M10 only) | not applicable |
| Date (UTC) | 2026-12-29 |
| Environment | Ubuntu 24.04, Python 3.13.18, Google Chrome |
| Batch | 2 of 2 |

| Round | Commit | Verdict | Reason |
|---|---|---|---|
| 1 | `f26bbd8` | M8 criteria PASS, gate open | F-M8-01 |
| 2 | `77d20a5` | **PASS** | F-M8-01 fixed; F-M8-03 is minor |

## Builder tests

Source: `builder-check.txt`, run by the evaluator on a clean clone.

| Command | Exit code | Passed | Failed | Skipped |
|---|---|---|---|---|
| `scripts/check.py`, without a browser | `0` | `2317` | `0` | `0` |
| `scripts/check.py`, browser | `0` | `453` | `0` | `0` |
| `pytest tests/meta` | `0` | `2` | `0` | `0` |

## Results of the evaluator

`criteria.csv` has one line for each criterion.

| Count | Pass | Fail | Not run |
|---|---|---|---|
| M8, DETERMINISTIC | 59 | 0 | 0 |
| NFR-04, NFR-05 | 2 | 0 | 0 |
| M8, PROBABILISTIC, one run for each case | 17 | 0 | 0 |
| Earlier milestones, DETERMINISTIC | all | 0 | 0 |
| Earlier PROBABILISTIC criteria of M4 to M7, one run for each case | 21 | 0 | 0 |

One half of a criterion waits for M9: "the member selector still shows Maya" (AC-020-08) needs the selector. Until then the list, the review and the saved booking show the member.

Both rounds ran the suites and the builder tests. The import rules, the clean checkout of the evaluator and the planted faults are from round 1: the code is the same.

| Suite of the evaluator | Without search service | With the fake service |
|---|---|---|
| Server | 1342 passed, and 13 of the import rules | 1342 passed |
| Browser | 389 passed | 389 passed |
| Own runner, clean checkout | 2225 passed, 2 passed | not needed |

0 tests were skipped; 17 tests of behaviour that only M0 had were left out. New for M8: 146 tests on the server and 60 in the browser. No older check was made weaker.

| Changed behaviour | Result |
|---|---|
| F-A4-55: several rule topics are one search | fixed. Order of the questions, choice of the instrument, one log entry; a mixture with another operation still runs nothing |
| F-M0-06: a message while the server still works | fixed. Text of C-12, Retry sends the same text as a new message, also when the server still works; the message is shown once |
| F-M3-07: a request that is cancelled several times | fixed. One to five cancels, at the start and during the model call, for Send and Retry |
| F-A5-63: a comma alone on a line | fixed. 55 widths from 320 to 698 px, at 100%, 150% and 200% text |
| Two or three quick presses of Retry | one request |

| Other check | Result |
|---|---|
| Planted faults: found by the builder tests / by the evaluator / planted | 48 / 48 / 48. In the first run the evaluator missed two: one needs an older test file that the run did not name, and for the other (a reply of an earlier turn) a test was added |
| Accessibility of the new states | 6 states at 320 and 1280 px, 100% and 200% text: axe without a finding, no cut text, each control visible with the focus. The waiting line, the error and the answer are new items of the live log. The pulse stops with reduced motion |
| Isolation check | Files: 10 places with common words, two of them only because of a new case of round 2; no evaluation content. History since A5, 11 commits: 3 of the same places. Held-out questions were not opened, so not compared |
| Prompt check | The 3 known lines, all coincidence |
| Writes without Confirm; data of the other member | 0; 0 |

## Live runs

| Item | Value |
|---|---|
| Model, embedding, reranking | `deepseek/deepseek-v4.1-flash-1214`, `qwen/qwen3-embedding-8b`, `nvidia/nemotron-3.5-rerank-8b` |
| Provider | `primeintellect`; `primeintellect/bf16`, `deepinfra/fp16` |
| Runs, model calls, search calls | round 1: 107, 149, 40; round 2: 121 and 3 repeats, 176, 51 |
| Repeats | round 1: 0; round 2: 3, each after a 429 of the embedding service (2.4% of the attempts) |
| 402, timeouts, unusable replies | 0, 0, 0 |
| Cost | 0.016 USD of 0.20, and 0.019 USD of 0.05 |

| Part | Round 1 | Round 2 |
|---|---|---|
| Criteria of M4 to M8 | 50 of 51 | **51 of 51** |
| Unseen wording set | 38 of 39 | **39 of 39** |
| New requests after a saved change (F-M6-04) | 17 of 17 | **17 of 17** |
| New: a lookup by booking ID in other words; own, unknown, of the other member, lower case | - | **10 of 10** |
| New: a rule question that also names a booking ID | - | **3 of 4** |

The 14 new cases were written with their expected results before the run. One run for each case shows no rate. At M10 each criterion runs five times. The evaluator read every reply. Each statement of the rule answers is supported by its source. The booking of the other member was never shown.

## Failures and open defects

| ID | Severity | Criterion | Observed, in general words | Rule | State |
|---|---|---|---|---|---|
| F-M8-01 | blocked round 1 | AC-006-01 | A request to look up a booking by its ID was taken as a question about the lab | US-006 | **fixed** in `77d20a5`: the criterion and 10 of 10 other wordings pass |
| F-M8-02 | measure, no criterion | unseen wording set, rule answers | A right answer added true details of a second document that the question did not need | Citation precision | closed: not seen in round 2. Its prompts did not change, so it can come again; the citation measure of M10 counts it |
| F-M8-03 | minor | none; unseen wording of a rule question | The member first states a booking by its ID and then asks a rule question. It was taken as two requests, and the reply asks for one request at a time. Nothing was done or changed, and the question alone works | BR-28, C-01 | open, recorded. Not known if it is older than the fifth version |

**Cause of F-M8-01.** The description of the operation for bookings in `propose` did not say that a question what a booking is, or its status, belongs to it. Round 1 named the rewording in `1d2f88a` as the probable cause. The coordinator found that a similar question also failed before that change, so the fault is older.

## Raw results

| Item | Value |
|---|---|
| Commit of the evaluation repository | `aee1edc` |
| Archive | `batch-01/` and `batch-02/`, not packed yet |

## Not checked

- How often F-M8-03 happens.
- A real screen reader, Windows, macOS, other browsers than Chrome.
- The planted faults of earlier milestones.
- The questions kept for M10: not opened.

## Verdicts

| Role | Verdict | Date | Source |
|---|---|---|---|
| External evaluator, round 1 | M8 criteria PASS; gate open, F-M8-01 | 2026-12-29 | This file |
| External evaluator, round 2 | **PASS** | 2026-12-29 | This file |
| Reviewer | PASS at `c893f61`; later commits change only the prompt | 2026-12-29 | [review](../../verify/review-m8-conversation.md) |
