# Review note: A4, reasoned answers

2026-12-29. The reviewer worked in an own clone and did not write the code. The coordinator wrote this note from the reports.

| Commit | Checked | Verdict |
|---|---|---|
| `5f2fd03` | Choice in turn against an own implementation, 1,000 random searches with failed and late rerankings; `compose` mode equal to A3 byte for byte except the prompt; 52 removal combinations; 24 failures, cancel, late turn, Retry; 38 wrong replies; page at 320 px and 200%, keyboard, axe; 39 removals | PASS, two minor findings |
| `2865d56` | The repairs; frames after 28 failures and cancels; end of the time in each step; 8 removals | PASS, no open finding |

| ID | Severity | Finding | State |
|---|---|---|---|
| F-A4-01 | Minor | The prompts had the rule "later date" only for two rules of the lab | Closed |
| F-A4-02 | Minor | One check of the time changed nothing, and no test noticed it | Closed |

After `2865d56` only two builder tests (F-A4-58) and the report changed; the evaluator checked `8e96dd0`. The reviewer did not run `check.py`, meta or live calls; the evaluator did.

Verdict: **PASS**
