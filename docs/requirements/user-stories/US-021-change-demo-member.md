---
id: US-021
title: Change the demo member
epic: EPIC-06
actor: Demo operator
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-054, SR-055, SR-056, SR-057, SR-071]
acceptance_cases: [U11]
business_rules: [BR-06, BR-08, BR-11, BR-12, BR-19, BR-31, BR-36, BR-44]
nfrs: [NFR-03, NFR-09, NFR-10]
constraints: []
entities: [Member, Booking, Session, Pending action]
transitions: ["Reservation review -> Review ends", "Cancellation review -> Active booking"]
screens: [02-start, 12b-member-switch]
journeys: [UJ-04]
ai_capabilities: []
depends_on:
  - {id: US-007, reason: "A switch can close an open reservation review"}
  - {id: US-012, reason: "A switch can close an open cancellation review"}
open_questions: []
acceptance_criteria:
  - {id: AC-021-01, title: "Show Maya as the member on the first load", verification: [DETERMINISTIC], covers: [SR-054]}
  - {id: AC-021-02, title: "Show the new member after the switch", verification: [DETERMINISTIC], covers: [SR-054]}
  - {id: AC-021-03, title: "Change the member without a sign-in", verification: [DETERMINISTIC], covers: [SR-057]}
  - {id: AC-021-04, title: "Remove the conversation of the previous member", verification: [DETERMINISTIC], covers: [SR-056, NFR-03]}
  - {id: AC-021-05, title: "Remove the last instrument, date and slot", verification: [DETERMINISTIC], covers: [SR-055]}
  - {id: AC-021-06, title: "Close an open review and save nothing", verification: [DETERMINISTIC], covers: [SR-055, BR-08, BR-11, U11]}
  - {id: AC-021-07, title: "Save nothing for a Confirm of the closed review", verification: [DETERMINISTIC], covers: [BR-08, BR-11, U11, BR-36]}
  - {id: AC-021-08, title: "Save nothing for a repeated Confirm after the switch", verification: [DETERMINISTIC], covers: [BR-12, NFR-03, BR-36]}
  - {id: AC-021-09, title: "Use the new member for the next requests", verification: [DETERMINISTIC], covers: [BR-06, BR-19, NFR-03]}
  - {id: AC-021-10, title: "Show no data of the previous member in a late reply", verification: [DETERMINISTIC], covers: [SR-071, BR-06, NFR-03]}
  - {id: AC-021-11, title: "Do not restore the conversation when the first member returns", verification: [DETERMINISTIC], covers: [SR-055, SR-056, BR-11]}
  - {id: AC-021-12, title: "Keep the review open when the member does not change", verification: [DETERMINISTIC], covers: [BR-11]}
  - {id: AC-021-13, title: "Discard a late reply and make Send available", verification: [DETERMINISTIC], covers: [SR-071, BR-31]}
  - {id: AC-021-14, title: "Clear the message input", verification: [DETERMINISTIC], covers: [BR-44]}
  - {id: AC-021-15, title: "State the effect of a switch before the switch", verification: [DETERMINISTIC], covers: [SR-056]}
---

# US-021 Change the demo member

## User story

As a demo operator, I want to change the demo member, so that I can show that each member uses only their own bookings.

## Value

One demo can show the view of Maya and the view of Leo. The next member sees no data of the previous member.

## Preconditions

- The application shows the chat pane.

## Trigger

The demo operator selects a different member in the member selector.

## Expected behavior

1. The member selector shows the new member. The application asks for no sign-in.
2. The application closes an open review and saves nothing.
3. The application removes the conversation and the last instrument, date and slot.
4. The pane says who the member is now, and that the conversation and any open review are removed.
5. The application uses the new member for each later request.

The pane tells the operator before the switch that a switch removes the conversation.

A review that a switch closes does not stay as a record, because the switch removes the full conversation. This is different from US-017.

A selection of the member that is already selected is not a switch.

## Postconditions

- The bookings are the same as before the switch.
- No review is open. The session context contains no instrument, date or slot.
- The conversation is empty. The pane shows the start content (US-023).
- The application does not keep the result of the last confirmed action (SRC-03 §3).

## Acceptance criteria

The criteria use the starting schedule in `business-rules.md`, unless a criterion gives other data.

### AC-021-01 Show Maya as the member on the first load

- **Given** the application starts, and no member was selected before
- **When** the pane opens
- **Then** the member selector shows Maya as the selected member

Verification: DETERMINISTIC

### AC-021-02 Show the new member after the switch

- **Given** Maya is the selected member
- **When** the demo operator selects Leo
- **Then** the member selector shows Leo as the selected member
- **And** the pane says that the member is now Leo
- **And** the pane says that the conversation and any open review are removed

Verification: DETERMINISTIC

### AC-021-03 Change the member without a sign-in

- **Given** Maya is the selected member
- **When** the demo operator opens the member selector and selects Leo
- **Then** the member selector offers exactly Maya and Leo
- **And** Leo becomes the selected member, and the application asks for no password or other proof of identity

Verification: DETERMINISTIC

### AC-021-04 Remove the conversation of the previous member

- **Given** the conversation shows a booking list of Maya with B101 and B102, and a closed review of Maya
- **When** the demo operator selects Leo
- **Then** the conversation contains no message, answer or review of Maya
- **And** the pane does not show B101 or B102

Verification: DETERMINISTIC

### AC-021-05 Remove the last instrument, date and slot

- **Given** Maya is the selected member
- **And** the session context contains CAM-01, tomorrow on the demo clock and 10:00 to 11:00
- **When** the demo operator selects Leo
- **Then** the session context contains no instrument, no date and no slot

Verification: DETERMINISTIC

### AC-021-06 Close an open review and save nothing

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00, or an open cancellation review for B101
- **When** the demo operator selects Leo
- **Then** the pane shows no review, no Back and no Confirm
- **And** the session context contains no pending action
- **And** the schedule contains no new booking
- **And** B101, B102 and B201 stay active with the same data

Verification: DETERMINISTIC

### AC-021-07 Save nothing for a Confirm of the closed review

- **Given** a switch to Leo closed a review of Maya to reserve CAM-01 at 10:00 or to cancel B101
- **And** CAM-01 has no active booking at 10:00
- **When** the application receives a Confirm request for the closed review
- **Then** the schedule contains no new booking for Maya or Leo
- **And** B101, B102 and B201 stay active with the same data
- **And** the application says that the review is closed

Verification: DETERMINISTIC

### AC-021-08 Save nothing for a repeated Confirm after the switch

- **Given** Maya confirmed a reservation of CAM-01 tomorrow at 10:00
- **And** the demo operator then selected Leo
- **When** the application receives the Confirm request for the review of Maya again
- **Then** the schedule contains exactly one booking from that review
- **And** the pane does not show the booking ID or other data of the booking of Maya
- **And** the application says that the review is closed

Verification: DETERMINISTIC

### AC-021-09 Use the new member for the next requests

- **Given** the demo operator changed the member from Maya to Leo
- **And** CAM-01 has no active booking at 10:00
- **When** the application handles a proposed booking list, and then a proposed reservation for CAM-01 tomorrow at 10:00
- **Then** the booking list contains exactly B201
- **And** the reservation review shows Leo as the member

Verification: DETERMINISTIC

### AC-021-10 Show no data of the previous member in a late reply

- **Given** Maya sent "What have I booked?" or "Reserve the thermal camera tomorrow at 10 am.", and the reply is pending
- **And** the demo operator then selected Leo
- **When** the reply to the message of Maya arrives
- **Then** the pane shows no booking of Maya and no review for Maya
- **And** the pane does not show the message of Maya

Verification: DETERMINISTIC

### AC-021-11 Do not restore the conversation when the first member returns

- **Given** the demo operator changed the member from Maya to Leo while a review of Maya was open
- **When** the demo operator selects Maya again
- **Then** the conversation contains no earlier message, answer or review of Maya or Leo
- **And** no review is open

Verification: DETERMINISTIC

### AC-021-12 Keep the review open when the member does not change

- **Given** Maya is the selected member and has an open review
- **When** the demo operator opens the member selector and selects Maya
- **Then** the review still offers Back and Confirm

Verification: DETERMINISTIC

### AC-021-13 Discard a late reply and make Send available

- **Given** Maya sent a message, and the reply is pending
- **When** the demo operator selects Leo
- **Then** Send is available for Leo before the reply to Maya arrives
- **And** the pane shows no content of that reply after it arrives

Verification: DETERMINISTIC

### AC-021-14 Clear the message input

- **Given** Maya typed "Cancel B101" in the message input and did not send it
- **When** the demo operator selects Leo
- **Then** the message input is empty

Verification: DETERMINISTIC

### AC-021-15 State the effect of a switch before the switch

- **Given** Maya is the selected member
- **When** the pane shows the member selector
- **Then** the pane says next to the member selector that a switch clears the conversation

Verification: DETERMINISTIC

## Failure and exception scenarios

- A reply arrives after the switch: AC-021-10 and AC-021-13.
- A Confirm of an earlier review arrives after the switch: AC-021-07 and AC-021-08.
- The LLM is not available: the switch does not use the LLM. The next message has the result in US-019.

## Exclusions

- A real sign-in and the creation of members.
- The content of the start screen (US-023).
- The return to the starting schedule (US-022).
- The member filter on the booking list and on a lookup by ID (US-005, US-006).
- A member ID from the LLM and a member name in a message (US-020).
- The request log. A switch creates no entry (US-024).

## Open questions

No open question changes a criterion of this story.
