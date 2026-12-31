# Results of M1b: Model trial

## Identity

| Item | Value |
|---|---|
| Branch | `m1b-model-trial` |
| Commit checked | `ce2a224ceae314a859758e2d1085838ff8afb563` |
| Release hash (M10 only) | not applicable |
| Date and time (UTC) | 2026-12-28 02:49 (trial) to 2026-12-28 03:36 |
| Environment | Ubuntu 24.04.5 LTS, Python 3.13.18, SQLite 3.55.0, Google Chrome for Testing 159.0.8154.112 |
| Batch | 1 of 1 |

The commit contains the tags `m0-accepted`, `a1-accepted`, `m1a-accepted`, `m2-accepted` and `m3-accepted`. The trial ran on `423ea5c`. Both prompts have the same SHA-256 there and here, and `src/borrowbay/llm` did not change, so the live results count for this commit.

## Builder tests

Source: `builder-check.txt`, run by the evaluator on a clean clone of the commit.

| Command | Exit code | Passed | Failed | Skipped |
|---|---|---|---|---|
| `scripts/check.py`, without a browser | `0` | `1053` | `0` | `0` |
| `scripts/check.py`, browser | `0` | `22` | `0` | `0` |
| `pytest tests/meta` | `0` | `2` | `0` | `0` |

## Results of the evaluator

| Criterion | Class | Result | Live runs |
|---|---|---|---|
| ENB-12 | TASK | pass: the user approved on 2026-12-28, after the evaluation | 18 of 18 trial cases, each 5 of 5 |

| Count | Pass | Fail | Not run |
|---|---|---|---|
| Closing in this milestone | 1 | 0 | 0 |
| Earlier milestones, checked again | 9 | 0 | 0 |

Checked again: ENB-01, ENB-02, ENB-03, ENB-05, ENB-06, ENB-07, ENB-10, ENB-14 and NFR-02, each as far as it is due.

The evaluator's suite for the application: 625 tests, 625 passed, 0 failed, 0 skipped; 63 are new since M3. 17 tests of behaviour that only M0 had were left out. The tests of the evaluator's own runner and trial commands: 1704 passed.

The default pair was checked with 16 forms of the host, 3 states of the key, 5 of the model and 5 of the provider, from the environment, from `.env` and as arguments: 3600 combinations, all as the rule says. `.env.example` starts with only a key added, equals the defaults, and works for another host as its comment says.

| Other check | Result |
|---|---|
| Planted faults: found by the builder tests / by the evaluator / planted | 21 / 21 / 21, missed rules: none. One more planned fault changed nothing that can be seen, so it was replaced |
| Provider error bodies | Both are byte-identical to the saved real replies; no key, no user ID. In the running program: one request, the right error, nothing of the body in the console, the request log or the reply |
| Isolation check | 0 leaks |
| Prompt check | 0 errors |
| Checks of the library (A1) | 0 errors |
| Writes without Confirm; data of the other member | 0; 0 |

| Exit gate, point under "In addition" | Result | Evidence |
|---|---|---|
| The chosen model passed every trial case five of five and gave no invalid reply | pass | 110 of 110 runs, 20 of 20 schema replies, 30 answers read (15 for each model) |
| Each trial point of OpenRouter has an answer | pass | Trial report. A wrong key could not be tried, because the proxy of the environment replaces it |
| The licence and the published weights were read at the source | pass, with a limit | MIT licence file and model page of the maker, as stored copies of 2026-12-15 and 2026-12-27. The revision of the weights was not read |
| The user approved model, provider, licence and data policy | pass | `verify/STATE.md`, 2026-12-28 |

## Live runs

| Item | Value |
|---|---|
| Model, as requested and as served | `deepseek/deepseek-v4.1-flash-1214`, the same in the reply; `deepseek/deepseek-v4.1-flash-20261214` in the lookup of the call |
| Embedding model, reranking model, from A3 | not applicable |
| Provider | `primeintellect` |
| LLM calls, repeats after a provider error (each one with its cause) | Trial: 150 for each of the two models, 0 repeats. Live check of this commit: 7 calls, 0 repeats |
| LLM failures, schedule failures (P-60) | 0, 0 |
| Cost | Whole trial and live check: 0.0219 USD of the limit of 3 USD. Live check alone: 0.0003 USD |
| Time of a call: median, 95th percentile | 0.45 s, 0.59 s (110 trial runs) |

Live check: the application was started with only a key and a port. Five development messages went through its HTTP interface to the hosted model with the default pair: 5 of 5 replies as expected (availability with an indirect name, a reservation with typing errors, a cancellation, two rule answers with the right source). No action was confirmed.

The other candidate, `qwen/qwen4-35b-a3b` at `primeintellect/fp8`, also passed 18 of 18. The difference between the two is small and comes from one run.

## Question set, A2 to A4 and M10

Not applicable at M1b.

## Failures and open defects

None found by the evaluator in this milestone. Earlier open points were not checked again: F-M0-06 and F-M3-07 (M8), F1 of A1 (A2).

## Raw results

| Item | Value |
|---|---|
| Commit of the evaluation repository | `12c9b95` |
| Archive | `results/m1b-model-trial/batch-01.tar.gz` |
| SHA-256 | `d24b16112187cec7a354de3112a83d16b00654b27525f5e30cbd1dd7a6ce3b48` |

## Not checked

- The quantization of the endpoint: the provider does not state it.
- How long the provider keeps prompts: its terms name no period. OpenRouter lists the endpoint as zero retention.
- The privacy settings of the OpenRouter account.
- Harder cases than the 18 of the trial, with the real model: they follow from M4 on.
- Planted faults of M2 and M3: not repeated, because only `settings.py` changed in `src/` since the trial commit and the prompts since M3.

## Verdicts

| Role | Verdict | Date | Source |
|---|---|---|---|
| Reviewer | PASS, 2 minor points of wording, fixed after it | 2026-12-28 | `verify/review-m1b-model-trial.md` |
| External evaluator | PASS for all that can be tested; the approval came after it | 2026-12-28 | This file |
| User, only at M0, M1b, M6, A3, A4 and M10 | Approved model, provider, licence and data policy | 2026-12-28 | `verify/STATE.md` |
