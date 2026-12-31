---
id: US-022
title: Reset the demo
epic: EPIC-06
actor: Demo operator
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-059, SR-060, SR-061]
acceptance_cases: []
business_rules: [BR-01, BR-08, BR-11, BR-12, BR-13, BR-20, BR-31, BR-34, BR-36, BR-44]
nfrs: [NFR-09, NFR-10]
constraints: [ARC-04]
entities: [Member, Booking, Session, Pending action]
transitions: ["Any saved state -> Starting schedule", "Reservation review -> Review ends"]
screens: [12c-reset-confirm, 12d-after-reset, 14c-reset-failure, 14f-no-answer-reset]
journeys: [UJ-08]
ai_capabilities: []
depends_on:
  - {id: US-009, reason: "A Reset removes the bookings that members confirmed"}
  - {id: US-013, reason: "A Reset restores a starting booking that a member cancelled"}
open_questions: []
acceptance_criteria:
  - {id: AC-022-01, title: "Ask for a confirmation before the Reset", verification: [DETERMINISTIC], covers: [SR-061]}
  - {id: AC-022-02, title: "Keep all data when the operator does not confirm", verification: [DETERMINISTIC], covers: [SR-061, BR-11]}
  - {id: AC-022-03, title: "Restore the starting schedule", verification: [DETERMINISTIC], covers: [SR-059, SR-060, BR-20]}
  - {id: AC-022-04, title: "Restore a cancelled starting booking with the same ID", verification: [DETERMINISTIC], covers: [SR-059, BR-13, BR-20]}
  - {id: AC-022-05, title: "Restore a starting booking when another booking has its slot", verification: [DETERMINISTIC], covers: [SR-059, SR-060, BR-01, BR-20]}
  - {id: AC-022-06, title: "Clear the session", verification: [DETERMINISTIC], covers: [SR-060, BR-11, BR-20]}
  - {id: AC-022-07, title: "Save nothing for a Confirm of a review that the Reset closed", verification: [DETERMINISTIC], covers: [BR-11, BR-36]}
  - {id: AC-022-08, title: "Save nothing for a repeated Confirm after the Reset", verification: [DETERMINISTIC], covers: [BR-12, BR-20, BR-36]}
  - {id: AC-022-09, title: "Say that the demo is reset", verification: [DETERMINISTIC], covers: [SR-059]}
  - {id: AC-022-10, title: "Select Maya after the Reset", verification: [DETERMINISTIC], covers: [SR-060, BR-20]}
  - {id: AC-022-11, title: "Discard a late reply and make Send available", verification: [DETERMINISTIC], covers: [SR-060, BR-31]}
  - {id: AC-022-12, title: "Clear the message input", verification: [DETERMINISTIC], covers: [BR-44]}
  - {id: AC-022-13, title: "Say that nothing changed when the Reset is not saved", verification: [DETERMINISTIC], covers: [BR-34]}
  - {id: AC-022-14, title: "Complete the Reset after Retry", verification: [DETERMINISTIC], covers: [SR-059, BR-34]}
---

# US-022 Reset the demo

## User story

As a demo operator, I want to reset the demo, so that each demo and each acceptance case starts with the same bookings.

## Value

The operator can repeat a case with known data. The confirmation prevents an accidental loss of the current bookings.

## Preconditions

- The application shows the chat pane.

## Trigger

The demo operator selects Reset.

## Expected behavior

1. The application asks the operator to confirm the Reset. It states the effect on the bookings and on the conversation.
2. The operator confirms the Reset or keeps the bookings.
3. If the operator keeps the bookings, nothing changes.
4. If the operator confirms, the application restores the starting schedule in `business-rules.md` and removes all other bookings.
5. The application also clears the session. The conversation, the context and an open review do not continue.
6. The pane says that the demo is reset and shows the start content (US-023). Maya is the selected member.

Reset is the exception to BR-08 and BR-13. A cancelled starting booking becomes active again with the same ID.

## Postconditions

After a confirmed Reset:

- The schedule contains exactly B101, B102 and B201 as active bookings.
- No review is open in any session (BR-20). The session context contains no instrument, date or slot.
- The application does not keep the result of the last confirmed action (SRC-03 §3).

After the operator keeps the bookings, the schedule and the session are the same as before.

## Acceptance criteria

The criteria use the starting schedule in `business-rules.md`, unless a criterion gives other data.

### AC-022-01 Ask for a confirmation before the Reset

- **Given** Maya has a new active booking for CAM-01 tomorrow at 10:00
- **When** the demo operator selects Reset
- **Then** the application asks the operator to confirm the Reset
- **And** the confirmation says that the Reset restores the starting bookings, removes all other bookings and clears the conversation
- **And** the confirmation offers a control to keep the bookings and a control to reset
- **And** the new booking stays active until the operator confirms

Verification: DETERMINISTIC

### AC-022-02 Keep all data when the operator does not confirm

- **Given** B101 is cancelled, and Maya has a new active booking for CAM-01 tomorrow at 10:00
- **And** Maya has an open review to reserve LOG-01 tomorrow at 10:00
- **And** the application asks the operator to confirm the Reset
- **When** the operator selects the control to keep the bookings
- **Then** B101 stays cancelled, and the new booking stays active
- **And** the conversation is the same as before
- **And** Maya stays the selected member, and the review still offers Back and Confirm

Verification: DETERMINISTIC

### AC-022-03 Restore the starting schedule

- **Given** Maya has a new active booking for CAM-01 tomorrow at 10:00
- **And** Leo has a new cancelled booking for LOG-01 tomorrow at 09:00
- **When** the demo operator selects Reset and confirms it
- **Then** the schedule contains exactly the bookings B101, B102 and B201
- **And** each booking is active with the member, instrument and time in the starting schedule
- **And** the schedule contains no active or cancelled booking other than these three

Verification: DETERMINISTIC

### AC-022-04 Restore a cancelled starting booking with the same ID

- **Given** Maya cancelled B101 for OSC-01 at 14:00
- **When** the demo operator selects Reset and confirms it
- **Then** B101 is active for Maya and OSC-01 tomorrow from 14:00 to 15:00
- **And** the schedule contains exactly one booking with the ID B101

Verification: DETERMINISTIC

### AC-022-05 Restore a starting booking when another booking has its slot

- **Given** Maya cancelled B101 for OSC-01 at 14:00
- **And** Leo then booked OSC-01 tomorrow at 14:00
- **When** the demo operator selects Reset and confirms it
- **Then** B101 is the only active booking for OSC-01 at 14:00
- **And** the schedule does not contain the booking of Leo for OSC-01

Verification: DETERMINISTIC

### AC-022-06 Clear the session

- **Given** the conversation contains messages and answers
- **And** the session context contains CAM-01, tomorrow on the demo clock and 10:00 to 11:00
- **And** a reservation review or a cancellation review is open
- **When** the demo operator selects Reset and confirms it
- **Then** the conversation contains no earlier message, answer or review
- **And** the session context contains no instrument, no date, no slot and no pending action
- **And** the pane shows no Back and no Confirm

Verification: DETERMINISTIC

### AC-022-07 Save nothing for a Confirm of a review that the Reset closed

- **Given** a Reset closed a review of Maya to reserve CAM-01 at 10:00 or to cancel B101
- **When** the application receives a Confirm request for the closed review
- **Then** the schedule contains exactly B101, B102 and B201
- **And** the three bookings stay active with the same data
- **And** the application says that the review is closed

Verification: DETERMINISTIC

### AC-022-08 Save nothing for a repeated Confirm after the Reset

- **Given** Maya confirmed a reservation of CAM-01 at 10:00 or the cancellation of B101
- **And** the demo operator then confirmed a Reset
- **When** the application receives the Confirm request for the same review again
- **Then** the schedule contains exactly B101, B102 and B201
- **And** the three bookings stay active with the same data
- **And** the application says that the review is closed

Verification: DETERMINISTIC

### AC-022-09 Say that the demo is reset

- **Given** the application asks the operator to confirm the Reset
- **When** the operator confirms it
- **Then** the pane says that the demo is reset
- **And** the pane says that the three starting bookings are active

Verification: DETERMINISTIC

### AC-022-10 Select Maya after the Reset

- **Given** Leo is the selected member
- **When** the demo operator selects Reset and confirms it
- **Then** the member selector shows Maya as the selected member

Verification: DETERMINISTIC

### AC-022-11 Discard a late reply and make Send available

- **Given** Maya sent "Reserve the thermal camera tomorrow at 10 am.", and the reply is pending
- **When** the demo operator selects Reset and confirms it
- **Then** Send is available before the reply arrives
- **And** the pane shows no content of that reply and no review after it arrives

Verification: DETERMINISTIC

### AC-022-12 Clear the message input

- **Given** the message input contains text that Maya did not send
- **When** the demo operator selects Reset and confirms it
- **Then** the message input is empty

Verification: DETERMINISTIC

### AC-022-13 Say that nothing changed when the Reset is not saved

- **Given** Maya cancelled B101, and the application cannot save a change to the schedule
- **When** the demo operator selects Reset and confirms it
- **Then** the application says that nothing changed
- **And** B101 stays cancelled
- **And** the application offers Retry
- **And** the conversation and the selected member are the same as before

Verification: DETERMINISTIC

### AC-022-14 Complete the Reset after Retry

- **Given** a confirmed Reset was not saved, and the application offers Retry
- **And** the application can save a change again
- **When** the demo operator selects Retry
- **Then** the schedule contains exactly B101, B102 and B201 as active bookings
- **And** the conversation contains no earlier message, answer or review

Verification: DETERMINISTIC

## Failure and exception scenarios

- A Confirm of an earlier review arrives after the Reset: AC-022-07 and AC-022-08.
- A reply is pending when the operator confirms the Reset: AC-022-11.
- The application cannot save the starting schedule: AC-022-13.

## Exclusions

- The content of the start screen (US-023).
- A change of the member without a Reset (US-021).
- A Reset of the documents, the demo clock, the members or the instruments. These data do not change during the demo.
- The return of the bookings that a Reset removed.
- The request log entry. A Reset creates no entry (US-024).
- The entries of the request log. A Reset keeps them (US-024).

## Open questions

No open question changes a criterion of this story.
