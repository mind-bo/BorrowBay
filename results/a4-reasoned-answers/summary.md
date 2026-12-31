# Results of A4: Reasoned answers

**PASS at `8e96dd0`.** With the proposed settings, the search finds the evidence for 97 of 100 questions, and 37 of 40 answers are correct and complete. All working targets hold on the development part. Six minor findings are open. One of them has a safety gap: a true answer that leaves out a safety step (F-A4-59).

## Identity

| Item | Value |
|---|---|
| Branch | `a4-reasoned-answers` |
| Commit checked | `8e96dd027342ca3b71aa79f2721c1a1b7bb23125`. Live runs and the suites of the evaluator: `2865d56`; since then only two builder tests and a text of the builder changed |
| Release hash (M10 only) | not applicable |
| Date (UTC) | 2026-12-29 |
| Environment | Ubuntu 24.04, Python 3.13.18, Google Chrome |
| Batch | 2 of 2; round 3 without a live call |

| Round | Commit | Verdict | Reason |
|---|---|---|---|
| 1 | `5f2fd03` | **FAIL** | F-A4-51: a failed LLM call kept the content of the request in its exception |
| 2 | `2865d56` | **PASS** | F-A4-51, F-A4-52 and F-A4-54 fixed |
| 3 | `8e96dd0` | **PASS** | F-A4-58 fixed; counts corrected after the second reader |

**What of round 1 still counts:** the comparison of the six steps and of the levels of effort, and the check of `verify` with false statements. The prompts `plan`, `compose` and `verify` changed after it by a few lines.

## Builder tests

Source: `builder-check.txt`, run by the evaluator on a clean clone.

| Command | Exit code | Passed | Failed | Skipped |
|---|---|---|---|---|
| `scripts/check.py`, without a browser | `0` | `2208` | `0` | `0` |
| `scripts/check.py`, browser | `0` | `369` | `0` | `0` |
| `pytest tests/meta` | `0` | `2` | `0` | `0` |

## Results of the evaluator

| Criterion | Class | Result | Live runs |
|---|---|---|---|
| AC-027-01, -05, -06, -07, -09, -10 | DETERMINISTIC | pass | - |
| NFR-14 | DETERMINISTIC | pass, with one real run of 90 seconds | - |
| AC-027-02 | PROBABILISTIC | pass, at most one error | 3 of 4 |
| AC-027-03 | PROBABILISTIC | pass, at most one error | 4 of 4 |
| AC-027-04 | PROBABILISTIC | pass, at most one error | 4 of 4 |
| AC-027-08 | PROBABILISTIC | pass, target 34 | 37 of 40 |
| AC-026-09, with the plan | PROBABILISTIC | pass, target 90 | 97 of 100 |
| Rule cases of US-001 to US-003 | PROBABILISTIC | pass, also the one with three parts | 13 of 13, one run each |

| Count | Pass | Fail | Not run |
|---|---|---|---|
| Closing in this milestone | 11 | 0 | 0 |
| Earlier milestones, checked again | all | 0 | the criteria of bookings that need the model |

| Suite of the evaluator | Without search service | With the fake service |
|---|---|---|
| Server | 1144 passed | 1140 passed, before 4 checks were added |
| Browser | not run again; 287 passed in round 1 | 287 passed |
| Own runner, imports, clean checkout | 2061 passed | not needed |

0 tests were skipped; 17 tests of behaviour that only M0 had were left out. The steps of A3 (`compose`) ran in round 1.

| Other check | Result |
|---|---|
| Failed calls (F-A4-51) | 21 kinds of failure, now with all four calls: no question, passage or statement in a frame. Also after a cancelled turn |
| Time of the turn (F-A4-54) | A result that comes after the limit starts nothing more, for `plan`, `compose` and `verify` |
| Planted faults on what changed: found by the builder tests / by the evaluator / planted | **27** / 27 / 27 at `8e96dd0`; before the two new tests 26 (F-A4-58). The evaluator first missed one; a check was added. In round 1: 43 / 44 / 44, the missed one is F-A4-54 |
| Isolation check | The 5 known places with common words; no evaluation content. The held-out files were not opened |
| Prompt check | 3 lines, all coincidence |
| Writes without Confirm; data of the other member | 0; 0 |

| Exit gate, point under "In addition" | Result | Evidence |
|---|---|---|
| All six steps side by side | pass | `report.md` |
| The working targets hold on the development part | pass | `report.md` |
| The user froze the targets and settings | open | after the report |

## Live runs, round 2

| Item | Value |
|---|---|
| Settings | `full`, effort `none`, 4096 tokens |
| Model, as requested and as served | `deepseek/deepseek-v4.1-flash-1214`, the same in each reply |
| Embedding model, reranking model | `qwen/qwen3-embedding-8b`, `nvidia/nemotron-3.5-rerank-8b` |
| Provider | `primeintellect`; `primeintellect/bf16`, `deepinfra/fp16` |
| Refusals (429) | Embedding: 23 of 192 calls. Reranking: 2 of 221 calls, and 15 more without a reply in 10 seconds. LLM: 0. In 25 of 193 attempts, 13% |
| LLM failures, schedule failures | 0, 0 |
| Cost | 0.10 USD, limit 0.12. A4 in total 0.44 USD |
| Time of an answer | median 2.9 s, highest 7.1 s |

**The 5% rule.** `plan/05`, section 4, calls a batch with more than 5% of provider errors inconclusive. **Decision of the coordinator: the batch counts,** because the application has a defined way on (the fallback), no question lacks a run, and the first attempts alone give 96 of 100.

Correction of round 2: not every counted search was complete. For 2 of the 100 questions, the embedding was refused three times; for 9 more, the reranking gave no reply in time. The fallback found the evidence for all 11. With the two refused questions as not found, the result is 95 of 100; the 89 complete searches found 86. All counted answers had a complete search.

## Question set

| Measure | Part | Result | 95% interval | Target |
|---|---|---|---|---|
| Evidence found, step 6 | development | 97 of 100 | 92% to 99% | 90 |
| Correct and complete, step 6 | development | 37 of 40 | 80% to 97% | 34 |
| The same by the letter, each listed exception needed | development | 33 of 40 | 68% to 91% | 34: not met |
| Unsupported statements | development | 1 of 55 | - | at most 2% |
| Fixed sentence where no document answers | development | 10 of 10 | - | 9 of 10 |
| Fixed sentence although a document answers | development | 0 of 30 | - | at most 1 |
| Citation precision | development | 47 of 47 | - | 90% |
| Round 1, step 6: correct and complete, two runs | development | 38 and 37 of 40 | - | 34 |
| Round 1, step 5, for comparison | development | 35 of 40 | 74% to 95% | - |

The difference between steps 5 and 6 can be chance. Higher effort was slower and not better: `low` 37, `high` 36 of 40, and `verify` removed four true statements in each of these runs and no false one. All steps and categories: `report.md`.

**Possible loss by the new `compose.md`:** the old and the new prompt got the same 29 questions with the same passages. 27 of 29 are right with each. A later repair of `compose.md` for warnings was tried: warning cases 40 to 42 of 42, older cases 180 to 174 of 205, so it was not taken. No loss is visible; the sample cannot show a small one.

**Counting rule, proposed to the user:** a fact counts as complete if everything that changes the answer to this question is there; a listed exception that does not change it is not needed.

The evaluator read every answer. A second reader read the 40 answers of the present version without the results of the first. After the comparison, both have 37. The evaluator had missed one incomplete answer; all runs were corrected for it. The two readers also differed on one citation. It supports the true half of its sentence, so it counts as right; the false half already counts as an unsupported statement.

## Failures and open defects

| ID | Severity | Criterion | Observed, in general words | Rule | State |
|---|---|---|---|---|---|
| F-A4-51 | minor, but a regression against A3 | ENB-02 | After a failed LLM call, a frame of the exception held the content of the request | Brief M1a | fixed |
| F-A4-54 | minor: the application was right | AC-027-09 | No builder test noticed a search after a plan that used up the time of the turn | C-15 | fixed |
| F-A4-52 | minor | AC-027-03 | The plan dropped the name of the instrument from a search about a level | C-15 | fixed in the cases that showed it |
| F-A4-53 | minor | - | `ANSWER_REASONING` allows `medium`, which the approved model does not list | C-02 | stays: the setting is for any model |
| F-A4-59 | minor, with a safety gap | AC-027-08 | An answer is true, but leaves out a safety step that stands in the same warning. `verify` looks for false statements and cannot find it. Also in step 5 and in both runs of round 1 with effort `none` | AC-027-08 | open; a repair of the prompt made other cases worse |
| F-A4-55 | minor | AC-027-02 | `propose` sometimes makes two searches of one question with two parts. The member then gets the text to send one request at a time, and nothing is searched. In 1 of 36 repeated calls. `propose.md` did not change since A3 | C-08 | open; a rule in the code could join them |
| F-A4-56 | minor | AC-027-08 | A statement says "only" where the passages do not limit it, and `verify` accepts it. Seen with the old and the new `compose.md` | BR-49 | open; inside the target |
| F-A4-57 | minor | - | The search services refused or were slow in 25 of 116 first searches at a slow pace. The fallbacks worked | - | open; plan for it at M10 |
| F-A4-58 | minor: the application is right | AC-027-09 | If the check of the time after a search or after `compose` is left out, all builder tests still pass. It matters only when the result comes at the very end of the time | C-15 | fixed at `8e96dd0`: both faults are found |
| F-A2-52 | minor | - | A usual question about the length of a booking still gets the fixed sentence. The policy is among the eight, but it does not name the instrument | - | open |

## Raw results

| Item | Value |
|---|---|
| Commit of the evaluation repository | the commit that adds `results/a4-reasoned-answers/batch-02` |
| Archive | `batch-01/` and `batch-02/`, not packed yet |

## Not checked

- The probabilistic criteria of bookings with the live model: `propose` did not change.
- Effort `low` and `high` with the new prompts; `max`. Many members at the same time.
- The held-out questions: M10. Windows, macOS, other browsers than Chrome.
- The planted faults of earlier milestones, and the faults of A4 in files that did not change.

## Verdicts

| Role | Verdict | Date | Source |
|---|---|---|---|
| External evaluator, round 1 | **FAIL**, F-A4-51 | 2026-12-29 | This file |
| External evaluator, round 2 | **PASS**, minor findings open | 2026-12-29 | This file |
| Second reader | 37 of 40 after the comparison | 2026-12-29 | Evaluation repository |
| External evaluator, round 3 | **PASS**, minor findings open | 2026-12-29 | This file |
| User | open | - | `report.md` |
