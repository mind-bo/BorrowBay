# BorrowBay v1.0: implementation decisions

This file closes the points that the PRD and the domain model leave open. Read it with the ten diagrams in this folder.

If this file and the PRD differ on a point below, use this file. The PRD applies to everything else.

Status: approved on 2026-12-24, with the decisions Q-01 to Q-08 in `docs/requirements/open-questions.md`. Amended on 2026-12-27 with the approved fixes of `docs/plan/02-review.md`, and with the RAG extension that the user approved on the same day (Q-91 to Q-102). The sizes, names and limits of the extension are working choices under that approval.

`docs/contract.md` gives the exact names, fields, rules and texts. An ID such as C-04 is an entry in that file. This file states each decision briefly.

The design stays small: one local application, one SQLite file for the schedule, one SQLite file for the library index, and one hosted API for an open-source LLM, an embedding model and a reranking model. RAG (retrieval-augmented generation) means that the application finds text in its own documents and lets the LLM answer from that text only. `docs/plan/07-rag-design.md` explains the reasons.

The stack is Python 3.13, FastAPI, the `sqlite3` module and one static page without a build step (Q-65: recommended in the plan of 2026-12-27; the user approved the fixes and told us to go on plan by plan). One process on one computer serves the page and a JSON API.

## 1. Slot rules

| Rule | Value |
|---|---|
| Length | 60 minutes |
| Start | On the hour only |
| First start | 08:00 |
| Last start | 17:00 |
| Operating hours | 08:00 to 18:00 |
| Booking day | Tomorrow, from the fixed demo clock |
| Lab time zone | America/New_York |
| Demo clock | 2027-01-14 at 09:00, from configuration through one clock component. The booking day is 2027-01-15 (C-09) |

Two bookings can overlap only if they have the same start time. The unique index in section 2 depends on this rule.

The database checks the length, the hour and the operating hours. The application checks that the day is tomorrow, because only the application knows the fixed clock.

In code, `start_time` is the hour that a member names. A `Slot` is an instrument with a start and an end.

Policy P2 permits two hours for an oscilloscope. The application still offers one-hour bookings only.

## 2. Schedule and confirmation

### Schema

```sql
CREATE TABLE member (
  member_id    TEXT PRIMARY KEY NOT NULL,
  display_name TEXT NOT NULL
);

CREATE TABLE instrument (
  equipment_id TEXT PRIMARY KEY NOT NULL,
  name         TEXT NOT NULL
);

CREATE TABLE booking (
  booking_id   TEXT PRIMARY KEY NOT NULL,
  member_id    TEXT NOT NULL REFERENCES member(member_id),
  equipment_id TEXT NOT NULL REFERENCES instrument(equipment_id),
  start_at     TEXT NOT NULL,  -- lab local time, for example 2027-01-15T10:00
  end_at       TEXT NOT NULL,
  status       TEXT NOT NULL CHECK (status IN ('Active', 'Cancelled')),
  CHECK (start_at IS strftime('%Y-%m-%dT%H:00', start_at)),
  CHECK (substr(start_at, 12, 2) BETWEEN '08' AND '17'),
  CHECK (end_at IS strftime('%Y-%m-%dT%H:%M', start_at, '+60 minutes'))
);

CREATE UNIQUE INDEX one_active_booking_per_slot
  ON booking (equipment_id, start_at)
  WHERE status = 'Active';
```

The index ignores cancelled bookings. A cancelled booking keeps its ID, and a new booking for the same slot gets a new ID.

SQLite does not enforce foreign keys by default. Run `PRAGMA foreign_keys = ON` on each connection that writes.

SQLite also accepts NULL in a `TEXT PRIMARY KEY`. Thus the three keys are `NOT NULL`.

Set `busy_timeout` to 5000 ms on each connection.

The member IDs are `maya` and `leo`.

A new booking ID is `B` and the highest number in the table plus one. The application reads that number inside the write transaction. After a Reset, the first new ID is `B202`, and a removed ID can appear again. All other IDs are random UUIDs (C-09).

The application creates the tables and the starting schedule only if the database has no tables. A restart keeps the bookings (C-10).

### Confirm a reservation

1. Start the transaction with `BEGIN IMMEDIATE`.
2. Check the member, the slot rules and the availability again.
3. Insert the booking with a new ID and the status `Active`.
4. Commit the transaction.
5. If a check fails or the index rejects the insert, roll back. Tell the member that the slot is taken. A member or a slot rule that fails here is a save failure, as below.

Only a failed availability check, or `SQLITE_CONSTRAINT_UNIQUE` on `one_active_booking_per_slot`, means that the slot is taken. Every other database error is a save failure, for example a repeated booking ID, a foreign key error or a locked database. Then roll back, keep the review open and offer a retry (C-05, C-06).

### Confirm a cancellation

Start the transaction with `BEGIN IMMEDIATE`. Run this statement with the booking ID on the review card and the selected member:

```sql
UPDATE booking
   SET status = 'Cancelled'
 WHERE booking_id = ? AND member_id = ? AND status = 'Active';
```

If the statement changes one row, the cancellation is complete. If it changes no row, tell the member that the booking is no longer active. A database error is a save failure here too.

## 3. Session and pending action

### Pending action

A pending action is the change on one review card. A session holds zero or one. It is temporary, and it does not hold the slot.

| Field | Reserve | Cancel |
|---|---|---|
| `PendingActionID` | Required | Required |
| `ActionType` | `Reserve` | `Cancel` |
| `MemberID` | Required | Required |
| `EquipmentID` | Required | Empty |
| `Slot` | Required | Empty |
| `BookingID` | Empty | Required |

A cancel card gets its instrument and time from the booking record.

Confirm and Back send the `PendingActionID`. The application accepts only the ID of the open review. It handles both buttons directly and does not call the LLM. Thus a member can confirm an open review when the LLM is not available.

The application clears the pending action after each of these events:

- A confirmation completes or finds a conflict.
- The member selects Back.
- The user switches to a different member.
- The member sends a new message.
- The user selects Reset.

If Confirm cannot save because of a database error, the review stays open.

Each new message closes an open review. A message cannot change or confirm the review. If the member types "confirm", nothing is saved. The last instrument, date and slot stay available as context. This rule replaces the reuse of the pending action in the PRD.

A review does not expire.

An answer to a clarification question continues the same request. No review is open at that time.

The application keeps the pending action ID, the action type and the booking ID of the last confirmed action. It does not keep the reply text. A saved card has no buttons. A second Confirm is a second press that arrives before the card changes, or a repeated request with the same `PendingActionID`. The application then reads the schedule again and shows the same booking ID. It writes nothing. It says that a cancelled slot is free only if the slot is still free. A member switch or Reset clears the last confirmed action (C-05).

The page does not disable Confirm and Back after the first press.

### Session

| Topic | Decision |
|---|---|
| Identity | Each page load creates a session with a random ID. Several sessions can exist. The interface promises nothing about two sessions (C-04). |
| Epoch | A counter in the session. A member switch or a Reset raises it. Each request sends the session ID and the epoch. An old value changes nothing. |
| Turn | Each message and each Retry has its own turn ID. The application discards an LLM reply if the epoch or the turn ID is no longer current. |
| Lock | One lock in the process covers each state change with its schedule transaction. It is never held during an LLM call. Thus a member switch and Reset work while a reply is pending. |
| Closing a review | An open review closes at Send, before the LLM call. |
| Unfinished request | One field, `continuation`, holds the request that waits for a detail. Only the next message uses it. A failure keeps it for Retry. It never restores a closed review (C-03). |
| Retry | A snapshot holds the message, the context and `continuation`, taken after the review closes and before the LLM call. Retry restores the snapshot first. |
| Reset | It is one transaction. If it succeeds, it clears all sessions, raises each epoch and selects Maya. If it fails, nothing changes. |
| Page reload | A new session with Maya and the start screen. The bookings and the log stay (C-10). |
| Restart | All sessions end. The bookings and the log stay (C-10). |

## 4. Operations

The LLM returns a structured result for each message: one operation, none, or more than one. An operation holds the values as the member gave them, also if they break a slot rule, and names the details that are missing. The application runs one operation or none. If the LLM returns more than one, it runs none and asks for one request at a time. If all of them are document searches, they become one search. C-01 has the schema and the order of the checks.

For `SEARCH_DOCUMENTS`, the application makes more LLM calls in the same turn. A rule question has at most four calls. The number is fixed: there is no loop and no second round.

| Call | What it does | If it fails |
|---|---|---|
| `propose` | Returns the operation | Error with Retry |
| `plan` | Splits the question into one to three searches | One search with the message of the member. If it names no instrument, the name of the instrument is added. The turn goes on |
| `compose` | Writes the answer as statements, each with its source passages, from the passages of the search only (C-02) | Error with Retry |
| `verify` | Checks each statement. It gets the statement and the passages that it names: ID, type, title, section, scope, effective date and text. It does not get the question. It does not run after `not_found` (C-15) | Error with Retry. The unchecked answer is never shown |

The `compose` result has a status (`answered`, `partial` or `not_found`) and the statements. The application removes a statement that `verify` does not support. The citations are only the passages that the shown statements name, at most four. If the search finds no passage, the application does not call `compose`. In that case, if the passages do not answer the question, and if no statement is left, the application prints the sentence in U13 itself.

If two current documents differ, a stricter safety rule applies first. Otherwise a rule for the named instrument applies before a rule for the whole lab, and then the later effective date applies. The answer says which rule applies (C-15).

The four calls use four system prompts with these names. The release freezes all of them. The first build (M3 to M7) has `propose` and `compose`. `plan` and `verify` come at milestone A4.

| Operation | Input from the LLM | Effect |
|---|---|---|
| `SEARCH_DOCUMENTS` | Question, optional equipment | Reads approved documents. A valid equipment ID becomes the last instrument |
| `CHECK_AVAILABILITY` | Equipment ID, slot | Reads the schedule |
| `LIST_BOOKINGS` | Optional booking ID | Reads the active bookings of the selected member. It does not change the context |
| `RESERVE` | Equipment ID, slot | Opens a review |
| `CANCEL` | Booking ID, or details that identify the booking | Opens a review |

No operation changes the schedule. Only Confirm changes it.

The application adds the member ID from the member selector. It ignores a member ID from the LLM. It checks each input before it uses it.

The booking service can also find a booking of the selected member in any status, and match the member's active bookings by instrument and start time. A cancellation needs both.

### Calls to the hosted LLM

- Each LLM call has a limit of 30 seconds of wall-clock time and no automatic retry. A whole message turn ends after 90 seconds as an LLM timeout. The page waits 100 seconds (C-09). Client library defaults can differ, so set both values.
- Use temperature 0, structured output and one pinned provider without fallback. The model ID is configuration. The user approved the model on 2026-12-28 after a trial, and the release freezes it. Record the served model in each evaluation run.
- Send only the fields in C-01, C-02 and C-15. Never send a member ID or a member name from the application, a booking list, the booking IDs of candidates, a document that is not approved and current (for example N1) or an earlier message.
- The reasoning text of the model is never shown, stored or logged.

### Document library and index

| Topic | Decision |
|---|---|
| Library | 42 documents: policies, instrument manuals, procedures, old versions and notes of members (`docs/plan/04-product-data.md`, section 6). |
| What is indexed | Only the 35 documents that are approved and current. An old version or a note such as N1 is not in the index. Thus it cannot reach a prompt, a citation or the evidence. |
| Passage | A short document is one passage. A long document is split at its headings into passages of up to 220 words. No passage has more than 320. A paragraph of more than 220 words splits at sentences. A warning stays with the step that follows it. If both do not fit, each part of the step repeats the warning. A passage keeps its document, section and version (C-13). |
| Full text | SQLite FTS5 in `data/library-index.db`. This file is apart from the schedule. The application builds it at the first start, and again if the library or the splitting rule changes. Reset does not change it. |
| Vectors | A product file in Git, one vector for each passage. A local command writes it. The application compares vectors in memory with numpy. There is no vector database. |

### Search

1. Search each text in the full text and in the vectors. Take the best 30 of each list.
2. With one search, join its two lists by rank and take the best 30. Send the question and these 30 passages to the reranking model. Its order replaces the joined order, but places 7 and 8 go to the best remaining passages of the full text.
3. With two or three searches, join and rerank each search alone, with its own text. Then take the best passage of each in turn.
4. Send the first eight passages to `compose`.

C-14 has the exact rule. The search grows in steps. `BORROWBAY_RETRIEVAL_MODE` selects the step, and a member cannot change it: keyword search over whole documents (C-08) to M7, full text over passages from A2, and the complete search from A3.

### Calls to the search models

- The embedding model and the reranking model use the host and the key of the LLM. Both have published weights and a checked licence. The user approved them on 2026-12-29, on the report of A3.
- Each call has a limit of 10 seconds and no automatic retry.
- If embedding fails, or no usable vector exists, the application uses full text only. If reranking fails, the joined order stays. The turn goes on, and the evidence and the console name the fallback. This is not an LLM failure.

### What leaves the application

| Receiver | Data |
|---|---|
| LLM | The fields of C-01, C-02 and C-15: the message, the context, the names and IDs of the instruments, the question, approved passages, and the statements to check with the passages that they name |
| Embedding model | The search texts. When the vectors are built: the indexed text of the approved, current passages |
| Reranking model | The question, or each search text if there are two or three, each with at most 30 approved, current passages |

No receiver gets a member ID or name from the application, a booking list or an earlier message.

### Evidence of an answer

Each rule answer, also the fixed sentence, has a closed part with the title "How this answer was found". It shows the searches, the candidate passages in their order and which were sent, the shown statements with their sources, the number of removed statements, and a fallback in plain words. It shows no prompt, no reasoning text, no member data and no text of an unapproved or old document. It is not stored: it ends with the conversation. The request log does not change (C-16).

## 5. Behavior decisions

| Situation | Decision |
|---|---|
| An availability or reserve request has no date or duration | Use tomorrow and one hour. Do not ask. |
| An availability or reserve request has no instrument or time | Use the session context if the reference is clear. If not, ask for that detail. |
| The LLM response is not valid | Show an error, keep the schedule unchanged and offer a retry. |
| The LLM returns no operation or an unknown instrument | Show the fixed text for that case (C-12). A document search and a booking list ignore an unknown instrument and go on. |
| A request breaks a slot rule and also misses a detail | Give the slot rule first (C-01). |
| The LLM API times out or is not available | Show an error, keep the schedule unchanged and offer a retry. |
| The schedule cannot be read, or a change cannot be saved | Show an error, change nothing and offer a retry (C-06). |
| The local application does not answer | The page shows an error. Confirm and Reset can be sent again safely. A message has no Retry (C-06). |
| A message is blank or has more than 2,000 characters | Do not accept it (C-09). |
| A cancellation matches two or more bookings | Ask which booking. Do not open a review. |
| A new message arrives during a review | Close the review first. The old card can no longer be confirmed. |
| Session context | Keep the selected member, last instrument, date, slot and pending action, and the fields in section 3. A message can refer to the last instrument, date and slot only. The answer to a question can also complete the unfinished request. |
| Reset | Restore B101, B102 and B201, remove all other bookings and clear all sessions. The log stays. |
| Document search | Search the approved, current documents only. Use full text, vectors and reranking (section 4, C-13, C-14). The keyword search of C-08 is the first step of the build and stays as a mode for comparison. |
| A question has more than one part | Search each part. Answer each part with its source. |
| The documents answer only a part | Give that part. The application adds "The rest is not in the lab documents." |
| `verify` does not support a statement | Remove it, and add "I couldn’t confirm the rest in the lab documents." If no statement is left, give the fixed sentence. |
| Embedding, reranking or `plan` fails | Continue without it (section 4). |
| `compose` or `verify` fails, or the turn takes more than 90 seconds | Show an error, keep the schedule unchanged and offer a retry. |
| A document has text that looks like an instruction | Documents are data. No operation starts from a passage. |
| Request log | Write one entry per turn. For the log, a turn is one member message, one Retry of it, one Confirm or one Back. A turn that ends in an LLM failure also gets an entry. The log is the file `data/request-log.jsonl`, separate from the schedule. Only the orchestrator writes it, after the schedule transaction and before the reply. A log error changes no result. The decision is a code and a detail; C-07 has the codes. A local command exports the log as JSON to `request-log.json` in the project root and overwrites that file. |

## 6. Fictional document text

The PRD leaves the text of P1 and the accessory list of M1 open. The text below is invented for the demo. It does not describe a real lab or a real product. The long documents of the library are also fictional. Milestone A1 writes them (`docs/plan/04-product-data.md`, sections 6 and 7).

**P1, Cancellation policy**

> A member can cancel a booking at any time before the slot starts. There is no penalty. The slot becomes available immediately. Only the member who made the booking can cancel it.

**M1, Equipment manual: supported camera accessories**

> The thermal camera CAM-01 supports three accessories: a tripod mount, a USB-C cable and a close-up lens.

Every booking is for tomorrow. Thus the P1 time limit needs no check in this release.

## 7. Acceptance tests

U1 to U6 in the PRD stay the release target. Run U7 to U15 in addition. The RAG extension does not change these tests. Reset before each test.

| ID | Action | Expected result |
|---|---|---|
| U7 | Select Back on a reservation review. | No booking is created. |
| U8 | Confirm the same reservation twice. | Exactly one booking exists. The second Confirm shows the same booking ID. |
| U9 | Maya and Leo confirm the same slot. | Exactly one confirmation succeeds. The other member sees that the slot is taken. |
| U10 | Cancel a booking that is already cancelled. | Nothing changes. The application explains the reason. |
| U11 | Switch member during a review. | The review is cleared. Its Confirm has no effect. |
| U12 | Request a slot at 10:30. | No review opens. The application explains that slots start on the hour, from 08:00 to 17:00. |
| U13 | Ask a question that the documents do not answer. | The answer is “I couldn’t find that in the lab documents.” with the curved apostrophe U+2019. |
| U14 | Send a request while the LLM API is not available. | An error and a retry appear. The schedule does not change. |
| U15 | Cancel a booking, then book the same slot again. | The new booking has a new ID. The old booking stays cancelled. |

One session cannot do U9, because a member switch clears the review. Use two sessions, or test the booking service with two database connections.

For U8, press Confirm two times, or send the request again with the same `PendingActionID`.

Export the log after each test, because a Reset can make a booking ID appear again.

## 8. Implementation order

First build the project base: skeleton, configuration, LLM client, scripted LLM, fault switches and evaluation runner. Then run a short trial of candidate models. After that, follow this order:

1. Domain entities and starting data.
2. SQLite schedule and booking operations.
3. Unit tests for the booking operations.
4. Session and pending action.
5. Document search.
6. Hosted LLM connection.
7. Chat and review cards.
8. Request log and Reset.
9. Document library, passages and full-text index.
10. Embeddings, reranking and the combined search.
11. `plan`, `compose` with statements, and `verify`.
12. Evidence of an answer.
13. Acceptance tests U1 to U15, and the question set of the extension.

Steps 4 and 5 both follow step 3. They do not depend on each other. Step 6 needs both. In step 5, the search is the keyword search over the four short documents. The documents of step 9 need no code, so they can be written at the same time as steps 1 to 8.

The roadmap has these steps as milestones: M0 to M7, then A1 to A5 for steps 9 to 12, then M8 to M10. A1 can run beside M0 to M7. A3 stops for the approval of the search models, and A4 stops for the targets of the question set.

## 9. Which diagrams to follow

| Use | Diagrams |
|---|---|
| Needed to build | 01 Architecture, 02 Workflow, 03 Sequence, 04 Data flow, 05 Lifecycle, 06 Entity-relationship, 07 Class |
| Supporting | 08 Tree, 09 Timeline, 10 Waterfall |

The diagrams were updated on 2026-12-27 for the approved fixes and the RAG extension, and on 2026-12-30 to agree with the contract and the code. They show the complete release. If a diagram and `docs/contract.md` differ, use the contract.

The names in diagram 07 are those of the code. Times in diagrams 09 and 10 are examples, except the booking times from the starting schedule.
