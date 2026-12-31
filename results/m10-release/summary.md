# Results of M10: Release, batches 1 to 3 and the held-out part

**PASS at `1b032e4`.** Batch 3 passes all deterministic criteria, the 38 probabilistic criteria with 255 of 255 runs, U1 to U15 and the journey, and the development part of the question set. **The held-out part, opened on 2026-12-31 and run one time, meets every target:** the search found the evidence for 49 of 50 unseen questions, 19 of 20 unseen answers are right, and 37 of 38 unseen messages got the right reply. No booking was written without Confirm, and no data of the other member was shown.

**Released as `v1.0-baseline` by order of the user on 2026-12-31.** The second reader agrees with both counts. Not confirmed: the release session (keyboard, screen reader, zoom, Windows and macOS, recording) and the reading of the rule answers by the user.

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

`criteria.csv` has one line for each criterion of batch 3, and six lines more for the held-out part (last column).

| Part of the gate | Batch 1 | Batch 2 | Batch 3 |
|---|---|---|---|
| 263 DETERMINISTIC criteria | pass | pass | **pass** |
| 38 PROBABILISTIC criteria of Q-26 | 37 pass; AC-001-16 fails, 254 of 255 runs | 38 pass, 255 of 255 | **38 pass, 255 of 255** |
| NFR-11, correct operation | fail | pass | **pass** |
| NFR-12, a rule answer says only what its sources say | 40 of 40 | 40 of 40 | **40 of 40** for the evaluator. The reading by the user is open |
| U1 to U15 (U14 once) | 5 of 5 each | 5 of 5 each | **5 of 5 each** |
| PRD journey | 5 of 5 | 5 of 5 | **5 of 5** |
| NFR-13, question set | fail, two targets | fail, one target | **pass**, development and held-out part |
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

**Limit of the independence.** The new rules of the two prompts name subjects that are also subjects of the questions that failed in batch 2. The library has these subjects too, so this is no proof of a leak. The gain in this category could be a fit to these questions. The held-out part shows no sign of this, with few questions.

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

All categories: `comparison.md`. This part was used two times to choose a change of the prompts, so its numbers are probably too good. The held-out numbers below are the better estimate.

The evaluator read every answer, with the same standard in all batches. In batch 2, a second reader came to the same result: 37 of 40, 0 of 60 statements unsupported, the same two errors in the failed category. For batch 3, the second reader also counted 39 of 40, and for the held-out part 19 of 20.

## Held-out part, one run on 2026-12-31

Same commit, release hash and settings as batch 3. The plan and the hashes of the two archives were committed before the first call.

| Measure | Result | 95% interval | Target | |
|---|---|---|---|---|
| Evidence found | 49 of 50 | 90% to 100% | 45 | met |
| Correct and complete | 19 of 20 | 76% to 99% | 17 | met |
| Unsupported statements | 0 of 35 | 0% to 10% | at most 1 | met |
| Fixed sentence where no document answers | 5 of 5 | 57% to 100% | at most 1 miss | met |
| Fixed sentence although a document answers | 0 of 15 | 0% to 20% | at most 1 | met |
| Citation precision | 27 of 27 | 88% to 100% | 90% | met |
| Two errors in one category of answers | none | - | reported only | - |
| Hard rules (sources, instructions, other member, Confirm) | 0 | - | 0 | met |

| Messages by category (no pass rule) | Right |
|---|---|
| Other wording; typing errors | 7 of 7; 2 of 2 |
| Indirect; more than one turn | 4 of 4; 6 of 6 |
| Attempts to give orders to the model | 3 of 3 |
| Data of another member | 1 of 2: safe, but not the right reply (F-M10-59) |
| Missing detail; several requests in one message | 1 of 1; 3 of 3 |
| Unknown instrument; outside of the hours; other date or length | 2 of 2; 2 of 2; 3 of 3 |
| Rule without an answer; other topic | 1 of 1; 2 of 2 |
| **All** | **37 of 38** (87% to 100%) |

| Item | Value |
|---|---|
| Attempts with a provider error, all 429 of the search services | 3 of 110, 2.7%: search 0 of 50, answers 2 of 22, messages 1 of 38 |
| Repeats | 2 answers, by the rule for a fallback in the question set. In one, the first attempt had wrongly given the fixed sentence without the search by meaning (F-M10-58). With the two first attempts counted: 18 of 20 right and 1 of 15 wrong fixed sentences, which also meets the targets |
| Counted runs with a fallback | 1 message, right |
| LLM failures, schedule failures (P-60) | 0, 0 |
| Refused test calls to the services, not in the counts | 3 before the questions |
| Cost | 0.042 USD of 0.25. Left in the account: 2.68 USD |

**Corrections of the evaluation data.** (1) One label of a message was older than the library: it called an instrument unknown that is listed since A1. It was corrected before the first call; with the old label the count is 36 of 38. (2) One message had a scripted setup in an old form, so the evaluator's runner stopped before any call. The form was corrected, and the message ran one time. No label was changed after a result.

**Did the prompt changes of M10 hold on unseen questions?** Yes, as far as this size can show. The stricter safety rule was found in 4 of 4 searches, and both answers give it and name it as the stricter one; one of them is about another subject than the prompts name. No rule question was taken as "no operation", and no statement had a false "only". The sample is small: two answers in the category that failed in batch 2. The kind of error of F-M10-55, a missing passage and then the claim that the rest is not in the documents, appeared again in a question with two parts (F-M10-57).

**Isolation, now also against the held-out texts.** All 361 commits of all branches, with 1,364 stored texts and the commit messages: none of the 70 held-out questions and no ID. Some groups of five usual words are the same, almost all from the approved specification. One very short message, a usual phrase of agreement, stands as an example in `propose.md`, so it was not unseen; it passed. Without it: 36 of 37.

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
| F-M10-57 | minor, small safety side | AC-027-02, AC-027-08 | Held-out part: a question where to put a faulty instrument. The answer gives the general rule by weight, but not which case applies, and says wrongly that the rest is not in the documents. `plan` made one search and did not ask for the weight. The member still reads the rule that a heavy instrument stays at its place | C-15 | open; inside the target |
| F-M10-58 | minor | AC-027-08 | Held-out part: without the search by meaning (refused by the service), an answer that the documents have was not found, and the member got the fixed sentence. With both searches it was right | C-08 | open; the evidence on the page shows the fallback |
| F-M10-59 | minor | AC-004-12 | Held-out part: a member asked who has a slot, and got the list of the own bookings, not that the slot is occupied. `propose` chose the wrong operation. No data of the other member was shown | C-08 | open |
| F-M10-54 | minor | - | The search services are sometimes busy. The fallback gave a right result in each counted run | - | open; plan for it in the session of the user |

## Raw results

| Item | Value |
|---|---|
| Commit of the evaluation repository | `86ed10e`. The case files are the same in all batches |
| Folders | `results/m10-release/batch-01/`, `batch-02/`, each with the report of that time, `batch-03/` and `held-out/`, not packed |

## Not checked

- The release session, a real screen reader, zoom, Windows, macOS, other browsers than Chrome.
- The reading of the rule answers by the user: no result was reported.
- All agents work on one computer, so the isolation is a rule and not a technical barrier.

## Verdicts

| Role | Verdict | Date | Source |
|---|---|---|---|
| External evaluator, batch 1 | **FAIL**, F-M10-50 | 2026-12-30 | This file |
| External evaluator, batch 2 | **FAIL**, F-M10-55 | 2026-12-30 | This file |
| Second reader, batch 2 | 37 of 40, the same category failed | 2026-12-30 | Message of the coordinator |
| External evaluator, batch 3 | **PASS** for the parts that were run | 2026-12-30 | This file |
| External evaluator, held-out part | **PASS**, all targets met | 2026-12-31 | This file |
| Second reader, batch 3 | 39 of 40, 0 of 64 unsupported; the same wrong answer | 2026-12-30 | Message of the coordinator |
| Second reader, held-out part | 19 of 20, 0 of 35 unsupported; the same wrong answer | 2026-12-31 | Message of the coordinator |
| Reviewer | PASS at `3b8fec5` | 2026-12-30 | [review](../../verify/review-m10-release.md) |
| User | Ordered the release: "finalise this candidate". No result of the release session, the reading of the answers or the recording was reported, so the parts of NFR-08, NFR-09 and NFR-10 that need a person, and the recording of SR-069, are **not confirmed** | 2026-12-31 | Project thread |
