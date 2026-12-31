# Results of M4: Schedule answers

## Identity

| Item | Value |
|---|---|
| Branch | `m4-schedule-answers` |
| Commit checked | `9018c212f5e9330c821360aabeb56a36b00f964d` |
| Release hash (M10 only) | not applicable |
| Date and time (UTC) | 2026-12-28 04:13 to 2026-12-28 05:24 |
| Environment | Ubuntu 24.04.5 LTS, Python 3.13.18, SQLite 3.55.0, Google Chrome for Testing 159.0.8154.112 |
| Batch | 2 of 2 |

Batch 1 was the full evaluation of `bee06d5`. Since then only `web/app.js` changed in `src/`; the server, prompts, settings and content are the same. So batch 2 ran the builder tests, the browser suite, the isolation check and the faults of the changed behaviour again. The server tests, the runner tests and the live runs are from batch 1 and still count.

The commit contains the tags `m0-accepted`, `a1-accepted`, `m1a-accepted`, `m1b-accepted`, `m2-accepted` and `m3-accepted`. The prompts, the client of the LLM and the content folder are the same as at `m1b-accepted`.

## Builder tests

Source: `builder-check.txt`, run by the evaluator on a clean clone of the commit.

| Command | Exit code | Passed | Failed | Skipped |
|---|---|---|---|---|
| `scripts/check.py`, without a browser | `0` | `1114` | `0` | `0` |
| `scripts/check.py`, browser | `0` | `96` | `0` | `0` |
| `pytest tests/meta` | `0` | `2` | `0` | `0` |

## Results of the evaluator

| Criterion | Class | Result | Live runs |
|---|---|---|---|
| AC-004-01 | PROBABILISTIC | pass | 2 of 2 |
| AC-004-02 | DETERMINISTIC | pass | - |
| AC-004-03 | DETERMINISTIC | pass | - |
| AC-004-04 | DETERMINISTIC | pass | - |
| AC-004-05 | DETERMINISTIC | pass | - |
| AC-004-06 | DETERMINISTIC | pass | - |
| AC-004-08 | DETERMINISTIC | pass | - |
| AC-004-09 | DETERMINISTIC | pass | - |
| AC-004-11 | DETERMINISTIC | pass | - |
| AC-004-12 | PROBABILISTIC | pass | 1 of 1 |
| AC-004-13 | DETERMINISTIC | pass | - |
| AC-004-14 | DETERMINISTIC | pass | - |
| AC-005-01 | PROBABILISTIC | pass | 1 of 1 |
| AC-005-02 | DETERMINISTIC | pass | - |
| AC-005-03 | DETERMINISTIC | pass | - |
| AC-005-07 | DETERMINISTIC | pass | - |
| AC-005-09 | PROBABILISTIC | pass | 1 of 1 |
| AC-005-10 | DETERMINISTIC | pass | - |
| AC-006-01 | PROBABILISTIC | pass | 1 of 1 |
| AC-006-02 | DETERMINISTIC | pass | - |
| AC-006-03 | DETERMINISTIC | pass | - |
| AC-006-04 | DETERMINISTIC | pass | - |
| AC-006-05 | DETERMINISTIC | pass | - |
| AC-006-07 | DETERMINISTIC | pass | - |
| AC-006-09 | DETERMINISTIC | pass | - |
| AC-023-01 | DETERMINISTIC | pass | - |
| AC-023-02 | DETERMINISTIC | pass | - |
| AC-023-03 | DETERMINISTIC | pass | - |
| AC-023-04 | DETERMINISTIC | pass | - |
| AC-023-06 | DETERMINISTIC | pass | - |
| AC-023-08 | DETERMINISTIC | pass | - |

| Count | Pass | Fail | Not run |
|---|---|---|---|
| Closing in this milestone | 31 | 0 | 0 |
| Earlier milestones, checked again | 10 | 0 | 0 |

The five probabilistic criteria had the early run of this milestone, once for each case. They run again five times at M10.

Checked again: ENB-01, ENB-02, ENB-03, ENB-05, ENB-06, ENB-07, ENB-10, ENB-12, ENB-14 and NFR-02, each as far as it is due.

The evaluator's suite for the application: 697 tests, 697 passed, 0 failed, 0 skipped; 72 are new since M1b. The 57 browser tests ran on this commit, the other 640 in batch 1. 17 tests of behaviour that only M0 had were left out. The tests of the evaluator's own runner: 1704 passed.

| Other check | Result |
|---|---|
| Planted faults: found by the builder tests / by the evaluator / planted | 42 / 42 / 42, missed rules: none. 40 were planted in batch 1; the two for the changed behaviour, and two of the 40 again, in batch 2. In the first run the evaluator's suite missed one, the hidden line about the sample data; its check was corrected and then found it |
| Accessibility of the states | 24 states, each at 1280 and 320 px and at 100% and 200% text: 0 violations of WCAG 2.0 to 2.2 A and AA in axe, no sideways scroll, no cut text, all controls can be reached |
| Isolation check | 0 leaks |
| Prompt check; checks of the library (A1) | 0 errors; 0 errors |
| Writes without Confirm; data of the other member | 0; 0 |

| Exit gate, point under "In addition" | Result | Evidence |
|---|---|---|
| No reply contains data of the other member | pass | The whole JSON reply was searched, as Maya and as Leo, for slot, list and lookup; all 120 slots of the day for both members |
| Each probabilistic criterion passed its early live run | pass | 6 of 6 cases at the first try |

The rules of the planted faults: owner of a booking in the slot answer, list and lookup; instrument and hour of the slot check; words, hours and time zone of a slot answer; no state outside the slot rules or without a readable schedule; order and title of the table; equal answer for an unknown ID and an ID of the other member; dates, instruments, slot rule and sample data of the start screen; the start content only in an empty conversation; no effect of the clock and time zone of the computer; rows, columns, caption and roles of the table; the list of instruments; one message after Retry and its focus; small windows; text as characters; Send without a usable start content; booking IDs that stay whole in a text.

## Live runs

| Item | Value |
|---|---|
| Model, as requested and as served | `deepseek/deepseek-v4.1-flash-1214`, the same in the reply |
| Embedding model, reranking model, from A3 | not applicable |
| Provider | `primeintellect` |
| LLM calls, repeats after a provider error (each one with its cause) | 6, 0 |
| LLM failures, schedule failures (P-60) | 0, 0 |
| Cost | 0.0006 USD of the limit of 1 USD |
| Time of a call: median, 95th percentile | 0.45 s, 0.95 s (6 calls only) |

The turns went through the HTTP interface of the application with the approved default pair. A recording relay of the evaluator stood between the application and the provider.

## Question set, A2 to A4 and M10

Not applicable at M4.

## Failures and open defects

Open: none. The evaluator's batch 1 did not find F-M4-01; the reviewer did. The evaluator's suite now has checks for both points.

| ID | Severity | Criterion | Observed, in general words | Rule | State |
|---|---|---|---|---|---|
| F-M4-01 | minor | - | If the page could not draw the start content, Send did not work | BR-20 | fixed in `5480f89`; the new check fails on `bee06d5` and passes here |
| F-M4-02 | minor | - | No builder test for a booking ID that stays whole in a text. The page itself was correct | NFR-10 | test added in `b15e89e` |

Earlier open points were not checked again: F-M0-06 and F-M3-07 (M8), F1 of A1 (A2).

## Raw results

| Item | Value |
|---|---|
| Commit of the evaluation repository | `aeb547e` |
| Archive | `results/m4-schedule-answers/batch-02.tar.gz` |
| SHA-256 | `cb08dca8ce1c03aebd76cd149a56cd5e43187019cb89d00e5631e93377564bee` |
| Archive of batch 1, with the live runs | `results/m4-schedule-answers/batch-01.tar.gz` |
| SHA-256 | `3f7ab82f16a644b3159f74704779229942e063da805d1ffa52f38dc87e2fc4d0` |

## Not checked

- Commits after `9018c21`.
- The criteria of these stories that close at M5, M6, M8 and M9.
- Other wordings of the questions with the real model: only the cases of the five criteria ran, once each.
- A real screen reader, and other browsers than Chrome. 200% text was set as the font size of the page.
- Planted faults of M1b, M2 and M3: not repeated. Their checks ran again and passed.

## Verdicts

| Role | Verdict | Date | Source |
|---|---|---|---|
| Reviewer | PASS, second round, no open finding | 2026-12-28 | `verify/review-m4-schedule-answers.md` |
| External evaluator | PASS | 2026-12-28 | This file |
| User, only at M0, M1b, M6, A3, A4 and M10 | not applicable | - | - |
