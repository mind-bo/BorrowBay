# Review note M0

## Second round: commit e7881f67ae8a5026a77028e4de2b275a668b8ebd, 2026-12-27

Same reviewer. Diff 5c1e14f..e7881f6. Clean clone: yes, `/tmp/review-m0/clone2`.

**Commands** (complete output: `/tmp/review-m0/builder-check.txt`): `uv sync --locked` exit 0; `check.py --browser-channel chrome` exit 0, 178 + 14 passed, 0 skipped; `pytest tests/meta --browser-channel chrome` exit 0, 2 passed.

| Finding | State | Evidence |
|---|---|---|
| F-M0-01 | closed | `mode=ro` changed to `mode=rw`: 3 tests fail. `query_only` off: 3 tests fail |
| F-M0-02 | closed | Each protection broken again, one at a time: no lock, `0.0.0.0`, reader and writer timeout 0, plain `BEGIN`, early COMMIT, no status check, no `isComposing`. A test fails each time |
| F-M0-03 | closed | Lone surrogate and NaN epoch give 422, without the input in the answer |
| F-M0-04 | closed | Last day, wrong port, broken address, blank model and provider are named; a `.env` that is not UTF-8 is named as a file; exit 1, no traceback, no key |
| F-M0-05 | closed | `WEB_CONCURRENCY=2`: the server starts |
| F-M0-06 | open, minor | Contract gap; the coordinator moved it to M8 |
| F-M0-07 | open, minor, new | `tests/support/command.py:27` merges `os.environ` over the environment that the fixture in `tests/meta/test_clean_checkout.py` made without `VIRTUAL_ENV`. In `test_clean_checkout_starts` the variable of the outer environment comes back. Expected: the clean checkout does not see it. uv uses the environment of the folder anyway, so the test still passes for the right reason |

**Weakened tests:** none removed, no limit, skip or ignore changed; `scripts/`, `pyproject.toml`, `uv.lock` and `docs/` are unchanged. The one loss is F-M0-07. The changed 503 test is stricter.
**Test first:** 454d287 (8 failed) and 64a3077 (8 failed) fail before their fixes; I ran both. The tests of e362a94 guard code that was already right.
**Repeated:** all probes of the first round, same good results; five more runs of `tests/api` and `tests/integration`, no flaky test; five protections of the new code broken (one worker, integer epoch, error answer, last day, `.env`), a test failed each time.
**Not checked in addition:** `tests/integration/test_command.py` expects a refused connection on 127.0.0.2. This was seen on Linux only. On macOS that address is normally not set up, so the test may wait and fail there; try it before the check is run on a Mac. Else as in section 8 below.

**Verdict: PASS** (no open blocker or major; two minor points open)

---

## First round: commit 5c1e14f

Milestone M0, commit 5c1e14f38bde6b92e9c33bcde5a6d0e572433887, 2026-12-27. Reviewer: separate agent, did not write the code. Clean clone: yes, `/tmp/review-m0/clone`. Evaluation content opened: no. The builder's report was read only after sections 1 to 8 were written.

**1 Commands** (complete output of this round: `/tmp/review-m0/builder-check-5c1e14f.txt`)

| Command | Exit | Result |
|---|---|---|
| `uv sync --locked` | 0 | 44 packages, Python 3.13.18 |
| `uv run python scripts/check.py --browser-channel chrome` | 0 | 7 steps; 148 + 13 passed, 0 skipped; `schedule/writer.py` 100% of branches |
| `uv run pytest tests/meta --browser-channel chrome` | 0 | 2 passed, 0 skipped |
| `uv run borrowbay` without a key, page in Chrome | - | Page opens; a message gets "No reply" with Retry |

**2 Criteria** (no story criterion closes at M0; the rows are the tasks)

| Task | Builder test | Compares everything in "Done when"? | Result |
|---|---|---|---|
| ENB-01 | `tests/meta/test_clean_checkout.py`, `tests/test_architecture.py` (planted imports) | Yes | Pass |
| ENB-02 (M0 part) | `tests/unit/test_settings.py`, `test_message_without_a_key_gives_the_error_with_retry`, three static tests | Yes for the listed values; gaps F-M0-04, -05 | Pass |
| ENB-03 | `tests/integration/test_schedule_database.py` | Rows yes; one of the two read-only layers has no own test (F-M0-01) | Pass |
| ENB-06, first part | `tests/api/`, `tests/browser/test_page.py` | Yes; gaps F-M0-02 | Pass |

**3 Weakened checks:** none. The baseline had no tests. Commit 645ddfd changed the file list of the key test: without Git data it now asks Git which files it would track. The test still reads every tracked file. No skip, no expected failure. The warning exception and the exclusion of `raise NotImplementedError` are those of 03 and the brief.

**4 Test first:** yes for the database (e804866: 21 failed), settings (a7c186b: 34 failed), turns (0d139ca: 21 failed, 60 errors) and page (ff1a48e: 19 failed, 13 errors); I ran these commits. Exception: the import tests (932ba73) passed at once, 69 passed, because the contract and the lint ban came with the base in d1f3010. The planted imports show that they can fail. The meta tests (b11d2db) come before `check.py` (d45587c); I did not run them at that commit.

**5 Own probes**

| Probe | Result |
|---|---|
| Two sessions, one waits; the other sends | Each gets its own answer |
| 30 times two parallel messages in one session | Always one answer and one `turn_active` |
| Slot is booked while the LLM call waits | Not reported as free; error with Retry |
| Cancel a request while it waits for the lock, 50 times | No session stays blocked |
| Database locked in a turn, and at the start | 5 seconds, then error or start; Retry works after the lock |
| Corrupt, deleted, read-only database; name with `?`, `#`, `%` | Error, or answer for read-only; the corrupt file is not changed |
| Failure in the middle of the first creation; six first starts at once | 0 tables, next start creates all; 3 bookings, no repeat |
| Server killed during a waiting turn, then started again | "No answer"; next Send: notice and empty conversation; next message works |
| Retry after a restart; double click on Retry | Notice; one Retry request |
| Three sends in one script step | One message request |
| `<img onerror>`, `<script>`, right-to-left mark | Shown as characters, no element made |
| 2,000 characters without a space at 320 px; 200% text at 320 px | No horizontal scroll |
| Keyboard only: skip link, Enter, Shift+Tab, Space on Retry | Works; focus returns to the input |
| Other, empty and odd Host headers; `..` in `/static` | 400; 404 |
| Odd bodies: lone surrogate, NaN epoch | 500, F-M0-03 |
| Odd settings and environment | F-M0-04, -05; no key in any output |
| Connection lost while the server works, then Send | F-M0-06 |

Protections broken one at a time in a throwaway copy (23): 14 made a builder test fail (Host check, `turn_active`, epoch, `query_only`, foreign keys, snapshot cleared, turn ID cleared, duration, occupied slot, CSP, key in the start error, three of the page). **9 did not**: see F-M0-01 and -02.

**6 Questions of section 6**

1. Comment that repeats the code or is wrong: none.
2. Name that says something else: `settings.py:104` `_create_folder` is a validator with a side effect; the name says so. None.
3. Branch or parameter without need: `search` and `log` in `turns/messages.py:64-65` are unused, but the brief requires them. None.
4. Hidden error: none. `turns/messages.py:128` prints a traceback, as 03, section 3.1, says.
5. Rule in the page or in `http.py`, import that points up: none.
6. Test that passes with wrong behaviour: `tests/browser/test_page.py` `fail` (503) sends a body that is not JSON, so the test also passes without the status check in `app.js:36`. More in F-M0-01 and -02.
7. Same rule in two ways: the limit of 2,000 is in `http.py:35` and `index.html:26`; this follows the approved screen. None.

**7 Findings** (blocker 0, major 0, minor 6)

| ID | Severity | Rule | Steps | Expected | Actual | Fixed in |
|---|---|---|---|---|---|---|
| F-M0-01 | minor | 05, 2.2 rule 7: one test for each layer | In `schedule/reader.py:26` replace `mode=ro` with `mode=rw`; run the tests | A test fails | 148 passed. `query_only` alone keeps `test_reader_connection_cannot_write` green; only `query_only` has its own test. The code itself is right | open |
| F-M0-02 | minor | 05, 2.2 rule 1; brief section 3 (one lock, 127.0.0.1, `busy_timeout` 5000, status 5xx); 03, 3.1 and 3.3 | Break one at a time: `session.py:117` no lock; `__main__.py:22` host `0.0.0.0`; `reader.py:27` or `writer.py:41` timeout 0; `writer.py:55` plain `BEGIN`, or COMMIT directly after it; `app.js:36` no status check; `app.js:191` no `isComposing` | A test fails for each | All pass. The behaviour was right in my probes of the lock, the timeouts and the creation in one transaction | open |
| F-M0-03 | minor | Brief, HTTP: 422 for a text or body that is not permitted | POST `/messages` with `{"epoch":1,"text":"free \ud800"}` (JSON escape), or `{"epoch":NaN,"text":"x"}`. `http.py:32-36` | 422 | 500: the error answer repeats the input and cannot be encoded. The server goes on. I found no way to do this by typing in the page | open |
| F-M0-04 | minor | Brief, Settings: a wrong value stops the start with the setting name | (a) `BORROWBAY_CLOCK=9999-12-31T09:00`, new database; (b) `.env` with a byte that is not UTF-8; (c) key set and `BORROWBAY_LLM_MODEL=" "`, or `https://x:abc/v1` as base URL. `settings.py:58,70,81`, `__main__.py:13-21` | Name and message | (a) `OverflowError` traceback; (b) `UnicodeDecodeError` traceback, no setting name, no key in it; (c) the server starts | open |
| F-M0-05 | minor | Brief, Commands: one worker | `WEB_CONCURRENCY=2 uv run borrowbay`. `__main__.py:22` gives no `workers=1` | Starts with one worker | uvicorn takes the variable and ends with exit code 3 | open |
| F-M0-06 | minor, contract gap | 03, 3.2: the page draws nothing for `turn_active` | Send; the connection is lost while the server works; the page shows "No answer"; Send again before the first turn ends. `app.js:136-137` | The member sees what happened | The second message stands without a reply. The code follows 03; the coordinator decides if a text is needed | open |

**8 Not checked:** Chromium of Playwright (download refused here); Windows, macOS, Python 3.12; screen reader; a real IME; forced colours; `field-sizing` fallback; the hosted LLM; `uv` versions other than the installed one; the meta tests at their first commit; anything of the evaluation repository.

**Verdict: PASS** (no open blocker or major)

**Added after reading the builder's report:** its row "ENB-03, NFR-06 reader" says "each layer alone". That is not so for `mode=ro` (F-M0-01). The report names the missing IME test itself. Nothing else changes the findings.
