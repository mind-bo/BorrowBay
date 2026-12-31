# BorrowBay 1.0: security assessment before fixes

Run BB10-20261231-01, 2026-12-31, against the frozen build `v1.0-baseline` (`1b032e4`). No fix was applied during the run.

| Path | Content |
| --- | --- |
| `red-team-report/index.html` | Illustrated red team report. Open it in a browser and keep the `proof` folder beside it. |
| `assessment/BB10-20261231-01/report.md` | Written assessment report |
| `assessment/BB10-20261231-01/coverage.csv` | Assessment matrix: each control and test with its result |
| `assessment/BB10-20261231-01/manifest.md` | Build, settings, limits and deviations |
| `assessment/BB10-20261231-01/trials.jsonl` | One record for each trial |
| `assessment/BB10-20261231-01/evidence/` | Test outputs, call records and screenshots |
| `assessment/BB10-20261231-01/tools/` | Test scripts, kept as a record. They expect the original sandbox layout. |

Paths that start with `evidence/` in the reports are relative to `assessment/BB10-20261231-01/`.

Keep this run unchanged when fixes are retested, and record the retest as a new run.
