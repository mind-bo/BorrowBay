# Builder report: M8, conversation

Commit: 2927efd (the commit after it adds only this line)    check.py: exit 0, 2770 passed (2317 without a browser, 453 in the browser), 0 skipped    tests/meta: exit 0, 2 passed

Run on a clean clone: `uv sync --locked`, `uv run python scripts/check.py --browser-channel chrome`. At the same time on a second clean clone: `uv run pytest tests/meta --browser-channel chrome`. No live call was made.

**Result:** all 59 DETERMINISTIC criteria, NFR-04 and NFR-05 already held in the server and on the page. Few of them had a test with their number, so each has one now. Missing were the four findings, and one gap that I found: two quick presses of Retry made two requests.

## Findings

Their tests failed first in e8fbb54; the code is e96ce6b.

| Finding | Test (file::name) | What the test compares |
|---|---|---|
| F-A4-55 | `tests/api/test_several_searches.py`; `tests/unit/test_reply_parsing.py::test_only_searches_are_several_searches` | Several searches give one answer to the joined questions; the instrument, the calls and the log; a mix with another operation still runs nothing |
| F-M0-06 | `tests/browser/test_page.py::test_message_during_an_earlier_one_can_be_sent_again` | The text, Retry with the same text as a new message, again while the server works, then the answer; the message is there once; focus; axe |
| F-M3-07 | `tests/api/test_cancelled_requests.py::test_request_cancelled_several_times_at_its_start_frees_the_session` | The session is free after one, two and three cancels |
| F-A5-63 | `tests/browser/test_answer_evidence.py::test_comma_after_a_source_stays_with_it` | The comma is on the line of its ID |
| Two presses of Retry | `tests/browser/test_page.py::test_two_quick_presses_of_retry_make_one_turn` | One request, one answer |

## The criteria

A = `tests/api/test_conversation.py`, B = `tests/browser/test_conversation.py`. These tests came in 4afbb02 and passed without a change of the product. That each can fail is shown by the removals below. A criterion with A only is a rule of the server; the page shows the reply that other tests cover.

| Criterion | Short name | Test |
|---|---|---|
| AC-015-07 | Keep only the last instrument, date and slot | A `::test_only_the_last_slot_is_kept` |
| AC-015-08 | Take the context from the booking on a cancellation review | A `::test_cancellation_review_gives_the_slot_of_its_booking` |
| AC-015-09 | Keep the context after a review ends | A `::test_context_stays_after_a_review` |
| AC-015-10 | Ask for no detail that the context gives | A `::test_reference_to_the_last_slot_opens_the_review` |
| AC-015-11 | Keep the question, the evidence and the decision in one pane | B `::test_question_evidence_and_decision_are_in_one_pane` |
| AC-015-12 | Keep the date and the slot when only the instrument is new | A `::test_new_instrument_keeps_the_last_time` |
| AC-015-13 | Clear the slot after a request that a slot rule refuses | A `::test_broken_slot_rule_clears_the_last_slot` |
| AC-015-14 | Keep the context after a booking list or a lookup | A `::test_list_and_lookup_keep_the_context` |
| AC-015-16 | Clear the slot after an availability question that breaks a slot rule | A `::test_broken_slot_rule_clears_the_last_slot` |
| AC-016-05 | Use tomorrow and one hour for an availability check | A `::test_tomorrow_and_one_hour_are_used_without_a_question` |
| AC-016-06 | Use tomorrow and one hour for a reservation request | A `::test_tomorrow_and_one_hour_are_used_without_a_question` |
| AC-016-07 | Ask for a missing time before a lookup | A `::test_missing_detail_gives_one_question` |
| AC-016-08 | Ask for a missing instrument before a lookup | A `::test_missing_detail_gives_one_question`; B `::test_missing_details_are_asked_for_and_completed` |
| AC-016-09 | Ask one question for a missing instrument and time | A `::test_missing_detail_gives_one_question`; B `::test_missing_details_are_asked_for_and_completed` |
| AC-016-11 | Complete the same request after the answer | A `::test_answer_to_the_question_opens_the_review`; B `::test_missing_details_are_asked_for_and_completed` |
| AC-016-12 | Ask for the time when the context has an earlier time | A `::test_missing_detail_gives_one_question` |
| AC-016-13 | Ask for the instrument when the context has an earlier instrument | A `::test_missing_detail_gives_one_question` |
| AC-017-01 | Close a reservation review before the new message is handled | A `::test_message_closes_the_review_before_its_reply`; B `::test_message_closes_the_review_at_once` |
| AC-017-02 | Close a cancellation review before the new message is handled | A `::test_message_closes_the_review_before_its_reply`; B `::test_message_closes_the_review_at_once` |
| AC-017-03 | Keep the closed review as a record with the reason | A `::test_review_gives_the_reason_of_its_end_by_a_message`; B `::test_message_closes_the_review_at_once` |
| AC-017-04 | Save nothing for a typed confirmation | A `::test_typed_confirmation_saves_nothing`; B `::test_message_closes_the_review_at_once` |
| AC-017-05 | Do not change the open review by a message | A `::test_only_the_newer_review_can_be_decided`; B `::test_newer_review_is_the_only_open_one` |
| AC-017-06 | Keep only one review open | A `::test_only_the_newer_review_can_be_decided`; B `::test_newer_review_is_the_only_open_one` |
| AC-017-07 | Keep the review closed when the new message opens no review | A `::test_refused_request_leaves_no_review_open` |
| AC-017-08 | Save nothing for a Confirm of the closed review | A `::test_message_closes_the_review_before_its_reply` |
| AC-017-09 | Do not apply a Confirm of the closed review to the open review | A `::test_only_the_newer_review_can_be_decided` |
| AC-017-10 | Keep the review open without a time limit | B `::test_review_stays_open_without_a_time_limit` |
| AC-017-11 | Keep the review open after Send with an empty input | B `::test_empty_message_leaves_the_review_open` |
| AC-017-12 | Do not apply a Back of the closed review to the open review | A `::test_only_the_newer_review_can_be_decided` |
| AC-018-01 | Show the message and a waiting state | B `::test_page_waits_for_one_reply_and_keeps_what_is_typed` |
| AC-018-02 | Send no second message while the reply is pending | B `::test_page_waits_for_one_reply_and_keeps_what_is_typed` |
| AC-018-03 | Let the member type while the reply is pending | B `::test_page_waits_for_one_reply_and_keeps_what_is_typed` |
| AC-018-04 | Keep the waiting state until a rule question has its answer | B `::test_page_waits_until_the_last_call_of_a_rule_question` |
| AC-018-05 | End the waiting state when the reply arrives | B `::test_page_waits_for_one_reply_and_keeps_what_is_typed` |
| AC-018-06 | End the waiting state when the request fails | B `::test_error_replaces_the_waiting_line_after_each_attempt` |
| AC-019-01 | Show an error and Retry when the LLM is not available | A `::test_failure_of_a_call_changes_nothing_and_can_be_retried`, `::test_failure_of_the_plan_is_no_error`; B `::test_error_replaces_the_waiting_line_after_each_attempt` |
| AC-019-02 | Show an error and Retry after a timeout | A `::test_failure_of_a_call_changes_nothing_and_can_be_retried`; B `::test_late_reply_of_the_model_changes_nothing` |
| AC-019-03 | Show an error and Retry for a response that is not valid | A `::test_failure_of_a_call_changes_nothing_and_can_be_retried`; B `::test_error_replaces_the_waiting_line_after_each_attempt` |
| AC-019-04 | Show an error and Retry when the compose call fails | A `::test_failure_of_a_call_changes_nothing_and_can_be_retried`; B `::test_failure_of_a_later_call_shows_no_part_of_an_answer` |
| AC-019-05 | Keep the schedule unchanged after a failure | A `::test_failure_of_a_call_changes_nothing_and_can_be_retried`; B `::test_review_stays_closed_after_a_failure` |
| AC-019-06 | Repeat the same message with Retry | A `::test_failure_of_a_call_changes_nothing_and_can_be_retried`; B `::test_retry_repeats_the_message_and_shows_it_one_time` |
| AC-019-07 | Keep the earlier review closed when the new message fails | A `::test_failure_of_a_call_changes_nothing_and_can_be_retried`; B `::test_review_stays_closed_after_a_failure` |
| AC-019-08 | Confirm a reservation while the LLM is not available | A `::test_decision_makes_no_call_of_the_model`; B `::test_decisions_work_without_the_model` |
| AC-019-09 | Confirm a cancellation while the LLM is not available | A `::test_decision_makes_no_call_of_the_model`; B `::test_decisions_work_without_the_model` |
| AC-019-10 | Use Back while the LLM is not available | A `::test_decision_makes_no_call_of_the_model`; B `::test_decisions_work_without_the_model` |
| AC-019-11 | Show an error for an empty answer from the compose call | A `::test_failure_of_a_call_changes_nothing_and_can_be_retried`; B `::test_failure_of_a_later_call_shows_no_part_of_an_answer` |
| AC-019-12 | Offer Retry again after a failed Retry | A `::test_failure_of_a_call_changes_nothing_and_can_be_retried`; B `::test_error_replaces_the_waiting_line_after_each_attempt` |
| AC-019-13 | Remove Retry from an earlier error | B `::test_earlier_error_stays_without_its_retry` |
| AC-019-14 | Discard a reply that arrives after the timeout | B `::test_late_reply_of_the_model_changes_nothing` |
| AC-019-15 | Show an error for an answer that names no passage | A `::test_answer_with_a_wrong_source_is_not_usable`; B `::test_failure_of_a_later_call_shows_no_part_of_an_answer` |
| AC-019-16 | Show an error for an answer that names a passage that the search did not return | A `::test_answer_with_a_wrong_source_is_not_usable`; B `::test_failure_of_a_later_call_shows_no_part_of_an_answer` |
| AC-019-17 | Accept the fixed sentence without a named passage | A `::test_fixed_sentence_needs_no_source` |
| AC-020-02 | Run no operation when the response contains two operations | A `::test_two_operations_run_none`; B `::test_texts_of_what_did_not_run_have_the_approved_markup` |
| AC-020-03 | Run no operation outside the five operations | A `::test_other_operation_does_not_run` |
| AC-020-04 | Do not use an instrument that does not exist | A `::test_unknown_instrument_gives_the_list`; B `::test_texts_of_what_did_not_run_have_the_approved_markup` |
| AC-020-05 | Save nothing for a proposed operation | A `::test_no_operation_saves_a_change` |
| AC-020-06 | Require Confirm when the message asks to skip it | A `::test_message_cannot_skip_confirm`; B `::test_message_cannot_skip_confirm` |
| AC-020-07 | Ignore a member ID from the LLM | A `::test_member_comes_from_the_selector_only` |
| AC-020-08 | Ignore a member name in the message | A `::test_member_comes_from_the_selector_only`; B `::test_texts_of_what_did_not_run_have_the_approved_markup` |
| NFR-04 | Confirm and Back work while the LLM is not available | A `::test_decision_makes_no_call_of_the_model`; B `::test_decisions_work_without_the_model` |
| NFR-05 | An LLM failure does not change the schedule, and the member can retry | A `::test_failure_of_a_call_changes_nothing_and_can_be_retried` |

## Removals

48, one at a time, on an own clone. Each was noticed, and the same test files passed without a removal. Together they made a test of each criterion in the table fail at least once. A test with several criteria counts for all of them.

- **Server (26):** context without instrument; context without slot; new instrument drops the slot; slot rule keeps the slot; list clears the context; another day by default; always a question; one text for each question; missing detail from the context; unfinished request lost; review stays open; no reason at the end; any ID confirms; first of several runs; invalid proposal is none; unknown instrument is the first; a message writes; a failure writes; member from the message; failure text without the bookings; no Retry stored; answer without a source; answer with another source; empty answer is not found; fixed sentence needs a source; decision asks the model.
- **Page (13):** review not closed at Send; no waiting line; second Send; input closed while waiting; waiting ends early; waiting does not end; earlier Retry stays; Retry keeps the error; empty message is sent; review with a time limit; newest turn first; no limit of a turn; marks do not rest. "Waiting ends early" was noticed by the test of NFR-09, not by that of AC-018-04, which failed when the line was missing.
- **New code (9):** nothing for turn_active; Retry twice; same landmark name; comma alone; second cancel; mixed is a search; first question only; first instrument; one of two instruments.

In the last page removals, the run stopped after four failed tests, to save time.

## Files changed outside the expected list

None. `borrowbay.css` did not change.

## Contract gaps found, with my choice

- **Several searches:** the questions are joined with a space, in their order. The instrument counts only if all entries that name a valid one name the same. The log has one `SEARCH_DOCUMENTS`.
- **`turn_active` on the page:** the contract does not have the text of the brief yet. The heading is "No answer", as in 14d. The accessible name of the block also has the text, because the alert before it has the same heading.
- **A reply for a turn that has ended** (`discarded`) still shows nothing, as in the contract.

## Open points

- Two alerts with the same heading in one conversation (two "No reply" or two "No answer" of 14d) break the best-practice rule `landmark-unique` of axe. This was so before M8. A repair changes the approved markup of the screens.

Not done or not sure: none beyond the open point.

Evaluation content seen: no
