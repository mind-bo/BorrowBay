# Results of M2: Schedule

## Identity

| Item | Value |
|---|---|
| Branch | `m2-schedule` |
| Commit checked | `4f5a7267d536dd84b00d51c3a4ef2c7fbc51c43f` |
| Release hash (M10 only) | not applicable |
| Date and time (UTC) | 2026-12-27 22:46 to 2026-12-27 23:02 |
| Environment | Ubuntu 24.04.5 LTS, Python 3.13.18, SQLite 3.55.0, uv 0.11.32, Google Chrome for Testing 159.0.8154.112 |
| Batch | 2 of 2 |

The commit contains the tags `m0-accepted`, `a1-accepted` and `m1a-accepted`. The content folder is the same as at `a1-accepted`.

## Builder tests

Source: `builder-check.txt`, on a clean clone of the commit.

| Command | Exit code | Passed | Failed | Skipped |
|---|---|---|---|---|
| `scripts/check.py`, without a browser | `0` | `569` | `0` | `0` |
| `scripts/check.py`, browser | `0` | `14` | `0` | `0` |
| `pytest tests/meta` | `0` | `2` | `0` | `0` |

The evaluator also ran `scripts/check.py` with Google Chrome on a clone of its own: exit code 0, 569 and 14 passed. `pytest tests/meta`: 2 passed.

## Results of the evaluator

One line for each criterion, NFR, task and U-case that closes in this milestone, in the order of `docs/roadmap/M2.md`.

| Criterion | Class | Result | Live runs |
|---|---|---|---|
| ENB-07, first part | TASK | pass | - |

| Count | Pass | Fail | Not run |
|---|---|---|---|
| Closing in this milestone | 1 | 0 | 0 |
| Earlier milestones, checked again | 7 | 0 | 0 |

Checked again: ENB-01, ENB-03, ENB-06 (M0), ENB-14 (A1), ENB-02, ENB-05 and the first part of ENB-10 (M1a).

The evaluator's suite for the application: 390 tests, 390 passed, 0 failed, 0 skipped; 95 of them are for M2, 11 new since batch 1. The tests of the evaluator's own runner and scorer: 1689 passed. The runner has not changed since M1a.

The part of NFR-01, NFR-02, NFR-03 and NFR-06 below the turns was checked too, without a failure. These criteria close in later milestones.

| Other check | Result |
|---|---|
| Planted faults: found by the builder tests / by the evaluator / planted | 35 / 35 / 35, missed rules: none. 30 ran on this commit; the five of `slot_rules.py` are from batch 1, because that file has not changed |
| Isolation check | 0 leaks |
| Checks of the library (A1) | 0 errors |
| Writes without Confirm; data of the other member | 0; 0, in the paths that M2 has |

One line for each point under "In addition" in the exit gate of `docs/roadmap/M2.md`.

| Exit gate, point under "In addition" | Result | Evidence |
|---|---|---|
| 100% of branches in `slot_rules` and `schedule/writer` | pass | `check.py`, step 6: 12 of 12 and 26 of 26 branches |
| Every planted fault is found by the builder tests and by the evaluator | pass | 35 protections removed one at a time, each in a throwaway copy, both suites run for each |

The protections that were removed: the unique index; the availability check at Confirm; the immediate write lock; owner and status in the cancellation; the rollback; the single transaction of a Reset; the restored members and instruments; starting data that cannot be read; the numeric order of IDs and the count of cancelled bookings; the separation of "taken" from other constraint errors and from a locked database; the report of a failed COMMIT; the slot, member and instrument checks in `commit`; the closed connection; the wait for a lock; each of the five slot rules; both parts of the order, owner and status of the list; owner, status and exact ID of the lookup; owner and both details of the match; the error type of a failed read.

## Live runs

Not run: M2 has no live LLM call. Cost: none.

## Question set, A2 to A4 and M10

Not applicable at M2.

## Failures and open defects

Open: none. Batch 1, on commit `01698df`, ended with PASS. The points below were found by the reviewer or raised by batch 1 as a question.

| ID | Severity | Criterion | Observed, in general words | Rule | State |
|---|---|---|---|---|---|
| F-M2-01 | minor | - | The builder tests did not notice when the instrument was left out of the order of the list. Batch 1 did not plant this form. The behaviour itself was correct | BR-35 | test added in `3ba6af4` |
| F-M2-02 | minor | - | With starting data that cannot be read, a Reset changed nothing but gave another error than "not saved". The rule was clarified after batch 1. The new checks for it fail on `01698df` and pass on this commit | BR-34, C-04 | fixed in `8103b20` |

## Raw results

| Item | Value |
|---|---|
| Commit of the evaluation repository | ``dfbd3748223cf5397701b34dbb243b7633bd8aac`` |
| Archive | `results/m2-schedule/batch-02.tar.gz` |
| SHA-256 | `46865336d95fe021e76157a91b5ebbee100f5b918812e1b49b056d121a94705e` |

The archive of batch 1 stays beside this one: `results/m2-schedule/batch-01.tar.gz`.

## Not checked

- The log fault of ENB-07, second part (M3).
- Conversation turns that use the new functions: none exists before M3 to M6.
- Two operating-system processes that write at the same time: the races use separate connections in threads of one process.
- A loss of power during a COMMIT.
- The content of the builder tests: this is for the reviewer.

## Verdicts

| Role | Verdict | Date | Source |
|---|---|---|---|
| Reviewer | `PASS, no open finding` | `2026-12-27` | `verify/review-m2-schedule.md` |
| External evaluator | PASS | 2026-12-27 | This file |
| User, only at M0, M1b, M6, A3, A4 and M10 | not applicable | - | - |
