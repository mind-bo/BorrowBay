# Builder report: M4, schedule answers

Commit: 6edd7c0 (the commit after it adds only this file)    check.py: exit 0, 1208 passed (1114 without a browser, 94 in the browser), 0 skipped

Run on a clean clone: `uv sync --locked` (exit 0), `uv run python scripts/check.py --browser-channel chrome` (exit 0). At the same time on a second clean clone: `uv run pytest tests/meta --browser-channel chrome` (exit 0, 2 passed).

Files: Q = `api/test_schedule_questions.py`, S = `api/test_start.py`, BA = `browser/test_schedule_answers.py`, BS = `browser/test_start.py`. "At once" means that the server was already right since M3: the test passed when it was written, in 4b1f332. The page tests of BA for a free or occupied slot and for the read failure of a slot check also passed at once.

| Criterion or task | Test (file::name) | What the test compares | Commit where it failed first |
|---|---|---|---|
| AC-004-02 | Q `::test_free_slot`; BA `::test_slot_answer_starts_with_the_state` | Whole reply, as Maya and Leo; bold state and text on the page | At once |
| AC-004-03 | Q `::test_slot_of_another_member_is_only_occupied`; BA as above | Whole reply; no ID or name of the other member in the JSON, as Maya and Leo | At once |
| AC-004-04 | Q `::test_own_slot_has_its_booking_id`; BA as above | Whole reply with the ID, as Maya and Leo | At once |
| AC-004-05 | Q `::test_free_slot[first slot, last slot]` | Whole reply | At once |
| AC-004-06 | Q `::test_free_slot[hour before, hour after, other instrument]` | Whole reply | At once |
| AC-004-08 | Q `::test_question_changes_no_row_and_opens_no_review` | All rows before and after; open review | At once |
| AC-004-09 | Q `::test_slot_outside_the_rules_gets_the_rule`; BA `::test_text_without_instruments` | Whole reply, no state | Server at once; page d7bb3f6 |
| AC-004-11 | Q `::test_retry_after_a_read_failure_…`; BA `::test_retry_after_a_read_failure` | Whole error; alert with title, text and Retry | At once |
| AC-004-13 | Q `::test_slot_outside_the_rules_…[no time, no instrument]` | The rule, not the question | At once |
| AC-004-14 | Q and BA as AC-004-11 | Same request to the model, same answer; the message one time on the page | At once |
| AC-005-02 | Q `::test_list_has_only_…`; BA `::test_list_and_lookup_are_tables`, `::test_rows_keep_the_order_…`, `::test_list_with_one_booking_…` | Whole reply; caption, headers, cells by role, order | 4b1f332, d7bb3f6 |
| AC-005-03 | Q `::test_list_has_only_the_bookings_of_the_member` | Whole reply, no word about the other member, as Maya and Leo | 4b1f332 (the title only) |
| AC-005-07 | Q `::test_question_changes_no_row_…` | All rows; open review | At once |
| AC-005-10 | As AC-004-11, list | As AC-004-11 | Server at once; page d7bb3f6 |
| AC-006-02 | Q `::test_lookup_of_an_own_booking`; BA `::test_list_and_lookup_are_tables`, `::test_turn_has_the_markup_…` | Whole reply; cells by role; markup of screen 08 | 4b1f332, d7bb3f6 |
| AC-006-03 | Q `::test_booking_of_another_member_looks_like_an_unknown_id`; BA `::test_text_without_instruments` | Whole reply | Server at once; page d7bb3f6 |
| AC-006-04 | As AC-006-03 | The two replies are equal after the ID is replaced | Server at once; page d7bb3f6 |
| AC-006-05 | Q `::test_lookup_of_an_own_booking`, `::test_booking_of_another_member_…` | B201 and B101 as Leo | 4b1f332 (the title only) |
| AC-006-07 | Q `::test_question_changes_no_row_…` | All rows; open review, with and without a match | At once |
| AC-006-09 | As AC-004-11, lookup | As AC-004-11 | Server at once; page d7bb3f6 |
| AC-023-01 | S `::test_start_has_the_values_…`, `::test_dates_come_from_the_demo_clock`; BS `::test_empty_conversation_…`, `::TestAnotherDemoClock` | Both dates, also at the end of a month, a year and February 28; sample data | 4b1f332, d7bb3f6 |
| AC-023-02 | S and BS as above; S `::test_start_needs_no_schedule_and_no_key`; BS `::test_each_value_comes_from_the_server` | 12 names with IDs in order; invented values from a made answer | 4b1f332, d7bb3f6 |
| AC-023-03 | As AC-023-02 | The sentence | 4b1f332, d7bb3f6 |
| AC-023-04 | As AC-023-02; BS `::test_text_of_the_start_content_is_not_a_control` | Three examples as text | 4b1f332, d7bb3f6 |
| AC-023-06 | BS `::test_first_message_removes_…`, `::test_message_without_an_answer_removes_…`, `::test_page_without_the_start_content_…`, `::test_late_start_content_…` | Hidden while the reply is pending, after an answer, a failure and no answer; not behind a message | d7bb3f6 (the last one at once, because there was no start content) |
| AC-023-08 | BS `::test_computer_west_of_the_lab`, `::test_computer_east_of_the_lab` | Start content and lookup, two zones and two other dates | d7bb3f6 |
| BR-20, screen 12e | BS `::test_reload_…`, `::test_new_chat_after_a_restart_…` | Start content again; notice in view | d7bb3f6 |
| Markup | BA `::test_turn_has_the_markup_of_the_approved_screen` | The turn and the turn of screens 06b, 08, 11b and 11c are equal nodes | Written with the page (6edd7c0) |
| NFR-09, NFR-10 | BA `::test_state_is_accessible_and_fits_the_window` | Eight states at 320 and 1280 px, at 100% and 200% text: axe, no horizontal scroll, focus in the input | d7bb3f6 for the start content; the replies had the line of 8.1, and passed |
| No answer, 14d | `browser/test_page.py::test_message_without_an_answer_gives_the_alert` (M0) | Alert without Retry | Before M4 |

200% text is set as the font size of the page, not as a browser setting.

**Protections removed one at a time**, each on an own clone of 6edd7c0. 19 removals, a test failed each time. A control without a change passed.

| Removed | A test that failed |
|---|---|
| Own booking or not, in the answer | Q `::test_slot_of_another_member_…` |
| Owner filter of the list; of the lookup | Q `::test_list_has_only_…`; `::test_booking_of_another_member_…` |
| Order of the rows, in the query; on the page | BA `::test_rows_keep_the_order_…`; `::test_list_and_lookup_are_tables` |
| Start content removed at Send; not shown behind a message | BS `::test_first_message_removes_…`; `::test_page_without_the_start_content_…` |
| Date read without a time zone; hour the same; today from the computer | BS `::test_computer_west_of_the_lab` (twice); `::test_empty_conversation_…` |
| Booking day from the clock | S `::test_dates_come_from_the_demo_clock` |
| Start content, and the line below the composer, hidden without data | BS `::test_page_without_the_start_content_…` (twice) |
| Title of the lookup; roles of the table; IDs kept whole | Q `::test_lookup_of_an_own_booking`; BA `::test_turn_has_the_markup_…` (twice) |
| List of instruments; bold first sentence | BA `::test_turn_has_the_markup_…` (twice) |
| Text written as text | `browser/test_page.py::test_page_waits_and_shows_the_reply` |

**Pictures**, compared with screens 02 and 08: `/tmp/m4-screens/`, start, slot, list, lookup, and also instruments, read failure and chat ended, at 1280 and 320 px. The only differences that I saw are the member selector and Reset, which are not built yet, the sample data, and the focus ring after Send.

Files changed outside the expected list:

- `README.md`: status line.
- `tests/support/screen.py`, `tests/browser/conftest.py`: the page helpers of `test_page.py`, now for three files. `Faults` moved from `test_decision_turns.py` to `tests/support/faults.py`.
- `test_page.py`: the line of 8.1 is no longer tested for `bookings` and `text`, because the page draws them.

Contract gaps found:

- `slot_rule` is "the sentence below the instruments on screen 02", but there are two. It has the first one. "Nothing changes until you select Confirm." is markup, as the other fixed labels.
- `examples` has the questions without quotation marks. The page adds them.
- Without `start`, the whole line "Sample data. Today is …" is hidden. It appears when a later Send gets the session.
- `BORROWBAY_LAB_ZONE` is checked but changes nothing: the texts of C-12 have "Eastern time" as fixed words. This was so before M4.

The bold first sentence of a `text` reply is no gap: `DESIGN.md`, "Refusal Answer", defines it. The page finds these replies by the purposes `refusal` and `one_request` (F-M4-03).

**Second round, after the review of bee06d5.** Code: 5480f89; the commit after it changes only this file. `check.py --browser-channel chrome` in the work folder, not on a clean clone: exit 0, 1210 passed (1114 and 96 in the browser), 0 skipped. `tests/meta` was not run again.

| Finding | What changed | Test |
|---|---|---|
| F-M4-01 | A `start` that cannot be drawn is reported on the console, and the session is used. Before, each Send gave "No answer" | BS `::test_send_works_with_a_start_content_that_cannot_be_drawn`, failed first in b15e89e |
| F-M4-02 | Code kept, because screen 08b has the booking ID in a span that does not break | BA `::test_booking_id_in_a_text_is_kept_whole`, passed at once; without this part of the pattern it fails |
| F-M4-03 | The paragraph above | - |

Not done or not sure: the five probabilistic criteria (AC-004-01, AC-004-12, AC-005-01, AC-005-09, AC-006-01) were not run, because they need the live model.

Evaluation content seen: no
