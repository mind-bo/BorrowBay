# Builder report: A5, answer evidence

Commit: fc88b81 (the commit after it adds only this line)    check.py: exit 0, 2641 passed (2236 without a browser, 405 in the browser), 0 skipped    tests/meta: exit 0, 2 passed

Run on a clean clone: `uv sync --locked`, `uv run python scripts/check.py --browser-channel chrome`. At the same time on a second clean clone: `uv run pytest tests/meta --browser-channel chrome`. No live call was made.

E = `tests/api/test_answer_evidence.py`, B = `tests/browser/test_answer_evidence.py`

| Criterion or task | Test (file::name) | What the test compares | Commit where it failed first |
|---|---|---|---|
| AC-028-01 | B `::test_evidence_opens_and_closes` | Closed, open, closed with pointer, Enter and Space; `data-evidence`; the state in the accessibility tree; axe | 7d509e9 |
| AC-028-02 | E `::test_evidence_has_the_searches_the_passages_and_the_statements`, `::test_first_twelve_candidates_are_named_and_eight_were_sent`, `::test_evidence_names_the_mode_and_only_its_own_values`, `::test_time_of_each_step`; B `::test_each_value_has_its_place`, `::test_value_of_a_step_that_did_not_run_is_left_out` | The whole field `evidence`; `sent` against what `compose` got; every line on the page | 6100e58, 7d509e9 |
| AC-028-03 | E `::test_removed_statement_is_only_counted`, `::test_last_sentence_of_the_application_is_no_statement`; B `::test_evidence_of_a_real_answer`, `::test_result_of_the_check` | Statements with sources, the number, no removed text in the reply or on the page | 6100e58, 7d509e9 |
| AC-028-04, AC-026-06, -07 | E `::test_each_fallback_is_named`; B `::test_each_fallback_has_a_line_in_plain_words` | All eight combinations in the reply; the sentences of `SCREENS.md`, and no code on the page | 6100e58, 7d509e9 |
| AC-028-05 | E `::test_evidence_has_no_protected_content` | No old document, note, member, booking, key or passage text; the exact set of field names; nothing in the session or on the console | 6100e58 |
| AC-028-06 | E `::test_fixed_sentence_has_the_evidence`, `::test_search_without_a_passage_has_the_evidence`, `::test_no_other_reply_has_the_evidence`, `::test_retry_has_the_evidence_of_its_own_turn_only`; B `::test_only_rule_answers_have_the_control`, `::test_each_answer_keeps_its_own_evidence`, `::test_fixed_sentence_...` (two) | Each kind of fixed sentence; the other kinds of reply have none. The test for other replies passed before the code too | 6100e58, 7d509e9 |
| End of the conversation, log (BR-50) | B `::test_evidence_ends_with_the_conversation`; E `::test_request_log_is_the_one_of_a4` | Reload, switch and Reset; the same bytes of the log on the page side, the same fields and values in the API. The log test passed before the code too | 7d509e9 |
| Page | B `::test_evidence_has_the_markup_of_the_approved_screens`, `::test_open_evidence_fits_the_window`, `::test_words_in_the_evidence_are_characters`, `::test_open_evidence_is_not_read_aloud` | Elements, classes and labels of screens 15 and 15b; 320 and 1280 px, 100% and 200% text; text only | 7d509e9 |

ddc074f added a score of zero after the code; it failed when I removed that part.

## Removals

39, one at a time, on an own clone, with a control for each file that passed. In the end all were noticed.

- **Data (18):** more than 12; all marked as sent; all sent to `compose`; ranks exchanged; a source twice; removed statements shown; the number missing (two places); a statement shown with the fixed sentence; `no_plan` not named, or named in the mode `compose`; the fallbacks of the search not named; a planned text twice; no time for a failed plan; wrong unit; no time for `verify`; fixed mode; text of a passage.
- **Page (21):** open at first; no `data-evidence` after a change; live region; code in place of words; one fallback only; "Not sent" missing; section missing; words in the mode `vector`; meaning after `no_vectors`; score of zero left out; sentence on places in the mode `keyword` and with one search; "did not check" missing; wrong sentence after all were removed; no candidate; time of a step that did not run; label without statements; sources missing; HTML; place above the sources; none for the fixed sentence.

The score of zero was not noticed at first; its test came then. The first try for "fallbacks of the search not named" was not valid Python; the second one was, and a test noticed it.

## Files changed outside the expected list

- Earlier tests: `evidence` was `null` and is now any evidence there. Three tests that search a reply for forbidden words now compare `searches` with the message first, because a search without a plan is the message of the member (`test_rule_turns.py`, `test_library_questions.py`).
- `tests/support/screen.py`: the comparison with the screens before 15 leaves the evidence out, as `SCREENS.md` says.
- `Stopwatch` and `disclosures` moved to `tests/support/` and `tests/api/conftest.py`, because two files use them.
- `borrowbay.css` did not change in the first two rounds; see the third round.

## Contract gaps found, with my choice

- **A step that did not run** has `null` in `milliseconds`. A failed `plan` ran, so it has its time. The page leaves out a step without a time.
- **Order of `fallbacks`:** as in C-16: `no_vectors`, `no_reranking`, `no_plan`.
- **`mode`** is the setting, also after a fallback.
- **Mode `keyword`:** both ranks are `null`, because it has another order. It searches the planned texts as one text; `searches` names them one by one.
- **A rest equal to the fixed sentence** is not listed as a statement; only the removed ones are counted.
- **A source named twice** by one statement is there once.
- **Words that no screen has:** "No passage was found." and, for `ANSWER_STEPS=compose`, "BorrowBay did not check the statements."
- **`aria-live="off"`** on the content is not on the screens. Without it, the live region could read the evidence aloud.

## Open points

- After `no_plan`, `searches` has the message of the member. If the member writes a name or the ID of a note, the evidence shows these own words again.

Not done or not sure: none beyond the open points.

Evaluation content seen: no

## Second round

If only one of several searches had no ranking, the page now has the second sentence of `SCREENS.md`. This closes the open point on it. Test first: 9a75d14, B `::test_ranking_that_failed_for_one_search_only` (a score of zero counts as a score; without any score the first sentence stays). In the markup test of screen 15b, the candidates have no score now, as on that screen.

Commit 8cd5761 on a clean clone (the commit after it adds only this line): `check.py` exit 0, 2644 passed (2236 without a browser, 408 in the browser), 0 skipped; `tests/meta` exit 0, 2 passed.

The history was rewritten after these runs. The hashes above are the new ones of the same commits.

## Repair after the review

Tests first: 51eb264.

- **F-A5-60:** each source ID under a statement has its own span and stays whole if it fits in a line. A longer one still breaks (320 px with 200% text). Test: B `::test_source_of_a_statement_stays_whole`, every 4 px from 320 to 480 px. This needed one new rule in `src/borrowbay/web/borrowbay.css`, which `docs/ui-ux/borrowbay.css` does not have.
- **F-A5-61:** E `::test_planned_text_that_is_there_twice_is_named_once`. The code was right, so this test passed at once; it failed when I named the text twice in the evidence only.

**Removals:** 4, all noticed: the new rule, its largest width, the spans, and the text named twice.

Commit 40d5cf3 on a clean clone (the commit after it adds only this line): `check.py` exit 0, 2646 passed (2237 without a browser, 409 in the browser), 0 skipped; `tests/meta` exit 0, 2 passed.
