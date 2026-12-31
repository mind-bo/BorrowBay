# BorrowBay contract

This file binds the build. The user approved the fixes R-01 to R-38 of `plan/02-review.md` on 2026-12-27; the contract writes them out. On the same day the user approved the full RAG extension (Q-91); Q-92 to Q-102 write it out as working choices: C-13 to C-16 are new, and C-02, C-08, C-09 and C-12 changed. The contract defines the names, values, rules and texts that `requirements/` leaves open, and it repeats the approved rules that they depend on.

- If this file and `requirements/` differ, `requirements/` applies. Report the difference.
- **Basis:** "Source" means that an approved source fixes the point; the ID says which. "Choice" means that the sources are silent and this contract decides. Use all names verbatim.
- Q-26 applies to every check that depends on the LLM: five runs, and all five pass. The one addition is the large question set of the extension: it has pass rates (Q-100, `plan/05`, section 4). No existing check moves to a pass rate. Confirmed by the user on 2026-12-28 (Q-86): a provider error with no output at all is run again and reported; a timeout or an unusable reply counts as a failure.
- To change this file, follow section 7 of `plan/06-verification-loop.md`.

IDs such as BR-23, AC-008-01, Q-31, SR-003, NFR-03 and U9 are in `requirements/`. "DEC" is `arch/00-implementation-decisions.md`.

| Entry | Topic |
|---|---|
| C-01 | First LLM call: the proposed operation and its checks |
| C-02 | The rule answer: `compose` |
| C-03 | Session state |
| C-04 | Session identity, concurrency and late replies |
| C-05 | Confirm and Back |
| C-06 | Failures and Retry |
| C-07 | Request log |
| C-08 | Document search |
| C-09 | IDs, clock and time |
| C-10 | Page reload and restart |
| C-11 | Entry points |
| C-12 | Texts of the application |
| C-13 | Document library, passages and index |
| C-14 | Retrieval |
| C-15 | Reasoned rule answer: `plan`, `compose`, `verify` |
| C-16 | Evidence of an answer |

## C-01 First LLM call: `propose`

**Input (Choice):** the system prompt `propose`; `today` and `booking_day` with weekday (Thursday 2027-01-14, Friday 2027-01-15); the instruments as ID and name; `context`; `continuation`; `message`. Nothing else. Never send a member ID, a member name, a booking list, the booking IDs of candidates, N1 or an earlier message.

**Output:**

```json
{
  "outcome": "operation | none",
  "operations": [{
    "type": "SEARCH_DOCUMENTS | CHECK_AVAILABILITY | LIST_BOOKINGS | RESERVE | CANCEL",
    "question": "string | null",
    "equipment": "string | null",
    "date": "YYYY-MM-DD | null",
    "start_time": "HH:MM | null",
    "duration_minutes": "integer | null",
    "booking_id": "string | null",
    "missing": ["equipment", "start_time"]
  }]
}
```

In the schema all keys are required, each value that can be empty has type `[<type>, null]`, `type` and `outcome` are enums, and `additionalProperties` is false. The local parser still ignores unknown keys (BR-19).

| Point | Definition | Basis |
|---|---|---|
| Operation names | As above | Source, DEC §4 |
| No matching operation | `outcome: "none"`, empty list. Includes "confirm", a joke and "Move booking B102". A question about the lab or its equipment is SEARCH_DOCUMENTS, also if the documents may not answer it | Source for the result (BR-29, AC-020-10); shape Choice |
| Multiple operations | Two or more entries. Run none | Source (BR-28); shape Choice |
| What counts as multiple | "Free at 10 and at 11?", "Cancel both camera bookings", a rule question plus a schedule question. "Cancel all my bookings" is also several. Two rule topics are one search (AC-001-05). "Reserve it if it is free" is one RESERVE, because RESERVE already checks | Choice, from BR-27 and BR-28 |
| Missing detail | `null` **or** listed in `missing`. If a value is given and also listed in `missing`, the detail is missing. The value then counts nowhere: not for a slot rule, the context or `continuation`. Only `equipment` and `start_time` count, and only for CHECK_AVAILABILITY and RESERVE | Source (BR-23); shape Choice |
| Raw values | The LLM reports what the member asked for, also 10:30, 18:00, another date or 120 minutes. It never corrects a value | Source, AC-008-01 |
| `equipment` | The ID if the member's words match a listed instrument. Otherwise the member's words, for example "microscope". Words that fit several listed instruments, or no special one ("a machine"), give `null`, and the application asks (BR-23) | Choice |
| `booking_id` | Trim it and change it to upper case before the lookup. With a `booking_id`, the LLM gives other details only if the member states them | Choice |
| Time without am or pm | The reading inside 08:00 to 17:00: "at 9" is 09:00, "at 4" is 16:00. No reading is inside the hours: the afternoon, so "at 6" is 18:00 | Choice |
| References | The LLM fills values from `context` or `continuation` when the reference is clear. The application never fills an instrument or time by itself | Source, US-015, AC-016-12, -13 |
| `question` | Required for SEARCH_DOCUMENTS. It resolves "it". The keyword search does not depend on it (C-08). From A3 the reranker, and from A4 `plan`, use it (C-14, C-15) | Source (DEC §4, AC-015-05); second part Choice |
| Unknown keys | Ignored, also a member ID | Source, BR-19 |
| Form of the values | A duration is a JSON integer: `60.0` and `"60"` are invalid. A date is `YYYY-MM-DD`, a time `HH:MM` | Choice |

**Check order** (Choice, from BR-26, -28, -29, -37 and -46):

1. **Invalid** reply, error with Retry (AC-019-03): the reply is not JSON; it lacks a required key; `outcome` is `operation` with an empty list, or `none` with entries; one operation has an unknown `type`; a search has an empty `question`; or a value does not parse (time "25:00", date "2027-02-30", duration below 1).
2. `none`: the capabilities text. Two or more operations: the one-request text. One exception, because two rule topics are one search (BR-28): if every entry is SEARCH_DOCUMENTS, they become one search. Its `question` is all questions, joined with a space in their order; its `equipment` is the instrument, if all entries that name one name the same, and `null` otherwise (F-A4-55).
3. `equipment` is not an ID or name (letter case ignored): the text with the list of instruments (BR-29). This comes before slot rules. Exceptions: SEARCH_DOCUMENTS and LIST_BOOKINGS ignore an unknown value and continue. A list is always the full list (BR-35).
4. For CHECK_AVAILABILITY and RESERVE, a null date is the booking day and a null duration is 60 (BR-23). If a slot rule is broken, give all reasons, before any missing detail (BR-37, BR-46).
5. A detail is missing: ask, with one question for both details (BR-39).
6. Read the schedule and act.

LIST_BOOKINGS uses `booking_id` only.

**CANCEL:**

- With `booking_id`, look for a booking of the selected member in any status. Unknown, or a booking of another member: the text for an unknown ID (BR-30). Own and cancelled: "Already cancelled." Own and active: every other given detail must also match.
- Without an ID, match all given details against the member's own active bookings. No match: the no-match text. One match: a review. Two or more: the question "Which one".
- Another date than the booking day, or a time such as 10:30, gives no match. No slot rule applies to CANCEL.

## C-02 The rule answer: `compose`

**Input:** the system prompt `compose`, the member's message, `question`, and the passages of the search, at most eight: passage ID, source type, title, section, scope, effective date and text (Source: BR-45, AC-001-14).

**Output (Choice):**

```json
{
  "status": "answered | partial | not_found",
  "statements": [{"text": "string", "source_ids": ["P3"]}]
}
```

Each statement is complete in itself: an exception or a limit of a rule stands in the same statement as the rule. The application joins the texts with a space, in their order. There are one to eight statements.

| Case | Result | Basis |
|---|---|---|
| The search returned nothing | No `compose` call. Fixed sentence, no citation | Source, AC-003-02 |
| `not_found` | The application prints the fixed sentence, no citation. The content of `statements` is ignored, but the key must be there, as each required key | Source, BR-24, BR-41 |
| Joined text equal to the fixed sentence after normalising apostrophe, letter case, spaces and final stop, whatever `status` and the sources say | Same as `not_found` | Source, AC-003-03, AC-019-17 |
| `answered` or `partial` with no statement, an empty text, a statement without a source, a source that was not sent, more than eight statements, or more than four different sources | Invalid, error with Retry | Source, BR-41; limits Choice |
| `partial` | The application adds the last sentence itself: "The rest is not in the lab documents." | Source for the content (BR-45); author Choice |
| Citations | Exactly the sources of the shown statements, at most four, no repeats, in search rank order. Type, ID, title, section, version and passage come from the stored document | Source, BR-17 |

Fixed sentence: `I couldn’t find that in the lab documents.` with U+2019 (Source, Q-31).

## C-03 Session state

| Field | Content | Basis |
|---|---|---|
| `session_id`, `epoch`, `active_turn_id` | See C-04 | Choice |
| `member_id` | `maya` (start) or `leo` | Source; values Choice |
| `context` | `equipment_id`, `date`, `start_time`; each can be empty | Source, SR-003 |
| `pending_action` | The open review: DEC §3 fields, zero or one. Its ID is a random UUID | Source; UUID Choice |
| `last_confirmed` | `pending_action_id`, `action_type`, `booking_id`. No reply text is stored | Source that it exists (DEC §3); content Choice |
| `continuation` | An unfinished request: `type`, `equipment_id?`, `start_time?`, `missing[]`, `candidates[]` as `{equipment_id, start_time}` | Choice |
| `retry` | The message, plus `context` and `continuation` as they are directly after the open review was closed and before the LLM is called. Cleared when a turn ends without an LLM or read failure | Choice |

**Context changes** (Source: BR-38, AC-015-08, -13, -14, -16):

- A named valid instrument or slot sets its value, also when another detail is missing. A valid time without an instrument sets date and start time.
- A search sets the instrument only if the reply gives exactly one valid instrument.
- An answer with a slot rule sets a named instrument and clears date and time.
- A cancellation review sets all three values. A CANCEL request that names a valid instrument or time sets these values too, also if no booking matches.
- List, lookup, Back, Confirm, `none`, multiple operations and an unknown instrument change nothing.

**Life of `continuation`** (Choice):

| Event | Effect |
|---|---|
| The application asks for a missing detail | Set with the known values and `missing` |
| "Which one?" for a cancellation | Set to CANCEL with the candidates |
| RESERVE refused because the slot is occupied, or slot taken at Confirm | Set to RESERVE with the instrument and `missing: ["start_time"]` |
| Slot-rule answer to RESERVE or CHECK_AVAILABILITY | Set to the same type with the instrument, `missing: ["start_time"]`, and also `equipment` if no instrument is known |
| CHECK_AVAILABILITY or RESERVE with an unknown instrument | Set to the same type, with the start time if time, day and duration break no slot rule, `equipment_id` empty, `missing` with `equipment` and, if no valid time is known, `start_time`. The context does not change |
| CANCEL that opens no review and asks no question (unknown ID, no match, already cancelled) | Set to CANCEL without values |
| A new message closes a reservation review | Set to RESERVE with its instrument and `missing: ["start_time"]`, for "Make it 11 am." (AC-017-05). It never restores the review. A typed "yes" or "confirm" (AC-017-04) must still give `none` |
| The next message is handled | Used by that message only, then replaced or cleared, also if the message was unrelated |
| LLM failure or schedule read failure | Kept, so that Retry works, and also the same text typed again |
| Member switch, Reset | Cleared |

Retry first restores `context` and `continuation` from `retry`. Then it handles the message again.

## C-04 Session identity, concurrency and late replies

- **Identity (Choice):** each page load creates a session with a random `session_id`, which the page keeps in memory. Several sessions can exist, so tests can run U9. The interface promises nothing about two sessions (Source, Q-27).
- **Epoch (Choice):** a counter in the session. A member switch or a Reset raises it. Every request sends the epoch. A Confirm or Back with an old epoch or an unknown session gets "This review is closed." (Source, AC-021-07, AC-022-07). A message with an old epoch or an unknown session is not handled: the page starts a new session and shows a notice.
- **One lock (Choice):** one process-wide lock covers each state change together with its schedule transaction. It is **never held during an LLM call**. The database transaction of DEC §2 stays the protection for two connections.
- **Message turn:** (1) lock, refuse if a turn is active, close the open review, set `retry` and `active_turn_id`, unlock; (2) LLM calls; (3) lock, compare `epoch` and `turn_id`, then check, read the schedule and change the state, or discard; unlock.
- **A review closes at Send** (Source, AC-017-01), before the LLM call, in the server and on the page. A Confirm during a pending turn therefore gets "closed".
- **Late reply (Source, BR-31):** the application discards an LLM reply after a switch, a Reset or a timeout. Each Retry has a new `turn_id`, so a reply to an earlier attempt is also discarded (Choice). The page ignores every reply, also to Confirm, Back and Retry, if its session ID or epoch is not the current one.
- **Reset (Choice for "all sessions"):** delete and restore in one transaction. On success, every session is cleared, gets a new epoch and has Maya selected. On failure nothing changes. Starting data that cannot be read are also a failure to save (BR-34).
- **No session expiry**, because a review has none (Source, BR-11).

## C-05 Confirm and Back

Inside the lock, without an LLM call (Source, DEC §3):

1. Session or epoch does not match: closed.
2. The ID equals `last_confirmed.pending_action_id`: **repeat**, no write. Build the reply again from the schedule.
   - Reservation: the booked block with the same ID and "Already booked." (AC-009-06, -07). If the schedule cannot be read, show the read failure with Retry of the same Confirm. Nothing is written.
   - Reservation that was cancelled since then, for example in another session: `saved` with the status `Cancelled` and the text `Booking B202 was saved and is cancelled now.` It never says "Already booked."
   - Cancellation: the same cancelled block. Read the slot again, and omit "The slot is free again." if it is occupied or cannot be read (AC-013-10). If the booking cannot be read either, the block has its ID only, and `slot` is `null`.
3. The ID is not the open review: closed. Another open review stays open (BR-36).
4. Otherwise run DEC §2 with `BEGIN IMMEDIATE`.
   - Saved: set `last_confirmed`, clear the review.
   - Slot taken, or booking not active: clear the review.
   - Database error: roll back, **keep the review**, offer Retry (BR-34).

Only a failed availability check, or `SQLITE_CONSTRAINT_UNIQUE` on `one_active_booking_per_slot`, means "taken". Every other database error is a save failure (Choice).

A repeated Confirm after a conflict gets "closed" (AC-010-06, AC-014-05). Back closes the open review; otherwise "closed". The page does not disable Confirm and Back after the first press (AC-009-06).

## C-06 Failures and Retry

The first four rows are Source (BR-32, BR-34); the layout is Choice. A storage failure uses the red alert block, which `DESIGN.md` permits for error states.

| Failure | Surface | Retry |
|---|---|---|
| LLM unavailable, timeout or invalid reply | Screens 13 and 13b | Same message |
| The schedule cannot be read | Alert in the reply position | Same message |
| Confirm cannot save | The yellow review stays with Back and Confirm. An alert follows it | Same Confirm |
| Reset cannot save | The dialog stays open with the error; its buttons become Keep bookings and Retry | Same Reset |
| No answer from the local application | Alert made by the browser | Confirm and Reset: Retry sends the same request. Message: no Retry; the alert says `BorrowBay did not answer. Check your bookings, then send the message again.` |

**While a Confirm has no answer yet (Choice, M5):**

- If the member sends a message, the block says `You sent a new message. The change may be saved.` and not "Nothing was booked.", because the page does not know it. When the answer to the Confirm comes, the block shows its result.
- An answer counts as lost until a later answer to a Confirm of the same review says what was saved. Another Confirm that was not saved does not change this.
- While an answer is lost and Back gets "closed", the block says `This review is closed. The change may be saved.`, and the alert with Retry of the Confirm stays. It does not say that nothing changed.
- Two Confirms, and the first was not saved: its alert is shown until the answer to the second comes, which then replaces it. The alert was true when the server gave it.
- While a Retry of Confirm waits, its alert and its button are away, as on screen 13c.
- No answer to Back: the alert for a message, without Retry. The review stays.
- No answer to a member switch: the selector shows the earlier member again, the conversation stays, and the page says so. If the server had made the switch, the next message gets the notice of C-10.
- A confirmed Reset always resets, or the dialog says that it did not. If its session has ended (a restart, a Reset from another session, or an earlier Reset whose answer was lost), the page starts a new session and sends the Reset once more with it. The member sees the notice of a Reset, not that of C-10.
- A Reset that is confirmed while a member switch has no answer yet waits for that answer. Keep bookings and Escape work at once.
- The chat has ended and no new session could be started: the selector shows Maya, because the next session starts with Maya.
- A repeated Confirm that cannot read the booking keeps the booked block, and the alert with Retry follows it.
- A closed review whose reason the page does not know shows "Review closed", the slot and `This review is closed. This action changed nothing.`

At most one Retry is active in the conversation. The Reset dialog has its own. A new message, or the end of the review that it belongs to, removes the Retry in the conversation.

## C-07 Request log

- **Location (Choice):** `data/request-log.jsonl`, one JSON object per line, written by the orchestrator after the schedule transaction and before the reply. A write error goes to the server console and changes nothing else (Source, BR-43). Reset keeps the file (Source, BR-20).
- **Export (Source, BR-33):** a local command writes the entries as one JSON list; an empty or absent log gives `[]`. The file is `request-log.json` in the project root, and the command overwrites it (Choice).

| Field | Value | Empty value |
|---|---|---|
| `request_id` | Random UUID | never empty |
| `source_ids` | Cited sources only | `[]` |
| `proposed_operation` | `{"type": ..., non-null arguments}` without `question`, because US-024 keeps message text out | `null` for Confirm, Back, `none`, multiple operations and failure of the first call |
| `decision` | `"code: detail"` | never empty |
| `affected_record_ids` | Changed bookings only | `[]` |

The five items and the empty values are Source (SR-064, BR-25). The JSON shape and these codes are Choice:

| Turn | Codes |
|---|---|
| Message | `answered`, `not_found`, `asked`, `refused`, `review_opened`, `not_run`, `failed_llm`, `failed_read`, `failed_internal`, `discarded` |
| Confirm, Back | `saved`, `already_saved`, `not_saved_conflict`, `not_saved_storage`, `review_closed`, `back` |

- `refused` covers slot rules, occupied slots and cancel requests without an active match.
- Example: `not_saved_conflict: reserve CAM-01 2027-01-15T10:00 not saved, slot taken`.
- `failed_llm` says "the turn failed; the bookings did not change" (BR-25).
- The detail never names another member or that member's booking ID.
- A turn has exactly one entry. If a switch or a Reset ends a pending turn, the turn gets one entry with `discarded`, when the reply arrives or at the deadline.
- A repeated Confirm has `already_saved`, also if the schedule cannot be read for its reply.
- Every Confirm and every Back has one entry, also with an unknown session or an old epoch (BR-25). A message or Retry that is not handled has none: unknown session, old epoch, active turn, Retry without a stored failure. A member switch and a Reset have none.
- If `propose` succeeded and a later step failed, `proposed_operation` is that operation (BR-25).

## C-08 Keyword search

The first search of the build. M3 to M7 use it over the four short documents P1, P2, P3 and M1. C-14 replaces it as the default at A2. It stays as the mode `keyword`, so that each later step has a starting point to compare with.

Source: keyword search over the approved documents (BR-16, BR-45, ARC-05). The rest is Choice:

1. One passage for each document: its full approved text. Titles are not searched.
2. The search text is the member's message. Add the name of the resolved instrument only if the message names none, that is, contains no instrument ID and no full instrument name (letter case ignored). An instrument ID in the search text also stands for the name of the instrument.
3. Lower case. Split into letters and digits, and keep IDs such as `cam-01` whole. Remove the stop words. For a word without a digit, remove the first ending of the list below that leaves three or more letters; then, if the word has more than three letters, reduce a double last letter to one. `pickup` and `pick` count as `collect`; `reserve` counts as `book`; `long`, `limit` and `duration` count as `hour`. Compare these words after the same reduction.
4. A document matches if it shares one term with the search text. Its score is the sum of `ln(1 + N / number of documents with the term)`, where N is the number of documents that are searched, over the shared terms. Terms of the instrument IDs and names count half.
5. Highest score first, ties by document ID. Take four.

- **Endings, in this order:** `ations, ation, ions, ion, ings, ing, ies, ed, es, s, y, e`.
- **Stop words:** `a an and any are as at be been before but by can could did do does for from get had has have how i if in into is it its last made many may me much must my need no nobody not of on one only or our please should so than that the their them then there these they this three to two up us use was we were what when where which who why will with would you your`.

In the mode `keyword` over the whole library, each long document is one passage. That is a measurement only: no member gets an answer from it.

## C-09 IDs, clock and time

| Item | Value | Basis |
|---|---|---|
| Booking ID | `B` + (highest number in the booking table + 1), read inside the write transaction. The first after a Reset is `B202` | Free format, reuse after a Reset permitted (Source, Q-10); rule Choice |
| Review, session, turn and request IDs | Random UUIDs, never reused | Choice |
| Clock | `2027-01-14T09:00`, `America/New_York`, from configuration through one `Clock`. The booking day is the next date | Dates and zone Source (BR-03, DEC §1); 09:00 Choice, no behaviour uses it |
| Stored time | `YYYY-MM-DDTHH:MM`, lab time | Source, DEC §2 |
| LLM timeout | 30 seconds of wall-clock time for each call, no automatic retry | Source (BR-32) |
| Limits of a message turn | Embedding and reranking: 10 seconds each, no automatic retry, then the fallback of C-14. The whole message turn: 90 seconds; then it ends as an LLM timeout. The page waits 100 seconds | Choice (Q-102) |
| Message length | 1 to 2,000 characters. Blank text counts as empty (BR-42) | Choice |

A Reset can make a booking ID appear again. Therefore export the log after each acceptance case.

## C-10 Page reload and restart (Choice)

- **Reload:** new session, Maya, start screen. The old review cannot be confirmed from the page. The schedule and the log stay.
- **Restart:** all sessions end. The schedule and the log stay. Tables and the starting schedule are created only if the database has no tables.
- A page that was open during a restart starts a new session at its next message and shows "This chat ended, because BorrowBay restarted or the demo was reset."

## C-11 Entry points

`start_session`, `send_message(text)`, `retry()`, `confirm(pending_action_id)`, `back(pending_action_id)`, `switch_member(member_id)`, `reset()`. All except the first take `session_id` and `epoch`.

- The export is a local command, not an entry point (Source, BR-33).
- `retry()` repeats the failed message. Without a stored failure, the result is `discarded` and nothing changes. Retry of a Confirm or a Reset calls that action again.
- Selecting the current member is not a switch (Source, AC-021-12).

## C-12 Texts of the application

† = quoted by the PRD or an approved decision; it must be exact. The other texts are Choice and meet the named criteria. IDs, names and times are examples of a template. Texts that are not here come from the approved screens in `ui-ux/screens/`, with the real values. They are sample wording (Q-02): the behaviour is approved, the words are not. If a screen and this contract differ, this contract applies.

| Case | Text |
|---|---|
| Not found † | `I couldn’t find that in the lab documents.` |
| Two bookings, one instrument † | `Which one, 10:00 or 15:00?` |
| Three or more candidates: commas, and `or` before the last | `Which one, 09:00, 10:00 or 15:00?` |
| Bookings with different instruments (AC-012-09) | `Which one: Oscilloscope (OSC-01) at 14:00 or Thermal camera (CAM-01) at 15:00?` |
| Not on the hour (AC-008-02) | `Not booked. Slots start on the hour, from 08:00 to 17:00 Eastern time.` |
| Too early or too late (AC-008-03) | `Not booked. The first slot starts at 08:00 Eastern time.` or `Not booked. The last slot starts at 17:00 Eastern time.` |
| Another day or duration (AC-008-05, -06) | `Not booked. Only one-hour slots for tomorrow, January 15, are available.` |
| Several reasons (BR-37) | "Not booked." once, then each reason. The same sentence is shown one time |
| Availability outside the rules (AC-004-09) | `Slots are one hour long and start on the hour, from 08:00 to 17:00 Eastern time, for tomorrow, January 15, only.` |
| Missing time (AC-016-07) | `What time? Slots start on the hour, from 08:00 to 17:00 Eastern time.` |
| Missing instrument | `Which instrument?` and the list of instruments |
| Missing both (BR-39) | `Which instrument and what time? Slots start on the hour, from 08:00 to 17:00 Eastern time.` and the list of instruments |
| Unknown instrument (BR-29) | `BorrowBay has 12 instruments.` and the list of instruments |
| List of instruments (Q-93) | One line for each instrument, `Oscilloscope (OSC-01)`, in the order of `starting_schedule.json`. All 12, also on the start screen. The number in the text comes from the data |
| No matching operation (AC-020-10) | `BorrowBay can answer rule questions, check a slot, list your bookings, reserve a slot and cancel a booking.` |
| Several operations (BR-28) | `Nothing was done. Send one request at a time.` |
| Lookup, unknown ID or another member's | `You have no booking with ID B201.` |
| Lookup, own cancelled (AC-006-08) | `You have no active booking with ID B101.` |
| Cancel, unknown ID or another member's (AC-012-11) | `You have no active booking with ID B201. Give another booking ID.` |
| Cancel, no match (AC-012-16) | `You have no active booking that matches.` |
| Empty list (AC-005-06) | `You have no active bookings.` |
| Review closed by a message (AC-017-03) | `You sent a new message. Nothing was booked.` or `You sent a new message. Booking B101 is still active.` |
| Back on a cancellation (screen 09c) | `Review closed. You selected Back. Booking B101 is still active.` The first sentence is the heading of the block |
| Late Confirm or Back (BR-36) | `This review is closed. This action changed nothing.` |
| Read failure (BR-34) | `BorrowBay could not read the schedule. Your bookings did not change.` |
| Save failure (BR-34) | `BorrowBay could not save the change. Nothing changed. The review is still open.` |
| Reset failure (AC-022-13) | `BorrowBay could not reset the demo. Nothing changed.` |
| No answer to Confirm or Reset | `BorrowBay did not answer. The change may be saved. Select Retry to check.` |
| No answer to a message | `BorrowBay did not answer. Check your bookings, then send the message again.` |
| No answer to a member switch | `BorrowBay did not answer. Select the member again.` |
| A message during a running turn (`turn_active`) | `BorrowBay is still working on an earlier message. This message was not handled.` |

**Which slot rules apply:** `not_on_hour`, `too_early`, `too_late`, `other_day`, `other_duration`. `too_early` applies before 08:00 and `too_late` after 17:00, also when the start is not on the hour. The text for `not_on_hour` already gives the hours, so the text for early or late is then left out.

## C-13 Document library, passages and index

Basis: Q-91, Q-92, Q-94. The points are Choice. The documents are listed in `plan/04-product-data.md`; the reasons are in `plan/07-rag-design.md`.

| Item | Definition |
|---|---|
| Library | The short documents of `content/documents.json` and the long documents of `content/library/`: one Markdown file each and one `manifest.json` |
| Manifest entry | `document_id`, `file`, `title`, `source_type` (`policy`, `manual`, `procedure`, `member_note`), `version`, `status` (`current`, `superseded`), `approved`, `effective_date`, `scope` (`lab`, or a list of instrument IDs), `replaces` (a document ID or null) |
| Short documents | Version 1, `current`, effective 2026-12-24. Scope: P1 and P2 `lab`, P3 and M1 `CAM-01` |
| What is indexed | Only documents that are approved **and** current. All others never reach the index, a prompt, a citation or the evidence (BR-16) |
| Passage | A short document is one passage, and its passage ID is the document ID. A long document is split; the ID is the document ID, `#` and a number of three digits, for example `MAN-CAM-01#012` |
| Splitting | Never across a heading. Whole paragraphs, list items and table rows are joined up to the target size of 220 words; none has more than 320, the repeated parts included. The limit of 320 comes first. A paragraph over the target size splits at sentences into parts of up to the target size. (The experiment of A2 tries other target sizes; the limit of 320 stays.) A word is a run of characters between spaces; the bars and lines of a table do not count. A split table repeats its header row. A warning stays with the step that follows it; if both do not fit in 320 words, the warning is repeated at the start of each part of the step. Several warnings before one step count together, and the step is split into parts that leave room for them. `plan/04`, section 7 limits the size of a warning, a sentence, a list item and a table row, so this always works. A document that breaks these limits stops the build of the index with its name |
| Indexed text | Title, section path, names and IDs of the instruments in the scope, then the text. Only the text is shown as the passage |
| Passage on the page | An open source shows the form of the Markdown that `plan/04`, section 7 permits: a table as a table with its header row, a list as a list with its own numbers, a warning and bold text in weight 700. Text in backquotes, such as a file name or a command, is shown without the backquotes in a `code` element with the font of the page. The page builds elements from text; nothing in a passage becomes markup, a link or a request. A form that it does not know is shown as characters. No word is left out or added. A table that is too wide scrolls inside its own area, which the keyboard can reach |
| Full-text index | SQLite FTS5 with `porter unicode61`, in `data/library-index.db`, apart from the schedule. It is built at the first start and again if the hash of the library or of the splitting rule changes, or if it is damaged. One exception: a file whose first bytes do not show that it is an index of BorrowBay is never replaced, because it can be a file of the user. The console names it, and rule questions fail until it is moved |
| Vectors | `content/library/vectors.npz`, a product file in Git. The command `borrowbay build-vectors` writes it, one vector for each passage (also the short documents), with model, provider, dimension and the SHA-256 of each indexed text. Vectors have 1024 values, normalized and stored as float16. The command asks the service only for texts without a usable vector, at most 32 in one request, and replaces the file only when it is complete. A vector with another hash, model or dimension is not used, and a file that cannot be read has no usable vector; the console reports the number. The application starts in each case |
| Comparison of vectors | Cosine, exact, over all vectors in memory with numpy. No vector database and no SQLite extension |

The same library always gives the same passages and IDs. A changed document changes only its own passages.

## C-14 Retrieval

Basis: Q-95, Q-96. The points are Choice.

**Modes.** `BORROWBAY_RETRIEVAL_MODE` is `keyword`, `fulltext`, `vector`, `hybrid` or `hybrid_rerank`. The default is `keyword` to M7, `fulltext` from A2 and `hybrid_rerank` from A3. The other modes exist for the comparison. A member cannot change the mode.

1. **Search texts.** Before A4: one text, by point 2 of C-08. From A4: the searches of `plan` (C-15).
2. **Full text.** Remove the stop words of C-08 and repeated terms, quote each remaining term, join with OR. Take the best 30 by `bm25()`. A term with a hyphen, such as `CAM-01`, is one phrase, and so is a value with a decimal point, such as `3.5`. If no term is left, this list is empty.
3. **Vectors.** Embed each search text with the model of the stored vectors. Take the best 30.
4. **Combine.** Reciprocal rank fusion over all lists of all searches: the score of a passage is the sum of `1 / (60 + rank)`. Take the best 30. Equal scores, here and in steps 2, 3 and 5, are in the order of the passage IDs.
5. **Rerank.** Send `question` and the 30 indexed texts to the reranking model. Its order replaces the order of step 4, with one exception. Places 7 and 8 go to the two best passages of the full text (step 2) that are among the 30 and not among the first six; the others follow in the order of the reranking model. If the full text has fewer such passages, the reranking model fills the places. Reason (F-A3-52, 2026-12-29): the reranking model puts a short policy that answers one part of a question behind passages about the main topic.
   **With two or three searches**, steps 4 and 5 run for each search alone: combine its own two lists, take the best 30, and rerank them with the text of that search instead of `question`, all at the same time. There are no places for the full text. Then take the first passage of each search in the order of `plan`, then the second of each, and so on. A passage that is already taken is left out. The first 30 are the candidates. (Comparison of 2026-12-29: `results/a4-reasoned-answers/`.)
6. **Select.** The first eight go to `compose`. The modes without reranking take the first eight of their own order; `keyword` takes four documents (C-08).

| Failure | Result |
|---|---|
| Embedding fails, takes more than 10 seconds, or no usable vector exists | Full text only, also in the mode `vector`; then the reranking, if the mode has it. The turn goes on |
| Reranking fails or takes more than 10 seconds | The order of step 4. The turn goes on. With several searches, only the search whose reranking failed keeps its order of step 4; the lists are then taken in turn as before, and the fallback is named one time |
| A reply that is not complete: another number of results, an index that is missing or there twice, a value that is not a finite number, a vector of another dimension | As a failure of that service |
| No model is set for one of the two services, or there is no key | As a failure of that service, without a request |
| The full-text index cannot be read | The turn ends as `failed_internal` with Retry |

Vectors have no lowest similarity: with vectors, a search always finds something. The refusal of a question without an answer then comes from `compose` and `verify`, not from an empty search.

A fallback is written to the evidence (C-16, from A5) and to the console. It is not an LLM failure.

**What leaves the application:** the search texts, `question`, and approved passages. Never a member ID or name from the application, a booking, or an earlier message. The host and the key are those of the LLM.

**Models:** both have published weights and a checked licence, as the LLM. Approved by the user on 2026-12-29, on the report of A3: `qwen/qwen3-embedding-8b` at `primeintellect/bf16` (Apache-2.0) and `nvidia/nemotron-3.5-rerank-8b` at `deepinfra/fp16` (OpenMDW-1.1).

## C-15 Reasoned rule answer: `plan`, `compose`, `verify`

Basis: Q-97. From A4. The points are Choice.

A rule question makes at most four LLM calls: `propose`, `plan`, `compose`, `verify`. The number is fixed: no loop, no second round and no tool that the LLM starts.

| Call | Input | Output | If it fails or is invalid |
|---|---|---|---|
| `plan` | `question`, the names and IDs of the instruments | `{"searches": ["string"]}`, one to three texts of 1 to 200 characters. One for each part of the question | One search with the text of the search without `plan`: the message of the member (C-14, point 1). The turn goes on |
| `compose` | C-02 | C-02 | Error with Retry |
| `verify` | Each statement with the passages that it names: ID, type, title, section, scope, effective date and text. Not the question and not the other passages | `{"results": [{"index": 0, "supported": true}]}`, exactly one for each statement | Error with Retry. The unchecked answer is never shown |

Input of `plan`: `{"question": "string", "instruments": [{"id": "string", "name": "string"}]}`. Input of `verify`: `{"statements": [{"index": 0, "text": "string", "passages": [...]}]}`; a passage has the fields of the input of `compose`. The one search after a failed `plan` has the text of the search without `plan` (C-14, point 1). A search text that is there twice counts once.

`verify` runs only for `answered` and `partial`. After `not_found` there is nothing to check.

`BORROWBAY_ANSWER_STEPS` is `compose` (no `plan`, no `verify`; the default before A4) or `full` (the default from A4). `compose` stays for the comparison; it uses `LLM_REASONING` and `LLM_MAX_TOKENS`, so that it is the application of A3. More than three texts make a plan invalid.

**After `verify`:**

- The application removes each statement that is not supported, and the citations that no remaining statement names.
- If none is left, or the remaining text is equal to the fixed sentence (compared as in C-02), the answer is the fixed sentence without a citation. If some were removed, the application adds `I couldn’t confirm the rest in the lab documents.` in place of the sentence for `partial`.

**Which rule applies** if two current documents differ. The prompt `compose` has these rules, and the input has scope, type and effective date:

1. A stricter safety rule applies before a less strict rule.
2. Otherwise, a rule for the named instrument applies before a rule for the whole lab.
3. Otherwise, the later effective date applies.

The answer says which rule applies and to which instrument.

**Reasoning.** `BORROWBAY_ANSWER_REASONING` sets the effort of `plan`, `compose` and `verify`; `propose` keeps `LLM_REASONING`. A4 compares the levels that the approved model offers, and the report proposes the default. The reasoning text of the model is never shown, stored or logged.

**Log (C-07):** `source_ids` has passage IDs. A failure of `compose` or `verify`, or the end of the 90 seconds, is `failed_llm` with the document search as the proposed operation.

## C-16 Evidence of an answer

Basis: Q-99. From A5. The points are Choice.

Each rule answer, also the fixed sentence, has a closed part `How this answer was found`. The member can open it. The reply `answer` has the field `evidence`; it is `null` before A5.

| Field | Content |
|---|---|
| `mode`, `fallbacks` | The mode of the setting, and `no_vectors`, `no_reranking` or `no_plan` if a fallback was used |
| `searches` | The search texts |
| `candidates` | At most 12, in the final order: `passage_id`, `title`, `section`, `fulltext_rank`, `vector_rank` (the best rank over all searches), `rerank_score` (each can be null), `sent` |
| `statements` | The shown statements with their `source_ids` |
| `removed_statements` | The number only. The removed text is not shown |
| `milliseconds` | `plan`, `search`, `compose`, `verify`; `null` for a step that did not run |

It never holds text of a document that is not approved or not current, a prompt, the reasoning of the model, a member ID or the key. It is not stored: it ends with the conversation. The request log does not change.
