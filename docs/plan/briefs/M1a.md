# M1a: LLM client

Branch and folder: `m1a-llm-client`. Start tag: `m0-accepted`. Work only in this folder.

**Goal:** the application can make the calls `propose` and `compose` safely: one request, a hard limit of 30 seconds, strict checks of the reply, and one clear result for each kind of failure. No key and no live call.

**Tasks:** ENB-05 and the next part of ENB-02 (the key in console and error output). ENB-10 is the work of the external evaluator, not yours.

## 1. Read only

| File | Part |
|---|---|
| `docs/roadmap/M1a.md` | All |
| `docs/contract.md` | C-01 (input, output, check step 1), C-02, C-03 (fields of `context` and `continuation`), C-06, C-09 (LLM timeout) |
| `docs/plan/03-boilerplate-plan.md` | Sections 2.2, 3 (`llm/port.py`), 4, 5.1, 5.2, 5.4. Names and signatures are fixed |
| `docs/plan/05-test-strategy.md` | Section 2 |
| `docs/plan/06-verification-loop.md` | Sections 3, 4.2 and 8 |
| `verify/report-m0-walking-skeleton.md`, `verify/review-m0-walking-skeleton.md` | What exists, and finding F-M0-07 |
| `src/`, `tests/` | All |

**Do not open** the evaluation repository or any evaluation file, wherever it is. Invent your own test data. If you find such a file, stop and report it.

## 2. What to build

**Files:** `llm/openrouter.py`, the complete `llm/schema.py`, `llm/prompts/propose.md`, `llm/prompts/compose.md`, `tests/support/provider.py`, the tests of section 3, `README.md` (status line), `verify/report-m1a-llm-client.md`. Add a file only if it has a clear reason, and name it in the report.

| Part | Behaviour |
|---|---|
| Request | One `POST <base URL>/chat/completions` with the body of `03`, section 4.4, and nothing more. `Authorization: Bearer <key>`. No retry, no redirect. A loopback address never goes through a proxy |
| `provider`, `reasoning` | Sent if the host is `openrouter.ai` or `LLM_PROVIDER` is set (`03`, section 4.3, Swap). `provider` has the four fields of 4.4. `LLM_REASONING=omit` leaves out `reasoning` |
| Schema | `propose` and `compose`, `strict: true`, written inline without `$defs`, as C-01 and C-02 describe: all keys required, nullable types, enums, `additionalProperties: false`. `missing` allows `equipment` and `start_time` |
| System message | The text of `llm/prompts/<call>.md`, read from the package. The real prompts are written at M1b by another role. Put one neutral sentence in each file now, "Reply with one JSON object that follows the schema.", and no rule or example |
| User message of `propose` | One JSON object, UTF-8, with exactly these keys: `today` and `booking_day`, each `{"date", "weekday"}`; `instruments`, a list of `{"id", "name"}`; `context`, `{"equipment_id", "date", "start_time"}`; `continuation`, null or `{"type", "equipment_id", "start_time", "missing", "candidates": [{"equipment_id", "start_time"}]}`; `message`. Empty values are null. Times are `HH:MM`, weekdays are English. Never a member, a session, a booking or a booking ID |
| User message of `compose` | One JSON object with exactly: `message`, `question`, `passages`, a list of `{"id", "source_type", "title", "section", "scope", "effective_date", "text"}` in the given order |
| Deadline | `asyncio.timeout` around the whole call, from connecting to the last byte, with `LLM_TIMEOUT_SECONDS`. It ends the call also if bytes still arrive |
| Mapping | `03`, section 4.4, "Mapping", in that order. No key: `NOT_CONFIGURED`, without a request. The client raises `LlmFailure` and nothing else. A cancelled turn stays cancelled |
| `parse_propose` | Check step 1 of C-01 for **every** operation of the list, also if there are several. Then none, one or several. Date only as `YYYY-MM-DD` and time only as `HH:MM`, both existing. A key that is missing is invalid; an unknown key is ignored. A string that must hold something is not blank |
| `parse_compose` | The table of C-02, in this order: form of the JSON, `not_found`, the fixed sentence after normalising, then the limits. `sent` holds the passage IDs that were sent. The parser changes no text |
| Console | One line for each call: call name, result or failure kind, HTTP status, response ID, model, time. No header, body, message text or key. Values from the provider are cut to 80 printable characters, and the key is removed if a provider sends it back |
| Errors | No exception, cause or traceback that leaves the client holds the key, a header or a body |
| F-M0-07 | Correct the helper `tests/support/command.py`, so that a caller can really remove a variable |

`compose` is not called by a turn before M3. The page and the turns do not change; with a key and a fake provider, a supported question gives the M0 answer.

## 3. Behaviours to test

Write each test before its code, see it fail, commit it (`05`, section 2.2). The fake provider runs on 127.0.0.1 and records every request.

| Behaviour | Level | What must hold |
|---|---|---|
| The request has the agreed fields | integration | The whole body and the headers are compared, for both calls; with and without `provider` and `reasoning`; each value of `LLM_REASONING` |
| Nothing private is sent | integration | A session with a member, an open review and candidates: none of these IDs or names is in the body |
| A good reply gives the typed value | unit, integration | Each operation type, `none`, several; `answered`, `partial`, `not_found`; unknown keys |
| Each invalid reply is `INVALID_REPLY` | unit | One example for each case of C-01 step 1 and C-02, also in the second of two operations, wrong JSON types, and the limits on both sides (4 and 5 sources, 8 and 9 statements) |
| The fixed sentence counts as `not_found` | unit | Other apostrophe, letter case, spaces, no final stop, split over two statements, with sources |
| Each failed call has its kind | integration | 400, 401, 402, 403, 408, 429, 500, 502, 503, a redirect, a refused and a broken connection, an error inside a 200 at both places: `UNAVAILABLE`. Another `finish_reason`, no choice, no text, a body that is not JSON: `INVALID_REPLY` |
| Slow replies end at the deadline | integration | No answer at all, and one byte at a time: `TIMEOUT`, shortly after the limit |
| One request, no retry | integration | The provider counted one request in **each** case above, and none without a key |
| The key appears nowhere | integration, api | For each failure and one success, also if the provider sends the key back: console, logging, exception text, causes and traceback, answer of the API |
| Failure and Retry reach the page | api | Real client and fake provider: C-06 texts; Retry sends a second request with the same user message |
| An application with a fake provider answers | meta or integration | `uv run borrowbay` as a process, with `BORROWBAY_LLM_BASE_URL` on 127.0.0.1: a supported question gets the answer |

## 4. Not in this milestone

A live call, real prompts, a new reply kind, slot rules, search, log, a change of the page.

## 5. Done when

1. On a clean clone: `uv sync --locked`, `uv run python scripts/check.py --browser-channel chrome` with exit code 0 and 0 skipped tests, and `uv run pytest tests/meta --browser-channel chrome`.
2. The key test covers every failure kind.
3. `verify/report-m1a-llm-client.md` has the report of `06`, section 4.2.

## 6. Stop and ask when

- The contract, the plan and this brief disagree.
- A package must be added or changed, or a file in `docs/`, `content/` or `schema.sql` must change.
- You met evaluation data.
- A finding is not fixed after two rounds.
