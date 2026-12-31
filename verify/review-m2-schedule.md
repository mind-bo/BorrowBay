# Review note: M2, schedule, second round

Commit `4f5a7267d536dd84b00d51c3a4ef2c7fbc51c43f`, 2026-12-27, same reviewer. Reviewed: `01698df..4f5a726`. Clean clone: yes, `/tmp/review-m2/clone2`. The first round is below, unchanged. The findings table here replaces the one there.

**Commands.** New complete output in `/tmp/review-m2/builder-check.txt`; the check and the meta tests ran at the same time.

| Command | Exit | Result |
|---|---|---|
| `uv sync --locked` | 0 | |
| `uv run python scripts/check.py --browser-channel chrome` | 0 | 569 + 14 = 583 passed, 0 skipped; `slot_rules.py` and `writer.py` 100% of branches |
| `uv run pytest tests/meta --browser-channel chrome` | 0 | 2 passed |

**Findings**

| ID | Severity | Fix | Evidence | State |
|---|---|---|---|---|
| F-M2-01 | Minor | `test_schedule_reads.py::test_list_has_its_order_without_the_index` (`3ba6af4`) | With `ORDER BY start_at` only, this test fails. It could not fail first, because the code was correct. The report now states the first removal exactly | Closed |
| F-M2-02 | Minor | `writer.py:47` and `:92`; C-04 has the rule (`0e5d247`, before the test) | `50cb7c2`: the 6 new cases fail; `8103b20`: all pass. Own probe with 13 other contents, for example `null`, a number, a wrong row, a repeated booking, a start at 07:00, and a folder in the place of the file: `NotSaved` for all but one, all rows the same for all. The exception is a file with 100,000 open brackets (`RecursionError`), which is not realistic: no finding | Closed |

**Repaired test of M1a,** `test_command_helper.py::test_caller_can_remove_a_variable` (`2e1572a`). The cause in the report is right: `running` ends the process after the line with "Uvicorn running", so a second line could be lost. With 16 busy loops on 4 processors, the old test failed 7 of 60 times and the new one 0 of 100. It still fails if the helper passes on the environment of the caller. It is not weaker.

**New protections broken one at a time:** the second sort key; each of `OSError`, `ValueError`, `KeyError` and `TypeError`; the rollback; the deletes committed before the load. 7 of 7 noticed.

**Weakened checks:** none. No test, limit, skip or ignore was removed. Outside the tests, only `writer.py`, one sentence of C-04, the note and the report changed.

**New findings:** none. Open: blocker 0, major 0, minor 0.

**Not checked:** the list of section 8 below. The 52 changes of the first round were not all repeated; the code that they concern did not change, except `reset`.

Verdict: **PASS** (no open blocker or major)

---

# Review note: M2, schedule

Milestone M2, commit `01698dfaa9415d9501fec5af4c7ef105a5671a98` (branch `m2-schedule`, start of the milestone `2ce452b`), 2026-12-27. Reviewer: a separate agent that did not write the code, with no contact with evaluation files. Clean clone: yes, `/tmp/review-m2/clone`. The builder's report was read after sections 2 to 7 were decided.

## 1 Commands

Complete output: `/tmp/review-m2/builder-check.txt`.

| Command | Exit | Result |
|---|---|---|
| `uv sync --locked` | 0 | |
| `uv run python scripts/check.py --browser-channel chrome` | 0 | 562 + 14 passed, 0 skipped; `slot_rules.py` 25 statements and 12 branches, `writer.py` 115 and 26, both 100% |
| `uv run pytest tests/meta --browser-channel chrome` | 0 | 2 passed |

The last two ran at the same time.

**100% of branches is enforced.** I added one branch without a test, first in `slot_rules.py`, then in `writer.py`. `check.py` ended with exit 1 at step 6 both times ("total of 99 is less than fail-under=100"). In `writer.py`, no line was missed, only a branch.

## 2 Criteria

No story criterion closes at M2. These are the rows of the brief, section 3.

| Behaviour | Builder test | Compares everything? | Result |
|---|---|---|---|
| Slot rules at each limit | `tests/unit/test_slot_rules.py` | Yes, the whole tuple in order | Pass |
| A reservation adds one row | `test_schedule_writes.py::test_reservation_adds_one_row` | Yes, result and three tables | Pass |
| A cancellation changes one status | `::test_cancellation_changes_one_status`, `::test_cancelled_slot_is_free_...` | Yes | Pass |
| Owner and status in the write | `::test_only_an_own_active_booking_can_be_cancelled`, `::test_second_cancellation_...` | Yes | Pass |
| Each protection alone | `::test_check_refuses_...`, `::test_index_refuses_...` | Yes | Pass |
| Two connections | `test_schedule_races.py` | Yes, 50 rounds each | Pass; 15 repeats of the file, 15 passed |
| A failure at each step | `test_schedule_failures.py` | Yes, and the list of steps is compared | Pass |
| Only a taken slot is "taken" | `::test_other_...`, `::test_constraint_error_...`, `::test_unknown_...`, `::test_slot_outside_...` | Yes | Pass |
| New IDs | `::test_new_id_follows_the_highest_number` and three more | Yes | Pass |
| Reset | `::test_reset_...` | Yes, also the order of the instruments | Pass |
| Reads | `test_schedule_reads.py` | Yes, but see F-M2-01 | Pass |
| ENB-07, first part | `test_read_fails_...`, `test_write_works_while_reads_fail`, `test_reads_work_while_writes_fail` | Yes | Pass |

## 3 Weakened checks

From `2ce452b`: no test, limit or skip was removed. `pyproject.toml`, `uv.lock`, `docs/`, `content/` and `schema.sql` did not change.

- `scripts/check.py`: the coverage rule now also names `slot_rules.py`. Stronger.
- `test_schedule_database.py`: the fixture `database` moved to `conftest.py` without a change of behaviour.
- `test_message_turns.py`: its own `_connection_fails` was replaced by `read_fails`. Same fault.
- One new ignore: `# noqa: S608`, `writer.py:88`. The table names are constants in the line above. Justified.

## 4 Test first

I ran the unit, integration and API tests at each commit from `165fb41` to `e824528`.

| Tests commit | Failed | Code commit | Failed |
|---|---|---|---|
| `165fb41` slot rules | 30 | `527da45` | 0 |
| `baf98c8` reads | 28 | `247def0` | 0 |
| `2eeb8e0` reservation | 26 | `5554acb` | 0 |
| `cc64872` cancellation | 9 | `845b979` | 0 |
| `be620ac` Reset, failures | 11, all of Reset | `ca0ec20` | 0 |
| `e824528` races | 0 | none | - |

Exceptions: the failure tests of reservation and cancellation (`be620ac`) and the races (`e824528`) came after their code and never failed in the history. This is against `05`, section 2.2, and the brief, section 3. The report says so. I accept it without a finding: the code came from earlier failing tests, and section 5 shows that these tests fail when IMMEDIATE, the rollback, the `NotSaved` conversion or the single transaction is removed. The history cannot be repaired usefully.

## 5 Own probes

Scripts: `/tmp/review-m2/probe/p.py`, `full.py`, `mut.py`.

| Probe | Result |
|---|---|
| Each of the 86,400 seconds of a day against an own rule; one microsecond after 10:00; 0 and -60 minutes | All equal |
| 4 **processes** confirm one slot, 60 slots | Each time 1 `Saved`, 3 `SlotTaken`. IDs B202 to B261, no gap, no repeat |
| Reservation against Reset, 60 rounds; cancellation against Reset, 40 rounds, in two processes | No storage error. After a last Reset the whole dump equals a new database |
| 4 processes create the database | One complete schedule, 4 times exit 0 |
| `SIGKILL` directly before COMMIT, for reservation, cancellation and Reset | All rows as before |
| Real `SQLITE_FULL` in each change | `NotSaved`, dump unchanged |
| Corrupt file; read-only connection as the write connection | `NotSaved` |
| Connection after saved, taken, unknown member, unknown instrument, bad slot, wrong owner, Reset | Closed 8 of 8 |
| IDs B1000, B999, B99999, B0100000 | Next is B100001 |
| Each instrument and hour in `match_active`, each ID in `find_owned`, for both members; SQL text as ID | No booking of the other member |
| Start with a time zone | Reservation `NotSaved`; match finds nothing |
| Creation that fails in the middle | No table stays; the next start works |
| Reset with `starting_schedule.json` missing, not JSON, without keys, with a bad time | All rows as before, connection closed, but the error is not `NotSaved`: F-M2-02 |

**Protections broken one at a time:** 52 changes, tests of the schedule only. 50 were noticed, among them every check in `commit`, the index, IMMEDIATE, rollback, owner, status, foreign keys, both time limits, the numeric ID and each read filter. Not noticed:

1. `BEGIN EXCLUSIVE` for `BEGIN IMMEDIATE`. Stronger, not a lost protection. No finding.
2. `ORDER BY start_at` without `equipment_id`: F-M2-01.

**Judgement of the asked points**

| Point | Judgement |
|---|---|
| "Taken" = error name `SQLITE_CONSTRAINT_UNIQUE` plus occupied slot (`writer.py:122-126`) | Correct. It is the rule of `03`, 3.1. Each half has its own test, and each half removed is noticed. SQLite rolls back the statement only, so the second look is in the same transaction |
| `create_if_empty` in the shared helper | Correct. Same result as before; it still raises `sqlite3.Error`, which `app.py` handles. With `autocommit=True`, `executescript` does not commit, as the probe with a failed creation shows |
| Tests after the code | See section 4. Accepted |
| `write_fails_at(database, *steps)` | Accepted under `06`, section 7: a detail of a builder double that no member sees, and the evaluator does not use it. `03`, 5.4, shows the form without the path |
| Unreadable `starting_schedule.json` in Reset | C-04 "on failure nothing changes" **holds**. BR-34 and C-06 name no kind of error: each Reset that cannot save must say that nothing changed. `NotSaved` is the only failure that `reset` promises in `03`, section 3. The brief limits `NotSaved` to `sqlite3.Error`, so the builder followed it. No member can reach this before M9. Minor: F-M2-02 |

## 6 Questions of `06`, section 6

1. Comment that repeats or is wrong: none.
2. Name that says something else: none.
3. Branch, option or parameter without a need: none.
4. Hidden error: none. `suppress` at `writer.py:103` hides only an error of the ROLLBACK, as the brief asks; closing the connection then ends the transaction (tested).
5. Rule in the page or `http.py`, import that points up: none.
6. Test that passes with wrong behaviour: `test_schedule_reads.py::test_list_has_the_active_bookings_by_time_then_instrument` for one form of the error, see F-M2-01.
7. Same rule in two ways: `reader.py:52-54` and `writer.py:173-179` both hold the condition for an active booking of a slot. They run on different connections, and one line of SQL is shared text only. No finding.

Slop: nothing else found. `first_slot_check_sees_nothing` (`faults.py`) finds the query by a piece of its text. If that text changes, `test_index_refuses_...` would pass through the check instead of the index; `test_other_constraint_on_a_taken_slot_...` then fails, so it does not stay hidden (tried).

## 7 Findings

| ID | Severity | Rule | Steps and evidence | Expected | Actual | Fixed in |
|---|---|---|---|---|---|---|
| F-M2-01 | Minor | BR-35; brief, section 3, "Order with equal start times"; brief, 5, point 3 | `src/borrowbay/schedule/reader.py:62`: change to `ORDER BY start_at`, run `tests/integration/test_schedule_reads.py`: 32 passed. The query plan reads the rows through `one_active_booking_per_slot`, which is already in the order of the instruments. With that index dropped in the fixture `reader` (`test_schedule_reads.py:51`), the correct code passes 32 and the changed code fails 3 | A test fails when the second sort key is removed | None fails. The behaviour itself is correct. The report says that both parts of the order were removed and noticed; I could not repeat that for this form of the removal | open |
| F-M2-02 | Minor | BR-34, C-04, C-06 (row "Reset cannot save"); `03`, section 3 | `src/borrowbay/schedule/writer.py:83-92` with `:149-150`: make `starting_schedule.json` missing, invalid or incomplete, call `reset()` | The caller gets the one failure that the interface names, so that M9 can show "BorrowBay could not reset the demo. Nothing changed." | `FileNotFoundError`, `JSONDecodeError`, `KeyError` or `ValueError`. Rows unchanged, connection closed. If M9 catches `NotSaved` only, the page would get a server error. Either `reset` turns errors of the file into `NotSaved` (failing test first), or the brief of M9 states that the Reset turn handles every error. The coordinator chooses, because the brief of M2 names `sqlite3.Error` only | open |

Blocker 0, major 0, minor 2.

F-M2-01 is not major: the test does fail for a wrong order (sort by booking ID, by instrument first, or no sort), and no member sees a wrong list today.

## 8 Not checked

- Another SQLite version, another operating system, Python 3.12.
- A power loss, or a network drive.
- Behaviour through turns, replies and the page: not in M2.
- The texts of C-12: no code in M2.
- The independent suite and the planted faults of the evaluator.

The commit contains `m1a-accepted`, the last accepted tag in `STATE.md`, and `a1-accepted`.

Verdict: **PASS** (no open blocker or major)
