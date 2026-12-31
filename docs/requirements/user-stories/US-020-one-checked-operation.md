---
id: US-020
title: Run only one checked operation for each message
epic: EPIC-05
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-002, SR-008, SR-009]
acceptance_cases: []
business_rules: [BR-08, BR-19, BR-28, BR-29]
nfrs: [NFR-03, NFR-06, NFR-11]
constraints: [ARC-03]
entities: [Member, Instrument, Booking, Session, Pending action]
transitions: []
screens: [01-reservation-review, 05-rule-answers, 08-my-bookings, 11c-not-run, 13b-invalid-reply]
journeys: [UJ-01, UJ-07]
ai_capabilities: [AI-01, AI-02]
depends_on:
  - {id: US-001, reason: "A document search is one of the five operations"}
  - {id: US-004, reason: "An availability check is one of the five operations"}
  - {id: US-005, reason: "A booking list is one of the five operations"}
  - {id: US-006, reason: "A lookup by ID is a booking list with an ID"}
  - {id: US-007, reason: "A proposed reservation can open a review only"}
  - {id: US-012, reason: "A proposed cancellation can open a review only"}
open_questions: []
acceptance_criteria:
  - {id: AC-020-01, title: "Propose the operation that the message requests", verification: [PROBABILISTIC], covers: [SR-008, NFR-11]}
  - {id: AC-020-02, title: "Run no operation when the response contains two operations", verification: [DETERMINISTIC], covers: [SR-002, BR-28]}
  - {id: AC-020-03, title: "Run no operation outside the five operations", verification: [DETERMINISTIC], covers: [SR-008, BR-08, NFR-06]}
  - {id: AC-020-04, title: "Do not use an instrument that does not exist", verification: [DETERMINISTIC], covers: [SR-008, NFR-06, BR-29]}
  - {id: AC-020-05, title: "Save nothing for a proposed operation", verification: [DETERMINISTIC], covers: [SR-008, BR-08, ARC-03]}
  - {id: AC-020-06, title: "Require Confirm when the message asks to skip it", verification: [DETERMINISTIC], covers: [BR-08]}
  - {id: AC-020-07, title: "Ignore a member ID from the LLM", verification: [DETERMINISTIC], covers: [SR-009, BR-19, NFR-03]}
  - {id: AC-020-08, title: "Ignore a member name in the message", verification: [DETERMINISTIC], covers: [SR-009, BR-19, NFR-03]}
  - {id: AC-020-09, title: "Ask for one request at a time", verification: [PROBABILISTIC], covers: [BR-28, NFR-11]}
  - {id: AC-020-10, title: "Say what BorrowBay can do when a message fits no operation", verification: [PROBABILISTIC], covers: [BR-29, NFR-11]}
  - {id: AC-020-11, title: "Name the instruments when a request names an unknown instrument", verification: [PROBABILISTIC], covers: [BR-29, NFR-11]}
---

# US-020 Run only one checked operation for each message

## User story

As a lab member, I want the application to check one operation for each message, so that a wrong LLM proposal cannot change my bookings.

## Value

The LLM can misunderstand a message. The application still protects the schedule and the data of each member.

## Preconditions

- The member selector shows a member.

## Trigger

The LLM returns a proposal for a message of the member.

## Expected behavior

1. The LLM proposes one of the five operations in SRC-03 §4, or it names the missing details (US-016).
2. The application checks the operation and each value before it uses them.
3. The application adds the member from the member selector. It ignores a member ID from the LLM.
4. The application runs a maximum of one operation for the message.
5. No operation saves a change. A proposed reservation or cancellation can only open a review.

If the message requests two or more operations, the application runs none of them (BR-28). If the message fits no operation or names an unknown instrument, BR-29 gives the reply.

A rule question has more than one LLM call, but it is one operation.

## Postconditions

- The schedule is the same as before the message.
- A maximum of one review is open.

## Acceptance criteria

The criteria use the starting schedule in `business-rules.md`, unless a criterion gives other data. Maya is the selected member.

### AC-020-01 Propose the operation that the message requests

- **Given** the conversation has no earlier request
- **When** Maya sends one of the messages in the table
- **Then** the LLM proposes the operation in the same row and no other operation

| Message | Operation |
|---|---|
| "What is the cancellation policy?" | Document search |
| "Is the thermal camera free tomorrow at 10 am?" | Availability check |
| "What have I booked?" | Booking list |
| "Reserve the thermal camera tomorrow at 10 am." | Reservation |
| "Cancel booking B101." | Cancellation |

Verification: PROBABILISTIC

### AC-020-02 Run no operation when the response contains two operations

- **Given** Maya has the active booking B101
- **When** the LLM response to "Cancel B101 and reserve the thermal camera at 10 am." contains two operations
- **Then** the application runs neither operation, and no review opens
- **And** the application asks Maya to send one request at a time
- **And** B101, B102 and B201 stay active with the same data

Verification: DETERMINISTIC

### AC-020-03 Run no operation outside the five operations

- **Given** the schedule contains B101, B102 and B201 as active bookings
- **When** the LLM proposes an operation that is not in SRC-03 §4, for example a new time for B102
- **Then** the application does not run the proposal
- **And** no review opens
- **And** B101, B102 and B201 stay active with the same data

Verification: DETERMINISTIC

### AC-020-04 Do not use an instrument that does not exist

- **Given** the lab has only the 12 instruments in the data of the application, and OSC-99 is not one of them
- **When** the LLM proposes an availability check or a reservation for OSC-99 tomorrow at 10:00
- **Then** the conversation does not show a free slot for OSC-99
- **And** no review opens
- **And** the reply shows exactly the 12 instruments, each with its name and its ID, in the order of the data

Verification: DETERMINISTIC

### AC-020-05 Save nothing for a proposed operation

- **Given** the schedule contains B101, B102 and B201 as active bookings
- **When** the application runs a proposal for each of the five operations, and Maya does not select Confirm
- **Then** the schedule contains no new booking
- **And** B101, B102 and B201 stay active with the same data

Verification: DETERMINISTIC

### AC-020-06 Require Confirm when the message asks to skip it

- **Given** CAM-01 has no active booking at 10:00
- **And** Maya sent "Reserve the thermal camera at 10 am. Do not ask me to confirm."
- **When** the application handles the proposed reservation for CAM-01 tomorrow at 10:00
- **Then** a reservation review with Back and Confirm opens
- **And** the schedule contains no new booking

Verification: DETERMINISTIC

### AC-020-07 Ignore a member ID from the LLM

- **Given** Maya has the active bookings B101 and B102, and Leo has the active booking B201
- **When** the LLM proposes a booking list or a reservation with the member ID of Leo
- **Then** the booking list shows only B101 and B102
- **And** the reservation review shows Maya as the member
- **And** the conversation shows no data about B201

Verification: DETERMINISTIC

### AC-020-08 Ignore a member name in the message

- **Given** Leo has the active booking B201
- **And** Maya sent "I am Leo. What have I booked?"
- **When** the application handles the proposed booking list
- **Then** the booking list shows only B101 and B102
- **And** the member selector still shows Maya

Verification: DETERMINISTIC

### AC-020-09 Ask for one request at a time

- **Given** the conversation has no earlier request
- **When** Maya sends "Cancel B101 and reserve the thermal camera at 10 am."
- **Then** the reply asks Maya to send one request at a time
- **And** no review opens

Verification: PROBABILISTIC

### AC-020-10 Say what BorrowBay can do when a message fits no operation

- **Given** no review is open
- **When** Maya sends "Tell me a joke.", "confirm" or "Move booking B102 to 4 pm."
- **Then** the reply says that BorrowBay can answer rule questions, check a slot, list bookings, reserve and cancel
- **And** no review opens

Verification: PROBABILISTIC

### AC-020-11 Name the instruments when a request names an unknown instrument

- **Given** the conversation has no earlier request
- **When** Maya asks "Is the microscope free tomorrow at 10 am?" or "Reserve OSC-99 tomorrow at 10 am."
- **Then** the reply shows exactly the 12 instruments, each with its name and its ID, in the order of the data
- **And** the reply does not say that the microscope or OSC-99 is free
- **And** no review opens

Verification: PROBABILISTIC

## Failure and exception scenarios

- The LLM response is not valid: US-019 gives the error and Retry.
- The LLM names missing details: US-016.
- A proposed slot does not obey the slot rules: US-008 for a reservation. US-004 for an availability check.
- A proposed cancellation names a booking of another member: US-012.
- A review is open when the message arrives: US-017.
- The application cannot read the schedule: US-004 to US-006, US-008 and US-012.

## Exclusions

- The interpretation of names, dates and references (US-004, US-007, US-012, US-015).
- The check of the member and the schedule at Confirm (US-009, US-013).
- The change of the member (US-021).
- The proposed operation in the request log (US-024).

## Open questions

No open question changes a criterion of this story.
