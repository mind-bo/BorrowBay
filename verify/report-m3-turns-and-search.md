# Builder report: M3, turns and search

Commit: f37ec81, after the review of 4ed806a (the commit after it changes only this file)    check.py: exit 0, 1024 passed (1002 without a browser, 22 in the browser), 0 skipped

Run on a clean clone: `uv sync --locked` (exit 0), `uv run python scripts/check.py --browser-channel chrome` (exit 0). At the same time on a second clean clone: `uv run pytest tests/meta --browser-channel chrome` (exit 0, 2 passed). `slot_rules.py`, `schedule/writer.py`, `turns/proposal_check.py` and `turns/decisions.py`: 100% of lines and branches, enforced by step 6 of the check. Both import contracts are active.

| Criterion or task | Test (file::name) | What the test compares | Commit where it failed first |
|---|---|---|---|
| Documents, C-13 | unit/test_documents.py, all | Approved documents only, all fields | e0957ba |
| Search, C-08 | unit/test_document_search.py, all | IDs in order: four at most, score, half score, ties, endings, double letter, same meaning, IDs, added name, stop words | e0957ba |
| C-01, steps 2 to 5; C-03 | unit/test_proposal_check.py, all | The checked request of each step and pair of steps; context and `continuation` after it | 5aece3c |
| Texts, C-12 | unit/test_texts.py, all | Each text; all 23 combinations of slot rules | 5aece3c |
| Operations | api/test_schedule_turns.py, test_rule_turns.py | Whole reply, decision, open review, all rows | ca66e38 |
| Context, `continuation`, Retry | api/test_session_state.py | State and the next request to the model | ca66e38 |
| Late replies, limits | api/test_session_state.py `::test_late_…`, test_turn_limits.py, test_decision_turns.py `::test_reply_after_…`, `::test_switched_turn_…` | Reply, state before and after the arrival, one entry | ca66e38, 1328bc5 |
| Confirm, Back, switch, Reset | api/test_decision_turns.py | Whole reply, all rows, state, entry; faults at each write step | 1328bc5 |
| NFR-02 | api/test_two_sessions.py | 25 rounds for one slot: one saved, one conflict, rows; sessions apart; Reset ends both reviews | 1328bc5 |
| ENB-07, log fault | test_request_log.py `::test_message_has_its_result_…`, test_decision_turns.py `::test_decisions_have_their_result_…` | The usual reply and state | ca66e38, 1328bc5 |
| ENB-02, C-07 | api/test_request_log.py; test_hosted_model_turns.py `::test_log_has_no_key_…` | Fields; no entry where C-07 says none; no key, no message | ca66e38; the last one passed at once |
| C-01, C-02 fields | test_hosted_model_turns.py `::test_turns_of_leo_…` | Fields of each request with Leo and an open review | Passed at once (df6466c) |
| Routes | api/test_http.py `::test_decision_with_a_body_…` | 422, no change | 1328bc5 |
| 8.1 | browser/test_page.py, last three | The line, no button, Send works, all rows | 1328bc5 |
| Import contracts | test_architecture.py | A planted import is reported | 1328bc5 |

`test_rule_turns.py::test_lock_is_free_…` also came with its code and passed at once.

**Protections removed one at a time.** 46 removals on copies of 0783b68, run again after the review; a test failed each time, none was missed. A control without a change passed. The first round, on df6466c, had 36 and did not remove the clearing of `continuation` and `retry` (F-M3-01). The table names the kinds; the new ones are in the two rows before the last.

| Protection | A test that failed |
|---|---|
| Epoch: late reply, new message, decisions, not raised | session_state `::test_late_reply_…[epoch]`; message_turns `::test_unknown_session_or_epoch_…`; decision_turns `::test_old_epoch_…`, `::test_switch_clears_…` |
| Turn ID; second message refused; active turn cleared at a switch | session_state `::test_late_reply_…[turn]`; message_turns `::test_second_message_…`; decision_turns `::test_reply_after_a_switch_…` |
| Lock | decision_turns `::test_two_confirms_at_the_same_time_…` |
| Review closed at Send; its request kept | decision_turns `::test_decision_during_a_message_…`; session_state `::test_message_closes_a_reservation_review_…` |
| Owner: occupied slot, lookup and cancel, list | schedule_turns `::test_operation_without_a_review`; decision_turns `::test_reply_after_a_switch_…` |
| `last_confirmed`: used, set, cleared | decision_turns `::test_confirm_saves_…`, `::test_switch_clears_…` |
| Snapshot: restored, kept, cleared after success | session_state `::test_retry_restores_…`; decision_turns `::test_decision_keeps_the_retry_…`; message_turns `::test_retry_without_a_failure_…` |
| Clear at Reset: not done, only the own session, before the write | decision_turns `::test_reset_restores_…`; two_sessions `::test_reset_ends_…` |
| Log after the write | decision_turns `::test_entry_is_written_after_the_change` |
| Review: kept after a save failure, cleared after Confirm, cleared at a switch, its ID at Confirm and Back | decision_turns `::test_change_that_cannot_be_saved_…`, `::test_confirm_saves_…`, `::test_switch_clears_…`, `::test_other_open_review_…` |
| Limit of a call; limit in the last step; state after a failure; no second call for a late turn | decision_turns `::test_switched_turn_…`; turn_limits `::test_two_calls_…`; message_turns `::test_failed_read_…`; session_state `::test_rule_question_of_a_late_turn_…` |
| Each of the eight lines of `Session.restart` | decision_turns `::test_switch_clears_…`, `::test_switch_and_reset_clear_each_field`, `::test_reply_after_a_switch_…` |
| Cancelled request: turn freed, `retry` cleared, first step awaited, step runs to its end; reservation cancelled since then; unknown instrument with another day | test_cancelled_requests.py `::test_request_cancelled_at_a_critical_step_…`; decision_turns `::test_repeated_reservation_that_was_cancelled_…`; session_state `::test_state_after_a_message` |
| Log fault; approved documents only | decision_turns `::test_decisions_have_their_result_…`; rule_turns `::test_search_uses_…` |

Files changed outside the expected list:

- New: `lab.py` (instruments and member names from `starting_schedule.json`), `turns/schedule_answers.py` and `turns/rule_answers.py` (the answers, out of `messages.py`), `turns/results.py` (how a turn ends).
- `schedule/writer.py`: takes the path of the starting schedule from `lab.py`. No other change.
- `pyproject.toml`, `scripts/check.py`: contracts and coverage. `README.md`: status.
- Tests of M0 that expected an error for a proposal that was not supported yet, or for a read failure, now expect the reply of the contract.

**Texts that I chose** (in no contract entry and no listed screen)

- `Demo not reset`, title of the Reset failure.
- `Booking B101 cancelled. Your other bookings did not change.`, for a repeated Confirm that cannot read the slot.
- `Occupied by your booking B102. … No review opened. Ask for another time.`, from screens 06 and 10.
- `saved`, `cancelled`, `conflict` and Back have one `text`. Its first sentence is the heading of the screen, for example `Booked for Maya on January 15.` or `Not booked.`

**Decisions**

- Log codes: a lookup without a result and an empty list are `answered`; an unknown instrument is `not_run`. The detail for an unknown ID does not repeat the ID.
- A CANCEL with an unknown instrument also sets `continuation` to CANCEL without values. The table of C-03 has "opens no review and asks no question", but its examples do not name this case.
- A cancel request with a duration other than 60 minutes matches nothing. A blank `booking_id` counts as absent.
- `review_open` says if a review is open in the session, also for the error of a repeated Confirm.
- Confirm and Back do not clear the Retry of an earlier failed message.
- If the schedule cannot be read, `slot` is `null` in the `booking` of a repeated cancellation and in a conflict `no_longer_active`.
- Critical steps are not interrupted at the limit of the turn, because their thread would go on. The last step compares the time instead. So a slow read can delay the timeout reply by the length of the read.

Contract gaps found:

- C-08, point 2, needs all instruments, but the signature of `DocumentSearch` in `03`, section 3, has only the documents. The search takes them from `lab.py`.
- `MessageTurns` in `03`, section 3, has no parameter for the turn limit. It got an optional last one, `turn_limit_seconds`.
- `starting_schedule.json` has two readers in `04`, section 1. Search and decisions now read it too.
- C-07 logs all arguments of the proposal. `equipment` can hold words of the member, for example "microscope", and `booking_id` can be an ID that the member typed, also of another member. The detail never has them.

**Answers of 0975ad3**

| Answer | What changed | Test |
|---|---|---|
| A value that is also listed in `missing` counts nowhere (C-01) | Nothing, the code did this | unit/test_proposal_check.py `::test_value_that_is_listed_as_missing_…`; the second one is new and passed at once |
| A repeated Confirm is always `already_saved`; `slot` is `null` without a readable booking (C-05, C-07) | Nothing, the code did this | decision_turns `::test_repeated_…_without_a_readable_schedule` |
| Instruments from `starting_schedule.json` (`03`, 3.1) | `messages.py` takes them from `lab.py` (86ddec1). `ScheduleReader.instruments()` stays as a fixed interface; only its own test calls it | message_turns `::test_only_a_request_that_needs_the_schedule_fails_without_it`, failed first in cd606fe |

**Findings of the review**

| Finding | What changed | Test |
|---|---|---|
| F-M3-01 | Tests only (c6ee5cd). The code was correct, so they passed at once; without either line one fails | decision_turns `::test_switch_and_reset_clear_each_field` (each field alone, set by real turns), `::test_retry_after_a_switch_or_a_reset_does_nothing` |
| F-M3-02 | A cancelled request waits for its first step and then ends the turn with one `discarded` entry. `SessionStore.critical` finishes a step that has begun or waits for the lock, also the last one. `retry` is cleared, because the turn ended without a failure (C-03) | test_cancelled_requests.py, failed first in acbc6e7 |
| F-M3-03, -04, -05 | As the new rows of C-05, C-03 and C-12 | Failed first in acbc6e7: decision_turns `::test_repeated_reservation_that_was_cancelled_…`, `::test_back_closes_the_review`; test_proposal_check.py and session_state, unknown instrument |
| F-M3-06 | Parameter `status` of `booked()` removed (c6ee5cd) | - |

**The same weakness in other tests**, corrected in c6ee5cd. The field had its expected value already before the action:

- decision_turns `::test_reset_that_cannot_save_…`: `continuation` and `retry` are set before.
- decision_turns `::test_switch_and_reset_with_old_values_…`, `::test_selecting_the_current_member_…`: compare the whole session, with these fields set.
- session_state `::test_cancelled_booking_leaves_…`: the context is set before.
- rule_turns `::test_failure_of_the_second_call_…`, turn_limits, all: context and `continuation` are set before.

Back has one form, by the decision in 6021d38: both texts begin with "Review closed.", the heading (C-12). Failed first in ec13cdb: decision_turns `::test_back_closes_the_review`, test_texts.py `::test_text`; text in f37ec81. The removals above were not repeated for this change of one text.

Not done or not sure: none

Evaluation content seen: no
