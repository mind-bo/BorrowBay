# Results of A3: Hybrid retrieval

**PASS.** The three-part question of round 2 is repaired by a rule and passes 5 of 5. The search finds the evidence for 95 of 100 questions; the goal is 90. Two minor findings are open.

## Identity

| Item | Value |
|---|---|
| Branch | `a3-hybrid-retrieval` |
| Commit checked | `a0e873f` (code `899f97c`; later commits change texts only) |
| Release hash (M10 only) | not applicable |
| Date (UTC) | 2026-12-29 |
| Environment | Ubuntu 24.04, Python 3.13.18, Google Chrome |
| Batch | 3 of 3 |

| Round | Commit | Verdict | Reason |
|---|---|---|---|
| 1, batch 1 | `3fb9319` | PASS of the deterministic part | F-A3-51 open; no live call |
| 2, batch 2 | `01e0fdf` | **FAIL** | F-A3-52: a question with three parts loses one part |
| 3, batch 3 | `a0e873f` | **PASS** | F-A3-52 and F-A3-53 fixed; F-A3-54 and F-A2-52 open, both minor |

**What of batch 2 still counts.** Since `01e0fdf`, only `documents/retrieval.py` changed in `src/` (16 lines, the two places for the full text). So the live search of the 100 questions counts up to the ranking, and the checks of `vectors.npz`, of a 429 and of two builds at the same time count. Everything else ran again.

## Builder tests

Source: `builder-check.txt`, run by the evaluator on a clean clone. In a first run, one test failed, because the shell of the evaluator had switched off the interrupt signal that the test needs. The repeat with the usual signal is in the file.

| Command | Exit code | Passed | Failed | Skipped |
|---|---|---|---|---|
| `scripts/check.py`, without a browser | `0` | `2050` | `0` | `0` |
| `scripts/check.py`, browser | `0` | `366` | `0` | `0` |
| `pytest tests/meta` | `0` | `2` | `0` | `0` |

## Results of the evaluator

| Criterion | Class | Result | Live runs |
|---|---|---|---|
| AC-026-05, -06, -07, -08, -10 | DETERMINISTIC | pass; of -06 and -07, the line about the evidence: A5 | - |
| AC-026-01, for the two hosted services | DETERMINISTIC | pass | - |
| AC-026-09 | PROBABILISTIC | **pass**, goal 90 | 95 of 100, step 5 |
| AC-001-13 | PROBABILISTIC | pass | 5 of 5 |
| AC-001-06 | PROBABILISTIC | pass | 12 of 12 (8 cases) |
| AC-001-01 to -05, -11, -12, -16, AC-003-01 | PROBABILISTIC | pass | 1 of 1 each |

AC-026-09: the application computed the selection from the saved vectors and rankings of the real services. The lists are the same as in the evaluator's own program for 100 of 100 questions. The live run of round 2 had the same first eight for all 100 before the new rule.

The 130 earlier deterministic criteria pass again with the new defaults, without search models and with the evaluator's fake search service. The 10 probabilistic criteria of bookings do not use the search and were not run.

| Suite of the evaluator | Without search models | With the fake service |
|---|---|---|
| Server | 1009 passed | 1009 passed |
| Browser | 280 passed | 280 passed |
| Imports and a clean checkout | 15 passed | not needed |
| Own runner and live command | 2045 passed | not needed |

0 tests were skipped; 17 tests of behaviour that only M0 had were left out.

| Other check | Result |
|---|---|
| `vectors.npz` in Git | 1812 vectors for 1812 passages, each hash right, model and provider as approved, 1024 values, normalized. Lowest cosine to the evaluator's own vectors: 0.999999. Not built again |
| New rule, places 7 and 8 | Own implementation: the same order for 180 random searches with one, two and three texts. With 0, 1, 2 and 4 passages of the full text among the 30; best rank of several searches; equal scores; without the reranking the combined order stays |
| Planted faults of the new rule and F-A3-53: found by the builder tests / by the evaluator / planted | **13** / 14 / 14 (F-A3-54) |
| Planted faults of round 1 in the changed file, again | 17 of 17 found by both |
| Planted faults of round 2, changes since `3fb9319`: found by the builder tests / by the evaluator / planted | **18** / 19 / 19. The two of F-A3-51 are found now. One was missed; the builder tests find it now (F-A3-53). The evaluator's suite first missed two; checks were added |
| Planted faults of round 1 in the files changed before round 2 | 22 of 22 found by both |
| Question in full precision | Checked with 40 questions where rounding can change the order: the exact order each time |
| After a 429 | `build-vectors` sends the same request at most three times, waits as the service says, at most 60 seconds, and does not repeat another failure. A turn repeats nothing |
| Two builds at the same time (F-A3-05) | The file of another build counts only with the same model, provider and texts and a usable vector for each |
| Isolation check | The script reports 5 places, the same as at A2: two groups of common words, no evaluation content. The held-out files were not opened |
| Prompt check; data check; checks of the library | 0 errors; 0 errors without the comparison with the builder tests, which gives the same word group 2 times; 0 errors |

| Exit gate, point | Result |
|---|---|
| Steps 1 to 5 side by side, two embedding and two reranking models | pass: `report.md` |
| Written approval of the two models by the user | pass: 2026-12-29 |
| Step 5 finds 90 of 100 or more | pass: 95 |
| The rule cases pass once | pass: 10 of 10 cases |
| Every planted fault is found by both suites | not met at `a0e873f` (F-A3-54); met at `ac88d48`, planted again by the coordinator |
| The branch contains `a2-accepted` | pass |

## Live runs

| Item | Value |
|---|---|
| Model, as requested and as served | `deepseek/deepseek-v4.1-flash-1214`, the same in each reply |
| Embedding model, reranking model | `qwen/qwen3-embedding-8b`, `nvidia/nemotron-3.5-rerank-8b` |
| Providers | `primeintellect`; `primeintellect/bf16`, `deepinfra/fp16` |
| Calls | 124 in round 3 (62 LLM, 31 embeddings, 31 rankings); 346 in round 2 |
| Repeats after a provider error | 0 in round 3; 1 in round 2, a 429 of the embedding service |
| Cost | 0.015 USD in round 3, limit 0.10 USD; 0.046 in round 2; 0.007 for the comparison of rules; 0.313 in part 1. **A3 in total 0.38 USD, 0.067 of it since the user added credits** |

| Live part, round 3, with the library in the default mode | Result |
|---|---|
| The three-part question | 5 of 5, each complete with its three sources |
| The other 9 rule cases as whole turns | 9 of 9 |
| Four further rule questions of the development set | 3 of 4. The question about the length of a camera booking gets the fixed sentence (F-A2-52) |
| 10 development questions that no document answers | 10 of 10 get the fixed sentence |
| 3 rule questions on the page | 3 of 3; each source opens with its right text |
| Booking length, 15 old checks, from saved rankings | The short policy is among the eight in 11 (words only: 6) |

The evaluator read every answer of round 3. Each statement is in the passage that it names.

**How often a member would have seen a fallback.** 1 of 175 searches in rounds 2 and 3: 0 of 116 when only the search ran, and 1 of 59 in whole turns. The turn went on with the full text and gave an answer. The pace was slow; many members at once were not tested.

## Failures and open defects

| ID | Severity | Criterion | Observed, in general words | Rule | State |
|---|---|---|---|---|---|
| F-A3-52 | **major** | AC-001-13, AC-001-06 | A question with three parts gets only two parts and one false sentence: the rest is not in the documents. The short policy for the first part is at place 4 by words, is not found by meaning, and falls to place 19 of 30 after the reranking. So it is not among the eight passages. At A2 the same case passed. The LLM and the prompts are not the cause: there is one search text and one ranking for all parts | AC-001-13; `plan/05`, section 4: a failed single run blocks the milestone until it has a cause and a recorded change, and passes again | fixed at `899f97c`: places 7 and 8 go to the full text; 5 of 5 |
| F-A2-52 | minor | - | One usual question about the length of a booking still gets the fixed sentence: the policy is at place 12, because it does not name the instrument. The other checks are much better (11 of 15, before 6) | - | open |
| F-A3-54 | minor: the application is right | AC-026-07 | If the two places for the full text are also used without the reranking (mode `hybrid`, or after a failed reranking), all builder tests still pass | C-14, step 5; exit gate, planted faults | fixed at `ac88d48` (tests only): the coordinator planted the fault again, and two builder tests fail |
| F-A3-53 | minor: the application is right | - | If the provider of the file of another build is not compared, all builder tests still pass | C-13; exit gate, planted faults | fixed: the builder tests find it |
| F-A3-51 | minor | AC-026-05 | Constant 60 and ranks from 1 were not fixed by a builder test | C-14 | fixed: both faults are found |

For A4: `plan` alone does not replace the rule of F-A3-52. In a test with hand-written searches, the policy was first in its own search and at place 17 after the reranking with the whole question, and all five compared rules lost it. The table of the rules is in the archive of round 2 (`choice/`).

Earlier open points were not checked again: F-M0-06 and F-M3-07 (M8).

## Raw results

| Item | Value |
|---|---|
| Commit of the evaluation repository | `784cf8a` |
| Archive, round 3 | `results/a3-hybrid-retrieval/batch-03.tar.gz`, SHA-256 `83fe8ca436308a783c412c72b6f03daeb64f34e239a1d4eff2460dc1702d3344` |
| Archive, round 2 | `results/a3-hybrid-retrieval/batch-02.tar.gz`, SHA-256 `86fa96fd8c854b5a0984270f21fb9d6ea03e872fd6748248fa56110bc00d8379` |
| Archive, round 1 | `results/a3-hybrid-retrieval/batch-01.tar.gz`, SHA-256 `a6a6b6c98bea250ffa2f91ecfac51d8a4e85babf00dac9d35fbba4e1761590bb` |
| Part 1 | `report.md`, `models/` |

## Not checked

- Commits after `a0e873f`, by the evaluator. They add one builder test and texts; the builder ran `check.py` and meta on a clean clone (2052 + 366 + 2 passed), and the coordinator planted F-A3-54 again. The 100 questions live with the new rule (only from saved rankings). Many members at the same time.
- Answers to the long documents, except questions without an answer: A4. The held-out questions: M10.
- Windows, macOS, other browsers than Chrome.
- The planted faults of earlier milestones, and 19 faults of round 1 in files that did not change.

## Verdicts

| Role | Verdict | Date | Source |
|---|---|---|---|
| Reviewer | FAIL at `3fb9319`, PASS at `ba1db57`, `01e0fdf` and `a0e873f` | 2026-12-29 | `verify/review-a3-hybrid-retrieval.md` |
| External evaluator, round 1 | PASS of the deterministic part | 2026-12-29 | This file |
| External evaluator, round 2 | **FAIL**, F-A3-52 | 2026-12-29 | This file |
| External evaluator, round 3 | **PASS**, two open minor findings; the milestone can close when F-A3-54 is fixed | 2026-12-29 | This file |
| User, search models | approved | 2026-12-29 | `docs/contract.md`, C-14 |
