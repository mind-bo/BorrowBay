---
id: US-017
title: Send a new message while a review is open
epic: EPIC-05
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-043, SR-044, SR-045]
acceptance_cases: []
business_rules: [BR-08, BR-10, BR-11, BR-36, BR-38, BR-42]
nfrs: [NFR-09, NFR-10]
constraints: [ARC-03]
entities: [Member, Instrument, Booking, Session, Pending action]
transitions: ["Reservation review -> Review ends", "Cancellation review -> Active booking"]
screens: [12-replaced-review]
journeys: [UJ-04]
ai_capabilities: []
depends_on:
  - {id: US-007, reason: "A new message can close an open reservation review"}
  - {id: US-012, reason: "A new message can close an open cancellation review"}
open_questions: []
acceptance_criteria:
  - {id: AC-017-01, title: "Close a reservation review before the new message is handled", verification: [DETERMINISTIC], covers: [SR-043, BR-08, BR-11]}
  - {id: AC-017-02, title: "Close a cancellation review before the new message is handled", verification: [DETERMINISTIC], covers: [SR-043, BR-08, BR-11]}
  - {id: AC-017-03, title: "Keep the closed review as a record with the reason", verification: [DETERMINISTIC], covers: [SR-044]}
  - {id: AC-017-04, title: "Save nothing for a typed confirmation", verification: [DETERMINISTIC], covers: [SR-043, BR-08, BR-11]}
  - {id: AC-017-05, title: "Do not change the open review by a message", verification: [DETERMINISTIC], covers: [SR-043, SR-044, BR-11]}
  - {id: AC-017-06, title: "Keep only one review open", verification: [DETERMINISTIC], covers: [SR-045, BR-10]}
  - {id: AC-017-07, title: "Keep the review closed when the new message opens no review", verification: [DETERMINISTIC], covers: [SR-043, BR-11]}
  - {id: AC-017-08, title: "Save nothing for a Confirm of the closed review", verification: [DETERMINISTIC], covers: [SR-043, BR-08, BR-11, BR-36]}
  - {id: AC-017-09, title: "Do not apply a Confirm of the closed review to the open review", verification: [DETERMINISTIC], covers: [SR-043, BR-08, BR-10]}
  - {id: AC-017-10, title: "Keep the review open without a time limit", verification: [DETERMINISTIC], covers: [BR-11]}
  - {id: AC-017-11, title: "Keep the review open after Send with an empty input", verification: [DETERMINISTIC], covers: [BR-42]}
  - {id: AC-017-12, title: "Do not apply a Back of the closed review to the open review", verification: [DETERMINISTIC], covers: [BR-36]}
---

# US-017 Send a new message while a review is open

## User story

As a lab member, I want a new message to close the open review, so that I cannot confirm an earlier request by accident.

## Value

The member can change the subject at any time. Only the review for the latest request can change the schedule.

## Preconditions

- A reservation review (US-007) or a cancellation review (US-012) of the selected member is open.

## Trigger

The member sends a message.

## Expected behavior

1. The application closes the open review and saves nothing.
2. The closed review stays in the conversation as a record. It gives the reason and has no buttons.
3. The application then handles the new message as a new request.
4. If the new message leads to a review, only the new review is open.

These rules apply to each message. A message such as "confirm" or "yes" also closes the review and saves nothing.
Only a selection of Confirm on the open review can save its change.

An open review does not expire. It stays open until an event in BR-11 ends it.

## Postconditions

- The schedule is the same as before the message.
- The earlier review is closed. A maximum of one review is open.
- The last instrument, date and slot stay available as context until the new message changes them (US-015, BR-38).

## Acceptance criteria

The criteria use the starting schedule in `business-rules.md`, unless a criterion gives other data. Maya is the selected member.

### AC-017-01 Close a reservation review before the new message is handled

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **When** Maya sends "Where do I collect it?" and the reply is still pending
- **Then** the review is closed
- **And** the schedule contains no new booking

Verification: DETERMINISTIC

### AC-017-02 Close a cancellation review before the new message is handled

- **Given** Maya has an open cancellation review for B101
- **When** Maya sends "What have I booked?" and the reply is still pending
- **Then** the review is closed
- **And** B101 stays active with the same data

Verification: DETERMINISTIC

### AC-017-03 Keep the closed review as a record with the reason

- **Given** Maya has an open reservation review or an open cancellation review
- **When** Maya sends a new message
- **Then** the closed review stays in the conversation before the new message
- **And** the closed review says that it is closed, because Maya sent a new message
- **And** the closed review has no Back and no Confirm
- **And** a closed reservation review also says that nothing was booked

Verification: DETERMINISTIC

### AC-017-04 Save nothing for a typed confirmation

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00, or an open cancellation review for B101
- **When** Maya sends the message "confirm" or "yes"
- **Then** the review is closed
- **And** the schedule contains no new booking
- **And** B101 stays active with the same data

Verification: DETERMINISTIC

### AC-017-05 Do not change the open review by a message

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **And** CAM-01 has no active booking at 11:00
- **When** Maya sends "Make it 11 am." and the application handles a proposed reservation for CAM-01 at 11:00
- **Then** the first review is closed and still shows 10:00 to 11:00
- **And** a new reservation review for CAM-01 shows 11:00 to 12:00

Verification: DETERMINISTIC

### AC-017-06 Keep only one review open

- **Given** Maya has an open cancellation review for B101
- **When** Maya sends a new request, and the application opens a review to reserve LOG-01 tomorrow at 10:00
- **Then** the cancellation review for B101 is closed
- **And** only the review for LOG-01 offers Back and Confirm

Verification: DETERMINISTIC

### AC-017-07 Keep the review closed when the new message opens no review

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **When** Maya asks to reserve OSC-01 at 10:30, and the application refuses the request
- **Then** the review for CAM-01 stays closed
- **And** no review is open

Verification: DETERMINISTIC

### AC-017-08 Save nothing for a Confirm of the closed review

- **Given** a new message from Maya closed a review to reserve CAM-01 at 10:00 or to cancel B101
- **And** CAM-01 has no active booking at 10:00
- **When** the application receives a Confirm request for the closed review
- **Then** the schedule contains no new booking
- **And** B101 stays active with the same data
- **And** the application says that the review is closed

Verification: DETERMINISTIC

### AC-017-09 Do not apply a Confirm of the closed review to the open review

- **Given** a new request from Maya closed a review to reserve CAM-01 tomorrow at 10:00
- **And** Maya has an open review to reserve LOG-01 tomorrow at 10:00
- **When** the application receives a Confirm request for the review of CAM-01
- **Then** the schedule contains no new booking for CAM-01 or LOG-01
- **And** the review for LOG-01 stays open

Verification: DETERMINISTIC

### AC-017-10 Keep the review open without a time limit

- **Given** Maya has an open review
- **And** no event in BR-11 occurred after the review opened
- **When** Maya returns to the conversation after one hour without activity
- **Then** the review still offers Back and Confirm

Verification: DETERMINISTIC

### AC-017-11 Keep the review open after Send with an empty input

- **Given** Maya has an open review, and the message input is empty
- **When** Maya selects Send
- **Then** the conversation shows no new message
- **And** the review still offers Back and Confirm

Verification: DETERMINISTIC

### AC-017-12 Do not apply a Back of the closed review to the open review

- **Given** a new message from Maya closed a review to reserve CAM-01 tomorrow at 10:00
- **And** Maya has an open review to reserve LOG-01 tomorrow at 10:00
- **When** the application receives a Back request for the review of CAM-01
- **Then** the review for LOG-01 stays open with Back and Confirm
- **And** the application says that the review of CAM-01 is closed

Verification: DETERMINISTIC

## Failure and exception scenarios

- The LLM fails to handle the new message: US-019. The review stays closed.
- The new message has a reference such as "it": US-015.
- The new request does not obey the slot rules, or its slot is occupied: US-008.
- The typed message, for example "confirm", fits no operation: US-020 gives the reply.

## Exclusions

- The end of a review by Back (US-011, US-012), a member switch (US-021) or a Reset (US-022).
- The end of a review after Confirm (US-009, US-010, US-013, US-014).
- An answer to a question for a missing detail (US-016) or for one of two bookings (US-012). No review is open at that time.
- The return of a closed review. The member sends the request again.

## Open questions

No open question changes a criterion of this story.
