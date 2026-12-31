# Review note: A2, passages and index

Second round at `8ab7cbb`, 2026-12-28; the first round, at `78b1ad0`, was **FAIL**. After it only two rule texts, tests and seven words without italic marks changed; the evaluator checked the last commit `f38ee06`. The reviewer worked in an own clone and did not write the code. The coordinator wrote this note from the reports.

| Round | Checked | Result |
|---|---|---|
| 1 | Splitting: real library with four target sizes, 1,438 random documents | Rules hold, except F-A2-02 and -04 |
| 1 | 24 odd queries, 150 damaged index files, 10 double starts, search for old text in the index file | Passed |
| 1 | 48 protections removed on the server | 46 noticed |
| 2 | 396 wrong manifests, files and index paths | The server started and booked each time |
| 2 | 1,500 random libraries with up to four warnings | No error |
| 2 | Page: real library, 40,000 random texts, 20,000 tables | No word lost or added, no markup, no request |
| 2 | 53 protections removed | 46 noticed; five got tests afterwards, one changes nothing |

| ID | Severity | Finding | State |
|---|---|---|---|
| F-A2-01 | Major | Two kinds of wrong manifest stopped the start | Closed |
| F-A2-02 | Major | A heading directly below text did not end the section | Closed: such a document is refused |
| F-A2-03 | Minor | Two current versions in one chain were both used | Closed |
| F-A2-04 | Minor | Long warnings before a step stopped the build | Closed; `04` permits three warnings before one step |
| F-A2-05 | Minor | A wrong index path could overwrite another file | Closed |
| F-A2-06, -07 | Minor | Rest of a killed build; a missing test | Closed |
| F-A2-08 | Minor | A file that does not show that it is an index is not replaced | Accepted, stated in C-13 |
| F-A2-09 | Minor | Five parts of the passage view had no test | Closed in `f1f5cbd` |

Remark: `documents/library.py` has 372 lines and is near a split.

Verdict: **PASS** (no open blocker or major)
