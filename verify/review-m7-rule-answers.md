# Review note: M7, rule answers

Commit `8e53cba`, 2026-12-28, second round; the first round was at `642e2d7`. The reviewer worked in an own clone and did not write the code. The coordinator wrote this note from the reports.

| Round | Checked | Result |
|---|---|---|
| 1 | 60 random mixes of tags, IDs and "USB-C" in every field of the page | No character lost, nothing ran |
| 1 | 400 random answers on the server | No source cited that was not sent; always search order; no repeats |
| 1 | 31 protections removed | 30 noticed (F-M7-03 is the other) |
| 2 | 10 breaks of the fixes; 481 related tests; 150 random review sequences | All noticed; passed; no false sentence |

| ID | Severity | Finding | State |
|---|---|---|---|
| F-M7-01 | Minor | A reply that the page cannot draw left Send disabled | Closed, also for Confirm and Back |
| F-M7-02 | Minor | Line breaks in an answer or passage were lost | Closed; the rule is also in `docs/ui-ux/borrowbay.css` |
| F-M7-03 | Minor | One edge of the ID pattern had no test | Closed |
| F-M7-04 | Minor | A long ID in the citation line can be 7 px too wide at 320 px and 200% text. No short document has such an ID. The evaluator has the same point as F-M7-54 | Open, for A2 |

Accepted: the page shows the stored title of P3; a closed source shows its type only in its title, as `DESIGN.md` says.

Not checked by the reviewer: the live model, a screen reader, the full check (see `results/m7-rule-answers/builder-check.txt`).

Verdict: **PASS** (no open blocker or major)
