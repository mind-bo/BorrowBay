# Builder report: M5, reservations

Commit: 82b90af (the commit after it adds only this file)    check.py: exit 0, 1403 passed (1227 without a browser, 176 in the browser), 0 skipped

Run on a clean clone: `uv sync --locked` (exit 0), `uv run python scripts/check.py --browser-channel chrome` (exit 0). At the same time on a second clean clone: `uv run pytest tests/meta --browser-channel chrome` (exit 0, 2 passed).

Files: R = `api/test_reservations.py`, D = `api/test_decision_turns.py`, T = `api/test_two_sessions.py`, BR = `browser/test_reservations.py`. "Server at once": the server was already right since M3, so the test in 78a0e2c passed when it was written. "Page 4d89b62": the page test failed in this commit, before the page code of dcb0e64. R runs as Maya and as Leo, except where one member is part of the case.

| Criterion or task | Test (file::name) | What the test compares | Commit where it failed first |
|---|---|---|---|
| AC-004-07 | R `::test_slot_that_was_booked_since_the_last_answer` | Free, then occupied after Leo booked; whole reply | Server at once |
| AC-005-05 | R `::test_list_and_lookup_have_the_new_booking` | The list before and after a new booking | Server at once |
| AC-005-08 | As AC-005-05 | IDs in the order of the start, four cases | Server at once |
| AC-005-11 | As AC-005-05, 14:00 cases | Same start: order of the instrument IDs, before and after B101 | Server at once |
| AC-006-06 | As AC-005-05 | Lookup of B202: not found, then the whole booking | Server at once |
| AC-007-02 | R `::test_review_shows_the_change_and_saves_nothing` | Whole reply for each of the 12 instruments | Server at once |
| AC-007-03 | As AC-007-02; BR `::test_review_shows_the_change_and_what_it_means` | Whole reply; whole text and markup of screen 01 | Server at once; page 4d89b62 |
| AC-007-04 | As AC-007-02 | `member_name` for Maya and Leo | Server at once |
| AC-007-05 | R `::test_only_the_requested_instrument_and_hour_count` | OSC-01 beside its occupied hour, and at an hour when other instruments are occupied | Server at once |
| AC-007-06 | BR as AC-007-03 | "Not booked yet. …", also as the description of the region | Page 4d89b62 |
| AC-007-07 | As AC-007-03; BR `::test_message_ends_the_review_at_once` | All rows before and after | Server at once; page 4d89b62 |
| AC-007-08 | R `::test_review_does_not_hold_the_slot` | Free for Leo while the review of Maya is open | Server at once |
| AC-007-09 | As AC-007-08 | Leo books it; the row | Server at once |
| AC-008-02 | R `::test_request_outside_the_rules_gets_each_reason` | Whole reply, no review, all rows | Server at once |
| AC-008-03 | As AC-008-02, 07:00 and 18:00 | As AC-008-02 | Server at once |
| AC-008-04 | R `::test_only_the_requested_instrument_and_hour_count[8, 17]` | A review with the slot | Server at once |
| AC-008-05 | As AC-008-02, January 14 and 16 | As AC-008-02 | Server at once |
| AC-008-06 | As AC-008-02, OSC-01 for 120 minutes | As AC-008-02 | Server at once |
| AC-008-07 | R `::test_occupied_slot_is_refused` | Whole reply, no name of the owner | Server at once |
| AC-008-08 | As AC-008-07 | Whole reply with the own booking ID | Server at once |
| AC-008-09 | R `::test_slot_that_was_booked_since_the_last_answer` | Refusal after an earlier "free" | Server at once |
| AC-008-10 | As AC-008-02 and AC-008-07 | All rows before and after | Server at once |
| AC-008-11 | As AC-008-02, nine cases with two reasons | Each reason, one time, in order | Server at once |
| AC-008-12 | R `::test_reservation_without_a_readable_schedule` | Whole error, no review; then Retry | Server at once |
| AC-008-13 | As AC-008-02, no time | The reason, not the question | Server at once |
| AC-008-14 | As AC-008-02, no instrument | The reason, not the question | Server at once |
| AC-009-01 | R `::test_confirm_saves_exactly_the_change_of_the_review`; BR `::test_confirm_replaces_the_review_with_the_booking` | Old rows and one new row | Server at once; page 4d89b62 |
| AC-009-02 | As AC-009-01 | Text and booking of the reply; whole text of the block | Server at once; page 4d89b62 |
| AC-009-03 | R as AC-009-01 | All six values of the row | Server at once |
| AC-009-04 | R as AC-009-01 | All tables | Server at once |
| AC-009-05 | BR as AC-009-01 | No button in the block | Page 4d89b62 |
| AC-009-06 | BR `::test_second_press_shows_the_same_booking`; D `::test_two_confirms_at_the_same_time_save_one_booking` | Confirm stays enabled; one row; the same block for both orders of the replies | Page 4d89b62 |
| AC-009-07 | R as AC-009-01; BR `::test_retry_after_no_answer_to_confirm` | Same booking, one row; both requests are equal | Server at once; page 4d89b62 |
| AC-009-09 | R `::test_reservation_that_is_not_saved_can_be_confirmed_again`; BR `::test_change_that_is_not_saved` | Whole error, rows; markup of screen 14b, review still open | Server at once; page 4d89b62 |
| AC-009-10 | As AC-009-09 | One new row after two failures and a Retry | Server at once; page 4d89b62 |
| AC-009-11 | R `::test_earlier_confirmed_review_is_closed`; BR `::test_each_block_confirms_its_own_review` | Text and rows; two blocks with their own IDs | Server at once; page 4d89b62 |
| AC-010-01 | R `::test_slot_that_the_other_member_booked_during_the_review`; BR `::test_slot_that_was_taken` | Whole text; markup of screen 10b | Server at once; page 4d89b62 |
| AC-010-02 | R as AC-010-01, `::test_own_booking_of_the_slot_is_a_conflict_too` | Rows | Server at once |
| AC-010-03 | R and BR as AC-010-01 | No name and no booking ID of the other member in the whole JSON | Server at once; page 4d89b62 |
| AC-010-04 | T `::test_one_of_two_members_gets_the_slot` (M3) | One saved, one conflict, one row, in repeated rounds at the same time | Before M5 |
| AC-010-05 | BR as AC-010-01 | No button, `data-open` false | Page 4d89b62 |
| AC-010-06 | R and BR as AC-010-01 | Closed, rows the same, also after the slot is free again | Server at once; page 4d89b62 |
| AC-011-01 | R `::test_back_saves_nothing`; BR `::test_back_leaves_a_record` | All rows | Server at once; page 4d89b62 |
| AC-011-02 | As AC-011-01 | Whole text; record block without a button | Server at once; page 4d89b62 |
| AC-011-03 | R as AC-011-01; BR `::test_back_and_confirm_close_together` | Closed, rows the same, both orders of the replies | Server at once; page 4d89b62 |
| AC-011-04 | R as AC-011-01; BR `::test_block_has_the_markup_of_the_approved_screen[back, back]` | Closed, all rows; markup of screen 07d | Server at once; page 4d89b62 |
| AC-023-07 | BR `::TestAnotherComputerDate` | Start content, review and booking show January 15; two dates, two time zones | Page 4d89b62 |
| BR-08, BR-36 | BR `::test_keys_in_the_input_…`, `::test_message_before_the_reply_…`, `::test_confirm_that_arrives_after_the_message` | No key or message confirms; the block after a crossed Send and Confirm | Page 4d89b62 |
| BR-12, BR-20, BR-31, BR-34 | BR, the tests with these marks | Restart, old epoch, lost answers, failed reads, saved and cancelled, one Retry, new chat | Page 4d89b62; `::test_late_read_failure_does_not_appear_in_a_new_chat` passed at once in 82b90af |
| NFR-09, NFR-10 | BR `::test_state_is_accessible_and_fits_the_window` | Eight states at 320 and 1280 px, 100% and 200% text: axe, no horizontal scroll, focus, heading in view | Page 4d89b62 |

**Protections removed one at a time**, each on an own clone of c5c0ce3. 28 removals. 27 were noticed at once. One was not: "a late reply stays out of a new chat". The test of it could not fail, because Send had already closed the review. I added a test (82b90af) and repeated this removal: noticed. Two controls without a change passed.

| Side | Removed | A test that failed |
|---|---|---|
| Server | Review ID at Confirm; at Back | D `::test_other_open_review_stays_open` |
| Server | Epoch | D `::test_old_epoch_and_unknown_session_get_closed` |
| Server | `last_confirmed`; its comparison with the ID | D `::test_confirm_saves_the_reservation_one_time`; R `::test_earlier_confirmed_review_is_closed` |
| Server | Check in the transaction | `integration/test_schedule_writes.py::test_check_refuses_a_taken_slot_without_the_index` |
| Server | Unique index | `integration/test_schedule_writes.py::test_index_refuses_a_taken_slot_that_the_check_does_not_see` |
| Server | Rollback (made a COMMIT) | `integration/test_schedule_failures.py::test_failure_at_each_statement_changes_nothing` |
| Server | Review kept after a failure; review ended after a result | D `::test_change_that_cannot_be_saved_keeps_the_review`; `::test_slot_that_was_taken_before_confirm` |
| Server | Close at Send | D `::test_decision_during_a_message_gets_closed` |
| Page | Review ID; epoch in the request | BR `::test_confirm_replaces_…`; `::test_review_shows_…` |
| Page | Review kept after a failure | BR `::test_change_that_is_not_saved` |
| Page | Close at Send | BR `::test_message_ends_the_review_at_once` |
| Page | Order of the replies: late failure; late "closed"; saved after cancelled; first reply after the second | BR `::test_late_failure_…`; `::test_back_and_confirm_…`; `::test_cancelled_booking_…`; `::test_second_press_shows_…` |
| Page | "May be saved" for a Confirm on its way; for a lost answer | BR `::test_message_before_the_reply_…`; `::test_message_after_no_answer_…` |
| Page | Alert and Retry removed at Send; at the end of the review | BR `::test_end_of_the_review_removes_its_alert` (twice) |
| Page | Late reply stays out of a new chat | BR `::test_late_read_failure_…` |
| Page | Focus stays in the input; cancelled booking is not blue | BR `::test_message_before_the_reply_…`; `::test_booking_that_was_cancelled_…` |

The two page removals of the review ID and the epoch leave the field out. A page that sends the ID of another review, or a fixed epoch 1, cannot be told apart in M5: only one block has buttons, and each session of the page has epoch 1 until the member selector exists.

**Pictures**, compared with screens 01, 07, 07b, 07c, 10b and 14b: `/tmp/m5-screens/`, review, booked, booked-again, closed, taken, not-saved, and also closed-later, replaced and no-answer, at 1280 and 320 px. The only differences that I saw are the member selector and Reset, which are not built yet, the sample data and earlier messages, and the focus ring after Send.

Files changed outside the expected list:

- `web/app.js` is split into modules without a build step: `dom.js` (elements and values), `draw.js` (turns and blocks), `requests.js`, `conversation.js` (list of turns and the one alert), `reviews.js` (a review and its end), `app.js` (session, start content, input, messages).
- `README.md`: status line.
- `tests/conftest.py`: the fixture `faults`, before in three files. `tests/support/screen.py`: held replies, and the comparison with an approved screen, before in `test_schedule_answers.py`. That file has an own assertion for the no-break space, which the shared comparison ignores.
- `tests/api/test_http.py`: the list of scripts. `tests/browser/test_page.py`: the line of 8.1 is no longer tested for a reservation, because the page draws it.

Contract gaps found:

- Send while a Confirm has no reply yet: `closed_by_message_text` says "Nothing was booked.", which can be false. The page then says "You sent a new message. The change may be saved." until the reply is there. This departs from the brief, which names `closed_by_message_text` for each Send. The words are from the alert of 14e.
- No answer to Back has no text. The page uses the text for a message, without Retry, as the brief says.
- A second Confirm that cannot read the saved booking: the blue block stays, and the alert "Schedule not available" follows with Retry of the same Confirm.
- Closed for an unknown reason (restart, old epoch): heading "Review closed", the slot, and the text of the reply. No screen shows it.

Not done or not sure: AC-007-01 and AC-008-01 are probabilistic and were not run, because they need the live model.

Evaluation content seen: no. A plain listing of `/tmp` showed the name of one folder, `eval-a1`; it was not opened.

## Second round, after the first review

Commit: 11bd5b2 (the commit after it adds only this part)    check.py: exit 0, 1428 passed (1227 without a browser, 201 in the browser), 0 skipped. `tests/meta`: exit 0, 2 passed. Each on an own clean clone.

A review on the page now has one end (`#end`) and one failure (`#failure`), and the block and its alert are drawn from them. Before, it had separate flags. Its alert belongs to the review. `conversation.js` has only the list and the input; `app.js` removes the Retry of a message.

| Finding | Tests in BR | Failed first |
|---|---|---|
| 1 Lost answer forgotten | `::test_failed_confirm_does_not_end_the_doubt`, `::test_failed_confirm_after_the_message_…`, `::test_retry_that_is_not_saved_…`, `::test_closed_answer_to_retry_…` | b92de7b; the order "lost last" passed at once |
| 2 Lost answer, then Back | `::test_back_after_a_lost_answer`, `::test_back_while_a_confirm_has_no_answer_yet` | b92de7b |
| 3 Focus taken from a newer review | `::test_answer_of_an_earlier_review_leaves_the_newer_one` | b92de7b |
| 4 Retry of a newer message removed | `::test_late_answer_keeps_the_retry_of_a_newer_message[not read]` | b92de7b |
| 5 Rules without a test | `::test_two_failed_confirms_have_one_alert`; finding 4 `[saved, lost]`; `::test_alert_is_away_while_retry_waits`; finding 3 | The first two passed at once |

**Removals in the page state** (`reviews.js`, `conversation.js`, and the lines of `app.js` that end a review or remove a Retry), one at a time, against `test_reservations.py` and `test_page.py`. On 83dbc36: 71 removals or changes, 14 not noticed; the control passed. Then, in 11bd5b2:

- Four of the 14 concerned three pieces of code that nothing needs any more, and I deleted them: the check that the turn is still in the page, the special case for the sentence of a cancelled booking, and the `kind` of the end by message.
- The other ten have a test or an assertion now. I repeated these ten, and three beside the changed lines, on 11bd5b2: all noticed, and the control passed. The others were not repeated.

Not noticed at first, and tested now: a decided review with another Confirm on its way; the count of Confirms, not only a flag; focus that is nowhere; focus in the alert; the alert "still open" after a closed answer, in both orders (two lines); the turn ID of the result; a loss after a saved answer; kind and turn ID of the alert; an alert that stays is not made again.

My reading of C-06, for a case that it does not name: after a lost answer, a Confirm that gets "closed", for example after a restart, does not say what was saved. So the block says "The change may be saved." and Retry stays, although this Retry can get the same answer each time. A new message ends it.

If an answer is lost and the Retry gets "not saved", the alert says "No answer" again, not "Change not saved", as C-06 asks.

The pictures were not made again. The new text "This review is closed. The change may be saved." has no picture; it uses the block of `closed-later`.
