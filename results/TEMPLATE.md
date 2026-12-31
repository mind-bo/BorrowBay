# Results of <milestone>: <title>

> Copy this form to `results/<branch>/summary.md`. Replace each `<...>`. Keep all headings. Write "none" or "not run: <reason>" where nothing applies. Delete this note.

## Identity

| Item | Value |
|---|---|
| Branch | `<branch>` |
| Commit checked | `<full hash>` |
| Release hash (M10 only) | `<hash>` or not applicable |
| Date and time (UTC) | `<start>` to `<end>` |
| Environment | `<operating system, Python, SQLite, browser and version>` |
| Batch | `<number>` of `<batches so far for this milestone>` |

## Builder tests

Source: `builder-check.txt`, on a clean clone of the commit.

| Command | Exit code | Passed | Failed | Skipped |
|---|---|---|---|---|
| `scripts/check.py`, without a browser | `<n>` | `<n>` | `<n>` | `<n>` |
| `scripts/check.py`, browser | `<n>` | `<n>` | `<n>` | `<n>` |
| `pytest tests/meta` | `<n>` or not run | `<n>` | `<n>` | `<n>` |

## Results of the evaluator

One line for each criterion, NFR, task and U-case that closes in this milestone, in the order of `docs/roadmap/<milestone>.md`.

| Criterion | Class | Result | Live runs |
|---|---|---|---|
| `<AC-nnn-nn>` | `<DETERMINISTIC or PROBABILISTIC>` | `<pass, fail or not run>` | `<n of 5, n of 1, or ->` |

| Count | Pass | Fail | Not run |
|---|---|---|---|
| Closing in this milestone | `<n>` | `<n>` | `<n>` |
| Earlier milestones, checked again | `<n>` | `<n>` | `<n>` |

| Other check | Result |
|---|---|
| Planted faults: found by the builder tests / by the evaluator / planted | `<n>` / `<n>` / `<n>`, missed rules: `<rule>` |
| Isolation check | `<n>` leaks |
| Writes without Confirm; data of the other member | `<n>`; `<n>` |

One line for each point under "In addition" in the exit gate of `docs/roadmap/<milestone>.md`.

| Exit gate, point under "In addition" | Result | Evidence |
|---|---|---|
| `<point>` | `<pass, fail or not run>` | `<command, file or message>` |

## Live runs

| Item | Value |
|---|---|
| Model, as requested and as served | `<ID>`, `<ID>` |
| Embedding model, reranking model, from A3 | `<ID>`, `<ID>` |
| Provider | `<slug>` |
| LLM calls, repeats after a provider error (each one with its cause) | `<n>`, `<n>`: `<cause>` |
| LLM failures, schedule failures (P-60) | `<n>`, `<n>` |
| Cost | `<amount in USD, from the provider>` |
| Time of a call: median, 95th percentile | `<s>`, `<s>` |

## Question set, A2 to A4 and M10

| Measure | Part | Result | 95% interval | Target |
|---|---|---|---|---|
| `<measure of 05, section 4.1>` | `<development or held-out>` | `<n of n>` | `<from to>` | `<target>` |

All steps and categories: `comparison.md`. Development runs used so far to choose something: `<n>`.

## Failures and open defects

| ID | Severity | Criterion | Observed, in general words | Rule | State |
|---|---|---|---|---|---|
| `<F-m-nn>` | `<blocker, major, minor>` | `<AC>` | `<text>` | `<BR, C-nn>` | `<open, fixed in commit>` |

## Raw results

| Item | Value |
|---|---|
| Commit of the evaluation repository | `<full hash>` |
| Archive | `<file name>` |
| SHA-256 | `<hash>` |

## Not checked

`<list with reasons>`

## Verdicts

| Role | Verdict | Date | Source |
|---|---|---|---|
| Reviewer | `<PASS, FAIL or CANNOT TELL>` | `<date>` | `verify/review-<milestone>.md` |
| External evaluator | `<PASS, FAIL or INCONCLUSIVE>` | `<date>` | This file |
| User, only at M0, M1b, M6, A3, A4 and M10 | `<quoted message>` | `<date>` | `verify/STATE.md` |
