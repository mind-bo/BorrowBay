# Review M3: turns and search

Milestone: M3, branch `m3-turns-and-search`. Commit: 4ed806a (start e04cb4e). Date: 2026-12-28.
Reviewer context: fresh agent, did not write the code. Clean clone: yes (`/tmp/review-m3/clone`; the check ran on a copy of it with a new `.venv`).
The builder's report was read after my reading of the code and my own contract probes, races and scores, but **before** I broke the protections (part 5). My list of removals was not taken from it, but part of it overlaps.

## 1 Commands

| Command | Exit | Result |
|---|---|---|
| `uv sync --locked` | 0 | |
| `uv run python scripts/check.py --browser-channel chrome` | 0 | 981 + 22 passed, 0 skipped; 2 import contracts kept, 0 broken; 4 files at 100% branches |
| `uv run pytest tests/meta --browser-channel chrome` (in parallel with the check) | 0 | 2 passed |

Complete output: `/tmp/review-m3/builder-check.txt`.

- 100% of branches is really enforced: one uncovered branch planted in `decisions.py` gives `FAILED: step 6`, exit 1 (`cov.txt`).
- Both import contracts are active: an import of `borrowbay.llm` in `decisions.py` and of `schedule.writer` in `proposal_check.py` is reported.

## 2 Criteria

M3 closes no story criterion.

| Item | Builder test | Compares every "Then"? | Result |
|---|---|---|---|
| ENB-06, rest | `test_message_turns`, `test_session_state`, `test_schedule_turns`, `test_rule_turns` | No: clearing of `continuation` and `retry` at switch and Reset (F-M3-01) | Behaviour correct, check cannot fail |
| ENB-07, rest | `test_request_log`, `test_decision_turns` (log, read, write faults) | Yes | Pass |
| ENB-02, log part | `test_log_has_no_key_and_no_message` | Yes | Pass |
| NFR-02 | `test_two_sessions` (25 rounds) | Yes | Pass |
| Gate: 100% branches, `confirm-without-llm` | check, `test_architecture` | Yes | Pass |

## 3 Weakened checks (`git diff e04cb4e..4ed806a -- tests scripts pyproject.toml`)

- `test_other_proposal_ends_as_an_error` (M0, 14 cases) is removed: these proposals now have their contract reply, covered by `test_schedule_turns`. Correct.
- `test_message_without_a_usable_database_ends_as_an_error` and `test_failed_read_after_the_proposal_ends_as_an_error` are replaced. They now expect the read failure of C-12 instead of "Reply not usable". Correct.
- `check.py` and `pyproject.toml` only add files and contracts. No skip, no `pragma: no cover`, no lower limit.

None is weakened.

## 4 Test first

Run at the test commits: e0957ba and 5aece3c fail at collection (module missing), ca66e38 has 111 failures, 1328bc5 has 64, cd606fe has 2. The code follows in the next commit each time. Exceptions, which the builder names: `test_lock_is_free_...` and the tests of df6466c passed at once.

## 5 Own probes

Scripts: `/tmp/review-m3/probes/`. Own scripted LLM with raw JSON through the real parser, HTTP API.

| Probe | Result |
|---|---|
| Check order: 11 invalid forms, unknown instrument with broken rules, rule with missing detail, value also in `missing` | As C-01 |
| Context and `continuation` after the operations of C-03 that I ran; read fault keeps both | As C-03, see F-M3-04 |
| Confirm, second Send and Retry during a pending turn | closed / `turn_active` / `turn_active`; entries as C-07 |
| Late `propose` and `compose` after switch, Reset, limit | Discarded, state equal before and after, one entry |
| Turn limit over two calls (0.25 s each, limit 0.4 s) | LLM timeout, one entry with the operation |
| Repeated Confirm: slot booked again, read fault, other review open, other session cancelled | As C-05, except F-M3-03 |
| Booking of the other member: lookup, CANCEL, occupied slot, Confirm repeat | Same reply, state and log detail as an unknown ID. No name or ID in reply, detail or LLM request |
| Reset with a write fault; unknown session and old epoch on each route | As C-04 and C-06 |
| Races: 150 rounds of 10 parallel requests (Send, Retry, Confirm, Back, switch, Reset, old epochs) in two sessions | No stuck turn, no double booking, at most one save for a review, 917 entries = 917 expected |
| Client closes the socket on a real uvicorn: once during the call, 200 times at once after sending | Turn ends normally, 0 stuck |
| Request task cancelled inside the process | Stuck, F-M3-02 |
| C-08 by hand: "How long can I reserve an oscilloscope?" P2 = ln5/2 + ln5 + ln3 = 3.5128, P1 = ln3 = 1.0986; "Which cables does it support?" with CAM-01: M1 = 2 ln5 + ln3 = 4.3175, P3 = ln3 | Equal |

**Protections broken:** 62 different faults, one at a time (`mut.txt`, `mut2.txt`; `mut.py`, `mut2.py`), run against `tests/api`, `tests/unit` and `test_architecture.py`. A control without a fault passed. 58 were found, among them epoch, turn ID, lock, close at Send, owner, `last_confirmed`, snapshot, clear of all sessions at Reset, log after the write. Four were not:

| Fault | Meaning |
|---|---|
| `continuation` not cleared at switch and Reset | F-M3-01 |
| `retry` not cleared at switch and Reset | F-M3-01 |
| `retry` not cleared after a cancelled request | Part of F-M3-02 |
| `proposal_check` taken out of `llm-no-writes` | No gap: `messages` imports it, so the contract still finds the import |

Both lines of F-M3-01 removed together also passed (not counted again). In `mut.txt`, rows 25, 26, 51 and 52 name `test_no_tracked_file_has_a_key`. That was a fault of my first copy; `mut2.txt` has the valid results of these four.

## 6 Questions of section 6

1. Comments that repeat the code or are wrong: none.
2. Wrong names: none. `lab.py` is a new module without a place in the import order (F-M3-06).
3. Needless branch or option: parameter `status` of `booked()` in `tests/api/test_decision_turns.py:50` is never used (F-M3-06). `ScheduleReader.instruments()` has only its own test as caller; `03` fixes it.
4. Hidden errors: none. Broad `except` blocks log a traceback and give a failure reply.
5. Rule in the page or in `http.py`, import that points up: none.
6. Test that passes with wrong behaviour: `test_decision_turns.py:590` and `:642` (F-M3-01).
7. Rule written twice: none.

Design: the split of `messages.py` into `results.py`, `rule_answers.py` and `schedule_answers.py` is clear, functions are short, and the search is behind one method as `03`, 5.5 asks.

## 7 Findings

| ID | Severity | Rule | Steps | Expected | Actual | Fixed in |
|---|---|---|---|---|---|---|
| F-M3-01 | **major** (a check cannot fail) | C-03 "Member switch, Reset: cleared"; BR-23; brief, section 3, "Reset", and section 4, one test for each event | Delete `self.continuation = None` and `self.retry = None` in `src/borrowbay/session.py:99-100`. Run the complete `check.py` | A test fails | Exit 0, all pass (`full.txt`). `test_switch_clears_the_session` and `test_reset_restores_...` assert both as `None` (`test_decision_turns.py:590`, `:642`), but both are already `None` before the action. With this fault, a Retry after a switch to Leo sends Maya's failed message to the LLM and runs it for Leo (`probes/p6.py`). **The code of 4ed806a clears both correctly.** Set both fields before the switch and the Reset | |
| F-M3-02 | minor | C-04; `03`, 3.1 "Lock" and "Message turn" (a `finally` step clears `active_turn_id`) | Cancel the task of `send` while `_begin` waits for the lock or runs in its thread (`probes/p3.py`) | The session is free, one entry | `active_turn_id` stays set: each later message gets `turn_active` until a switch or Reset, and the turn has no entry. `messages.py:115`: `critical(_begin)` is outside the `try`. 36 of 200 with early random cancels. Not reached through uvicorn, which does not cancel at a disconnect. The line that clears `retry` after a cancel has no test | |
| F-M3-03 | minor | C-05, step 2 "build the reply again from the schedule"; BR-12 | Session 1 (Maya) confirms a reservation. Session 2 (Maya) cancels it. Session 1 repeats the Confirm | No claim that the booking exists | `Booked for Maya on January 15. Already booked. ...` with `booking.status` `Cancelled` (`decisions.py:201-216`). Only with two sessions of one member. C-05 does not name the case: the coordinator should decide the text | |
| F-M3-04 | minor, question on the contract | C-03, unknown instrument "with the start time if it is valid" | RESERVE "oven", 2027-01-20 (or 120 minutes), 10:00 | Decision needed | `continuation` keeps 10:00 and loses the other day or duration (`proposal_check.py:128`). So "the oscilloscope" can open a review for tomorrow 10:00, without the slot-rule text. The review shows the date. The builder reports this choice | |
| F-M3-05 | minor | C-12: other texts come from the approved screens | Back on a cancellation review | Screen `09c-cancel-back.html`: `You selected Back. Booking B103 is still active.` and the slot | `Review closed. You selected Back. Booking B101 was not cancelled.`, without the slot (`texts.py`, `back_on_cancellation`). The brief did not list 09c | |
| F-M3-06 | minor | `03`, 2.2; `06`, section 6, question 3 | Read | `lab.py` has a place in the import order; no unused parameter | It has none in `03`, 2.2 (coordinator); unused `status` in `booked()` (builder) | |

## 8 Not checked

- A live model, prompts, and the evaluation sets.
- The page by eye or with a screen reader; only the browser tests ran.
- `tests/integration` and `tests/browser` against the 62 single faults. They ran only for F-M3-01 (both lines) and the planted branch.
- Each C-12 text against its screen: I compared the texts of Confirm, Back, availability, refusals and empty results.
- Other Python versions and Windows.

Verdict: **FAIL** (one open major, F-M3-01). The fix is in the tests only; I found no wrong write, no leak and no wrong result in the normal path.

---

# Second round

Commit: 21428bd. Diff read: 4ed806a..21428bd. Date: 2026-12-28. Clean clone: yes (`clone2`, the check on a copy with a new `.venv`). The builder's report was read together with the diff.

**1 Commands** (new complete `/tmp/review-m3/builder-check.txt`; the first one is `builder-check-round1.txt`): `uv sync --locked` exit 0. `check.py --browser-channel chrome` exit 0, 1002 + 22 passed, 0 skipped, 2 contracts kept, 4 files at 100% branches. In parallel `pytest tests/meta --browser-channel chrome` exit 0, 2 passed.

**3 Weakened checks:** none. `scripts` and `pyproject.toml` did not change. The three asserts of `context`, `continuation` and `retry` moved to `test_switch_and_reset_clear_each_field`, where each field is set by real turns first. `test_cancelled_request_frees_the_session` moved to `test_cancelled_requests.py` with more cases. Other tests with the same weakness now set the fields before.

**4 Test first:** acbc6e7 and ec13cdb fail before their code. c6ee5cd passes at once, because the code of F-M3-01 was already correct; the removals below prove these tests.

**5 Probes:** 26 faults one at a time, all found, control passed (`mut3.txt`). They include each of the eight lines of `Session.restart` alone. All contract probes of round 1 pass. Race probe: 80 rounds of 10 parallel requests, no stuck turn, no double booking, 483 entries = 483 expected. Cancel probe: 0 of 600 stuck (round 1: 53 of 600), each begun turn has its entry. Socket closed on uvicorn: 0 of 200 stuck.

| Finding | State | Evidence |
|---|---|---|
| F-M3-01 major | **closed** | Removing `continuation`, `retry`, or both lines now fails `test_switch_and_reset_clear_each_field` |
| F-M3-02 minor | **closed** | Probe above; four removals in the new code found. Rest: F-M3-07 |
| F-M3-03 minor | **closed** | `Booking B301 was saved and is cancelled now.`, status `Cancelled`, `already_saved` (C-05) |
| F-M3-04 minor | **closed** | Another day or 120 minutes: no time kept, `missing` has both (C-03) |
| F-M3-05 minor | **closed** | Text as C-12; the coordinator decided the form without the slot |
| F-M3-06 minor | **closed** | `lab` is in `03`, 2.2; `status` removed |

New:

| ID | Severity | Rule | Steps | Expected | Actual | Fixed in |
|---|---|---|---|---|---|---|
| F-M3-07 | minor | `03`, 3.1 "Message turn" | Cancel the task of `send` twice while its first step waits for the lock (`probes/p7.py`, "twice") | Session free, one entry | The second cancel ends `begun = await beginning` in `_handle` (`messages.py`), so `active_turn_id` stays set and there is no entry. Also, a step that outlives its cancelled request can print `Task exception was never retrieved` on the console. I know no way to reach either through uvicorn while the server runs. Can be listed instead of fixed | |

**8 Not checked:** as in round 1.

Verdict: **PASS** (no open blocker or major; one open minor, F-M3-07).
