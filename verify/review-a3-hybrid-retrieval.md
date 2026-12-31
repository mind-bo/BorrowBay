# Review note: A3, hybrid retrieval

2026-12-29. The reviewer worked in an own clone and did not write the code. The coordinator wrote this note from the reports.

| Commit | Checked | Verdict |
|---|---|---|
| `3fb9319` | Own exact search on 20,000 combinations and 150 libraries; 45 wrong replies; 1,500 damaged vector files; 24 interrupted builds; 25 whole turns with fallbacks; what leaves the application; 84 removals | **FAIL**: weak tests, no wrong result |
| `ba1db57` | The fixes; 12 removals | PASS |
| `01e0fdf` | Default models, `vectors.npz`, new tries after 429 in `build-vectors` only; 7 removals | PASS |
| `a0e873f` | Selection rule of C-14 step 5 against an own one on 50,000 random lists and 150 libraries; 9 removals | PASS |

| ID | Severity | Finding | State |
|---|---|---|---|
| F-A3-01 | Major | The tests did not fix the constant 60, the ranks from 1 and exact sums | Closed |
| F-A3-02 | Minor | Two builds at once: a false message | Closed |
| F-A3-03 | Minor | A time check failed on a busy computer | Closed |
| F-A3-04 | Minor | No test for the warning on unused vectors | Closed |
| F-A3-05 | Minor | A failed write was reported as a success | Closed |

Accepted: different passages with exactly the same cosine can miss the order of the IDs. It was seen with invented mirror images only.

The reviewer did not run `check.py`, meta or the browser tests in this milestone; the evaluator did.

Verdict: **PASS** (no open finding)
