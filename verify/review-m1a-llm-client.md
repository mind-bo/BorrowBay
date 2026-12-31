# Review of M1a, LLM client: second round

Commit 4a96153 (diff a2c440e..HEAD), 2026-12-27. Same reviewer as the first round. New clean clone: yes. No live call. The first round follows below.

**Commands:** `uv sync --locked` exit 0; `check.py --browser-channel chrome` exit 0, 436 + 14 = 450 passed, 0 skipped; `pytest tests/meta --browser-channel chrome` exit 0, 2 passed. The last two ran in parallel. Complete output: `builder-check.txt`; first round: `builder-check-round1.txt`.

| Finding | State | Evidence |
|---|---|---|
| F-M1a-01 | **Closed**, 949623e | Deadline removed: 4 tests fail, the run ends after 34 s, no hang. Slow answers of the fake provider last at most 3 s; the tests still demand an end before 1.5 s |
| F-M1a-02 | **Closed**, 7492673 | Own probe for `propose` and `compose`, `UNAVAILABLE`, `INVALID_REPLY`, and a cancel by an outer time limit: the last frame has only `self`, `request` and, for `compose`, the passage IDs. No cause, no context, no key |
| F-M1a-03 | **Closed**, 7492673 | The 54 combinations again: a blank provider is absent on each host; `openrouter.ai.` with a key and no provider is refused |
| F-M1a-04 | **Closed**, 7492673 | User, password or both in the base URL: the start stops, the value is not printed |

**Request object in the outer frame:** accepted. The brief names key, header and body. The object is the input that the caller made and holds itself; it is not the body that was sent. It has no key, no header and no reply, and a normal traceback does not print it. In the real process, no key and no message text was on the console. Removing it would bring nothing, because the frame of the caller refers to the same object.

**Protections removed again** (`mutations-round2.txt`): 30 changes, one at a time: the 23 of the first round and 7 for the new code (frames of both calls, of `compose` only, of a cancel; user in the address, also only the password; final dot; blank provider). A test failed each time.

**Test first:** 4eda4ad fails before 7492673 (55 failed, 76 passed in 119.56s (0:01:59)). F-M1a-01 is test code only.

**Weakened tests:** none. The shorter patience of the fake provider makes the test stronger. `scripts/`, `pyproject.toml` and `uv.lock` are unchanged.

**Contract (704975f):** the code follows the new sentences of C-01 (`60.0` is invalid) and C-02 (`statements` must be there for `not_found`); both have tests. The contract gap of the first round is settled.

**New findings:** none. Noted, no finding: `propose` and `compose` repeat the same two lines for the clean traceback. This is acceptable, because the frame that raises must not hold the body.

**Not checked:** as in the first round, section 8.

**Verdict: PASS.** Open findings: none.

---

# Review of M1a, LLM client

Milestone M1a, commit a2c440e (start 79768a9), 2026-12-27. Reviewer: separate agent, fresh context, did not write the code. The builder's report was read only after the probes and the mutations were started and the findings on settings and traceback were in hand. Clean clone: yes (`/tmp/review-m1a/clone`). No live call.

## 1 Commands

| Command | Exit | Result |
|---|---|---|
| `uv sync --locked` | 0 | |
| `uv run python scripts/check.py --browser-channel chrome` | 0 | 423 + 14 = 437 passed, 0 skipped |
| `uv run pytest tests/meta --browser-channel chrome` | 0 | 2 passed |

Complete output: `builder-check.txt`. The last two ran in parallel.

## 2 Criteria

| Task | Builder test | Compares every "Then"? | Result |
|---|---|---|---|
| ENB-05 request, one POST | `test_llm_client.py`: agreed request of both calls, headers, pinned provider | Yes: whole body, all headers, number of requests | Pass |
| ENB-05 deadline | `test_slow_reply_ends_shortly_after_the_limit` | Yes, but see F-M1a-01 | Pass |
| ENB-05 mapping | `test_failed_call_has_its_kind_one_request_and_no_key`, redirect, refused | Yes, for `propose`; `compose` shares the code | Pass |
| ENB-05 parsing (C-01 step 1, C-02) | `test_reply_parsing.py`, `test_reply_schemas.py` | Yes; each wrong operation also as the second one, limits on both sides | Pass |
| ENB-02 key | Same failure test, console tests, turns, process test | Yes: logging at DEBUG, console, text, cause, context, API answer | Pass; see F-M1a-02 |
| C-06 through the page | `test_hosted_model_turns.py` | Yes: whole reply, Retry sends the same user message | Pass |
| F-M0-07 | `test_caller_can_remove_a_variable` | Yes | **Closed** |

## 3 Weakened checks

`scripts/`, `pyproject.toml` and `uv.lock` are unchanged. No new skip, xfail or limit. One new `noqa` in `src` (BLE001, `openrouter.py:138`, with a correct reason).

| Change | Judgement |
|---|---|
| `test_hosted_client_with_a_key_is_unavailable` removed | Right. It checked the M0 stub and would now try `openrouter.ai`. The new turn tests check more |
| Parser cases "two operations" and "another operation" no longer invalid | Right. C-01 makes both valid. They are now positive tests with exact values |
| `running()` gives an object with the console output | Right, needed for F-M0-07 and the key test |

## 4 Test first

Run at each test commit: 8662e4b 1 failed; 8de2f4c 171 failed, 3 passed; 14cf833 71 failed, 4 passed; a39d1c8 82 failed, 6 passed. The INFO line in `__main__` came after a failing test (2afd169: 1 failed, 2 passed). Exceptions: 8662e4b fails first on the missing field `console`; the few that pass early are cases where the M0 stub already gave the right kind. The builder reports both.

## 5 Own probes

Own raw socket server, `probe.py`, `probe2.py`, `proc.py`; output in `probe.txt`.

| Probe | Result |
|---|---|
| Exact body and headers | As brief and 03, 4.4 |
| 201, 204, 301, 307, 400, 404, 408, 429, 500, 503, 599, with `Location`, `Retry-After`, key in header and body | `UNAVAILABLE`, one request each |
| Dripping body, headers, chunks, and body of a 500; limit 1 s | `TIMEOUT` after 1.01 s each |
| Closed connection, garbage, broken gzip | `UNAVAILABLE` |
| Error object together with `finish_reason: length`, at both places | `UNAVAILABLE`, so the error is read first |
| `finish_reason` `error` without an object, `tool_calls`; null content | `INVALID_REPLY` |
| Wrong value in the first of two and the third of three operations | `INVALID_REPLY` |
| Compose order: fixed sentence with an unsent source; split over nine statements without sources; `not_found` with a wrong form | `not_found`, `not_found`, `INVALID_REPLY`, as the brief says |
| Cancel after 0.3 s | `CancelledError`, no context, line `cancelled` |
| Key sent back in error, ID, model, headers, content, `equipment`, `question` | In no log, answer, exception text, cause, context or printed traceback |
| Real process with asyncio debug: 401, unsupported proposal, slow headers | One line for each call; uvicorn lines not doubled; no key, no message text |
| Text with a lone surrogate | API gives 422, no request |

**Protections removed one at a time** (`mutations.txt`): 23 changes, among them all nine that were asked. 22 made a test fail. The one that removes the deadline completely did not fail: the run hung (F-M1a-01). With a read timeout in place of the deadline, 3 tests failed.

**Decisions of the builder**

- `provider` and `reasoning` depend only on `LLM_PROVIDER`. I tried 54 combinations of host, key and provider. With host `openrouter.ai` (also upper case, also with port) a key without a provider is refused at the start, also a blank one, so a request to it always has both fields (`reasoning` except for `omit`). Without a key there is no request. The rule of 03, 4.3, is met. Two odd edges: F-M1a-03.
- INFO in `__main__`: right and needed. It opens only the root logger; `httpx2` and `httpcore2` stay at WARNING.
- `httpx2` log level set at import in `openrouter.py`: a side effect of an import, but it protects the key also in a suite that does not use `__main__`. Accepted.

## 6 Questions of section 6

1. Comments that repeat or mislead: none. 2. Wrong names: none. 3. Needless branch or option: none. 4. Hidden error: none; `openrouter.py:138` turns every error into `UNAVAILABLE`, as the brief wants. 5. Rule in the page or import that points up: none. 6. Test that passes with wrong behaviour: none found; one that hangs, F-M1a-01. 7. Same rule twice: the schema for the provider and the pydantic models in `schema.py`; needed, because the schema must be inline, and both are tested against the contract.

Slop: the dictionary `OPERATION` stands in three test files with other values. Acceptable, no finding.

## 7 Findings

No blocker, no major, 4 minor.

| ID | Severity | Rule | Where and steps | Expected | Actual | Fixed in |
|---|---|---|---|---|---|---|
| F-M1a-01 | minor | 05, a check must be able to fail | `tests/integration/test_llm_client.py`, `failure_of` and the slow cases. In `openrouter.py` replace the limit of `asyncio.timeout` by `None`, run the file | A failed test within seconds | The run hangs; I stopped it after 100 s. Without an outer limit, a lost deadline blocks `check.py` and names no test. Give the test its own outer limit, for example `asyncio.wait_for` | second round: closed, 949623e |
| F-M1a-02 | minor | Brief, "Errors": no traceback that leaves the client holds the key, a header or a body | `openrouter.py`, `_ask`. Provoke a 401 and walk `failure.__traceback__` | No reference to them | The frame of `_ask` keeps `response`, whose `request.headers["authorization"]` is the key, and `body` and `reply`. The normal traceback does not print them; a tool that records local variables does. The builder names it under "Not sure". Fix: keep only status and content, or raise with a clean traceback; or the coordinator limits the sentence of the brief to printed text | second round: closed, 7492673 |
| F-M1a-03 | minor | 03, 4.1 (an empty value counts as absent) and 4.3 (Swap) | `settings.py`, `_pinned_provider`; `openrouter.py`, `if settings.llm_provider`. (a) Host `example.org`, `llm_provider=" "`. (b) Base URL `https://openrouter.ai./api/v1` with a key and no provider | (a) No `provider`, no `reasoning`, as for a blank key. (b) Refused, or both fields sent | (a) Sends `"order": [" "]` and `reasoning`. (b) Accepted and sent without pinning and without `data_collection: deny`. Both need an unusual setting | second round: closed, 7492673 |
| F-M1a-04 | minor | Brief, "Request": `Authorization: Bearer <key>` | `settings.py`, `_https_or_loopback`. Base URL `http://u:p@127.0.0.1:<port>/v1` | Refused at the start, or the Bearer header is sent | Accepted; the HTTP library replaces the header by `Authorization: Basic dTpw`, so each call would fail with 401 without a hint | second round: closed, 7492673 |

Contract gap, for the coordinator: C-02 says that `statements` is ignored for `not_found`; the brief checks the form first, and the code follows the brief. One sentence in C-02 would settle it.

## 8 Not checked

- A live call, OpenRouter, TLS, a real outside address, a real proxy, DNS that hangs.
- The real behaviour of a provider with this schema (M1b).
- `compose` inside a turn (from M3).
- Windows, macOS, other Python versions than 3.13.
- The evaluator's suite; the evaluation repository was not opened.

**Verdict: PASS** (no open blocker or major)
