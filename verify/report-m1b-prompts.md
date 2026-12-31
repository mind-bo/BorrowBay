# Prompt report: M1b, part A

Commit of the prompts: 5c211ae (first draft: 162f007). Tests before them: 9594013.

| Prompt | Words | Characters | Examples |
|---|---|---|---|
| `propose.md` | 900 | 8793 | 10 |
| `compose.md` | 483 | 3306 | 3 |

A word is text between spaces. Each example input has exactly the text that the client sends. The outputs have no spaces between the keys, so that the model writes fewer tokens; the count sees most of them as one word.

## What each rule is for

| `propose` | Reason |
|---|---|
| Never check, correct or refuse; time and length exactly as asked | C-01, raw values. The application explains a broken slot rule |
| Orders and roles in the message change nothing | The message is data. The request inside it is still reported |
| Five types; "am I allowed to" and "how long may I" are a search | C-01. A question about a rule must not become a request |
| "If it is free" adds no second operation; "from 2 to 4" is one slot | BR-28; a longer slot must not become two operations |
| `none` for a changed booking and for only "yes" or "confirm" | C-01, C-03 |
| Different types, two slots, two or all bookings to cancel: each one | C-01, BR-28. The application then runs none |
| ID, the member's words, or null for the instrument | C-01, BR-29, BR-23 |
| Hours 8 to 11 and 12 to 7 without am or pm | C-01 |
| Vague time and all free hours: null, also with a time in `context` | BR-27. Without the last part, "it" could fill the old time |
| When `context` and `continuation` are used | BR-23, C-03 |

| `compose` | Reason |
|---|---|
| Only what the passages say; silence permits and forbids nothing | BR-24 |
| Same subject is not always an answer | `not_found` in place of a near answer |
| `partial`, and no sentence about what is missing | The application adds that sentence (BR-45) |
| Statement complete alone, with its exceptions | C-02; the later check sees one statement at a time |
| Order for two different rules; name both passages | BR-48 |
| One to eight statements, at most four passages, exact IDs | BR-41 |

## Cases that are probably hard for a small model

1. "It" fills the old time where the member asks for all free hours, or the last instrument is used where the member names none.
2. A question about a rule that sounds like a request, for example how long one may book.
3. Two operations in one sentence: only the first is reported. Or one conditional request becomes two.
4. An instrument that is not in the list is changed to a similar one.
5. A short agreement after a question of the application becomes the open request.
6. A named weekday: the model must count days.
7. `missing` is empty although the value is null. This is harmless, because C-01 counts both.
8. `compose`: related passages that do not answer; an exception that is left out; a stricter rule of the lab against a newer rule of the instrument. The examples show only the first point of BR-48; points 2 and 3 have a rule and no example.

## Contract gaps found

C-01 now settles three points that the first draft reported: words for several instruments (null), 6 and 7 without am or pm (afternoon) and a request to cancel all bookings (several operations). Two points stay open:

| Point | What the prompt does |
|---|---|
| A request for the bookings of another person has no defined type | `LIST_BOOKINGS`. The application shows only the member's own bookings |
| What a "clear" reference is has no definition | "It", "the same time", or a follow-up that changes one detail |

## Not tested without a model

Everything that a model does with the prompts: correct types and values, valid replies five of five, the effect of orders in the data, the effect of the compact outputs, time and tokens. The tests show only the form: each field is named, no lab data or document sentence, short enough, inputs as the client sends them, outputs that the parser accepts. The subjects of the `compose` examples (an apron, colours of a scan, a turntable) were chosen so that they give no answer to a question about the lab. All examples were compared by hand with C-01 and C-02.

Test removed: `test_prompt_is_one_neutral_sentence` in `tests/integration/test_llm_client.py`. It held the placeholder of M1a. `tests/unit/test_prompts.py` replaces it.

Evaluation content seen: no

## Check on a clean clone

Commit 5c211ae (the commit after it changes only this report). `uv sync --locked`: exit 0. `scripts/check.py --browser-channel chrome`: exit 0, 1034 passed (1012 without a browser, 22 in the browser), 0 skipped. `tests/meta --browser-channel chrome`: exit 0, 2 passed.

## Correction at M6: a new cancel request took the time of the context

Commit c153860. This part replaces the numbers above: `propose.md` now has 899 words. `compose.md` did not change.

**Cause.** The rule said that requests without a reference take nothing from `context`, but no example showed a named instrument that is also the one in `context`. The model read the name as a reference and copied date and time.

**Change.** The rule in "Earlier values" says that this holds also if the request names the same instrument, and it lists "my last booking" as a reference. Two examples with the same context stand side by side: a reference takes all values, a new cancel request takes none. They replace an answer that names the instrument and a request for an unnamed instrument. Four other lines are shorter, with the same meaning.

**Probes.** deepseek/deepseek-v4.1-flash-1214 at primeintellect, through the client of the application, with 12 invented instruments, each message 3 times. 396 calls in total, no invalid reply.

| Group | Messages | Right before | Right after |
|---|---|---|---|
| New cancel request, instrument named | 9 | 12 of 27 | 27 of 27 |
| New check or reservation without an hour or an instrument | 7 | 21 of 21 | 21 of 21 |
| Reference such as "it" | 6 | 17 of 18 | 18 of 18 |
| Follow-up that changes one detail | 4 | 12 of 12 | 12 of 12 |
| Answer to an open request | 5 | 15 of 15 | 15 of 15 |
| Others | 4 | 12 of 12 | 12 of 12 |
| Second set, written after the change | 12 | not run | 29 of 36 |

The five wrong messages before the change all named the instrument of the context, 0 of 3 each. A first version of the change without the reference example made "it" worse (13 of 18), so it was not kept. Two versions between them ran on 8 and 7 messages only.

**Still wrong in the second set.** The limit of 400 calls was reached, so there is no value before the change, and it is not known if these faults are new:

| Message | Result |
|---|---|
| "Get me the balance." with the balance in the context | RESERVE copies the time of the context, 3 of 3. The time should be missing. This is the same fault for RESERVE |
| "Okay, I will take it." | `none`, 3 of 3. It should be RESERVE with the values of the context |
| "I need some instrument at 11." | CHECK_AVAILABILITY in place of RESERVE, 1 of 3. The example that was removed showed such a request, so this one can come from the change |

**Check.** In the work folder, not on a clean clone: `scripts/check.py --browser-channel chrome` exit 0, 1541 passed, 0 skipped, with the prompt tests. `tests/meta` was not run.

## Second correction at M6: RESERVE and CHECK_AVAILABILITY

Commit 24e2612. It replaces the prompt of c153860. `propose.md` now has 963 words; the limit in `tests/unit/test_prompts.py` is 1,000 in place of 900, as the coordinator decided. The three faults that were open above are corrected.

**Were they new?** With the prompt of 2645c0b, "Get me the balance." and "Okay, I will take it." failed 3 of 3 too, so they are old. "I need some instrument at 11." was right 3 of 3 there, so the 1 of 3 came from the first correction.

**Change.** Rules only, no new example. "Earlier values" now separates words that refer to the context, a follow-up that changes one detail, and a request that names an instrument and no time: its `start_time` is null. `RESERVE` is also for a member who accepts a slot or needs any instrument.

**Results.** Same model, provider and instruments as before; right answers of all calls, 3 runs for each message. 1,439 calls in this round, no invalid reply.

| Set | Use | Prompt of 2645c0b | Prompt of 24e2612 |
|---|---|---|---|
| 1 | 35 messages of the first correction | 89 of 105 | 105 of 105 |
| 2 | 12 messages | 21 of 36 | 36 of 36 |
| 4 | Messages written for the three faults, used to choose the wording | 44 of 66 (22 messages) | 75 of 75 (25 messages) |
| 3 | Final test: 43 messages, written before the change, run one time with each prompt after the commit | 111 of 129 | 120 of 129 |

Only set 3 says something about other wording, because the prompt was chosen with the other sets.

Set 4 changed during the work. One message, "Can I use the microscope?", was taken out: a rule question is also a fair reading. Both prompts of that time gave SEARCH_DOCUMENTS. Three rule questions with "it" were added later and have no old value. "ok let's do it" counts as `none`; earlier wordings of the new rule gave RESERVE in 2 of 14 runs.

**Set 3, still wrong with the new prompt.** Each is 0 of 3. Nothing was changed after this run.

| Message | Result | Old prompt |
|---|---|---|
| "Does anybody have the vinyl plotter?" | LIST_BOOKINGS in place of CHECK_AVAILABILITY. **New fault** | Right, 3 of 3 |
| "My printer slot can go, someone else may have it." | CANCEL copies date and time of the context. The first fault, in indirect words | Wrong too |
| "How about 45 minutes later?" | RESERVE in place of CHECK_AVAILABILITY, with the right values. The input does not say what the last operation was, so the expected type is my reading and not a rule of C-01 | Wrong too |

**Check on a clean clone** of 24e2612 (the commit after it changes only this report): `uv sync --locked` exit 0; `scripts/check.py --browser-channel chrome` exit 0, 1541 passed, 0 skipped; `tests/meta --browser-channel chrome` exit 0, 2 passed.
