# Review note: M4, schedule answers

Commit `9018c21`, 2026-12-28, second round; the first round was at `bee06d5`. The reviewer worked in an own clone and did not write the code. The coordinator wrote this note from the reports.

| Round | Checked | Result |
|---|---|---|
| 1 | 94 browser and 345 API tests; ruff, mypy, import contracts | Passed |
| 1 | Protections removed one at a time | 41 of 42 noticed (F-M4-02 is the other) |
| 1 | Own probes: markup in replies and start fields, restart after a long chat, table roles, axe, width 320 to 1280 px, real 200% font | No defect |
| 2 | 96 browser tests; each fix broken once; late or unusable start content | Passed, each noticed, one session call each time |

| ID | Severity | Finding | State |
|---|---|---|---|
| F-M4-01 | Minor | An unusable `start` in a 200 reply blocked Send until a reload | Closed, `5480f89` |
| F-M4-02 | Minor | No test noticed that a booking ID can break over two lines | Closed, `b15e89e` |
| F-M4-03 | Minor | The report called the bold first sentence undefined; `DESIGN.md` defines it | Closed, `9018c21` |

Remark for M9: `BORROWBAY_LAB_ZONE` changes nothing, because "Eastern time" is fixed text. Document or remove it.

Not checked by the reviewer: the live model, a screen reader, the full check (see `results/m4-schedule-answers/builder-check.txt`).

Verdict: **PASS** (no open finding)
