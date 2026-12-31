# Builder report: M0, walking skeleton

Commit: 0913560, after the review of 5c1e14f (the commit after it changes only `verify/`)    check.py: exit 0, 192 passed (178 without a browser, 14 in the browser), 0 skipped

Run on a clean clone with `uv sync --locked` and `uv run python scripts/check.py --browser-channel chrome`. `uv run pytest tests/meta --browser-channel chrome`: exit 0, 2 passed. Python 3.13.18, uv 0.11.32, Google Chrome. All versions of the plan were installed as named.

Screenshot: [m0-page.png](m0-page.png), looked at. The application was started with `uv run borrowbay` without a key; in Chrome, a message got the red block "No reply" with Retry. The server was stopped.

| Criterion or task | Test (file::name) | What the test compares | Commit where it failed first |
|---|---|---|---|
| ENB-03 first start | `tests/integration/test_schedule_database.py::test_first_start_creates_the_starting_schedule` | All rows of the three tables, with another clock | e804866 |
| ENB-03, C-10 later start | same file `::test_later_start_changes_nothing` | All rows before and after, with other data | Passed at once, see below |
| ENB-03 invalid rows | same file `::test_database_refuses_an_invalid_booking`, `::test_database_accepts_the_first_and_last_slot_and_a_cancelled_second_row`, `::test_writable_connection_checks_the_member` | SQLite error name and all rows | e804866 |
| ENB-03, NFR-06 reader | same file `::test_reader_connection_cannot_write`, `::test_query_only_refuses_a_write_without_the_read_only_mode`, `::test_read_only_mode_refuses_a_write_without_query_only` | `SQLITE_READONLY` for INSERT, UPDATE, DELETE; each layer alone | e804866; the last one: see "Findings of the review" |
| Database that cannot be opened | same file `::test_start_without_a_usable_database_goes_on_and_says_so`; `tests/api/test_message_turns.py::test_message_without_a_usable_database_ends_as_an_error` | Console text; whole reply and traceback | e804866, 0d139ca |
| ENB-01, NFR-06 imports | `tests/test_architecture.py::test_llm_facing_code_does_not_reach_the_writer`, `::test_direct_import_…`, `::test_indirect_import_…`, `::test_import_module_…`, `::test_dunder_import_…` | Exit code and named module for each planted form; the real tree | See below |
| ENB-02 settings | `tests/unit/test_settings.py` (all) | Exit code 1, exactly the named setting, no key in the output; defaults; order; limits | a7c186b |
| ENB-02 example file | `tests/test_architecture.py::test_env_example_names_every_setting` | Names of the file and of `Settings` | a7c186b |
| ENB-02 key in files | same file `::test_no_tracked_file_has_a_key`, `::test_env_file_is_ignored` | Content of each tracked file | Passed at once, see below |
| ENB-02, AC-019-01 no key | `tests/api/test_message_turns.py::test_message_without_a_key_gives_the_error_with_retry` | Whole reply, session, all rows, a second message | 0d139ca |
| C-06 failures and Retry | same file `::test_model_failure_gives_its_error`, `::test_retry_handles_the_stored_message_again` | Whole reply; the message of each LLM request; turn IDs | 0d139ca |
| ENB-06 answer | same file `::test_supported_question_gives_the_answer`, `::test_supported_forms_of_a_question`, `::test_lock_is_free_while_the_model_works`, `::test_model_receives_…`; `tests/unit/test_reply_parsing.py` | Whole reply and all rows; another request ends during the LLM call; whole LLM request; parsed values | 0d139ca |
| Section 3, other proposals | same file `::test_other_proposal_ends_as_an_error` (14 cases) | Whole reply, traceback, Retry and next message work, all rows | 0d139ca |
| C-04 active turn | same file `::test_second_message_is_refused_while_one_waits`, `::test_cancelled_request_frees_the_session` | Whole result for message and Retry; LLM requests; first answer | 0d139ca |
| C-04, C-10 unknown session | same file `::test_unknown_session_or_epoch_ends_the_chat` | Whole result; no LLM call | 0d139ca |
| C-11 Retry without failure | same file `::test_retry_without_a_failure_does_nothing` | Whole result; no LLM call | 0d139ca |
| C-09, BR-42 text length | `tests/api/test_http.py::test_blank_or_too_long_text_is_refused`, `::test_longest_text_is_accepted` | Status; LLM requests | 0d139ca |
| HTTP limits | `tests/api/test_http.py` (others) | Host names, security policy, no other page | 0d139ca |
| ENB-06, AC-018-01 page | `tests/browser/test_page.py::test_page_waits_and_shows_the_reply` | Turns, texts, attributes, Send, focus, axe | ff1a48e |
| C-06, C-10 restart, no answer | same file `::test_restart_of_the_server_…`, `::test_message_without_an_answer_…`, `::test_page_stops_waiting_…`, `::test_send_starts_the_session_…` | Notice, empty log, alert without Retry, next message works | ff1a48e |
| Retry, input, layout in the page | same file, other tests | Waiting line, removed Retry, Enter and Shift+Enter, 320 px, composer | ff1a48e |
| ENB-01 clean checkout | `tests/meta/test_clean_checkout.py` | Page after `uv run borrowbay`; exit code 0 of `check.py` with 0 skipped | b11d2db for the check |

**Tests that did not fail first in the history**

- `test_later_start_changes_nothing`, `test_no_tracked_file_has_a_key`, `test_env_file_is_ignored` and `test_page_writes_no_html_from_text` state that something does not happen. They passed, or had no file to read, before the code.
- The import rules came with `pyproject.toml` in d1f3010, before their tests in 932ba73. The rules were removed for one run: 10 tests failed. With the rules back, all passed. The `__import__` search is a part of its test, so nothing could fail there.
- `test_clean_checkout_starts` passed at once, because the application was ready.

Files changed outside the expected list: `src/borrowbay/**/__init__.py` and `tests/**/__init__.py`, where a package needs one; `src/borrowbay/web/borrowbay.css` and `fonts/`, copied as section 2 asks; `tests/support/schedule.py` and `tests/support/proposals.py`, shared by several tests.

**Findings of the review**

The first version of this report said that each read-only layer had its own test. That was wrong: only `query_only` had one.

| Finding | What changed | Test failed first |
|---|---|---|
| F-M0-01 | A test for the read-only mode with `query_only` off | The code was right, so the protection was removed for one run: the test failed. Test: e362a94 |
| F-M0-02 | Tests with real parts for the lock (two turns at once), the address (127.0.0.2 is refused), both busy timeouts (a second connection holds the database), `BEGIN IMMEDIATE` (two first starts at once), one transaction (a refused insert in the middle), the status (a 503 with a body that could be drawn) and the IME event | As F-M0-01: eight protections removed one at a time, each time a test failed. Tests: e362a94 |
| F-M0-03 | 422 for text that is not valid Unicode and for an epoch that is not an integer. The error answer no longer repeats the input | 454d287, fixed in dbc52ba |
| F-M0-04 | Named, without a traceback: a wrong port or address, a blank model or provider, the last day of the calendar, a `.env` that is not UTF-8 (the file is named, because the setting is not known). The message for an address no longer repeats a part of it | 64a3077, fixed in 3760d02 |
| F-M0-05 | Always one worker | 64a3077, fixed in 0913560 |

**Deviations from the plan**

- Step 2 of `check.py` runs `ruff check` without `TID251`. Otherwise a banned call stops at "lint" and step 3 can never report it.
- The turn takes the lock one more time, before the LLM call, to read the instruments. A failed read there must end as `failed_internal`, not break step 1.
- `BookingService` has one more public method, `create_if_empty`, for the first start.

Contract gaps found:

- `03`, section 5.3, gives no `data-kind` for the alert "No answer", which the page makes itself. It has none here. Its heading is "No answer".
- The brief does not say what a message gets if the database cannot be opened **and** no key is set. The schedule is read first, so it is `failed_internal`.

Not done or not sure:

- The script fallback for `field-sizing` is built, but no test covers it. The test of an input method (IME) sends the event that a browser sends; no real IME was used.
- The tests of the busy timeout show that a lock of 0.3 seconds is waited for. They do not show the full value of 5 seconds.
- F-M0-06 is open. It is a gap of the contract and goes to M8.
- The browser asks for `/favicon.ico` and gets 404. The approved design has no icon.
- The check ran only with Google Chrome, not with the Chromium of Playwright.

Evaluation content seen: no
