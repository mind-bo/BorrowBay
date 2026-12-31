# Builder report: M6, cancellations

Commit: a0b5d4d (the commit after it adds only this file)    check.py: exit 0, 1539 passed (1270 without a browser, 269 in the browser), 0 skipped

Run on a clean clone: `uv sync --locked` (exit 0), `uv run python scripts/check.py --browser-channel chrome` (exit 0). At the same time on a second clean clone: `uv run pytest tests/meta --browser-channel chrome` (exit 0, 2 passed).

Files: C = `api/test_cancellations.py`, D = `api/test_decision_turns.py`, BC = `browser/test_cancellations.py`. "Server at once": the server was already right since M3, so the test in 543d68b passed when it was written. "Page dcc3771": all 70 tests of BC failed in this commit, before the page code of aaa369b. The tests of C with `member` run as Maya and as Leo.

| Criterion or task | Test (file::name) | What the test compares | Commit where it failed first |
|---|---|---|---|
| AC-005-04 | C `::test_cancelled_booking_is_not_cancelled_or_shown_again` | Whole list with B102 only | Server at once |
| AC-005-06 | C `::test_list_after_the_last_cancellation`; BC `::test_texts_without_a_block` | Whole reply for Leo, list of Maya unchanged; markup of screen 08b | Server at once; page dcc3771 |
| AC-006-08 | C as AC-005-04; BC as AC-005-06 | Whole reply; markup of screen 08b | Server at once; page dcc3771 |
| AC-009-08 | C and BC `::test_reserve_list_cancel_and_reserve_again` | New ID, old row stays cancelled, all rows; markup of screen 10d | Server at once; page dcc3771 |
| AC-012-03 | C `::test_review_shows_the_booking_and_saves_nothing[instrument]` | Whole reply | Server at once |
| AC-012-04 | C `::test_time_finds_one_of_two_camera_bookings` | ID and slot of the review | Server at once |
| AC-012-05 | C `::test_only_own_active_bookings_match` | B102, beside a cancelled own booking and one of Leo | Server at once |
| AC-012-06 | C as AC-012-03; BC `::test_review_after_the_question` | Whole reply; markup of screen 09, name and description of the region | Server at once; page dcc3771 |
| AC-012-07 | As AC-012-06 | All rows; "Not cancelled yet. …"; Back and Confirm | Server at once; page dcc3771 |
| AC-012-08 | C as AC-012-04 `[True]` | Whole question, no open review, rows | Server at once |
| AC-012-09 | C `::test_question_for_bookings_of_different_instruments` | Whole question, no open review, rows | Server at once |
| AC-012-10 | C as AC-012-04 and AC-012-09; BC as AC-012-06 | Review of the chosen booking, three forms of the answer, rows | Server at once; page dcc3771 |
| AC-012-11 | C `::test_booking_of_the_other_member_is_as_an_unknown_one`; BC as AC-005-06 | Reply, log entry, context and continuation are equal to those of B999, apart from the ID; rows | Server at once; page dcc3771 |
| AC-012-12 | C as AC-005-04; BC as AC-005-06 | Whole refusal, no review, rows | Server at once; page dcc3771 |
| AC-012-13 | C `::test_back_keeps_the_booking`; BC `::test_back_leaves_a_record` | All rows | Server at once; page dcc3771 |
| AC-012-14 | As AC-012-13; BC `::test_block_has_the_markup_of_the_approved_screen[Back]` | Whole text with the slot, no button; markup of screen 09c | Server at once; page dcc3771 |
| AC-012-15 | C as AC-012-13; BC `::test_two_decisions_close_together` | Closed, rows, both orders of the replies | Server at once; page dcc3771 |
| AC-012-16 | C `::test_no_own_booking_matches`; BC as AC-005-06 | Whole reply, no review, rows; markup of screen 10e | Server at once; page dcc3771 |
| AC-012-17 | C `::test_cancellation_without_a_readable_schedule` | Whole error, no review; then Retry | Server at once |
| AC-012-19 | As AC-012-15 `[Back, Back]` | Closed, rows | Server at once; page dcc3771 |
| AC-013-01 | C `::test_confirm_changes_one_status_and_frees_the_slot`; BC `::test_confirm_replaces_the_review_with_the_result` | All tables: only one status differs | Server at once; page dcc3771 |
| AC-013-02 | C as AC-012-04 | Rows: B150 cancelled, B102 the same | Server at once |
| AC-013-03 | As AC-013-01; BC as AC-012-14 `[Confirm]` | Whole reply; whole text; markup of screen 09b | Server at once; page dcc3771 |
| AC-013-04 | C as AC-013-01; BC as AC-009-08 | "Free." for the slot; markup of screen 09b | Server at once; page dcc3771 |
| AC-013-05 | C as AC-013-01; BC as AC-009-08 | Whole list | Server at once; page dcc3771 |
| AC-013-06 | C as AC-013-01 | All columns of the row | Server at once |
| AC-013-07 | C `::test_confirm_does_not_cancel_a_booking_of_the_other_member` | A planted review for B201: rows, no data of Leo in the JSON | Server at once |
| AC-013-08 | BC as AC-013-01 | No button, `data-open` false | Page dcc3771 |
| AC-013-09 | C as AC-013-01, `::test_two_confirms_at_the_same_time_cancel_one_booking`; BC `::test_second_press_…`, `::test_retry_after_a_lost_answer` | Same result, rows; 25 rounds; both orders of the replies | Server at once; page dcc3771 |
| AC-013-10 | C `::test_repeated_confirm_keeps_the_later_booking_of_leo`; BC `::test_result_does_not_say_that_a_booked_slot_is_free` | Whole reply without the sentence, rows; all six orders of three replies | Server at once; page dcc3771 |
| AC-013-11 | C `::test_cancellation_that_is_not_saved_can_be_confirmed_again`; BC `::test_cancellation_that_is_not_saved` | Whole error at four steps, all rows; markup of screen 14b | Server at once; page dcc3771 |
| AC-013-12 | As AC-013-11 | One status changed after two failures and a Retry | Server at once; page dcc3771 |
| AC-013-13 | C `::test_earlier_cancellation_is_closed` | Closed, rows | Server at once |
| AC-014-01 | C `::test_booking_that_ended_during_the_review`; BC `::test_conflict_has_the_markup_of_the_approved_screen` | Whole reply; markup of screen 10c | Server at once; page dcc3771 |
| AC-014-02 | C as AC-014-01 | All rows | Server at once |
| AC-014-03 | C as AC-014-01 `[True]` | Rows; no "leo" and no ID of his booking in the JSON | Server at once |
| AC-014-04 | C as AC-014-01; BC `::test_booking_that_is_no_longer_active` | No open review; no button | Server at once; page dcc3771 |
| AC-014-05 | As AC-014-04 | Closed, rows | Server at once; page dcc3771 |
| NFR-01 | `integration/test_schedule_failures.py::test_failure_at_each_statement_changes_nothing` (M2); C as AC-013-11, `::test_two_sessions_cancel_one_booking`, `::test_cancellation_and_reservation_of_one_slot_at_the_same_time` | A fault at each statement of both changes: all rows as before. 25 rounds each: one cancellation; never two active bookings, none lost | Before M6; server at once |
| C-06, lost answer | BC `::test_message_before_the_reply_…`, `::test_back_after_a_lost_answer`, `::test_message_after_a_lost_answer`, `::test_failed_confirm_and_another_one` | Whole text: "The change may be saved.", never "still active" | Page dcc3771 |
| NFR-09, NFR-10 | BC `::test_state_is_accessible_and_fits_the_window` | Seven states at 320 and 1280 px, 100% and 200% text: axe, no horizontal scroll, focus, heading in view | Page dcc3771 |

**Removals, one at a time**, each on an own clone: 24 on the server, 28 on the page (each line of the page that M6 adds or touches). 3 of the 52 were not noticed at first, all on the page:

- The rule that a first answer does not replace a later one. Nothing needs it, so I deleted it.
- A successful Retry removes the alert, also if the block does not change. New test in `test_reservations.py`.
- No empty line in a closed block. New assertion.

After these changes I repeated the removals of the changed lines on a0b5d4d: all noticed, and both controls passed. The other results are from b84571f.

The first control of the server tests failed. My new fixture `chat` in `tests/api/conftest.py` had replaced the general one for other files, so their tests also ran as Leo. Corrected in 9e0c68e. One removal (the lock before the check) had been "noticed" only by such a test, so I repeated it: noticed by `test_checks_run_with_the_write_lock`.

| Side | Removed | A test that failed |
|---|---|---|
| Server | Owner filter: at commit, in the lookup, in the matches | C `::test_confirm_does_not_cancel_…`, `::test_booking_of_the_other_member_…`, `::test_only_own_active_bookings_match` |
| Server | Active check in the transaction; its result; active filter of the matches | C `::test_booking_that_ended_…`; `::test_confirm_does_not_cancel_…`; `::test_only_own_active_bookings_match` |
| Server | Booking ID at commit; ID, instrument and time of a match | C `::test_time_finds_one_of_two_camera_bookings`, `::test_review_shows_the_booking_…` |
| Server | "Already cancelled"; the question | C `::test_cancelled_booking_is_not_…`; `::test_time_finds_…[True]` |
| Server | `last_confirmed`; its ID; review ID at Confirm and at Back; epoch | C `::test_confirm_changes_one_status_…`, `::test_earlier_cancellation_is_closed`, `::test_message_ends_the_review_…`; D `::test_old_epoch_…` |
| Server | Rollback; lock before the check; review kept; review closed at a result; close at Send | C `::test_cancellation_that_is_not_saved_…`, `::test_booking_that_ended_…`; D `::test_decision_during_a_message_…` |
| Server | `slot_free_again` read again; false if not readable | C `::test_repeated_confirm_keeps_…`; D `::test_repeated_cancellation_without_a_readable_schedule` |
| Page | The result that no later answer replaces, whole and each part | BC `::test_result_does_not_say_…`; `test_reservations.py::test_second_press_…` |
| Page | No sentence for a repeated cancellation; an earlier sentence goes away | BC `::test_second_press_…`, `::test_back_after_a_lost_answer` |
| Page | Words of the lost answer | BC `::test_booking_that_is_no_longer_active` |
| Page | Words of the review, booking line, whole ID, slot of the closed block, `data-booking-id`, focus | BC `::test_review_after_the_question`, `::test_confirm_replaces_…` |

**Pictures**, compared with screens 09, 09b, 09c, 09d, 10c and 10d: `/tmp/m6-screens/`, question, review, cancelled, back, no-longer-active, booked-again, at 1280 and 320 px. The only differences that I saw are the member selector and Reset, which are not built yet, a later message on screen 09b, and the focus ring after Send.

**README**: the steps followed one time on a clean clone on Linux, with `.env` copied and no key: the page opens, a message gives "No reply" with Retry. The Windows and macOS forms were not tried. The table "What to try" was not run with the real model, because this milestone makes no live call; the browser test of the circle uses planted proposals.

Files changed outside the expected list:

- `web/draw.js`, `web/reviews.js`, `web/app.js`: the review of M5 with the words of a cancellation. No new file.
- `README.md`: start on an own computer, what to try, status.
- `tests/api/conftest.py`, `tests/browser/conftest.py`, `tests/support/`: helpers of the tests of M5, now for both files.
- `test_page.py`: the line of 8.1 is tested only for `answer`.

Contract gaps found:

- Several answers to one Confirm can say different things about the slot, and can arrive in any order. If one of them does not say "The slot is free again.", the block does not say it either, whatever comes later. It can be left out when the slot is free again, but it is never wrong.
- A repeated cancellation shows "the same block again". So a sentence "This review is closed. …" from an earlier Back goes away with it.
- Screens 09c and 10c have the booking ID without the span that keeps it whole; screens 08b and 10e have it, and `DESIGN.md` asks for it. The page has it in all texts, and the comparison with the screens ignores this span for booking IDs.

Not done or not sure: AC-012-01, AC-012-02 and AC-012-18 are probabilistic and were not run, because they need the live model.

Evaluation content seen: no

## Second round, after the review of 85f1cbd

Commit: 26c740f (the commit after it adds only this part)    check.py on a clean clone: exit 0, 1541 passed (1270 without a browser, 271 in the browser), 0 skipped. `tests/meta` was not run again.

| Finding | What changed | Test |
|---|---|---|
| F-M6-01 | Until the page knows the result, a repeated Confirm that cannot read the booking keeps the alert "BorrowBay did not answer. The change may be saved. Select Retry to check." with Retry | `test_reservations.py::test_saved_booking_that_cannot_be_read_again` (its expected alert changed) and `::test_read_failure_before_the_first_answer_…`, failed first in 8d30adb |
| F-M6-01, cancellation | No code: the server answers "cancelled" with the ID only, without a read failure | BC `::test_retry_after_a_lost_answer_without_a_readable_schedule`, passed at once |
| F-M6-02 | Nothing, accepted as a limit | - |
| F-M6-03 | `README.md`: zip and folder, where a key is made, new terminal after the installation of uv | Not followed again |
| Header of `reviews.js` | Names the reservation and the cancellation | - |

The rule also holds if the first answer is only late, not lost: the page does not know the result then either. When the booked block is already shown, the alert stays "Schedule not available", as C-06 says.

Each changed line of `reviews.js` was removed or changed one time, 8 in total: a test failed each time, and the control passed.
