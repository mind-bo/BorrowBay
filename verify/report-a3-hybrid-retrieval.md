# Builder report: A3, hybrid retrieval

The second round is at the end. The part before it describes the first round, with corrections where the second round changed a statement.

Commit of the first round: 488c23f    check.py: exit 0, 2387 passed (2021 without a browser, 366 in the browser), 0 skipped

Run on a clean clone: `uv sync --locked`, `uv run python scripts/check.py --browser-channel chrome` (exit 0). At the same time on a second clean clone: `uv run pytest tests/meta --browser-channel chrome` (exit 0, 2 passed). No live call was made, so no real embedding or reranking model has answered this code yet.

Files: C = `integration/test_search_clients.py`, V = `integration/test_vectors.py`, H = `integration/test_hybrid_search.py`, T = `api/test_hybrid_turns.py`, B = `integration/test_build_vectors_command.py`, S = `unit/test_settings.py`.

| Criterion or task | Test (file::name) | What the test compares | Commit where it failed first |
|---|---|---|---|
| AC-026-05 | H `::test_score_is_the_sum_over_the_lists`, `::test_two_lists_are_combined`, `::test_combined_list_has_at_most_thirty`; V `::test_equal_vectors_are_…`; T `::test_answer_comes_from_a_passage_in_other_words` | Hand-made lists, exact sums, equal scores by ID, 30 at most; a whole turn that finds a passage in other words | 588fb76, ef3cbb9, f0449a9 |
| AC-026-06 | H `::test_without_embedding_…`, `::test_without_a_usable_vector_…`; C, all failures; T `::test_answer_without_embedding` | Error, error in a 200, slow and incomplete reply: full text, an answer, one console line `no_vectors` | 588fb76, aaaacc6, f0449a9 |
| AC-026-07 | H `::test_without_reranking_…`; T `::test_answer_without_reranking` | The same faults: the first eight of the combined order, `no_reranking` | 588fb76, f0449a9 |
| AC-026-08 | V, part "Vectors that cannot be used"; H `::test_console_gives_…`, `::test_console_line_of_the_start` | Other text, model or dimension, NaN, zero, 18 kinds of unreadable file: not used, the number in the console | ef3cbb9, 588fb76 |
| AC-026-10 | C `::test_request_has_the_texts_and_nothing_else`; T `::test_only_search_texts_question_and_approved_passages_leave` | Whole bodies of both requests; no earlier message, member, booking, note, old version or key | aaaacc6, f0449a9 |
| ENB-15 | V, B, S | One vector for each passage, only changed texts asked for, at most 32 in a request, old file after each failure, defaults as pairs | ef3cbb9, f0449a9, aaaacc6 |

AC-026-09 is for the evaluator.

## Figures

Product library with invented random vectors: 1,812 passages (the brief says 1,816).

| Item | Value |
|---|---|
| Start with index and vectors present, without the import of the packages | 0.21 s |
| First start, with the build of the index | 0.17 s |
| One vector search | median 0.4 ms, highest of 200: 2.0 ms |
| Size of `vectors.npz` | 3.8 MB |

A test also compares one search over 1,816 vectors with 10 ms.

## Removals

73, one at a time, each on an own clone, with a control that passed. 69 were noticed at once. For the constant 60, equal scores of the reranking and the length of a stored vector I added a test (298eb7d). The removal of the exact sums had no effect as I first wrote it. Written correctly, it was not noticed either, until 488c23f.

**Correction:** the tests noticed the constant 0 only, not 10, 50, 59 or 61, and not sums of floats in the combination. The second round closes both.

| Protection | File |
|---|---|
| Hash, model, dimension, provider, NaN, zero, no pickle, type and shape, damaged file | V |
| Atomic file, clean-up of a killed build, no second request, 32 in one request, number of vectors | V |
| Order: exact sums, equal scores in each step, IDs, constant 60 | V, H |
| 30 vectors, 30 candidates, 8 sent; no candidate, no request | V, H |
| Complete reply: count, index and its type, number and its type, finite, dimension, zero, order of the reply | C |
| Deadline, own time limit, status, error in a 200, no key, no model | C |
| Key, bodies and frames of an error; quiet HTTP package; provider pinned, data policy | C, `test_llm_client.py` |
| What leaves: `question` and indexed text to the reranking | H, T |
| Each fallback: caught, console line, name, full text in the mode `vector` | H |
| Limit of the turn over the search; a late turn does not compose; the right model for the vectors | T |
| Command: model, each error, interruption | B |
| Settings: provider and model as a pair, host, time limit, suffixes | S |

Files changed outside the expected list:

- `src/borrowbay/hosted_service.py` (new): the one careful request that the LLM client and the search clients share. `llm/openrouter.py` uses it, and `LlmFailureKind` is now a name for its `FailureKind`. The tests of the LLM client did not change.
- `documents/files.py` (new): the complete file that gets its name at the end, shared by the index and the vectors.
- `documents/build_vectors.py` (new): the build of the file.
- `turns/messages.py`: the limit of 90 seconds now covers the search too, and a turn that is late after the search does not ask the LLM again.
- `.gitignore`: files of a killed `build-vectors`.

Contract gaps found, with my choice:

- **Another provider, same model.** The file names one provider. So `build-vectors` makes all vectors again if the provider changed. The application compares the model only, as C-13 says.
- **Console at the start:** "Vectors: 1810 of 1812 passages have one, 3 stored vectors are not used". A file that cannot be read has 0 stored vectors.
- **Vector of zeros** in a reply counts as an incomplete reply, because it has no direction.
- **A provider without a model** stops the start if a key is set, and names the provider setting. A key without a model of the search is permitted.
- **Equal vectors** get one score, computed one time. The question is not rounded; only the stored vectors are float16.
- **Mode `keyword`** takes one search text only.
- **Two builds at the same time:** one of them can fail with a sentence. The file is complete in each case.

The default models and the file `vectors.npz` came after this round: see "After the choice of the models".

Not done or not sure: the services themselves. The replies of the fake service follow section 3 of the brief.

Evaluation content seen: no

## Second round

Commit: a2d4603 (the commit after it adds only this part). On a clean clone: `check.py` exit 0, 2392 passed (2026 without a browser, 366 in the browser), 0 skipped; on a second one `tests/meta` exit 0, 2 passed.

| Finding | What happens now | Test |
|---|---|---|
| F-A3-01 | Pairs of ranks that separate 60 from 59 and 61, and an equal sum that differs as floats | H `::test_constant_of_the_sum_is_60`, `::test_equal_sums_are_equal_in_each_order_of_the_lists` |
| F-A3-02 | If another build ended first with vectors for the same texts, model and provider, the command succeeds. If they are for other texts, it fails and says "This command built no vectors and changed no file". The later clean-up can still remove the unfinished file of the other build | V `::test_other_build_of_the_same_vectors_is_enough`, `::test_other_build_of_other_vectors_is_an_error` |
| F-A3-03 | The fastest of 100 searches counts | V `::test_one_search_is_fast` |
| F-A3-04 | Unused vectors alone give a warning | H `::test_unused_vectors_alone_give_a_warning` |
| Question in full precision | The order is that of the cosine with the question as it came. Equal stored vectors share one score. One search still takes 0.4 ms (highest of 200: 0.9 ms) | V `::test_order_is_that_of_the_cosine_with_the_exact_question` |

**Removals:** 17, one at a time, with a control that passed. They include the constants 0, 10, 50, 58, 59, 61, 62 and 100, a rank from 0, and sums of floats. The sums of floats were noticed only after I corrected the test in a2d4603; the others were noticed at once.

**F-A3-05:** after a failed write, the command succeeds only if the file of the other build also has a usable vector for each text. Test: V `::test_wrong_vector_that_cannot_be_replaced_is_an_error`, which failed before the fix.

## After the choice of the models

Tests first: 78c82ee. Code: 5e5fd98. No live call.

- **Defaults:** `qwen/qwen3-embedding-8b` at `primeintellect/bf16` and `nvidia/nemotron-3.5-rerank-8b` at `deepinfra/fp16`, only as pairs and only for openrouter.ai. `.env.example` and the README have the same values.
- **Vectors of the product:** `tests/unit/test_library_of_the_product.py::test_each_passage_has_a_vector_of_the_default_model` fails if a passage has no usable vector, a vector is left over or the provider is another one. The message names `build-vectors`.
- **F-A3-06:** after a 429, `build-vectors` sends the same request again, at most three tries in all. It waits as long as `Retry-After` says in seconds, at most 60; without a usable number it waits 5 and then 20 seconds. Each other failure stops at once. A turn never repeats a call. After three 429 the work of that run is still lost, because the file is written at the end.

**Removals:** 8, one at a time, with a control that passed; all noticed: no waits in the command, waits in a turn, each failure repeated, no highest wait, header not used, a short and a long document changed, another default provider.

Commit bb42441 on a clean clone (the commit after it adds only this line): `check.py` exit 0, 2407 passed (2041 without a browser, 366 in the browser), 0 skipped; `tests/meta` exit 0, 2 passed.

## After the live check

Tests first: a128b1a. Code: 6c93b2e. No live call.

- **F-A3-52, C-14 step 5:** after a successful reranking, places 7 and 8 go to the two best passages of the full text that are not among the first six. Tests: H `::test_places_7_and_8_are_for_the_full_text`, `::test_places_for_the_full_text_stay_without_vectors`, `::test_thirty_candidates_and_eight_sent`. The rule chooses among the 30 candidates: a passage of the full text that step 4 left out has no score of the reranking and does not come back.
- **F-A3-53:** V `::test_other_build_at_another_provider_is_an_error`. The code was correct already; only the test was missing.

**Removals:** 5, one at a time, with a control that passed; all noticed: one place, three places, the order of the reranker for the two places, the first list only, provider not compared.

Commit 899f97c on a clean clone (the commit after it adds only this line): `check.py` exit 0, 2416 passed (2050 without a browser, 366 in the browser), 0 skipped; `tests/meta` exit 0, 2 passed.

**F-A3-54:** H `::test_no_place_is_for_the_full_text_without_reranking` covers the mode `hybrid` and the fallback `no_reranking`. Both cases failed when I applied the rule of the two places without a reranking too. The code did not change.
