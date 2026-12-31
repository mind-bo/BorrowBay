# Builder report: M7, rule answers

Commit: fc4e933 (the commit after it adds only this file)    check.py: exit 0, 1588 passed (1293 without a browser, 295 in the browser), 0 skipped

Run on a clean clone: `uv sync --locked` (exit 0), `uv run python scripts/check.py --browser-channel chrome` (exit 0). At the same time on a second clean clone: `uv run pytest tests/meta --browser-channel chrome` (exit 0, 2 passed).

Files: R = `api/test_rule_turns.py`, BR = `browser/test_rule_answers.py`. "Server at once": the server was already right since M3, so the test in 8c97ce9 passed when it was written. "Page 0602870": the test failed in this commit, before the page code of f3faed2.

| Criterion or task | Test (file::name) | What the test compares | Commit where it failed first |
|---|---|---|---|
| AC-001-07 | R `::test_note_that_is_not_approved_is_not_used` | ID, type, title and text of each passage that the LLM gets: exactly those of the search | Server at once |
| AC-001-08 | R `::test_citations_are_the_named_sources_in_the_order_of_the_search`; BR `::test_answer_has_its_text_and_its_closed_sources` | Whole list for one, two and four sources, also with repeats and in another order than the statements; order on the page | Server at once; page 0602870 |
| AC-001-09 | R as AC-001-08; BR as AC-001-08, `::test_source_has_a_name_and_a_state`, `::test_each_source_opens_and_closes_alone` | `source_type` and ID; chip and title; "Manual M1", "Policy P3" when open | Server at once; page 0602870 |
| AC-001-10 | R and BR `::test_rule_question_…` | All tables as before; the open review is closed | Server at once; page 0602870 |
| AC-001-15 | As AC-001-08 | P3 only, although M1 was found too | Server at once; page 0602870 |
| AC-002-01 | R as AC-001-08; BR `::test_each_source_opens_and_closes_alone`, `::test_sources_work_with_the_keyboard` | Stored text of P1, P2, P3 and M1; visible passage of M1 and P3 | Server at once; page 0602870 |
| AC-002-02 | BR `::test_each_source_opens_and_closes_alone` | Line with type and ID in the open passage; closed line still visible | Page 0602870 |
| AC-002-03 | As AC-002-02 | M1 open and P3 closed, then both open | Page 0602870 |
| AC-002-04 | As AC-002-01 | Passage hidden, source line visible, the other source still open, same answer text | Page 0602870 |
| AC-003-02 | R `::test_search_without_a_passage_…`; BR `::test_fixed_sentence_has_no_source` | Whole reply, no `compose` call; markup of screen 05 | Server at once; page 0602870 |
| AC-003-03 | R `::test_passages_that_do_not_answer`; BR as AC-003-02 | Same whole reply for `not_found` and for the fixed sentence as an answer | Server at once; page 0602870 |
| AC-003-04 | R `::test_note_that_is_not_approved_is_not_used`, `::test_note_that_is_not_approved_is_not_found` | No N1 in passages, reply and log entry, also if the message quotes it or names its ID | Server at once |
| BR-41, C-02 | R `::test_invalid_answer_can_be_tried_again`; BR `::test_answer_that_cannot_be_used_…` | Ten invalid answers: whole error; Retry sends the same two requests | Server at once; page 0602870 |
| NFR-06 | BR `::test_text_is_shown_as_characters` | Tags, entities, links and Markdown in the answer, in all six fields of a citation and in the message: same characters, no element, no script, no request | Page 0602870 |
| NFR-09, NFR-10 | BR `::test_state_is_accessible_and_fits_the_window`, `::test_sources_work_with_the_keyboard`, `::test_source_has_a_name_and_a_state` | Closed, open and fixed sentence at 320 and 1280 px, 100% and 200% text, four sources, long title, section, words of 300 letters: axe, no horizontal scroll, focus. Name and state in the accessibility tree | Page 0602870 |
| Section 8.1 | `test_page.py::test_reply_of_an_unknown_kind_is_no_answer`; `unit/test_texts.py::test_no_text_says_that_a_reply_is_not_available` | "No answer" alert, and Send works again; the text is in no `.py` or `.js` file of `src/` | Page 0602870 |

**Removals, one at a time**, each on an own clone: 40 on the page, 18 on the server. The controls passed. Two of the 58 were not noticed at first, both on the page: the own ID of each alert, and the span that keeps a booking ID whole. Two new tests in fc4e933; both removals repeated and noticed. No page or server code changed after the removals.

| Side | Removed or changed | A test that failed |
|---|---|---|
| Server | Approved documents only; one approved document missing | R `::test_search_uses_the_instrument_of_the_proposal`, `::test_answer_has_its_statements_and_its_sources` |
| Server | Source was sent; statement without a source; empty text; no statement; more than eight | R `::test_failure_of_the_second_call_and_retry`, `::test_invalid_answer_can_be_tried_again` |
| Server | Limit of four, in the search and in the answer | `unit/test_document_search.py::test_at_most_four_documents`; `unit/test_reply_parsing.py::test_other_answer_is_invalid` |
| Server | Order of the search; order of the citations; named sources only | R `::test_answer_has_its_statements_and_its_sources`, `::test_part_of_an_answer_…` |
| Server | Fixed sentence: without a passage, for `not_found`, for the same text; last sentence of a partial answer | R `::test_search_without_a_passage_…`, `::test_passages_that_do_not_answer`, `::test_part_of_an_answer_…` |
| Server | No `compose` call without a passage; message in the request | R `::test_note_that_is_not_approved_is_not_found` or another test without a passage; `::test_answer_has_its_statements_…` |
| Page | Each entry and line of `showReply` and of the choice in `runTurn` | BR `::test_answer_has_its_text_…`, `::test_answer_that_cannot_be_used_…`; tests of `test_page.py` |
| Page | Each part of a source: chip, title, section (always, never), chevron, passage, type, ID, section and version in the line, class, `data-source-id`, space in the name | BR `::test_answer_has_its_text_…`, `::test_source_with_a_section`, `::test_each_source_…`, `::test_answers_have_the_markup_…` |
| Page | Closed at first; independent of each other; order; sources at all; text as characters | BR `::test_answer_has_its_text_…`, `::test_each_source_…`, `::test_text_is_shown_as_characters` |
| Page | Each kind of name that is kept whole, in the answer and in the passage | BR `::test_answers_have_the_markup_…`, `::test_ids_in_an_answer_are_kept_whole` |

**Pictures**, compared with screens 04, 04b and 05: `/tmp/m7-screens/`, 1-one-source-closed, 2-two-sources-one-open, 3-four-sources, 4-fixed-sentence, at 1280 and 320 px. The differences that I saw: no member selector and no Reset yet, the title of P3 (below), and the focus ring after Send.

Files changed outside the expected list (the brief has none; these are not named in it):

- `web/dom.js`: the pattern of names that are kept whole now also has an instrument ID without brackets and "USB-C", as `DESIGN.md` asks and screens 04 and 05 show. It applies to all texts.
- `tests/support/proposals.py`, `tests/support/views.py`: the raw answer and the four documents, for both test files.

Contract gaps found:

- **Title of P3.** The screens show "Camera collection policy"; `business-rules.md` and the stored document have "Camera collection". The page shows the stored title (C-02).
- **Type in a closed source.** AC-001-09 asks that a citation identifies its source as a policy or a manual. The closed line has no type (`DESIGN.md`, `SCREENS.md`); for P1, P2 and M1 the title says it, for P3 it does not. The type is in the open source. I followed the design.
- **ID in the citation line.** Screen 04b keeps it whole with a span, screens 04 and 05 do not. The page follows 04 and 05. The short documents have IDs without a hyphen, so nothing can break; for IDs such as MAN-CAM-01 this must be decided with the library.
- **"More than four different sources"** cannot be reached by HTTP in this build, because the search gives four passages at most. It is tested in the parser.
- **Quoted note.** If the member quotes N1, the words are in the request to the LLM as the message of the member. No passage has them.

Not done or not sure: the 11 probabilistic criteria were not run, because they need the live model. The rule question of the README was tested with a planted answer only. AC-001-14 is not part of M7.

Evaluation content seen: no

## Second round, after the review of 642e2d7

Commit: 3b0582e (the commit after it adds only this part)    check.py on a clean clone: exit 0, 1608 passed (1293 without a browser, 315 in the browser), 0 skipped. `tests/meta` was not run again.

| Finding | What changed | Test, failed first in 11f471e |
|---|---|---|
| F-M7-01, message and Retry | Own-property check; if drawing fails for any cause, the page shows "No answer" and Send works again | `test_page.py::test_reply_that_cannot_be_drawn_is_no_answer`, eight results |
| F-M7-01, Confirm and Back | It could happen there: the block broke, or no alert came. An answer that cannot be drawn now counts as no answer: the review stays open, and Confirm gets the alert with Retry | `test_reservations.py::test_answer_that_cannot_be_drawn_is_no_answer`, six results for each button |
| F-M7-02 | `white-space: pre-line` for the paragraph of a reply and for a passage. The other texts have no line breaks | BR `::test_line_breaks_are_kept` |
| F-M7-03 | No code | BR `::test_ids_in_an_answer_are_kept_whole`, now with "XB101" and "CAM-011"; passed at once |
| Decision: document ID | Kept whole in the citation line, as on screen 04b. The comparison with the screens ignores this span for P and M IDs | BR `::test_source_with_a_section` |

**Removals:** 11, with a control that passed. 10 noticed, the end of a kept name only after "CAM-011" was added (3b0582e). Not noticed: the own-property check. Without it, "constructor" also ends in "No answer", because the drawing fails. I kept it, as the review asks.

`web/borrowbay.css` now differs from `docs/ui-ux/borrowbay.css` by this one rule, because `docs/` must not change here.

## Third round

Commit: 6e2e19d (the commit after it adds only this part)    On clean clones: check.py exit 0, 1642 passed (1326 without a browser, 316 in the browser), 0 skipped; `tests/meta` exit 0, 2 passed.

| Point | What changed | Test |
|---|---|---|
| F-M7-53 | `views.words_in` leaves out only values that are a whole random UUID, in any field, and searches everything else in any letter case. Used in `test_schedule_questions.py`, `test_cancellations.py`, `test_reservations.py` and `test_two_sessions.py` | `unit/test_words_in_a_result.py`: a random ID that contains "b201" is not found; a planted "B201" is found in eight fields, also in the fields of the random IDs and beside a UUID |
| F-M7-52 | New test, no page code | BR `::test_new_answer_leaves_an_earlier_source_open`. It passed at once, and failed when I let each new reply close the open sources |
| Own-property check | Deleted from `web/app.js`. "constructor" still gives "No answer" | `test_page.py::test_reply_that_cannot_be_drawn_is_no_answer` |
