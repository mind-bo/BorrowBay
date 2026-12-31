# Builder report: M2, schedule

Commit: 2e1572a, after the review of 01698df (the commit after it changes only this file)    check.py: exit 0, 583 passed (569 without a browser, 14 in the browser), 0 skipped

Run on a clean clone: `uv sync --locked` (exit 0), `uv run python scripts/check.py --browser-channel chrome` (exit 0). On a second clean clone: `uv run pytest tests/meta --browser-channel chrome` (exit 0, 2 passed). `slot_rules.py` and `schedule/writer.py`: 100% of lines and branches, enforced by step 6 of the check. The races ran 20 more times at 18c96e0: 20 passed.

"rules" is `tests/unit/test_slot_rules.py`. In `tests/integration`: "reads" is `test_schedule_reads.py`, "writes" is `test_schedule_writes.py`, "failures" is `test_schedule_failures.py`, "races" is `test_schedule_races.py`.

| Criterion or task | Test (file::name) | What the test compares | Commit where it failed first |
|---|---|---|---|
| DEC 1, BR-03, BR-04, BR-37 | rules, all | The whole tuple of broken rules, in order, at each limit and beside it | 165fb41 |
| BR-35, BR-06 | reads `::test_list_…`, `::test_member_without_an_active_booking_…`, `::test_lookup_…`, `::test_match_…` | Whole bookings in order, for both members | baf98c8 |
| ENB-07, read | reads `::test_read_fails_…` (5 reads, 2 faults); failures `::test_write_works_while_reads_fail`, `::test_reads_work_while_writes_fail` | `ScheduleUnavailable`; result and row of the other connection | baf98c8; the last two passed at once in be620ac |
| Reservation | writes `::test_reservation_adds_one_row` | Result, and all rows of the three tables | 2eeb8e0 |
| Two protections | writes `::test_check_refuses_…_without_the_index`, `::test_index_refuses_…_the_check_does_not_see` | `SlotTaken`, all rows | 2eeb8e0 |
| Only a taken slot is "taken" | writes `::test_other_…_does_not_mean_taken`, `::test_constraint_error_on_a_free_slot_…`, `::test_slot_outside_the_rules_…`, `::test_unknown_…` | `NotSaved`, all rows | 2eeb8e0 |
| New IDs (C-09, BR-13) | writes `::test_new_id_…`, `::test_schedule_without_bookings_…`, `::test_cancelled_slot_is_free_…`, `::test_first_new_id_after_a_reset_…` | The IDs | 2eeb8e0, cc64872, be620ac |
| Cancellation (BR-14) | writes `::test_cancellation_changes_one_status`, `::test_only_an_own_active_booking_…`, `::test_second_cancellation_…` | Result, all rows | cc64872 |
| Reset (C-04, BR-20) | writes `::test_reset_…` | All rows and the order of the instruments, against a new database | be620ac |
| ENB-07, write (BR-34) | failures, all others | `NotSaved`, all rows, transaction ended, connection closed, next try works; for all three changes | be620ac for Reset; see below |
| NFR-01 below the turns | races, all; writes `::test_checks_run_with_the_write_lock` | Two times 50 pairs for one slot or booking, 25 pairs for different slots: outcomes; rows of the 50 slots. A second connection cannot write during the checks | 2eeb8e0 for the lock; see below |

**Tests that did not fail first**

- "failures" for a reservation and a cancellation (be620ac) and "races" (e824528) came after the code that they test, so they passed at once. The removals below show that they notice a lost protection.
- `test_connection_waits_five_seconds_for_a_lock` checks a value of M0.

**Protections removed one at a time.** 45 removals or changed limits, on a copy of 18c96e0; the tests of the schedule failed each time, none was missed.

| Protection | A test that failed |
|---|---|
| Slot rules in `commit` | writes `::test_slot_outside_the_rules_is_not_saved` |
| Member check | writes `::test_unknown_member_is_not_saved` |
| Availability check | writes `::test_check_refuses_a_taken_slot_without_the_index` |
| Availability check counts a cancelled booking | writes `::test_cancelled_slot_is_free_for_a_booking_with_a_new_id` |
| Unique index | writes `::test_index_refuses_a_taken_slot_that_the_check_does_not_see` |
| Name of the error; slot occupied after it | writes `::test_other_constraint_on_a_taken_slot_…`; `::test_other_unique_rule_…` |
| `IMMEDIATE` | writes `::test_checks_run_with_the_write_lock`; races, both for reservations |
| Rollback; error in the rollback; rollback of a refused action; connection closed | failures `::test_failure_at_each_statement_…`; `::test_failed_rollback_does_not_hide_a_taken_slot` for the next two; `::test_failure_at_each_statement_…` |
| `sqlite3.Error` to `NotSaved`, for `commit` and `reset` | failures `::test_failure_at_each_statement_changes_nothing` |
| Reset in one transaction | failures `::test_reset_that_fails_in_a_table_changes_nothing` |
| Owner; status in the UPDATE | writes `::test_only_an_own_active_booking_can_be_cancelled` |
| Foreign keys | writes `::test_unknown_instrument_is_not_saved` |
| ID as a number; ID counts cancelled bookings | writes `::test_new_id_follows_the_highest_number` |
| `busy_timeout`, read and write | failures `::test_connection_waits_five_seconds_for_a_lock` |
| Hour, first start, last start, day, duration: 15 changes (removed, one-sided, limit moved) | rules |
| Reads: owner, status, order without the time, order by booking ID in place of the instrument, owner of a lookup, each detail of a match, error: 8 changes | reads |

Files changed outside the expected list:

- `src/borrowbay/domain.py`: `SLOT_MINUTES`, so that the length exists once.
- `tests/conftest.py`, `tests/support/schedule.py`, `tests/integration/test_schedule_database.py`: the fixture `database` and the test values are shared.
- `tests/api/test_message_turns.py`: uses `read_fails` of `faults.py` in place of its own copy.

**Decisions**

- `create_if_empty` now uses the same transaction helper as the changes. It behaves as before and still raises `sqlite3.Error`.
- A refused action (`SlotTaken`, `NoLongerActive`) ends with ROLLBACK, not COMMIT (DEC section 2, step 5).
- A start with seconds counts as not on the hour, because a stored time has only minutes.

Contract gaps found:

- DEC section 2, step 5, tells the member that a slot is "not valid". C-05, step 4, and the brief have no such result. An invalid slot is `NotSaved`; the turns never create one.
- `03`, section 5.4, shows `write_fails_at("INSERT")`. The factory also needs the path of the database, so it is the first argument. The log fault of the same file comes at M3.

**Findings of the review**

| Finding | What changed | Test failed first |
|---|---|---|
| F-M2-01 | reads `::test_list_has_its_order_without_the_index` (3ba6af4). The first report said that both parts of the order were removed. That was not exact: the instrument was replaced by the booking ID, not left out | The code was correct, so the test passed at once. With `equipment_id` left out of the ORDER BY, it fails |
| F-M2-02 | `reset` also turns `OSError`, `ValueError`, `KeyError` and `TypeError` into `NotSaved` (8103b20). `create_if_empty` did not change | failures `::test_reset_with_unusable_starting_data_changes_nothing`, 6 cases, in 50cb7c2 |
| Unreliable `test_caller_can_remove_a_variable` | Cause: the helper ends the process when it has read "Uvicorn running", and the test program printed the variable in a second line after that. Under load, the process ended between the two lines. The program now prints one line (2e1572a) | With 16 busy loops on 4 processors, the old test failed 9 of 60 times, the new one 0 of 60 and 0 of 200. A pause between the two lines made the old test fail at once. The new test still fails if the helper passes on the variable |

Not done or not sure: none

Evaluation content seen: no
