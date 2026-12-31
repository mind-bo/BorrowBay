# Builder report: A2, passages and index

The second round is at the end. The part before it describes the first round, with corrections where the second round changed a statement.

Commit: fa262fc (the commit after it adds only this file)    check.py: exit 0, 1866 passed (1547 without a browser, 319 in the browser), 0 skipped

Run on a clean clone: `uv sync --locked` (exit 0), `uv run python scripts/check.py --browser-channel chrome` (exit 0). At the same time on a second clean clone: `uv run pytest tests/meta --browser-channel chrome` (exit 0, 2 passed).

Files: L = `unit/test_library.py`, P = `unit/test_library_of_the_product.py`, I = `integration/test_library_index.py`, S = `integration/test_library_search.py`, Q = `api/test_library_questions.py`, BR = `browser/test_rule_answers.py`.

| Criterion or task | Test (file::name) | What the test compares | Commit where it failed first |
|---|---|---|---|
| AC-001-14 | Q `::test_model_gets_the_eight_best_passages`; S `::test_only_the_first_eight_are_sent` | ID, type, title, section, scope, date and text of exactly the first eight of eleven and of forty | 9409b08, 294acfc |
| AC-026-01 | L `::test_only_approved_and_current_documents_are_split`; P `::test_no_old_document_and_no_note`; S `::test_no_note_and_no_old_version_is_found`; Q `::test_old_document_and_note_reach_nothing`, `::test_note_is_in_no_request_reply_or_entry` | Planted text of an old version and of a note: not in the passages, the bytes of the index file, the request, the reply or the log entry | ba95255, 294acfc, 9409b08; P passed at once |
| AC-026-02 | L, part "Splitting" and "A warning and its step"; P `::test_figures_of_the_library`, `::test_passages_have_each_word_…`; Q `::test_citation_has_the_section_and_the_version`; BR `::test_sources_of_the_library_have_the_markup_…` | Whole passages; every line of all 31 long documents, in order; whole citation; markup of the sources on screen 04b | ba95255, 9409b08, 02b0f7b; P passed at once |
| AC-026-03 | L `::test_change_in_one_document_…`; I `::test_index_is_built_one_time`, `::test_index_is_built_again_after_a_change`; S `::test_same_question_gives_the_same_list` | Same passages and IDs; same file; only the changed document differs | ba95255, d8524e2, 294acfc |
| AC-026-04 | I `::test_word_or_value_is_found`, `::test_id_or_value_is_one_phrase`; S `::test_exact_text_is_in_a_passage_that_is_sent` | IDs, part numbers and decimal values, small and in the product library | d8524e2, 294acfc |
| US-001 to US-003 | Q `::test_short_documents_are_found_beside_the_library`, `::test_question_without_a_passage_…`, `::test_index_and_question_do_not_touch_the_schedule`; all tests of M7 | P1, P2, P3 and M1 are among the eight for six questions; no `compose` call; same bytes of the schedule | 9409b08 |

## Figures of the product library

| Item | Value |
|---|---|
| Documents in the index | 35 of 42: 31 long and 4 short ones |
| Passages | 1,812: 1,808 of long documents and 4 short ones |
| Words in the passages of the long documents | 186,898, mean 103 |
| Longest passage | 220 words; the limit is 320 |
| First build, with reading and splitting | 0.18 s; the file has 2.2 MB |
| Start with the file present, with reading and splitting | 0.15 s, no new build |
| One search | 0.6 to 3.1 ms |

`07` expected about 1,000 passages. There are more, because most sections are shorter than 220 words. With a target of 120 words there are 2,371 passages, and with 320 words 1,728. So the experiment on the size compares sets that are much alike above 220 words.

Every document keeps the form and the sizes of `04`, section 7.

| Own question | `keyword`, first three | `fulltext`, first three |
|---|---|---|
| How long must the thermal camera warm up before I measure? | MAN-CAM-01, MAN-DMM-01, MAN-ENV-01 | SOP-07#024, SOP-07#032, MAN-CAM-01#036 |
| What is the highest output voltage of the programmable power supply? | MAN-PSU-01, P10, P5 | MAN-PSU-01#004, #013, #044 |
| May a visitor use the oscilloscope? | P10, P11, P12 | P11#039, P11#041, SOP-02#007 |
| How long do I wait before I open the environmental chamber after a cold run? | MAN-ENV-01, P5, P9 | SOP-06#029, SOP-06#036, SOP-06#039 |
| Which torque do I use for an SMA connector? | MAN-SIG-01, MAN-VNA-01, SOP-04 | SOP-04#005, SOP-04#026, MAN-VNA-01#072 |

## What the application does with a wrong library

The server starts. The console names the document and its error one time. Slots, lists, Reserve and Cancel work. Each rule question ends as `failed_internal`, with the error "Reply not usable" and Retry; the LLM gets no `compose` request. The same applies to a missing library and to an index that cannot be written. An index that becomes unreadable later gives the same error, and Retry works when the file is back. After a correction of the library, the application must be started again.

## Removals

One at a time, each on an own clone, with a control that passed: 46. 42 were noticed at once. One was a change without an effect, so I replaced it (header row); it was noticed. For three I added a test in fa262fc, and all were noticed then: limit of 320, repeated terms, `quick_check`.

| Protection | A test that failed |
|---|---|
| Approved; current; two current versions; double ID; absent file; unknown instrument, field or replaced document | L `::test_only_approved_and_current_…`, `::test_wrong_entry_…`, `::test_id_that_is_used_twice_…` |
| Header row; header repeated; warning before its step, kept whole, repeated | L `::test_each_part_of_a_table_…` and the tests of "A warning and its step" |
| Target size; limit of a passage, warning, sentence, item, row and header; HTML; level of a heading; section path; heading in the indexed text | L, tests of the form and of splitting |
| Hash; tokenizer in the hash; number of rows; `quick_check` | I, tests of "The file" |
| Quoting; stop words; repeated terms; ID and decimal value as one phrase | I, tests of "Finding" |
| Order by score; order of equal scores; limit of 30 | I `::test_best_passage_is_first`, `::test_equal_scores_…`, `::test_at_most_thirty_…` |
| Atomic build; clean-up; faster other start; read-only connection | I, tests of "The file" |
| Limit of eight, in the search and in the turn; name of the instrument; ID of a short document | S `::test_only_the_first_eight_…`, `::test_id_of_a_short_document_…`; Q |
| Start without a library; own file for the index; document ID in the chip and in the line | Q `::test_wrong_library_…`; `unit/test_settings.py`; BR `::test_source_with_a_section` |

**Pictures**, beside screen 04b: `/tmp/a2-screens/`, 1-library-sources, at 1280 and 320 px. The differences that I saw: no member selector and no Reset yet, and the title of P3.

Files changed outside the expected list: `documents/search.py` (its function for the search text is now public), `tests/support/library.py`, and the expected order in `test_rule_turns.py` and BR, because `bm25()` ranks P3 before M1. `borrowbay.css` changed in the second round.

Contract gaps found, with my choice:

- **Section.** C-13 names a section path, the screen shows one heading. `section` is the lowest heading, and the full path is in the indexed text.
- **"The step that follows" a warning** is the whole next paragraph, list or table. If the warning and this block fit in 320 words, they stay together, also above 220. A warning at the end of a section has no step and stays with the text before it. The heading is never crossed.
- **Two sources with the same line.** If an answer cites two passages of one section, both closed lines and both citation lines are equal, because the page shows the document ID (`DESIGN.md`).
- **Text of a passage** was shown as its characters. C-13 now has a rule for it; see the second round.
- **Mode `keyword`** searches whole documents, also in the application. C-08 calls this a measurement only. A turn in this mode sends up to four whole manuals to the LLM.
- **Modes `vector`, `hybrid`, `hybrid_rerank`:** `03` permits five values. Until A3 the start refuses these three and names the setting.
- **Several searches:** `search` accepts exactly one text until A4.

Not done or not sure: the comparison of the steps and of the passage sizes with questions is the task of the evaluator. The replacement of an open file on Windows is tested with a planted error only.

Evaluation content seen: no

## Second round

Commit: 3c839cc (the commit after it adds only this file). On a clean clone: `check.py` exit 0, 2082 passed (1722 without a browser, 360 in the browser), 0 skipped; on a second one `tests/meta` exit 0, 2 passed.

First commit of the failing tests: bef42dd (part 1), ea26f14 (part 2). W = `browser/test_passage.py`.

| Finding | What happens now | Test |
|---|---|---|
| F-A2-01 | Values of another type and very deep JSON are a wrong library. The start also continues after any other error of the library or the index, and logs it | L `::test_wrong_entry_…`, `::test_library_without_a_readable_manifest_…`; Q `::test_unusual_manifest_…`, `::test_library_that_fails_in_another_way_…` |
| F-A2-02 | A heading line inside a block, also with up to three spaces before it, is refused with the name of the document | L `::test_document_with_another_form_or_size_is_refused` |
| F-A2-03 | All documents that lead to the same first version by `replaces` have at most one current version. Versions that replace each other are refused | L `::test_second_current_version_is_refused` |
| F-A2-04 | A paragraph or a list item after warnings is split at sentences if it does not fit | L `::test_long_warnings_leave_room_for_the_step`: targets 120, 220 and 320, one to four warnings |
| F-A2-05 | The header of the index file has an ID of this application. Another file is not replaced: the console names it, and rule questions get the error. The export path is compared too | I `::test_file_that_is_no_index_…`; Q `::test_index_path_that_names_another_file_…`; `unit/test_settings.py` |
| F-A2-06 | After a build, files of killed builds are removed. A start that loses its file in this way uses the index of the other start | I `::test_next_build_removes_…` (a real killed process), `::test_build_whose_file_another_start_removed_…` |
| F-A2-07 | The start with `sqlite3.Error` is tested, and that a search cannot write (`mode=ro`) | Q `::test_library_that_fails_in_another_way_…`; I `::test_search_cannot_write_…` |

**Passage on the page.** `web/passage.js` makes the elements. One browser test draws all 1,808 passages of the long documents and compares the words, the numbers of the lists and the kind of each block. The text in the API and in the prompt is as stored. `borrowbay.css` has new rules after `.passage cite`; the copy in `docs/ui-ux` does not have them, because I do not change `docs/`.

**Removals:** 39, one at a time, with a control that passed. 37 were noticed at once. The two edges of bold text had no test of their own; I added them in 3c839cc, and both were noticed.

**Pictures** in `/tmp/a2-screens/`: passage-table, passage-steps, passage-steps-from-later and passage-warning, at 1280 and 320 px.

My choices:

- **Damaged index.** It is built again if its header is still right, or if the file is empty. If the header is damaged too, it cannot be told from another file, so it stays and the console says what to do. An index of the first round has no ID and must be deleted one time.
- **Table row after many warnings.** A row is not split. With header and warnings above 320 words, the document is refused. The library has no such case.
- **Text in backquotes**, after the second round: C-13 has a rule for it now. It is shown without backquotes in a `code` element with the font of the page (`.passage code` in `borrowbay.css`); an unpaired backquote stays. Test: W `::test_text_in_backquotes_is_code_in_the_font_of_the_page`, failed first in a6aa3bd; `check.py` on a clean clone of the commit with this line.
- **Table area.** It can always be reached with Tab, also if the table fits.

**F-A2-09**, tests only: W now notices the removal of `scope="col"`, of whole IDs in code and before a mark, of `trimEnd`, of line breaks in list items and of the `min-width` of a column. Each was removed one at a time, with a control that passed.

**F-A2-54**, tests only: W now notices missing lines between the rows of a table, and a star or a backquote that is left on the page outside code, over the whole library. The second test failed with the library before 9e19464.
