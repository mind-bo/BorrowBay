# BorrowBay v1.0: implementation decisions

This file closes the points that the PRD and the domain model leave open. Read it with the ten diagrams in this folder.

If this file and the PRD differ on a point below, use this file. The PRD applies to everything else.

Status: approved on 2026-12-24, with the decisions Q-01 to Q-08 in `docs/requirements/open-questions.md`.

The design stays small: one local application, one SQLite file, keyword search and one hosted API for an open-source LLM.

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

Two bookings can overlap only if they have the same start time. The unique index in section 2 depends on this rule.

The database checks the length, the hour and the operating hours. The application checks that the day is tomorrow, because only the application knows the fixed clock.

Policy P2 permits two hours for an oscilloscope. The application still offers one-hour bookings only.

## 2. Schedule and confirmation

### Schema

```sql
CREATE TABLE member (
  member_id    TEXT PRIMARY KEY,
  display_name TEXT NOT NULL
);

CREATE TABLE instrument (
  equipment_id TEXT PRIMARY KEY,
  name         TEXT NOT NULL
);

CREATE TABLE booking (
  booking_id   TEXT PRIMARY KEY,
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

SQLite does not enforce foreign keys by default. Run `PRAGMA foreign_keys = ON` on each connection.

### Confirm a reservation

1. Start the transaction with `BEGIN IMMEDIATE`.
2. Check the member, the slot rules and the availability again.
3. Insert the booking with a new ID and the status `Active`.
4. Commit the transaction.
5. If a check fails or the index rejects the insert, roll back. Tell the member that the slot is taken or not valid.

### Confirm a cancellation

Run this statement with the booking ID on the review card and the selected member:

```sql
UPDATE booking
   SET status = 'Cancelled'
 WHERE booking_id = ? AND member_id = ? AND status = 'Active';
```

If the statement changes one row, the cancellation is complete. If it changes no row, tell the member that the booking is no longer active.

## 3. Pending action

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

Each new message closes an open review. A message cannot change or confirm the review. If the member types "confirm", nothing is saved. The last instrument, date and slot stay available as context. This rule replaces the reuse of the pending action in the PRD.

A review does not expire.

An answer to a clarification question continues the same request. No review is open at that time.

The application keeps the ID and the result of the last confirmed action. A saved card has no buttons. A second Confirm is a second press that arrives before the card changes, or a repeated request with the same `PendingActionID`. The application then shows the same result. It does not create a second booking. A member switch or Reset clears this result.

## 4. Operations

The LLM returns one operation per turn, or it names the details that are missing.

For `SEARCH_DOCUMENTS`, the application calls the LLM a second time in the same turn. It sends the question and the retrieved passages. The LLM composes the answer from these passages only. If they do not answer the question, the answer is the sentence in U13. The application adds the citations.

| Operation | Input from the LLM | Effect |
|---|---|---|
| `SEARCH_DOCUMENTS` | Question | Reads approved documents |
| `CHECK_AVAILABILITY` | Equipment ID, slot | Reads the schedule |
| `LIST_BOOKINGS` | Optional booking ID | Reads the active bookings of the selected member |
| `RESERVE` | Equipment ID, slot | Opens a review |
| `CANCEL` | Booking ID, or details that identify the booking | Opens a review |

No operation changes the schedule. Only Confirm changes it.

The application adds the member ID from the member selector. It ignores a member ID from the LLM. It checks each input before it uses it.

## 5. Behavior decisions

| Situation | Decision |
|---|---|
| An availability or reserve request has no date or duration | Use tomorrow and one hour. Do not ask. |
| An availability or reserve request has no instrument or time | Use the session context if the reference is clear. If not, ask for that detail. |
| The LLM response is not valid | Show an error, keep the schedule unchanged and offer a retry. |
| The LLM API times out or is not available | Show an error, keep the schedule unchanged and offer a retry. |
| A cancellation matches two or more bookings | Ask which booking. Do not open a review. |
| A new message arrives during a review | Close the review first. The old card can no longer be confirmed. |
| Session context | Keep the selected member, last instrument, date, slot and pending action. A message can refer to the last instrument, date and slot only. |
| Reset | Restore B101, B102 and B201, remove all other bookings and clear the session. |
| Document search | Use keyword search. The release does not need embeddings. |
| Request log | Write one entry per turn. For the log, a turn is one member message, one Confirm or one Back. A turn that ends in an LLM failure also gets an entry. Export the log as JSON. |

## 6. Fictional document text

The PRD leaves the text of P1 and the accessory list of M1 open. The text below is invented for the demo. It does not describe a real lab or a real product.

**P1, Cancellation policy**

> A member can cancel a booking at any time before the slot starts. There is no penalty. The slot becomes available immediately. Only the member who made the booking can cancel it.

**M1, Equipment manual: supported camera accessories**

> The thermal camera CAM-01 supports three accessories: a tripod mount, a USB-C cable and a close-up lens.

Every booking is for tomorrow. Thus the P1 time limit needs no check in this release.

## 7. Acceptance tests

U1 to U6 in the PRD stay the release target. Run U7 to U15 in addition. Reset before each test.

| ID | Action | Expected result |
|---|---|---|
| U7 | Select Back on a reservation review. | No booking is created. |
| U8 | Confirm the same reservation twice. | Exactly one booking exists. The second Confirm shows the same booking ID. |
| U9 | Maya and Leo confirm the same slot. | Exactly one confirmation succeeds. The other member sees that the slot is taken. |
| U10 | Cancel a booking that is already cancelled. | Nothing changes. The application explains the reason. |
| U11 | Switch member during a review. | The review is cleared. Its Confirm has no effect. |
| U12 | Request a slot at 10:30. | No review opens. The application explains that slots start on the hour, from 08:00 to 17:00. |
| U13 | Ask a question that the documents do not answer. | The answer is "I couldn't find that in the lab documents." |
| U14 | Send a request while the LLM API is not available. | An error and a retry appear. The schedule does not change. |
| U15 | Cancel a booking, then book the same slot again. | The new booking has a new ID. The old booking stays cancelled. |

One session cannot do U9, because a member switch clears the review. Use two sessions, or test the booking service with two database connections.

## 8. Implementation order

1. Domain entities and starting data.
2. SQLite schedule and booking operations.
3. Unit tests for the booking operations.
4. Session and pending action.
5. Document search.
6. Hosted LLM connection.
7. Chat and review cards.
8. Request log and Reset.
9. Acceptance tests U1 to U15.

Steps 4 and 5 both follow step 3. They do not depend on each other. Step 6 needs both.

## 9. Which diagrams to follow

| Use | Diagrams |
|---|---|
| Needed to build | 01 Architecture, 02 Workflow, 03 Sequence, 04 Data flow, 05 Lifecycle, 06 Entity-relationship, 07 Class |
| Supporting | 08 Tree, 09 Timeline, 10 Waterfall |

Method names in diagram 07 are design choices. Times in diagrams 09 and 10 are examples, except the booking times from the starting schedule.
