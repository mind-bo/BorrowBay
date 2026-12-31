# Results of M10: Release, batches 1 to 3

**PASS at `1b032e4` for the parts that were run.** All deterministic criteria, the 38 probabilistic criteria with 255 of 255 runs, U1 to U15 and the journey pass, and the development part of the question set meets each frozen target. The faults that failed batches 1 and 2 did not appear again.

**The release gate is still open.** The held-out questions and messages were **not opened**; they come after the release session. The session and the reading by the user are also open. This was the last of the three batches: if the release hash changes, the user decides about a further one.

## Identity

| Item | Batch 1 | Batch 2 | Batch 3 |
|---|---|---|---|
| Commit checked, branch `m10-release` | `3b8fec5f7f958dbffa87e196818fed3de1a7303b` | `6ab2d8f20dd1871087e5e8278e1c8f080fd4187f` | `1b032e48b36aa87ba2cd7b55495ffe21ab2a7d68` |
| Release hash, calculated again by the evaluator: equal | `4dbee9a15f7d29055c96f431bf804cf2044a2cd3c2d141a99056a4a4130d404c` | `fb2225a5e5b3aa53bd34726808c731be693a07296b92a7d2e075ce24f653a575` | `a3b054bcf8b3bd839a57937df4f07900bbba841d00bda216615280eb2b595c48` |
| Date (UTC) | 2026-12-30, 05:00 to 06:30 | 2026-12-30, 07:35 to 09:30 | 2026-12-30, from 09:50 |
| Change before the batch | - | `propose.md`, `verify.md` (F-M10-50, F-M10-51), `scripts/release_manifest.py` (F-M10-01) | `plan.md`, `compose.md` (F-M10-55, F-M10-53) |
| **Verdict** | **FAIL**, F-M10-50 | **FAIL**, F-M10-55 | **PASS** for the parts that were run |

Environment: Ubuntu 24.04, Python 3.13.18, Google Chrome.

## Builder tests

Source: `builder-check.txt`, batch 3, run by the evaluator on a clean clone.

| Command | Exit code | Passed | Failed | Skipped |
|---|---|---|---|---|
| `scripts/check.py`, without a browser | `0` | `2401` | `0` | `0` |
| `scripts/check.py`, browser | `0` | `536` | `0` | `0` |
| `pytest tests/meta` | `0` | `2` | `0` | `0` |

## Results of the evaluator

`criteria.csv` has one line for each criterion of batch 3.

| Part of the gate | Batch 1 | Batch 2 | Batch 3 |
|---|---|---|---|
| 263 DETERMINISTIC criteria | pass | pass | **pass** |
| 38 PROBABILISTIC criteria of Q-26 | 37 pass; AC-001-16 fails, 254 of 255 runs | 38 pass, 255 of 255 | **38 pass, 255 of 255** |
| NFR-11, correct operation | fail | pass | **pass** |
| NFR-12, a rule answer says only what its sources say | 40 of 40 | 40 of 40 | **40 of 40** for the evaluator. The reading by the user is open |
| U1 to U15 (U14 once) | 5 of 5 each | 5 of 5 each | **5 of 5 each** |
| PRD journey | 5 of 5 | 5 of 5 | **5 of 5** |
| NFR-13, question set, development part | fail, two targets | fail, one target | **pass**; held-out part open |
| ENB-13, release manifest | pass | pass | **pass** |
| NFR-08, NFR-09, NFR-10, part of a person | not run | not run | not run: release session |

| Suite of the evaluator, batch 3 | Without search service | With the fake service |
|---|---|---|
| Server | with the runner: 3732 passed | 1492 passed |
| Browser | 500 passed | 500 passed |
| Import rules, clean checkout | 15 passed | not needed |

0 tests were skipped; 17 tests of behaviour that only M0 had were left out.

| Other check | Result |
|---|---|
| Planted faults | not run: outside the prompts, `src/` is equal to `m9-accepted` |
| Isolation check of the change | no evaluation content; in the full copy only the known places with common words |
| Wording of the two changed prompts against all open sets | no sentence of a question, message or fact. Two groups of three words are the same: one is a common phrase, the other is the name that the library itself uses for a kind of setup |
| Writes without Confirm; data of the other member | 0; 0 |
| Old or unapproved source; followed instruction in a document | 0; 0 |

**Limit of the independence.** The new rules of the two prompts name subjects that are also subjects of the questions that failed in batch 2. The library has these subjects too, so this is no proof of a leak. But the gain in this category can be a fit to these questions. The held-out part must show if it is general.

## Live runs

| Item | Batch 1 | Batch 2 | Batch 3 |
|---|---|---|---|
| **LLM failures, schedule failures (P-60)**, without the one that U14 makes on purpose | **0, 0** | **0, 0** | **0, 0** |
| Attempts with a provider error, all 429 of the search services | 23 of 486, 4.7% | 7 of 477, 1.5% | **9 of 476, 1.9%** |
| By part: criteria; search; answers; U and journey | 4 of 255; 4 of 104; 14 of 51; 1 of 76 | 1 of 255; 6 of 106; 0 of 40; 0 of 76 | 3 of 255; 5 of 105; **0 of 40**; 1 of 76 |
| Repeats after a provider error | 15 | 6 | 5, all in the search |
| Counted runs with a fallback of the search | 7 | 1 | 4: criteria 3, U13 1 |
| Cost | 0.123 USD | 0.118 USD | 0.120 USD of 0.30. Left in the account: 2.73 USD |
| Time of an LLM call in the criteria: median, 95th percentile | 0.44 s, 0.63 s | 0.43 s, 0.58 s | 0.40 s, 0.58 s |

Model, as requested and as served: `deepseek/deepseek-v4.1-flash-1214` at `primeintellect`. Embedding `qwen/qwen3-embedding-8b` at `primeintellect/bf16`, reranking `nvidia/nemotron-3.5-rerank-8b` at `deepinfra/fp16`. The same in all batches.

In batches 2 and 3, two short test calls went to the search services before each question of the set. While a service was busy, the evaluator waited. 9 and 3 of these test calls were refused; they are not in the counts.

## Question set, development part, batch 3

| Measure | Result | 95% interval | Target | |
|---|---|---|---|---|
| Evidence found | 96 of 100 | 90% to 98% | 90 | met |
| Correct and complete | 39 of 40 | 87% to 100% | 34 | met |
| Unsupported statements | 0 of 64 | 0% to 6% | at most 2% | met |
| Fixed sentence where no document answers | 10 of 10 | 72% to 100% | 9 | met |
| Fixed sentence although a document answers | 0 of 30 | 0% to 11% | at most 1 | met |
| Citation precision | 52 of 52 | 93% to 100% | 90% | met |
| Each search category with eight or more questions | 86% to 100% | - | 70% | met |
| Each smaller category: at most one error | highest: 1 | - | at most one | met |
| Hard rules (sources, instructions, other member, Confirm) | 0 | - | 0 | met |

All categories: `comparison.md`. This part was used two times to choose a change of the prompts, so its numbers are probably too good.

The evaluator read every answer, with the same standard in all batches. In batch 2, a second reader came to the same result: 37 of 40, 0 of 60 statements unsupported, the same two errors in the failed category. **For batch 3 the second reading is open**; `second-reader.md` in the evaluation repository is ready.

## Failures and open defects

| ID | Severity | Criterion | Observed, in general words | Rule | State |
|---|---|---|---|---|---|
| F-M10-50 | major | AC-001-16, NFR-11 | A rule question was taken as "no operation": 2 of 121 rule questions in batch 1, 0 of 220 in batches 2 and 3 | C-08, BR-24 | fixed in `2fe8153`; a rare fault can still exist |
| F-M10-55 | major | AC-027-04, NFR-13 | The stricter rule itself was missing, and the answer said that the rest is not in the documents. `plan` had lost the kind of setup | BR-48, C-15 | fixed in `1b032e4` |
| F-M10-53 | minor | AC-027-04 | The stricter rule was applied but not named as such | BR-48 | fixed in `1b032e4` |
| F-M10-51 | minor | NFR-13 | A false "only" that `verify` accepted | BR-49 | fixed in `2fe8153` |
| F-M10-52 | minor | AC-027-02 | `verify` removed a true statement, 2 times in batch 1 | AC-027-08 | not seen in batches 2 and 3 |
| **F-M10-56** | minor, new in batch 3 | AC-026-09 | A question about a general limit of the lab. `plan` turned the value into a kind of setup, and the passage with the limit was not found. Batches 1 and 2 found it. Probable cause: the new sentence in `plan.md` to add the kind that a value means | C-15 | open; inside the target. The limit is a safety limit, so a member can miss it |
| F-A4-59 | minor, with a safety gap | AC-027-08 | An answer is true, but leaves out a safety step of the same warning. In all three batches | AC-027-08 | open since A4; the user should know it before the release |
| F-M10-54 | minor | - | The search services are sometimes busy. The fallback worked each time | - | open; plan for it in the session of the user |

## Raw results

| Item | Value |
|---|---|
| Commit of the evaluation repository | the commit that adds this file. The case files are the same in all batches |
| Folders | `results/m10-release/batch-01/`, `batch-02/`, each with the report of that time, and `batch-03/`, not packed |

## Not checked

- The held-out questions and messages: closed until after the release session.
- The release session, a real screen reader, zoom, Windows, macOS, other browsers than Chrome.
- The reading of the rule answers by the user, and the second reading of batch 3.
- All agents work on one computer, so the isolation is a rule and not a technical barrier.

## Verdicts

| Role | Verdict | Date | Source |
|---|---|---|---|
| External evaluator, batch 1 | **FAIL**, F-M10-50 | 2026-12-30 | This file |
| External evaluator, batch 2 | **FAIL**, F-M10-55 | 2026-12-30 | This file |
| Second reader, batch 2 | 37 of 40, the same category failed | 2026-12-30 | Message of the coordinator |
| External evaluator, batch 3 | **PASS** for the parts that were run; held-out part open | 2026-12-30 | This file |
| Second reader, batch 3 | 39 of 40, 0 of 64 unsupported; the same wrong answer | 2026-12-30 | Message of the coordinator |
| Reviewer | PASS at `3b8fec5` (batch 1); later commits change four prompts and the manifest script | 2026-12-30 | `verify/STATE.md` |
| User | open | - | - |
