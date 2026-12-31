# Builder report: A4, reasoned answers

Commit: cd16e57 (the commit after it adds only this line)    check.py: exit 0, 2546 passed (2177 without a browser, 369 in the browser), 0 skipped    tests/meta: exit 0, 2 passed

Run on a clean clone: `uv sync --locked`, `uv run python scripts/check.py --browser-channel chrome`. At the same time on a second clean clone: `uv run pytest tests/meta --browser-channel chrome`. No live call was made, so no real model has answered `plan` or `verify` through this code yet.

T = `tests/api/test_checked_answers.py`, L = `tests/api/test_turn_limits.py`, H = `tests/api/test_hosted_model_turns.py`, C = `tests/integration/test_llm_client.py`, P = `tests/unit/test_reply_parsing.py`, S = `tests/unit/test_settings.py`, B = `tests/browser/test_checked_answers.py`

| Criterion or task | Test (file::name) | What the test compares | Commit where it failed first |
|---|---|---|---|
| AC-027-01 | T `::test_each_planned_search_is_made`, `::test_search_that_is_there_twice_counts_once`, `::test_without_a_plan_there_is_one_search_and_no_error`; P `::test_plan_gives_its_searches`, `::test_other_plan_is_invalid`; H `::test_plan_that_times_out_leaves_time_for_the_answer` | The exact texts of each search; after a failed plan the text of A3, one console line `no_plan`, and an answer | aa3bd68, 8f77838 |
| AC-027-05 | T `::test_only_supported_statements_and_their_sources_are_shown`, `::test_removed_text_is_in_no_output`; B `::test_answers_have_the_markup_of_the_approved_screen` | Whole reply and log entry for each case of the statements; the page has the markup of screen 05b | 8f77838 |
| AC-027-06 | T, the same test with no supported statement; `::test_answer_that_was_not_found_is_not_checked` | The fixed sentence, no citation, no `verify` after `not_found` | 8f77838 |
| AC-027-07 | T `::test_failed_check_shows_an_error_and_retry_is_a_new_turn`; P `::test_other_result_of_the_check_is_invalid`; B `::test_failed_check_shows_an_error_and_no_part_of_the_answer` | Error, no unchecked text in reply, log, console and session; Retry makes four new calls; the same rows | aa3bd68, 8f77838 |
| AC-027-09, NFR-14 | L `::test_four_calls_together_have_90_seconds`, `::test_slow_new_call_ends_with_the_turn`, `::test_plan_that_ends_at_the_limit_starts_no_search`; T `::test_late_result_changes_nothing_and_asks_nothing_more`, `::test_cancelled_turn_leaves_nothing` | Number of calls, the error, and the unchanged session | 8f77838 |
| AC-027-10 | B `::test_answers_have_the_markup_of_the_approved_screen` | Open source with title, section, version and passage. The page did this since A2 | none |
| What leaves | C `::test_plan_sends_the_question_and_the_instruments_only`, `::test_verify_sends_each_statement_with_the_passages_that_it_names`; H `::test_turns_of_leo_send_only_the_permitted_fields` | Whole bodies | aa3bd68, 8f77838 |
| Settings | S `::test_defaults`, `::test_settings_of_an_answer`; C `::test_pinned_provider_and_reasoning_are_sent`, `::test_reasoning_text_of_the_model_is_ignored` | Values, limits, and which call uses which setting | aa3bd68 |
| `ANSWER_STEPS=compose` | T `::test_steps_of_a3`; `tests/api/test_hybrid_turns.py` runs in this mode | Calls, searches and answer of A3 | 8f77838 |
| Prompts | `tests/unit/test_prompts.py`, now for four prompts | Fields, examples through the client and the parsers' types, no lab data | aa3bd68 |

All tests of earlier milestones, except the ones of `test_hybrid_turns.py`, now run with the default `full`. If a test gives no result for the two new calls, the scripted model says that `plan` is not available and supports each statement.

## Removals

29, one at a time, on an own clone, with a control that passed. All were noticed: result of the check ignored; `verify` never called, called in the mode `compose`, and called after `not_found`; `plan` in the mode `compose`; a search made twice; a late turn asks more, also after a failed plan; a failed plan hides the end of the 90 seconds (see the correction in "Repair after the review"); no limit over a wait; no console line; `ANSWER_STEPS` not passed on; number, index and order of the results; loose types; nothing left; each last sentence; sources of removed statements; four searches, a search of 201 characters, empty or not trimmed; all passages to `verify`; reasoning also for `propose` and in the mode `compose`; own token limit; first search only in the mode `keyword`.

A late failed plan was a real fault of my first version: the turn still made its search. The code came before that test (82e9942), which fails without the fix.

## Files changed outside the expected list

- `documents/retrieval.py`: the mode `keyword` joins several searches to one text. It refused them before, so with the default `full` each question with several planned searches would fail there.
- `tests/support/screen.py`: the comparison with a screen ignores a second, inner span around an ID in brackets. Screen 05b has it, the page does not, and it changes nothing that a member sees.

## Contract gaps found, with my choice

- **Mode `compose` and the two answer settings.** The brief says that `ANSWER_REASONING` and `ANSWER_MAX_TOKENS` are for `compose`, and that the mode sends exactly the requests of A3. I kept A3: in this mode `compose` uses `LLM_REASONING` and `LLM_MAX_TOKENS`. C-15 says so now.
- **Log code if no statement is left:** `not_found: no statement was confirmed`. A removed statement is not in the log, also not as a number.
- **More than three texts** make the plan invalid, also if some are equal. Equal texts are compared after trimming, with their letter case.
- **Planned texts are searched as they are.** The name of the instrument is added only to the one text without a plan.
- **A remaining statement equal to the fixed sentence** was shown with its source if `verify` supported it. C-15 has a rule for it now: see "Second round".

The selection of the eight passages did not change in this round.

Not done or not sure: the default of `ANSWER_REASONING` stays `none` until the report of the evaluator.

Evaluation content seen: no

## Second round

Tests first: f4e709d. Code: 37485a0. No live call.

| Change | Test (Y = `tests/integration/test_hybrid_search.py`, Z = `tests/api/test_hybrid_turns.py`) |
|---|---|
| C-14, step 5: with several searches, each has its own combined list and its own reranking with its text, all at the same time; the passages are taken in turn; no places for the full text | Y `::test_each_search_has_its_own_reranking`, `::test_passages_of_several_searches_are_taken_in_turn`, `::test_several_searches_have_at_most_thirty_candidates`; Z `::test_each_planned_search_has_its_own_reranking`, `::test_one_planned_search_is_reranked_with_the_question` |
| Only the search whose reranking failed or is late keeps its combined order; one fallback | Y `::test_only_a_search_without_reranking_keeps_its_combined_order`; Z `::test_late_rerankings_take_the_time_of_one` |
| A cancelled turn ends all three requests | Z `::test_cancelled_turn_ends_each_call` |
| C-15: a rest equal to the fixed sentence | T `::test_rest_that_is_the_fixed_sentence_has_no_source` |
| Examples of `plan.md` and `verify.md` | `tests/unit/test_prompts.py` already covered both files in the first round; the results of their examples are new |

My choices, where C-14 says nothing:

- The modes `fulltext`, `vector` and `hybrid` take the passages of several searches in turn too. So `hybrid` gives the same order as `hybrid_rerank` without a reranking.
- `rerank_score` is the score of the search that gave the passage first. It is empty if that reranking failed.
- A search without a passage makes no request for a reranking, and this is no fallback.

**Removals:** 13, one at a time, with a control that passed; all noticed: `question` for each search, the text of a single search in place of `question`, one reranking after the other, places for the full text with several searches, one failure drops all, a fallback for each failure, lists not in turn, score of another search, a short list ends all, more than 30, a request without a passage, one list for all searches, the rest not compared.

Commit 593bfe0 on a clean clone (the commit after it adds only this line): `check.py` exit 0, 2565 passed (2196 without a browser, 369 in the browser), 0 skipped; `tests/meta` exit 0, 2 passed.

## Repair after the review

Tests first: cf62cbf, 1f28949. Code: 9651320, 239b98b. No live call.

- **F-A4-51:** the four calls of the client are plain functions that end before the request starts, so no frame of a failure or a cancel has a question, a passage or an answer. A turn that is cancelled also leaves without its inner frames, which had the unchecked answer. Tests: C `::test_failure_of_each_call_has_its_kind_and_one_request`, `::test_cancelled_call_stays_cancelled`, each for all four calls; T `::test_cancelled_turn_leaves_nothing`.
- **F-A4-54 and F-A4-02:** the check of the time was only after a failed plan. It is now in one place (`_require_time`), after each step: a turn without time starts no search and prints no `no_plan`. Test: L `::test_plan_that_ends_at_the_limit_starts_no_search`, for a good and a failed plan.

**Correction:** the first round says that a test noticed the removal of the time check after a failed plan. At 5f2fd03 this was no longer true, as the reviewer found: the turn ended as a timeout without this check too, and no test looked at the search or the console line.

**Removals:** 2, with a control that passed, both noticed: the check of the time, and `verify` as a function that stays in the traceback.

Commit 5d2e647 on a clean clone (the commit after it adds only this line): `check.py` exit 0, 2575 passed (2206 without a browser, 369 in the browser), 0 skipped; `tests/meta` exit 0, 2 passed.

**F-A4-58:** the first repair tested the check of the time after `plan` only. Now L `::test_search_that_ends_at_the_limit_starts_no_compose` and `::test_compose_that_ends_at_the_limit_starts_no_check` cover the other two steps (8fa2d12). Each failed when I removed the check after its step only; a control passed. The code did not change.

Commit 513dca4 on a clean clone (the commit after it adds only this line): `check.py` exit 0, 2577 passed (2208 without a browser, 369 in the browser), 0 skipped; `tests/meta` exit 0, 2 passed.
