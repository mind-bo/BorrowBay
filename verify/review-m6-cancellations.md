# Review note: M6, cancellations

Commit `f6d2bb8`, 2026-12-28, second round; the first round was at `85f1cbd`. The reviewer worked in an own clone and wrote neither the code nor the prompt. The coordinator wrote this note from the reports.

| Round | Checked | Result |
|---|---|---|
| 1 | 50 rounds of parallel reserve and cancel on two application instances | No lost and no doubled booking |
| 1 | 32 protections removed (17 server, 15 page) | All noticed |
| 1, 2 | 330 random sequences over both kinds of review | Round 1: F-M6-01 and -02. Round 2: no false sentence |
| 2 | 4 breaks of the fix; 177 review and 12 prompt tests | All noticed; passed |
| 2 | New prompt, by reading | Agrees with C-01, BR-15, -23, -28, -38; no lab data, no wording of a criterion |

| ID | Severity | Finding | State |
|---|---|---|---|
| F-M6-01 | Minor | After a lost answer, a repeated Confirm that could not be read said "Your bookings did not change." | Closed |
| F-M6-02 | Minor | Another tab of the same member cancels the booking during the review, and Back still says "still active" | Accepted as a limit: AC-012-14 needs the sentence |
| F-M6-03 | Minor | Start steps of the README had gaps | Closed |
| F-M6-04 | Minor | `propose.md`: the rule for a named instrument without a time should say "new request", because an answer to a question keeps its time | Open, for M8, together with the weak cases that `verify/report-m1b-prompts.md` lists |

Not checked by the reviewer: the live model, a screen reader, the start on Windows and macOS, the full check (see `results/m6-cancellations/builder-check.txt`).

Verdict: **PASS** (no open blocker or major)
