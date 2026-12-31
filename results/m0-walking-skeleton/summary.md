# Results of M0: Walking skeleton

## Identity

| Item | Value |
|---|---|
| Branch | `m0-walking-skeleton` |
| Commit checked | `e7881f67ae8a5026a77028e4de2b275a668b8ebd` |
| Release hash (M10 only) | not applicable |
| Date and time (UTC) | 2026-12-27 17:39 to 17:43 |
| Environment | Ubuntu 24.04.5 LTS, Python 3.13.18, SQLite 3.55.0, uv 0.11.32, Google Chrome for Testing 159.0.8154.112 |
| Batch | 2 of 2 |

## Builder tests

Source: `builder-check.txt`, on a clean clone of the commit.

| Command | Exit code | Passed | Failed | Skipped |
|---|---|---|---|---|
| `scripts/check.py`, without a browser | 0 | 178 | 0 | 0 |
| `scripts/check.py`, browser | 0 | 14 | 0 | 0 |
| `pytest tests/meta` | 0 | 2 | 0 | 0 |

## Results of the evaluator

One line for each criterion, NFR, task and U-case that closes in this milestone, in the order of `docs/roadmap/M0.md`.

| Criterion | Class | Result | Live runs |
|---|---|---|---|
| ENB-01 | TASK | pass | - |
| ENB-02, M0 part | TASK | pass | - |
| ENB-03 | TASK | pass | - |
| ENB-06, first part | TASK | pass | - |

| Count | Pass | Fail | Not run |
|---|---|---|---|
| Closing in this milestone | 4 | 0 | 0 |
| Earlier milestones, checked again | 0 | 0 | 0 |

The evaluator's suite: 98 tests, 98 passed, 0 failed, 0 skipped (91 without a browser, 7 in the browser).

| Other check | Result |
|---|---|
| Planted faults: found by the builder tests / by the evaluator / planted | none planned at M0. For ENB-01, 9 forbidden imports were planted, and the check command reported all 9 |
| Isolation check | 0 leaks |
| Writes without Confirm; data of the other member | 0; 0, in the paths that M0 has |

One line for each point under "In addition" in the exit gate of `docs/roadmap/M0.md`.

| Exit gate, point under "In addition" | Result | Evidence |
|---|---|---|
| Each behaviour of the brief, section 4, has a test at its level | pass, by the names and levels of the tests | List of the builder tests. Their content is for the reviewer |
| The user has started the application | accepted by the user on the decision card, which asked for the answer after the start. The start itself was not observed | `verify/STATE.md` |

## Live runs

Not run: M0 has no live LLM call. Cost: none.

## Question set, A2 to A4 and M10

Not applicable at M0.

## Failures and open defects

Open for the evaluator: none. The reviewer has two minor points open: F-M0-06 (after a lost connection, a second message during a running turn gets no visible reaction; a gap of `03`, section 3.2, planned for M8) and F-M0-07 (a test helper passes on one variable of the outer environment; next change of the helper). Batch 1, on commit `5c1e14f`, ended with PASS, but its checks did not cover the points below. The checks that were added for batch 2 fail on `5c1e14f` and pass on this commit.

| ID | Severity | Criterion | Observed, in general words | Rule | State |
|---|---|---|---|---|---|
| F-M0-03 | minor | ENB-06 | A message text that is not valid Unicode gave a server error | `03`, section 3.2: 422 for a body that the page never sends | fixed in `dbc52ba` |
| F-M0-04 | minor | ENB-02 | Some wrong values (address, blank model with a key, last possible date) and an unreadable `.env` did not stop the start with a clear message. The key was not shown | `03`, sections 4.1 and 4.3 | fixed in `3760d02` |
| F-M0-05 | minor | ENB-01 | The start failed if the environment asked for more than one worker | `briefs/M0.md`, section 3: one worker | fixed in `0913560` |

## Raw results

| Item | Value |
|---|---|
| Commit of the evaluation repository | `01209be464389d8fcfd3ca680a5a1d3fc0b1dcdd` |
| Archive | `results/m0-walking-skeleton/batch-02.tar.gz` |
| SHA-256 | `5cfbbb32406da5f664951a01f483c6cc4c4d390edbb81b8f93e3d07c1b24074b` |

## Not checked

- The user's own start of the application.
- The check command with the Chromium of Playwright: its download is refused in this environment. Google Chrome was used.
- The default port 8000 in a real start. The start used a free port; the default value was checked in the settings.
- ENB-02: the key in the console (M1a), the request log (M3) and the export (M9). ENB-06: the other seams (M3).
- Accessibility checks with a tool, other browsers, and small screens: no criterion closes here.
- The archive of batch 1 stays beside this one: `results/m0-walking-skeleton/batch-01.tar.gz`.

## Verdicts

| Role | Verdict | Date | Source |
|---|---|---|---|
| Reviewer | PASS, two minor points open (F-M0-06, F-M0-07) | 2026-12-27 | `verify/review-m0-walking-skeleton.md` |
| External evaluator | PASS | 2026-12-27 | This file |
| User, only at M0, M1b, M6, A3, A4 and M10 | accepted: chose "Accept the base" on the decision card | 2026-12-27 | `verify/STATE.md` |
