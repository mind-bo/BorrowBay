# Builder report: M9, demo control and log

Commit: fb89bac, with the accepted M8 merged (the commit after it adds only this line)    check.py: exit 0, 2913 passed (2378 without a browser, 535 in the browser), 0 skipped    tests/meta: exit 0, 2 passed

The first full run (8c8d8eb) failed: a new test read the start content before it was there. A second new test failed one time under load. Both faults were in the tests; the second one passed 16 more runs with two processes after its repair.

Run on a clean clone: `uv sync --locked`, `uv run python scripts/check.py --browser-channel chrome`. At the same time on a second clean clone: `uv run pytest tests/meta --browser-channel chrome`. No live call was made.

## The criteria

All 59 hold now and have a test with their number. 22 held already (US-024), 6 were built in part A (US-025), 31 needed a control on the page (part B).

| Criterion | Short name | State | Tests |
|---|---|---|---|
| AC-021-01 | Show Maya as the member on the first load | Server held already, page built in part B | `test_demo_control::test_first_member_is_maya`, `browser/test_demo_control::test_first_load_has_the_member_selector` |
| AC-021-02 | Show the new member after the switch | Server held already, page built in part B | `test_demo_control::test_switch_closes_the_review_and_clears_the_context`, `browser/test_demo_control::test_switch_clears_the_chat` |
| AC-021-03 | Change the member without a sign-in | Server held already, page built in part B | `test_demo_control::test_switch_closes_the_review_and_clears_the_context`, `browser/test_demo_control::test_first_load_has_the_member_selector`, `browser/test_demo_control::test_switch_clears_the_chat` |
| AC-021-04 | Remove the conversation of the previous member | Built in part B | `browser/test_demo_control::test_switch_clears_the_chat` |
| AC-021-05 | Remove the last instrument, date and slot | Server held already, page built in part B | `test_decision_turns::test_switch_and_reset_clear_each_field`, `test_decision_turns::test_switch_clears_the_session`, `test_demo_control::test_switch_closes_the_review_and_clears_the_context` |
| AC-021-06 | Close an open review and save nothing | Server held already, page built in part B | `test_decision_turns::test_switch_clears_the_session`, `test_demo_control::test_switch_closes_the_review_and_clears_the_context`, `browser/test_demo_control::test_switch_clears_the_chat` |
| AC-021-07 | Save nothing for a Confirm of the closed review | Server held already, page built in part B | `test_decision_turns::test_switch_clears_the_session`, `test_demo_control::test_switch_closes_the_review_and_clears_the_context` |
| AC-021-08 | Save nothing for a repeated Confirm after the switch | Server held already, page built in part B | `test_decision_turns::test_switch_clears_the_session`, `test_demo_control::test_repeated_confirm_after_a_switch_names_no_booking`, `browser/test_demo_control::test_late_answer_to_confirm_does_not_appear` |
| AC-021-09 | Use the new member for the next requests | Server held already, page built in part B | `test_decision_turns::test_reply_after_a_switch_or_a_reset_is_discarded`, `test_demo_control::test_next_requests_are_of_the_new_member`, `browser/test_demo_control::test_switch_clears_the_chat` |
| AC-021-10 | Show no data of the previous member in a late reply | Server held already, page built in part B | `test_decision_turns::test_reply_after_a_switch_or_a_reset_is_discarded`, `test_demo_control::test_late_reply_has_no_content_and_the_next_message_works`, `browser/test_demo_control::test_late_reply_does_not_appear`, `browser/test_demo_control::test_late_answer_to_confirm_does_not_appear` |
| AC-021-11 | Do not restore the conversation when the first member returns | Server held already, page built in part B | `test_decision_turns::test_switch_clears_the_session`, `test_demo_control::test_first_member_returns_to_an_empty_session`, `browser/test_demo_control::test_first_member_returns_to_an_empty_chat` |
| AC-021-12 | Keep the review open when the member does not change | Server held already, page built in part B | `test_decision_turns::test_selecting_the_current_member_changes_nothing`, `test_demo_control::test_same_member_keeps_the_review_open`, `browser/test_demo_control::test_same_member_changes_nothing` |
| AC-021-13 | Discard a late reply and make Send available | Server held already, page built in part B | `test_decision_turns::test_reply_after_a_switch_or_a_reset_is_discarded`, `test_demo_control::test_late_reply_has_no_content_and_the_next_message_works`, `browser/test_demo_control::test_late_reply_does_not_appear`, `browser/test_demo_control::test_late_reply_does_not_end_the_wait_of_the_next_message`, `browser/test_demo_control::test_late_reply_before_the_answer_to_the_switch` |
| AC-021-14 | Clear the message input | Built in part B | `browser/test_demo_control::test_switch_clears_the_chat` |
| AC-021-15 | State the effect of a switch before the switch | Built in part B | `browser/test_demo_control::test_first_load_has_the_member_selector` |
| AC-022-01 | Ask for a confirmation before the Reset | Built in part B | `browser/test_demo_control::test_reset_asks_first` |
| AC-022-02 | Keep all data when the operator does not confirm | Built in part B | `browser/test_demo_control::test_keep_bookings_changes_nothing` |
| AC-022-03 | Restore the starting schedule | Server held already, page built in part B | `test_demo_control::test_reset_restores_the_starting_schedule`, `browser/test_demo_control::test_confirmed_reset_starts_the_demo_again` |
| AC-022-04 | Restore a cancelled starting booking with the same ID | Server held already, page built in part B | `test_demo_control::test_reset_restores_a_cancelled_booking_in_its_slot`, `browser/test_demo_control::test_confirmed_reset_starts_the_demo_again` |
| AC-022-05 | Restore a starting booking when another booking has its slot | Server held already, page built in part B | `test_demo_control::test_reset_restores_a_cancelled_booking_in_its_slot` |
| AC-022-06 | Clear the session | Server held already, page built in part B | `test_demo_control::test_reset_clears_the_session_and_closes_its_review`, `browser/test_demo_control::test_confirmed_reset_starts_the_demo_again` |
| AC-022-07 | Save nothing for a Confirm of a review that the Reset closed | Server held already, page built in part B | `test_decision_turns::test_reset_restores_the_schedule_and_clears_the_session`, `test_demo_control::test_reset_clears_the_session_and_closes_its_review`, `test_two_sessions::test_reset_ends_the_reviews_of_both` |
| AC-022-08 | Save nothing for a repeated Confirm after the Reset | Server held already, page built in part B | `test_demo_control::test_repeated_confirm_after_a_reset_saves_nothing` |
| AC-022-09 | Say that the demo is reset | Server held already, page built in part B | `test_demo_control::test_reset_clears_the_session_and_closes_its_review`, `browser/test_demo_control::test_confirmed_reset_starts_the_demo_again` |
| AC-022-10 | Select Maya after the Reset | Server held already, page built in part B | `test_demo_control::test_reset_restores_the_starting_schedule`, `browser/test_demo_control::test_confirmed_reset_starts_the_demo_again` |
| AC-022-11 | Discard a late reply and make Send available | Server held already, page built in part B | `test_demo_control::test_late_reply_has_no_content_and_the_next_message_works`, `browser/test_demo_control::test_late_reply_does_not_appear`, `browser/test_demo_control::test_late_reply_does_not_end_the_wait_of_the_next_message` |
| AC-022-12 | Clear the message input | Built in part B | `browser/test_demo_control::test_confirmed_reset_starts_the_demo_again` |
| AC-022-13 | Say that nothing changed when the Reset is not saved | Server held already, page built in part B | `test_demo_control::test_reset_that_is_not_saved_can_be_sent_again`, `browser/test_demo_control::test_reset_that_is_not_saved_offers_retry` |
| AC-022-14 | Complete the Reset after Retry | Server held already, page built in part B | `test_demo_control::test_reset_that_is_not_saved_can_be_sent_again`, `browser/test_demo_control::test_reset_that_is_not_saved_offers_retry` |
| AC-023-05 | Show the start content for each empty conversation | Built in part B | `browser/test_demo_control::test_switch_clears_the_chat`, `browser/test_demo_control::test_confirmed_reset_starts_the_demo_again`, `browser/test_demo_control::test_start_content_that_came_after_the_first_message` |
| AC-024-01 | Create one entry for each member message | Held already | `test_schedule_turns::test_operation_without_a_review` |
| AC-024-02 | Create one entry for each Confirm | Held already | `test_decision_turns::test_confirm_saves_the_reservation_one_time` |
| AC-024-03 | Create one entry for each Back | Held already | `test_decision_turns::test_back_closes_the_review` |
| AC-024-04 | Create one entry for a turn that ends in an LLM failure | Held already | `test_request_log::test_entry_without_an_operation`, `test_session_state::test_failure_keeps_the_state_and_retry_uses_it` |
| AC-024-05 | Create one entry for a repeated Confirm | Held already | `test_decision_turns::test_confirm_saves_the_reservation_one_time` |
| AC-024-06 | Create no entry for a member switch or a Reset | Held already | `test_decision_turns::test_switch_clears_the_session`, `test_decision_turns::test_reset_restores_the_schedule_and_clears_the_session` |
| AC-024-07 | Give each entry its own request ID | Held already | `test_decision_turns::test_confirm_saves_the_reservation_one_time`, `test_request_log::test_message_that_is_not_handled_has_no_entry`, `test_request_log::test_each_entry_has_its_own_id`, `test_schedule_turns::test_operation_without_a_review` |
| AC-024-08 | Trace a rule answer to its sources | Held already | `test_rule_turns::test_answer_has_its_statements_and_its_sources` |
| AC-024-09 | Trace a request to the proposed operation and the decision | Held already | `test_request_log::test_entry_has_the_values_of_the_proposal`, `test_schedule_turns::test_operation_without_a_review` |
| AC-024-10 | Trace a confirmed change to the changed booking | Held already | `test_decision_turns::test_confirm_saves_the_reservation_one_time` |
| AC-024-11 | Trace a Confirm that saves nothing to its decision | Held already | `test_decision_turns::test_slot_that_was_taken_before_confirm`, `test_decision_turns::test_change_that_cannot_be_saved_keeps_the_review` |
| AC-024-12 | Create one entry for each Retry | Held already | `test_session_state::test_failure_keeps_the_state_and_retry_uses_it` |
| AC-024-13 | Use empty values for items that do not apply | Held already | `test_schedule_turns::test_operation_without_a_review` |
| AC-024-14 | Name no affected record when no booking changes | Held already | `test_schedule_turns::test_operation_without_a_review` |
| AC-024-15 | Keep the entries after a Reset | Held already | `test_decision_turns::test_reset_restores_the_schedule_and_clears_the_session` |
| AC-024-16 | Save a confirmed change when the log entry cannot be written | Held already | `test_decision_turns::test_decisions_have_their_result_without_a_log` |
| AC-024-17 | Create no entry for a Retry of a Reset | Held already | `test_decision_turns::test_reset_restores_the_schedule_and_clears_the_session`, `test_demo_control::test_reset_that_is_not_saved_can_be_sent_again`, `browser/test_demo_control::test_reset_that_is_not_saved_offers_retry` |
| AC-024-18 | Create one entry for a Retry of a Confirm | Held already | `test_decision_turns::test_change_that_cannot_be_saved_keeps_the_review` |
| AC-024-19 | Name the document search after a failure of a later LLM call | Held already | `test_rule_turns::test_failure_of_the_second_call_and_retry` |
| AC-024-20 | Record a Confirm that cannot save its change | Held already | `test_decision_turns::test_change_that_cannot_be_saved_keeps_the_review` |
| AC-024-21 | Answer a message when the log entry cannot be written | Held already | `test_request_log::test_message_has_its_result_without_a_log` |
| AC-024-22 | Close a review with Back when the log entry cannot be written | Held already | `test_decision_turns::test_decisions_have_their_result_without_a_log` |
| AC-025-01 | Give the log as JSON | Built in part A | `test_export_log_command::test_export_has_each_entry_one_time` |
| AC-025-02 | Export each entry one time | Built in part A | `test_export_log_command::test_export_has_each_entry_one_time` |
| AC-025-03 | Export the five data items of each entry | Built in part A | `test_export_log_command::test_export_has_each_entry_one_time` |
| AC-025-04 | Change no booking and create no log entry | Built in part A | `test_export_log_command::test_export_has_each_entry_one_time` |
| AC-025-05 | Write a JSON file to the project folder | Built in part A | `browser/test_demo_control::test_first_load_has_the_member_selector`, `test_export_log_command::test_export_has_each_entry_one_time` |
| AC-025-06 | Export an empty log as an empty list | Built in part A | `test_export_log_command::test_empty_log_gives_an_empty_list` |
| AC-028-07 | Remove the evidence with the conversation | Server held already, page built in part B | `test_demo_control::test_result_of_a_switch_or_a_reset_has_no_evidence`, `browser/test_demo_control::test_evidence_ends_with_the_chat` |

## Requirements over all parts (part C)

These tests came after the code, and all of them passed at once. The removals show that each can fail. Tests that existed before are not repeated here.

| Requirement | New tests | What they compare |
|---|---|---|
| NFR-03 | `test_privacy` (3 tests, for Maya and for Leo) | All kinds of reply of the contract, each log entry and each call of the model: no name, booking ID or session of the other member. An ID of the other member gets the text of an unknown one |
| NFR-06 | `test_values_of_the_model` (3 tests) | Wrong, extreme and additional values of `propose`, `compose` and `verify`: no review, no change, never shown |
| NFR-07 | `browser/test_journey` | The exported log against each step of the journey |
| NFR-09 | `browser/test_accessibility` | Order of the focus, skip link, focus in the dialog, outline, Shift+Tab to Confirm with 1, 3, 8 and 12 lines; axe and width for waiting, errors, closed review, dialog and notices at 320 and 1280 px with 100% and 200% text |
| NFR-10 | `browser/test_accessibility` | `borrowbay.css` is the approved file; the input grows line by line to 8 and then scrolls, also without `field-sizing` |
| ENB-02 | `test_export_log_command::test_export_needs_no_key_and_never_shows_it` (part A) | No key in the export or in the output, also with a wrong setting |
| UJ-01 (Q-87) | `browser/test_journey` | The journey of the PRD in one conversation: six messages, two Confirms, only the 10:00 booking is cancelled, every element ID is there once |

Part C found no fault in the product.

## Findings

| Finding | What was done | Test |
|---|---|---|
| `BORROWBAY_LAB_ZONE` | The setting, its check and its line in `.env.example` are gone. A `.env` that still has it does not stop the start | `test_settings::test_name_that_is_no_setting_is_left_out` |
| `landmark-unique` | Every block of the conversation has `role="group"`, so equal blocks are no landmarks. Two closed reviews had the same fault as two alerts. The log announces them as before | `test_page::test_equal_blocks_in_one_conversation_are_accessible` |
| Waiting message and Reset | The notice of screen 12e comes with the late reply, and the page starts a new chat. The contract permits it: the reply is discarded, and only the end of the chat is shown | `test_page::test_reset_of_another_session_ends_a_chat_that_waits` |

These tests and those of the export failed first in 37ad1d2; the code is 8f1b49a.

### Findings of the review at fb2108a

The coordinator decided the rules in C-06. The tests are in `browser/test_demo_control`. Those of the first three findings failed first in 1fa90f8; the code is 18d3911.

| Finding | What was done | Test |
|---|---|---|
| F-M9-01, major: a Reset after a restart did not reset | The page ends the old chat, starts a new session and sends the Reset once more. If that fails, the dialog stays with its error and Retry | `test_reset_after_a_restart_resets`, `test_reset_after_a_restart_that_fails_offers_retry` (no new session, no answer, ended again), `test_reset_without_an_answer_offers_retry` |
| F-M9-02: a waiting switch blocked the dialog | Keep bookings and Escape close it at once. A confirmed Reset waits for the switch | `test_reset_waits_for_the_answer_to_a_switch`, `test_keep_bookings_works_during_a_switch` |
| F-M9-03: ended chat without a new session showed the old member | The selector shows the first member, Maya | `test_ended_chat_without_a_new_session_shows_the_first_member` |
| F-M9-04 and F-M9-50: four removals that no test noticed | Three have a test. The focus after Keep bookings came from the browser already, so the line is gone | `test_retry_of_a_message_during_a_switch_sends_nothing`, `test_second_switch_during_a_switch_makes_one_request`, `test_failure_of_a_reset_opens_a_dialog_that_the_browser_closed` |

An older test, `test_reset_that_is_not_saved_offers_retry`, failed one time under load: it ended the planted fault before the Reset had its answer. It now waits for that answer.

## Removals

Part A: 46, one at a time, on own clones, with a control for each group of tests. All were noticed in the end: first member is Leo; member stays; context stays; review stays; last confirmed stays; epoch stays and turn stays; late reply is used; same member restarts; reset only restarts this session; reset keeps the schedule; failed reset clears the sessions; text of the reset; text of the switch; text of a failed reset; closed review saves; entry for a switch; entry for a reset; reset deletes the log; no entry for a message; two entries for a decision; same request ID; same request ID of messages; no sources in the log; sources that were not cited; no operation in the log; operation at Confirm; no changed booking; changed booking of a message; decision of a conflict; decision of a storage failure; decision of a failure; refusal without its word; write error of the log goes on; order of the export; lines and no list; entry twice; absent log is an error; nothing written for an empty log; broken line left out; direct write; export makes an entry; export starts the application; key in the output; export over the log; blocks are landmarks; no notice after another Reset.

"Same request ID" (of a Confirm) and "direct write" were not noticed at first. Their checks came then.

Part B, on the page: 35, all noticed in the end: no effect named; last member first; name not changed; turns stay; input stays; no notice; no start content; old session goes on; late reply shown; late reply before the switch; Send stays closed; late Confirm shown; same member is a switch; evidence stays; new name before the answer; no word after a lost switch; Send during a switch; Reset does not ask; not modal; other effect named; Keep resets; Escape is not handled; Escape during the request; Keep during the request; focus after Keep; focus after Reset; dialog closes after a failure; no Retry; text of a failure left out; no answer says nothing changed; old failure in a new dialog; Retry out of the window; two requests; ended session after a Reset; export button. "Late reply before the switch" was not noticed at first; the test now also counts the new sessions. A check in the page for the same member had no effect, because the server has it, so I removed it. `autofocus` on Keep bookings has no effect of its own, because it is the first button; it stays as on the screen.

Part C: 26, all noticed. A name or an ID of the other member in a reply, in the lookup or in a call (4); a value that is not checked: type, date, time, duration, text for a number, slot rules, source, number of results; an unknown key as an error; focus order, skip link, modal dialog, height of the input, outline, two widths, one more style rule, ten lines, no script for the height; in the journey: time of the cancellation, equal IDs, changed booking not in the log.

Repair after the review: 14, all noticed in the end: other member after the end of a chat; no second Reset; a chat that ended again counts as a Reset; its text in the dialog; no wait for the switch; second press sends; a closed dialog still sends; a dialog that was opened again still sends; Keep waits for the switch; Keep during the request; press during the request; Retry of a message during a switch; second switch; dialog stays closed after a failure. "A closed dialog still sends" and "press during the request" were not noticed at first. Their checks came then.

## Choices

- A line that is no entry, at any place of the log, stops the export: exit code 1, its number on stderr, nothing written.
- The export file must not be the database, the log or the index. A setting that says so stops the start.
- **Switch:** the selector keeps the old name until the server answers. Then the new name, the empty chat and the notice come together. Send does nothing in between.
- **No answer to a switch:** name and chat stay, and the notice says "BorrowBay did not answer. Select the member again." This is now in the contract (C-06, C-12). If the server did switch, the next action ends the chat with the notice of 12e.
- **Reset of a session that has ended:** the page behind the dialog shows the ended chat (12e, Maya) as soon as it knows of it. If the second Reset fails, that page stays behind the dialog.
- **A chat that ends again before the second Reset:** the dialog says that BorrowBay did not answer, with Retry. The page does not try a third time.
- **Keep bookings or Escape while a confirmed Reset waits for a switch** withdraws the Reset. The buttons do not change while it waits, because no screen has such a state.
- **During the request of a Reset itself**, Keep bookings and Escape do nothing, because it is too late to keep them.
- **At 320 px**, the page stays at the notice after a Reset, and the input has the focus below the window. The coordinator accepted this.

## Known limits

- If the application is killed while it writes an entry, the line stays incomplete. The export then stops and names it, and someone must delete that line (README). The next entry starts a new line, so only the broken one is lost (`test_request_log::test_entry_after_a_broken_line_has_its_own_line`, which failed first).
- A value of the model that the log keeps, such as the instrument, can have words of the member (C-01, C-07).
- WCAG with a screen reader and with the zoom of a browser needs a person (M10).

## Differences from the screens

- `role="group"` on the blocks (part A). `value` on the options and `autocomplete="off"` on the selector.
- In the dialog, `autofocus` stays on Keep bookings after a failure. The script gives the focus to Retry, as on 14c and 14f.
- `borrowbay.css` did not change.

Evaluation content seen: no
