# Review note: M9, demo control and log

2026-12-30. The reviewer worked in an own clone and did not write the code. The coordinator wrote this note from the reports.

| Commit | Checked | Verdict |
|---|---|---|
| `fb2108a` | 8 random browser runs with delays and lost answers, own probes of the dialog, the switch and the export, 19 removals, 1,731 tests without a browser and 279 with one | CHANGES |
| `50ffb42` | The repairs: 20 random browser runs with lost answers and restarts, own probes of the four findings, 14 removals, 107 browser tests | PASS |

| ID | Severity | Finding | State |
|---|---|---|---|
| F-M9-01 | Major | After a restart, a first confirmed Reset did not reset, and the dialog closed as if it had | Fixed, new rule in C-06 |
| F-M9-02 | Minor | While a member switch waited, the buttons of the Reset dialog and Escape did nothing | Fixed, new rule in C-06 |
| F-M9-03 | Minor | The chat ended and no new session started: the selector kept the old name | Fixed, new rule in C-06 |
| F-M9-04 | Minor | Four removals that no test noticed | Fixed |
| F-M9-05 | Minor, tests only | No test notices if a switch in an ended chat is sent again (the evaluator's F-M9-51) | Open, for M10 |

The reviewer did not run `check.py` and meta; the evaluator did.

Verdict: **PASS**
