# Results of M1a: LLM client

## Identity

| Item | Value |
|---|---|
| Branch | `m1a-llm-client` |
| Commit checked | `4a96153d354d79c2f892e7d75979b5dac86f7be1` |
| Release hash (M10 only) | not applicable |
| Date and time (UTC) | 2026-12-27 20:38 to 20:41 |
| Environment | Ubuntu 24.04.5 LTS, Python 3.13.18, SQLite 3.55.0, uv 0.11.32, Google Chrome for Testing 159.0.8154.112 |
| Batch | 2 of 2 |

The commit contains the tags `m0-accepted` and `a1-accepted`. The content folder is the same as at `a1-accepted`.

## Builder tests

Source: `builder-check.txt`, on a clean clone of the commit.

| Command | Exit code | Passed | Failed | Skipped |
|---|---|---|---|---|
| `scripts/check.py`, without a browser | 0 | 436 | 0 | 0 |
| `scripts/check.py`, browser | 0 | 14 | 0 | 0 |
| `pytest tests/meta` | 0 | 2 | 0 | 0 |

The evaluator also ran `scripts/check.py` with Google Chrome on a clone of its own: exit code 0.

## Results of the evaluator

One line for each criterion, NFR, task and U-case that closes in this milestone, in the order of `docs/roadmap/M1a.md`.

| Criterion | Class | Result | Live runs |
|---|---|---|---|
| ENB-05 | TASK | pass | - |
| ENB-02, M1a part | TASK | pass | - |
| ENB-10, first part | TASK | pass | - |

| Count | Pass | Fail | Not run |
|---|---|---|---|
| Closing in this milestone | 3 | 0 | 0 |
| Earlier milestones, checked again | 4 | 0 | 0 |

Checked again: ENB-01, ENB-03, ENB-06 (M0) and ENB-14 (A1). The M0 part of ENB-02 was checked again too and is in its line above.

The evaluator's suite for the application: 295 tests, 295 passed, 0 failed, 0 skipped. The tests of the evaluator's own runner and scorer: 1689 passed, 0 failed, 0 skipped. They include four tests of the whole runner with the real client against a fake provider.

| Other check | Result |
|---|---|
| Planted faults: found by the builder tests / by the evaluator / planted | none planned at M1a for the application |
| Isolation check | 0 leaks |
| Checks of the library (A1) | 0 errors |
| Writes without Confirm; data of the other member | 0; 0, in the paths that M1a has |

One line for each point under "In addition" in the exit gate of `docs/roadmap/M1a.md`.

| Exit gate, point under "In addition" | Result | Evidence |
|---|---|---|
| The key appears in no console output, error text or exception, also after a failure | pass | The running program with each kind of failure and one success, also with a provider that sends the key back; the whole chain of each exception, with the local variables of its traceback |
| The evaluator has shown that its runner and scorer report planted errors | pass | A wrong value in each compared field is rejected. 23 faults were planted in the runner and scorer, and its tests found all 23 (batch 1; the runner has not changed since) |

## Live runs

Not run: M1a has no live LLM call. Cost: none.

## Question set, A2 to A4 and M10

Not applicable at M1a.

## Failures and open defects

Open: none. Batch 1, on commit `a2c440e`, ended with PASS, but its checks did not cover the points below. The checks that were added for batch 2 fail on `a2c440e` and pass on this commit.

| ID | Severity | Criterion | Observed, in general words | Rule | State |
|---|---|---|---|---|---|
| F-M1a-02 | minor | ENB-05, ENB-02 | The traceback of a failed call held the request body and, for some failures, the reply in its local variables. The outputs of the program did not show them | `briefs/M1a.md`, section 2, Errors | fixed in `7492673` |
| F-M1a-03, F-M1a-04 | minor | ENB-05, ENB-02 | A blank provider was accepted and sent. The host with a final dot did not demand a provider. A user in the base URL replaced the key in the header | `03`, sections 4.1 and 4.3; `briefs/M1a.md`, section 2, Request | fixed in `7492673` |

## Raw results

| Item | Value |
|---|---|
| Commit of the evaluation repository | `8f8bbe530bc4011bb073b7f4fde5cca1af5b100e` |
| Archive | `results/m1a-llm-client/batch-02.tar.gz` |
| SHA-256 | `b90959283f03457bf99894f6834fa39ea6770ba39cb522c4743728d58b6178c4` |

## Not checked

- A call to OpenRouter, a TLS connection and a proxy for an outside address: they need the live call of M1b.
- The rule that `provider` and `reasoning` are sent because the host is `openrouter.ai`: without a live call only the way over `LLM_PROVIDER` was run. The settings demand a provider for this host.
- The key in the request log (M3) and in the export (M9).
- ENB-10, second part (M3): the separate counts of LLM and schedule failures.
- The content of the builder tests: this is for the reviewer.
- The archive of batch 1 stays beside this one: `results/m1a-llm-client/batch-01.tar.gz`.

## Verdicts

| Role | Verdict | Date | Source |
|---|---|---|---|
| Reviewer | PASS, no open finding | 2026-12-27 | `verify/review-m1a-llm-client.md` |
| External evaluator | PASS | 2026-12-27 | This file |
| User, only at M0, M1b, M6, A3, A4 and M10 | not applicable | - | - |
