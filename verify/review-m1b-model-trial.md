# Review note: M1b, model trial

Commit `ce2a224`, 2026-12-28. Reviewed: the changes since `m3-accepted` (prompts, default pair, provider errors). The reviewer worked in an own clone and did not write the prompts or the code. The coordinator wrote this note from the report.

| Checked | Result |
|---|---|
| `propose.md`, `compose.md` against C-01 to C-03 and the business rules | No contradiction, no missing hard case, no lab data; the examples pass the real parser; orders in the input are data |
| Default pair, 1,008 combinations of settings | 0 wrong |
| Code or data broken one at a time | 14 of 14 noticed by a test |
| Related tests | 214 passed. The full check was not repeated: see `results/m1b-model-trial/builder-check.txt` |

| ID | Severity | Where | State |
|---|---|---|---|
| F-M1b-01 | Minor | `.env.example`: the comment did not say that an empty value in the environment does not remove a value of `.env` | Fixed after the review |
| F-M1b-02 | Minor | `03`, section 4.2: old sample | Fixed after the review |

Watch in the live runs: `propose.md`, a follow-up that changes one detail, beside AC-015-06.

Not checked: live calls and the trial results.

Verdict: **PASS** (no open blocker or major)
