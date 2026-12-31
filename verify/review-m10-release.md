# Review note: M10, release

2026-12-31. The reviewer worked in an own clone and did not write the code. The coordinator wrote this note from the report.

| Commit | Checked | Verdict |
|---|---|---|
| `3b8fec5` | Manifest made again and equal, own calculation of the release hash, `src/` equal to `m9-accepted`, the 26 corrected places of the diagrams, `check.py` and meta on clean clones, a start from a fresh zip | PASS, one minor finding |

| ID | Severity | Finding | State |
|---|---|---|---|
| F-M10-01 | Minor | The manifest script wrote a relative path that leaves the project, and a secret in the query of the base URL | Fixed in the commits before `6ab2d8f` |

After that commit only the four prompts, the manifest script with its tests, and reports changed. The reviewer did not see these changes. The external evaluator ran `check.py`, meta and the full suite at the released commit `1b032e4`.

Verdict: **PASS**
