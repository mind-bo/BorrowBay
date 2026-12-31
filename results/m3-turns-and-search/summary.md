# Results of M3: Turns and search

## Identity

| Item | Value |
|---|---|
| Branch | `m3-turns-and-search` |
| Commit checked | `21428bd6cb628c797a17f7341750bca017e3ddd2` |
| Release hash (M10 only) | not applicable |
| Date and time (UTC) | 2026-12-28 01:05 to 2026-12-28 01:24 |
| Environment | Ubuntu 24.04.5 LTS, Python 3.13.18, SQLite 3.55.0, uv 0.11.32, Google Chrome for Testing 159.0.8154.112 |
| Batch | 2 of 2 |

The commit contains the tags `m0-accepted`, `a1-accepted`, `m1a-accepted` and `m2-accepted`. The content folder is the same as at `a1-accepted`.

## Builder tests

Source: `builder-check.txt`, on a clean clone of the commit.

| Command | Exit code | Passed | Failed | Skipped |
|---|---|---|---|---|
| `scripts/check.py`, without a browser | `0` | `1002` | `0` | `0` |
| `scripts/check.py`, browser | `0` | `22` | `0` | `0` |
| `pytest tests/meta` | `0` | `2` | `0` | `0` |

The evaluator also ran `scripts/check.py` with Google Chrome on a clone of its own: exit code 0, 1002 and 22 passed. `pytest tests/meta`: 2 passed.

## Results of the evaluator

One line for each criterion, NFR, task and U-case that closes in this milestone, in the order of `docs/roadmap/M3.md`.

| Criterion | Class | Result | Live runs |
|---|---|---|---|
| ENB-06, rest | TASK | pass | - |
| ENB-07, rest | TASK | pass | - |
| ENB-02, next part | TASK | pass | - |
| ENB-10, rest | TASK | pass | - |
| NFR-02 | DETERMINISTIC | pass | - |

| Count | Pass | Fail | Not run |
|---|---|---|---|
| Closing in this milestone | 5 | 0 | 0 |
| Earlier milestones, checked again | 8 | 0 | 0 |

Checked again: ENB-01, ENB-03, the first part of ENB-06 (M0), ENB-14 (A1), ENB-02, ENB-05, the first part of ENB-10 (M1a), the first part of ENB-07 (M2).

The evaluator's suite for the application: 562 tests, 562 passed, 0 failed, 0 skipped; 191 of them are for M3, 8 new since batch 1. 17 tests of behaviour that only M0 had were left out. The tests of the evaluator's own runner and scorer: 1692 passed; they now include whole turns of the application with a fake provider.

| Other check | Result |
|---|---|
| Planted faults: found by the builder tests / by the evaluator / planted | 53 / 53 / 53, missed rules: none |
| Isolation check | 0 leaks |
| Checks of the library (A1) | 0 errors |
| Writes without Confirm; data of the other member | 0; 0 |

One line for each point under "In addition" in the exit gate of `docs/roadmap/M3.md`.

| Exit gate, point under "In addition" | Result | Evidence |
|---|---|---|
| 100% of branches in `turns/proposal_check` and `turns/decisions` | pass | `check.py`: 40 of 40 and 34 of 34 branches |
| The import rule "confirm without LLM" is active | pass | A forbidden import, added in a throwaway copy, made `check.py` fail at this rule. The same for the other direction and for `proposal_check` |
| Every planted fault is found by both suites | pass | 53 protections removed one at a time, each in a throwaway copy, both suites run for each |

The protections that were removed: the new epoch, the ended turn, and the cleared context, unfinished request, review, last confirmed action and stored message, each at a switch and at a Reset; the check of a late reply; the review that closes at Send; a Reset for all sessions and only after its success; the lock; one turn at a time; the end of a turn after an error; the remembered Confirm; the unfinished request after a closed review, a failure, its use and a conflict; the state that Retry restores; the stored context; the old epoch for messages and decisions; the action ID of Confirm and Back; the open review after a storage failure and its end after a conflict; the reply to a repeated Confirm; the owner of a booking in lookup, list and cancellation; the occupied slot; the slot rules; each rule of the log entry; a log fault without effect; approved documents only, at most four, in their order, and the instrument of the search; the limit of the turn; the line of the page.

## Live runs

Not run: M3 has no live LLM call. Cost: none.

## Question set, A2 to A4 and M10

Not applicable at M3.

## Failures and open defects

Open: none. Batch 1, on commit `4ed806a`, ended with FAIL because of F-M3-01. The reviewer found the points F-M3-02 to F-M3-06.

| ID | Severity | Criterion | Observed, in general words | Rule | State |
|---|---|---|---|---|---|
| F-M3-01 | major | - | The builder tests still passed if a member switch or a Reset kept the stored failed message. The application itself was correct | C-03, C-04 | tests added in `c6ee5cd`; both suites now find it |
| F-M3-02 | minor | - | A request that was cancelled during its first step left the turn active, so later messages were refused until a switch or a Reset | C-04 | fixed in `0783b68` |
| F-M3-03 | minor | - | A repeated Confirm of a reservation that was cancelled since then said "Already booked." The rule was clarified after batch 1 | C-05 | fixed in `0783b68` |
| F-M3-04 | minor | - | With an unknown instrument, a valid time was kept although the day or the duration broke a rule. The rule was clarified after batch 1 | C-03 | fixed in `0783b68` |
| F-M3-05 | minor | - | The text of Back on a cancellation differed from the approved screen | C-12 | fixed in `0783b68` and `f37ec81` |
| F-M3-06 | minor | - | Import order of one new module not in the plan; an unused parameter in a test. The evaluator did not check this point | - | see the review |

The evaluator's new checks for F-M3-02 to F-M3-05 fail on `4ed806a` and pass on this commit.

## Raw results

| Item | Value |
|---|---|
| Commit of the evaluation repository | ``009cb1e48f319ca432a55dbd95ff09da61f90d33`` |
| Archive | `results/m3-turns-and-search/batch-02.tar.gz` |
| SHA-256 | `f0a69865f59893561c26aefd00c34c65d8d9eb9a8ae35a67b31127383609340b` |

The archive of batch 1 stays beside this one: `results/m3-turns-and-search/batch-01.tar.gz`.

## Not checked

- Planted faults of M2: not repeated. In `src/borrowbay/schedule` and `slot_rules.py` only the place of one file path changed. The M2 checks ran again and passed.
- Removing only the check of the epoch, or only of the turn ID: not planted, because a switch and a Reset change both, so no result differs.
- Quality of the prompts and of real replies: no live call before M1b.
- The page for the new replies, except the line of `03`, section 8.1.
- The key in the export (M9).
- The content of the builder tests beyond the planted faults: this is for the reviewer.

## Verdicts

| Role | Verdict | Date | Source |
|---|---|---|---|
| Reviewer | `PASS, one minor point open (F-M3-07)` | `2026-12-28` | `verify/review-m3-turns-and-search.md` |
| External evaluator | PASS | 2026-12-28 | This file |
| User, only at M0, M1b, M6, A3, A4 and M10 | not applicable | - | - |
