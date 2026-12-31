# Review note: A5, answer evidence

2026-12-29. The reviewer worked in an own clone and did not write the code. The coordinator wrote this note from the reports. The history of A4 and A5 was rewritten after the first round (F-A5-62: a report in `results/` had questions of the evaluation). The code did not change by that; the first round names the old hash.

| Commit | Checked | Verdict |
|---|---|---|
| `2f85b25` (now `a1985a9`) | 480 random turns with 404 answers against the captured requests; planted texts; log equal byte for byte; 90-character IDs at 320 px and 200%, keyboard, axe; 21 removals | PASS, no finding |
| `27a104a` | The sentence for a partial ranking, IDs that stay whole, a test for a repeated search | PASS, one minor finding |

| ID | Severity | Finding | State |
|---|---|---|---|
| F-A5-63 | Minor | At 200% text and 320 px, a comma stands alone on a line after a wrapped ID | Open, for M8 |

The reviewer did not run `check.py` and meta; the evaluator did.

Verdict: **PASS**
