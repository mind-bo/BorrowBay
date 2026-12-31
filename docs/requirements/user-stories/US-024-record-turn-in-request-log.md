---
id: US-024
title: Record each turn in the request log
epic: EPIC-07
actor: Demo operator
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-064]
acceptance_cases: []
business_rules: [BR-20, BR-25, BR-43]
nfrs: [NFR-07]
constraints: [ARC-02]
entities: [Request log entry, Lab document, Booking, Pending action]
transitions: []
screens: []
journeys: []
ai_capabilities: []
depends_on:
  - {id: US-009, reason: "Confirm of a reservation is a turn, and it supplies the ID of the new booking"}
  - {id: US-011, reason: "Back on a reservation review is a turn"}
  - {id: US-012, reason: "Back on a cancellation review is a turn"}
  - {id: US-013, reason: "Confirm of a cancellation is a turn, and it supplies the ID of the cancelled booking"}
  - {id: US-020, reason: "A member message is a turn. The check of its operation supplies the proposed operation and the decision"}
open_questions: []
acceptance_criteria:
  - {id: AC-024-01, title: "Create one entry for each member message", verification: [DETERMINISTIC], covers: [SR-064, BR-25]}
  - {id: AC-024-02, title: "Create one entry for each Confirm", verification: [DETERMINISTIC], covers: [SR-064, BR-25]}
  - {id: AC-024-03, title: "Create one entry for each Back", verification: [DETERMINISTIC], covers: [SR-064, BR-25]}
  - {id: AC-024-04, title: "Create one entry for a turn that ends in an LLM failure", verification: [DETERMINISTIC], covers: [BR-25]}
  - {id: AC-024-05, title: "Create one entry for a repeated Confirm", verification: [DETERMINISTIC], covers: [BR-25]}
  - {id: AC-024-06, title: "Create no entry for a member switch or a Reset", verification: [DETERMINISTIC], covers: [BR-25]}
  - {id: AC-024-07, title: "Give each entry its own request ID", verification: [DETERMINISTIC], covers: [SR-064, NFR-07]}
  - {id: AC-024-08, title: "Trace a rule answer to its sources", verification: [DETERMINISTIC], covers: [SR-064, BR-25, NFR-07]}
  - {id: AC-024-09, title: "Trace a request to the proposed operation and the decision", verification: [DETERMINISTIC], covers: [SR-064, NFR-07]}
  - {id: AC-024-10, title: "Trace a confirmed change to the changed booking", verification: [DETERMINISTIC], covers: [SR-064, NFR-07, BR-25]}
  - {id: AC-024-11, title: "Trace a Confirm that saves nothing to its decision", verification: [DETERMINISTIC], covers: [SR-064, NFR-07, BR-25]}
  - {id: AC-024-12, title: "Create one entry for each Retry", verification: [DETERMINISTIC], covers: [BR-25]}
  - {id: AC-024-13, title: "Use empty values for items that do not apply", verification: [DETERMINISTIC], covers: [SR-064, BR-25]}
  - {id: AC-024-14, title: "Name no affected record when no booking changes", verification: [DETERMINISTIC], covers: [SR-064, BR-25]}
  - {id: AC-024-15, title: "Keep the entries after a Reset", verification: [DETERMINISTIC], covers: [BR-20]}
  - {id: AC-024-16, title: "Save a confirmed change when the log entry cannot be written", verification: [DETERMINISTIC], covers: [BR-43]}
  - {id: AC-024-17, title: "Create no entry for a Retry of a Reset", verification: [DETERMINISTIC], covers: [BR-25]}
  - {id: AC-024-18, title: "Create one entry for a Retry of a Confirm", verification: [DETERMINISTIC], covers: [BR-25]}
  - {id: AC-024-19, title: "Name the document search after a failure of a later LLM call", verification: [DETERMINISTIC], covers: [SR-064, BR-25]}
  - {id: AC-024-20, title: "Record a Confirm that cannot save its change", verification: [DETERMINISTIC], covers: [SR-064, BR-25]}
  - {id: AC-024-21, title: "Answer a message when the log entry cannot be written", verification: [DETERMINISTIC], covers: [BR-43]}
  - {id: AC-024-22, title: "Close a review with Back when the log entry cannot be written", verification: [DETERMINISTIC], covers: [BR-43]}
---

# US-024 Record each turn in the request log

## User story

As a demo operator, I want one log entry for each turn, so that I can trace an answer or a change to its cause.

## Value

The log is evidence for the release. A reader can see what the LLM proposed, what the application decided and which bookings changed.

## Preconditions

- The application shows the chat pane.

## Trigger

One of these events is a turn:

- The member sends a message.
- The member selects Confirm.
- The member selects Back.

## Expected behavior

1. The application creates exactly one log entry for each turn.
2. The entry has a request ID, the source IDs, the proposed operation, the decision and the IDs of the affected records.
3. A turn that ends in an LLM failure also gets an entry.
4. A repeated Confirm is also a Confirm and gets its own entry.

The source IDs are the IDs of the cited passages. A short document is one passage, and its passage ID is the document ID, for example P3.

A rule question has more than one LLM call but it is one turn. A reservation has two or more turns: the messages and the Confirm.

A member switch and a Reset are not turns. They create no entry. The end of a review by a new message creates no entry in addition to the entry for that message.

## Postconditions

- The log contains one more entry than before the turn, unless the application cannot write the entry (BR-43).
- The entry is in the local request log.

## Acceptance criteria

The criteria use the starting schedule in `business-rules.md`, unless a criterion gives other data. Maya is the selected member. The LLM is available, unless a criterion says that it is not.

### AC-024-01 Create one entry for each member message

- **Given** the operator knows the number of log entries
- **When** Maya sends one of the messages in the table and the application replies
- **Then** the log contains exactly one new entry for this message

| Message | Reply of the application |
|---|---|
| "What have I booked?" | The booking list |
| "Is the thermal camera free?" | A question for the missing time |
| "Reserve the thermal camera at 10:30." | A refusal |
| "Where do I collect it?" while a review for CAM-01 is open | A rule answer. The review is closed |

Verification: DETERMINISTIC

### AC-024-02 Create one entry for each Confirm

- **Given** Maya sent "Reserve the thermal camera tomorrow at 10 am.", and the application opened a review
- **And** the log contains one entry for that message
- **When** Maya selects Confirm
- **Then** the log contains exactly one new entry for the Confirm
- **And** the entry for the message stays in the log

Verification: DETERMINISTIC

### AC-024-03 Create one entry for each Back

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00 or to cancel B101
- **When** Maya selects Back
- **Then** the log contains exactly one new entry for the Back

Verification: DETERMINISTIC

### AC-024-04 Create one entry for a turn that ends in an LLM failure

- **Given** the LLM call times out, the LLM API is not available or the LLM response is not valid
- **When** Maya sends "Is the thermal camera free tomorrow at 10 am?" and the conversation shows the error
- **Then** the log contains exactly one new entry for this message
- **And** the entry has a request ID
- **And** the decision in the entry says that the turn failed and that the bookings did not change
- **And** the proposed operation in the entry is empty

Verification: DETERMINISTIC

### AC-024-05 Create one entry for a repeated Confirm

- **Given** Maya confirmed a reservation, and the log contains one entry for that Confirm
- **When** the application receives the Confirm request for the same review again
- **Then** the log contains exactly one new entry for the repeated Confirm
- **And** the two entries have different request IDs

Verification: DETERMINISTIC

### AC-024-06 Create no entry for a member switch or a Reset

- **Given** no reply is pending
- **When** the demo operator selects Leo in the member selector, or confirms a Reset
- **Then** the log contains no entry for the switch and no entry for the Reset

Verification: DETERMINISTIC

### AC-024-07 Give each entry its own request ID

- **Given** Maya sent the same message two times, and selected Confirm on one review
- **When** the operator reads the log entries for these turns
- **Then** each entry has a request ID
- **And** no two entries have the same request ID

Verification: DETERMINISTIC

### AC-024-08 Trace a rule answer to its sources

- **Given** Maya sent "Where do I collect the thermal camera?"
- **And** the application showed an answer with a citation of P3
- **When** the operator reads the log entry for this message
- **Then** the source IDs in the entry contain P3
- **And** the proposed operation in the entry is the document search
- **And** the log contains only one entry for all LLM calls of the turn
- **And** the source IDs in the entry contain only the cited source P3

Verification: DETERMINISTIC

### AC-024-09 Trace a request to the proposed operation and the decision

- **Given** the LLM proposed a reservation of CAM-01 tomorrow at 10:30 for a message of Maya
- **And** the application refused the request
- **When** the operator reads the log entry for this message
- **Then** the proposed operation in the entry is the reservation
- **And** the decision in the entry says that the application refused the request

Verification: DETERMINISTIC

### AC-024-10 Trace a confirmed change to the changed booking

- **Given** Maya confirmed a reservation of CAM-01 at 10:00 and then confirmed the cancellation of B101
- **When** the operator reads the log entries for the two Confirms
- **Then** the affected record IDs of the first Confirm contain exactly the new booking ID
- **And** the affected record IDs of the second Confirm contain exactly B101
- **And** the decision in each entry says that the application saved the change
- **And** the proposed operation in each entry is empty

Verification: DETERMINISTIC

### AC-024-11 Trace a Confirm that saves nothing to its decision

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **And** Leo then booked that slot
- **When** Maya selects Confirm, and the operator reads the log entry for this Confirm
- **Then** the decision in the entry says that the application did not save the change
- **And** the proposed operation in the entry is empty

Verification: DETERMINISTIC

### AC-024-12 Create one entry for each Retry

- **Given** a message of Maya ended with an LLM failure, and the log contains one entry for that turn
- **When** Maya selects Retry two times, each time after the error appears
- **Then** the log contains exactly two new entries, one for each Retry
- **And** each entry has its own request ID

Verification: DETERMINISTIC

### AC-024-13 Use empty values for items that do not apply

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **When** Maya selects Back, and the operator reads the log entry for this Back
- **Then** the proposed operation, the source IDs and the affected record IDs in the entry are empty
- **And** the entry has a request ID and a decision

Verification: DETERMINISTIC

### AC-024-14 Name no affected record when no booking changes

- **Given** the application showed Maya a booking list with B101 and B102
- **When** the operator reads the log entry for this message
- **Then** the affected record IDs in the entry are empty

Verification: DETERMINISTIC

### AC-024-15 Keep the entries after a Reset

- **Given** the log contains entries
- **When** the demo operator selects Reset and confirms it
- **Then** the log contains the same entries as before the Reset

Verification: DETERMINISTIC

### AC-024-16 Save a confirmed change when the log entry cannot be written

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00, and the slot has no active booking
- **And** the application cannot write to the request log
- **When** Maya selects Confirm
- **Then** the schedule contains exactly one new active booking for Maya and CAM-01 at 10:00
- **And** the application shows the ID of that booking

Verification: DETERMINISTIC

### AC-024-17 Create no entry for a Retry of a Reset

- **Given** a confirmed Reset was not saved, and the application offers Retry
- **When** the demo operator selects Retry
- **Then** the log contains no new entry

Verification: DETERMINISTIC

### AC-024-18 Create one entry for a Retry of a Confirm

- **Given** a Confirm of Maya was not saved, and the log contains one entry for that Confirm
- **When** Maya selects Retry
- **Then** the log contains exactly one new entry for the Retry

Verification: DETERMINISTIC

### AC-024-19 Name the document search after a failure of a later LLM call

- **Given** Maya sent "Where do I collect the thermal camera?"
- **And** the first LLM call proposed a document search
- **When** the LLM call that composes the answer fails, and the operator reads the log entry for this message
- **Then** the proposed operation in the entry is the document search
- **And** the decision in the entry says that the turn failed and that the bookings did not change
- **And** the source IDs in the entry are empty

Verification: DETERMINISTIC

### AC-024-20 Record a Confirm that cannot save its change

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00 or to cancel B101
- **And** the application cannot save a change to the schedule
- **When** Maya selects Confirm, and the operator reads the log entry for this Confirm
- **Then** the decision in the entry says that the change was not saved
- **And** the proposed operation and the affected record IDs in the entry are empty

Verification: DETERMINISTIC

### AC-024-21 Answer a message when the log entry cannot be written

- **Given** Maya has the active bookings B101 and B102
- **And** the application cannot write to the request log
- **When** the application handles a request from Maya for the booking list
- **Then** the conversation shows the list with B101 and B102

Verification: DETERMINISTIC

### AC-024-22 Close a review with Back when the log entry cannot be written

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **And** the application cannot write to the request log
- **When** Maya selects Back
- **Then** the review closes, and the schedule contains no new booking

Verification: DETERMINISTIC

## Failure and exception scenarios

- The LLM fails: AC-024-04. US-019 gives the error that the member sees.
- The member selects Confirm or Back while the LLM is not available: the turn still gets one entry (AC-024-02, AC-024-03).
- A later LLM call of a rule question fails, and the turn ends with an error: AC-024-19.
- The application cannot save the change of a Confirm: AC-024-20.
- The application cannot write the log entry: AC-024-16, AC-024-21 and AC-024-22.
- The member selects Retry after a failure: AC-024-12.

## Exclusions

- The export of the log (US-025).
- The view of how an answer was found (US-028). It is not a part of the log.
- A log view in the chat pane and an analysis of the log.
- An entry for each LLM call, for the start of the application or for an expanded citation.
- Data that SR-064 does not name, for example the member, the time or the text of the message.
- The exact words of the operation and the decision. The criteria check their meaning.
- A separate item for an error type. The decision code shows it (BR-25). The release results report model errors and schedule errors separately (SR-069).
- A criterion for the decision of a turn whose reply the application discards, and of a message for which the application cannot read the schedule. BR-25 gives the two codes.

## Open questions

No open question changes a criterion of this story.
