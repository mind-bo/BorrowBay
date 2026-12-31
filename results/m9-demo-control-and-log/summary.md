# Results of M9: Demo control and log

**PASS at `50ffb42`.** All 59 criteria of M9 and all 263 DETERMINISTIC criteria pass on this commit. The three new rules of C-06 (`9ea4183`) are met, and F-M9-50 is fixed. One minor finding about a missing builder test blocks nothing. The journey of the PRD passed live in round 1 and is fast enough for a recording of two minutes.

## Identity

| Item | Value |
|---|---|
| Branch | `m9-demo-control-and-log` |
| Commit checked | `50ffb42` (`50ffb42a220168e81fc6a71b353f6cde5554d08c`), clean clone. Since `fb2108a` only `demo.js`, `session.js`, the contract, one builder test file and the report changed |
| Release hash (M10 only) | not applicable |
| Date (UTC) | 2026-12-29 to 2026-12-30 |
| Environment | Ubuntu 24.04, Python 3.13.18, Google Chrome |
| Batch | 2 of 2 |

| Round | Commit | Verdict | Reason |
|---|---|---|---|
| 1 | `fb2108a` | PASS | F-M9-50, minor. The review then found F-M9-01 to F-M9-04. This evaluation had seen that a Reset of an ended chat only ends the chat, and accepted it as the rule of that time |
| 2 | `50ffb42` | **PASS** | New rules in C-06, all met |

## Builder tests

Source: `builder-check.txt`, run by the evaluator on a clean clone.

| Command | Exit code | Passed | Failed | Skipped |
|---|---|---|---|---|
| `scripts/check.py`, without a browser | `0` | `2378` | `0` | `0` |
| `scripts/check.py`, browser | `0` | `535` | `0` | `0` |
| `pytest tests/meta` | `0` | `2` | `0` | `0` |

## Results of the evaluator

`criteria.csv` has one line for each criterion.

| Count | Pass | Fail | Not run |
|---|---|---|---|
| M9, DETERMINISTIC (US-021, US-022, US-024, US-025, AC-023-05, AC-028-07) | 59 | 0 | 0 |
| AC-020-08, second half: the selector still shows Maya | 1 | 0 | 0 |
| All DETERMINISTIC criteria | 263 | 0 | 0 |
| NFR-03, NFR-06, NFR-07, and the rest of ENB-02 | 4 | 0 | 0 |
| NFR-09, NFR-10, the automatic part | 2 | 0 | 0 |

A script compared the numbers of the criteria with the tests: none is without a test.

| Suite of the evaluator | Without search service | With the fake service |
|---|---|---|
| Server | 1482 passed, and 13 of the import rules | 1482 passed |
| Browser | 500 passed (one was added after the full run; its file ran again) | the same |
| Own runner, clean checkout | 2231 passed, 2 passed | not needed |

0 tests were skipped; 17 tests of behaviour that only M0 had were left out. New for M9: 141 tests on the server and 111 in the browser, 25 of them in round 2. One test held the old rule for a lost answer to a saved Reset; it now holds the new one, and one page state is reached in another way. No older check was made weaker.

In the full run, one check of the evaluator's own runner gave one alarm for data of the other member in a reply. The reply had only the review of the own member and random IDs, the server code is the same as in round 1, and the repeat had no alarm. The check looked for the letters and digits of a booking ID also inside random IDs. The raw reply was not kept, so this cause is the only one that fits, but it is not shown directly. The check now leaves random IDs out; six new tests show that it still finds a real booking ID and a name.

| Area | Result |
|---|---|
| Switch | Empty chat, input, context, review and evidence; the new name comes together with the notice. A late reply to a message, Confirm or Back shows nothing, also when it comes before the answer to the switch |
| Switch without an answer | The earlier member and the chat stay, with the text of C-12. If the server did switch, a later Confirm saves nothing and the next message ends the chat |
| Reset | Asks first. Keep bookings and Escape change nothing. Two presses are one request. The starting schedule comes back from every state tried |
| Reset that is not saved or not answered | The dialog stays with the error and Retry. Retry resets, also when the lost Reset was saved |
| New rule: a confirmed Reset always resets | After a restart, a Reset from another page or a lost answer, the page starts a new session and resets with it. If that also fails (not saved, no answer, no new session, ended again), the dialog says so, and Retry works |
| New rule: a Reset during a switch waits | One Reset after the answer, also after a lost answer and with three presses. Keep bookings, Escape or a dialog that the browser closed withdraw it; a new question starts without it |
| New rule: no new session starts | The selector shows Maya, after a message and after a switch |
| Log | One entry for each message, Retry, Confirm and Back, five fields; none for a switch or a Reset. A log that cannot be written stops nothing |
| Export | Equal to the log, in order. A broken line, a full disk or a wrong target gives exit code 1 and leaves the old file. No key in it, no control for it on the page |
| Data of the other member | 0 in all replies, log entries and model calls that were compared |

| Other check | Result |
|---|---|
| Planted faults: found by the builder tests / by the evaluator / planted | round 2, page part: 46 / 47 / 47, F-M9-50 included. The evaluator missed one in the first run; a test was added. Round 1, server part: 21 / 21 / 21; its code did not change |
| Accessibility | 9 new states at 320 and 1280 px, 100% and 200% text: axe without a finding, nothing cut. The dialog keeps the focus and gives it back. The journey, a switch and a Reset work by keyboard alone at both widths. A focused Confirm is visible with 1, 3, 8 and 12 lines in the input. The input grows to 8 lines, also without the CSS property |
| Isolation check | Files: 10 places with common words, the same as at M8; no evaluation content. The change of round 2, 7 commits: no place. Round 1, 24 commits: 8 places of the same kind. The questions kept for M10 were not opened, so not compared |
| Prompts | Not changed since M8 |

## Live runs

From round 1. Round 2 made no live call: no prompt, no server code and no call to a service changed.

| Item | Value |
|---|---|
| Model, embedding, reranking | `deepseek/deepseek-v4.1-flash-1214`, `qwen/qwen3-embedding-8b`, `nvidia/nemotron-3.5-rerank-8b` |
| Provider | `primeintellect`; `primeintellect/bf16`, `deepinfra/fp16` |
| Service calls | 14, all with status 200 |
| Repeats, 402, timeouts, unusable replies | 0, 0, 0, 0 |
| Cost | 0.0019 USD of 0.05 |

| Part | Result |
|---|---|
| Journey of the PRD: six messages, two Confirms, one chat, real browser | **8 of 8 steps**. Only the new booking changed; the log has eight entries and its ID only in the two Confirms; the export equals the log |
| Switch and Reset | 5 of 5 steps. The list and the review are of Leo; after the Reset the three starting bookings are active and Maya is selected |

| Time of the journey | Value |
|---|---|
| Whole journey, with typing at 60 ms for each character and 4 s to read each answer | **51.5 s** |
| Waiting for the application in all steps | 5.4 s: the rule answer 2.9 s, each other message 0.4 to 0.6 s, each Confirm less than 0.1 s |
| The same with 10 s to read each answer, calculated | 1 min 46 s |
| Start of the application until the page is ready | 0.9 s |

It is fast enough for a recording of two minutes. This is one run; the evaluator read every answer.

## Failures and open defects

| ID | Severity | Criterion | Observed, in general words | Rule | State |
|---|---|---|---|---|---|
| F-M9-50 | minor, tests only, round 1 | none | A browser can close the Reset dialog by itself while the Reset runs. If the Reset then fails, the page opens the dialog again with the error. The page does this right, but no builder test notices if that line is removed | C-06 | **fixed**: the removal is found now |
| F-M9-51 | minor, tests only, round 2 | none | A switch in a chat that has ended only ends the chat; it is not sent again as a Reset is. The page does this right, but no builder test notices if a switch is sent again too | C-06 | open, recorded |

F-M8-03 (minor) is still open. The prompts did not change.

## Raw results

| Item | Value |
|---|---|
| Commit of the evaluation repository | `b72bc27` |
| Archive | `batch-01/` and `batch-02/`, not packed yet |

## Not checked

- PROBABILISTIC criteria: not repeated, because prompts and model settings did not change.
- A real screen reader, browser zoom, Windows, macOS, other browsers than Chrome.
- The planted faults of earlier milestones.
- The questions kept for M10: not opened.

## Verdicts

| Role | Verdict | Date | Source |
|---|---|---|---|
| External evaluator, round 1 | PASS | 2026-12-30 | This file |
| External evaluator, round 2 | **PASS** | 2026-12-30 | This file |
| Reviewer | CHANGES at `fb2108a`; PASS at `50ffb42` | 2026-12-30 | [review](../../verify/review-m9-demo-control-and-log.md) |
