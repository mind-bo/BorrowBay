# Builder report: M1a, LLM client

Commit: 7492673, after the review of a2c440e (the commit after it changes only `verify/`)    check.py: exit 0, 450 passed (436 without a browser, 14 in the browser), 0 skipped

Run on a clean clone with `uv sync --locked` (exit 0) and `uv run python scripts/check.py --browser-channel chrome`. `uv run pytest tests/meta --browser-channel chrome`: exit 0, 2 passed. No live call and no real key. `llm/openrouter.py` and `llm/schema.py`: 100% of lines and branches.

"client" is `tests/integration/test_llm_client.py`, "turns" is `tests/api/test_hosted_model_turns.py`, "parsing" is `tests/unit/test_reply_parsing.py`.

| Criterion or task | Test (file::name) | What the test compares | Commit where it failed first |
|---|---|---|---|
| ENB-05 request | client `::test_propose_sends_the_agreed_request`, `::test_compose_sends_the_agreed_request`, `::test_propose_sends_context_and_continuation`, `::test_pinned_provider_and_reasoning_are_sent` | Whole body of both calls, with and without the two fields, each value of `LLM_REASONING` | 14cf833 |
| ENB-05 headers | client `::test_request_is_one_post_with_the_key_in_one_header`, `::test_spaces_around_the_key_are_left_out` | Method, path, all headers | 14cf833, a39d1c8 |
| ENB-05 proxy, redirect | client `::test_loopback_address_never_goes_through_a_proxy`, `::test_redirect_is_not_followed` | Requests of both servers, kind | 14cf833 |
| C-01, C-02 schemas | `tests/unit/test_reply_schemas.py` | Both schemas, whole | 8de2f4c |
| C-01 check step 1 | parsing `::test_operation_…`, `::test_each_operation_type_is_accepted`, `::test_no_operation_and_several_operations`, `::test_reply_without_the_agreed_form_is_invalid`, `::test_operation_with_a_wrong_value_is_invalid` | Typed value, or kind without a cause; each wrong operation alone and as the second one | 8de2f4c |
| C-02 table | parsing `::test_answer_…`, `::test_not_found_ignores_the_statements`, `::test_fixed_sentence_counts_as_not_found`, `::test_other_answer_is_invalid` | Typed value, or kind without a cause; 4 and 5 sources, 8 and 9 statements | 8de2f4c |
| ENB-05 mapping, one request; ENB-02 key | client `::test_failed_call_has_its_kind_one_request_and_no_key` (34 cases), `::test_refused_connection_is_unavailable`, `::test_key_that_no_header_can_hold_…`, `::test_no_key_gives_no_request` | Kind, number of requests, cause, context, traceback, logging at DEBUG, console | 14cf833 |
| ENB-05 deadline, cancel | client `::test_slow_reply_ends_shortly_after_the_limit`, `::test_cancelled_call_stays_cancelled` | Kind and time between 0.5 and 1.5 s for a limit of 0.5 s | 14cf833 |
| ENB-02 console line | client `::test_console_has_one_line_for_each_call`, `::test_values_of_the_provider_are_cut_and_have_no_key` | Whole lines | 14cf833 |
| C-06; nothing private | turns `::test_failure_gives_its_error_and_retry_asks_again`, `::test_nothing_private_of_the_session_is_sent` | Whole reply; user message of both requests; no key in the answers; body without member, booking, review and session ID | a39d1c8 |
| Application with a fake provider | `tests/integration/test_command.py::test_application_answers_with_a_provider_on_this_computer` | Answer, one request, complete console output | a39d1c8 |
| F-M0-07 | `tests/unit/test_command_helper.py::test_caller_can_remove_a_variable` | Environment of the started process | 8662e4b |

**Tests that did not fail first for their own reason**

- F-M0-07: at 8662e4b the test stopped at the new field `console`. With that field and the old environment, it failed with the variable from outside.
- `test_no_key_gives_no_request` for a missing key, the one for a refused connection, and similar cases of `UNAVAILABLE` could pass before, because the client of M0 gave that kind to every call.
- Eight protections of the code were removed one at a time (level of the two loggers, proxy, redirect, deadline, exception without context, key before the cut, printable characters, number of sources). A test failed each time.

Files changed outside the expected list:

- `src/borrowbay/texts.py`: the fixed sentence of C-12, which `parse_compose` needs.
- `src/borrowbay/settings.py`: `is_loopback` is now public, so that the rule exists once.
- `src/borrowbay/__main__.py`: one line sends log lines of level INFO to the console.
- `tests/api/test_message_turns.py`: the M0 test for a client with a key is removed. It tried to reach `openrouter.ai`; the new tests replace it. In `test_reply_parsing.py`, two M0 cases changed, because C-01 permits several operations and all five types.
- `tests/meta/test_clean_checkout.py`: follows the corrected helper.

**Findings of the review**

| Finding | What changed | Test failed first |
|---|---|---|
| F-M1a-01 | Slow answers of the fake provider end after 3 seconds (949623e). This is the outer limit for every test that uses them | Only test code. With the deadline removed from the client, 4 tests failed and the run ended after 18 seconds |
| F-M1a-02 | `propose` and `compose` raise a failure, and also a cancellation, without the inner frames. The tests read the local variables of each frame, for each failure kind and for a cancelled call | 4eda4ad, fixed in 7492673 |
| F-M1a-03 | A blank `LLM_PROVIDER` is absent; `openrouter.ai.` needs a provider like `openrouter.ai` | 4eda4ad, fixed in 7492673 |
| F-M1a-04 | A base URL with a user or a password stops the start; the message names the setting, not the value | 4eda4ad, fixed in 7492673 |

The clearer rules of C-01 and C-02 have tests in "parsing": `60.0` (new in 4eda4ad, passed at once), `"60"`, the forms of date and time, and `not_found` with and without the key `statements`.

**Decisions**

- `provider` and `reasoning` depend only on `LLM_PROVIDER`. The settings refuse a key for `openrouter.ai` without a provider, so the rule "or the host is `openrouter.ai`" adds no case.
- The two HTTP libraries log only from level WARNING. At DEBUG they print the headers of a reply, which can repeat the key.
- A key of spaces counts as no key. Spaces and line ends around a key are left out.
- A key in the ID or model of a reply is shown as `[key]`. A cancelled call also prints its line, as `cancelled`.
- A field that is missing from a reply, for example the ID after a 503, is shown as `-`.

Contract gaps found:

- `05`, section 2.1, puts the tests of the client in `tests/unit/llm`; the brief says integration. The brief was followed.
- `not_found` without the key `statements`, and a duration of `60.0`: both invalid. The contract now says so.

Not done or not sure:

- Nothing was tried against OpenRouter, a TLS connection or a real proxy.
- The connection guard of the tests lets a proxy on 127.0.0.1 through. No test uses an outside address now.
- The frame of `propose` or `compose` still refers to the request object that its caller gave, with the message of the member.

Evaluation content seen: no
