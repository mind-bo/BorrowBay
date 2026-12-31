# Review note: M5, reservations

Commit `125a506`, 2026-12-28, second round; the first round, at `b7aed08`, was **FAIL**. The reviewer worked in an own clone and did not write the code. The coordinator wrote this note from the reports. The IDs below are those of the reviewer; the evaluator's summary has its own F-M5-01 to -03.

| Round | Checked | Result |
|---|---|---|
| 1 | Server: 40 rounds of 12 parallel Confirms from four sessions on two application instances | One booking each time, no data of the other member |
| 1 | Protections removed: 8 on the server, 26 in the page | 8 and 18 noticed |
| 2 | 220 random sequences of Confirm, failure, Back, Retry, Send, restart, lost and late answers | No wrong claim when all answers were in; never two Retry buttons |
| 2 | 30 protections of the page removed or changed | 29 noticed; the other changes nothing that can be seen |
| 2 | Tests of reservations and page | 125 passed |

| ID | Severity | Finding | State |
|---|---|---|---|
| F-M5-01 | Major | After a lost answer, the block could say "Nothing was booked." though the booking existed | Closed |
| F-M5-02 | Minor | Two rules for Retry had no test | Closed |
| F-M5-03 | Minor | A late answer for one review took the focus from another | Closed |
| F-M5-04 | Minor | Back after a lost answer said that nothing changed | Closed, new rule in C-06 |
| F-M5-05 | Minor | A late read failure removed the Retry of a newer message | Closed |
| F-M5-06 | Minor | Two Confirms: until the answer of the second comes, the alert of the first is shown | Accepted, C-06 |

Not checked by the reviewer: the live model, a screen reader, the full check (see `results/m5-reservations/builder-check.txt`).

Verdict: **PASS** (no open blocker or major)
