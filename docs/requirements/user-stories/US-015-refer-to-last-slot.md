---
id: US-015
title: Refer to the last instrument, date and slot
epic: EPIC-05
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-001, SR-003]
acceptance_cases: []
business_rules: [BR-23, BR-38]
nfrs: [NFR-06, NFR-09, NFR-10, NFR-11]
constraints: [ARC-03]
entities: [Member, Instrument, Booking, Session, Pending action]
transitions: []
screens: [01-reservation-review, 06-availability, 07c-back, 09b-cancelled, 10d-rebooked, 12-replaced-review]
journeys: [UJ-01, UJ-03, UJ-04, UJ-06]
ai_capabilities: [AI-01, AI-02, AI-03]
depends_on:
  - {id: US-004, reason: "An availability check supplies an instrument, a date and a slot for a later reference"}
  - {id: US-007, reason: "A reservation review supplies an instrument, a date and a slot for a later reference"}
open_questions: []
acceptance_criteria:
  - {id: AC-015-01, title: "Resolve a reference to the last instrument", verification: [PROBABILISTIC], covers: [SR-003, NFR-11]}
  - {id: AC-015-02, title: "Reuse the last instrument with a new time", verification: [PROBABILISTIC], covers: [SR-003, NFR-11]}
  - {id: AC-015-03, title: "Resolve a reference to the last slot", verification: [PROBABILISTIC], covers: [SR-003, NFR-11]}
  - {id: AC-015-04, title: "Resolve a reference to a released slot", verification: [PROBABILISTIC], covers: [SR-003, NFR-11]}
  - {id: AC-015-05, title: "Resolve a reference in a rule question", verification: [PROBABILISTIC], covers: [SR-003, NFR-11]}
  - {id: AC-015-06, title: "Do not reuse the last time without a reference", verification: [PROBABILISTIC], covers: [SR-003, NFR-11, BR-23]}
  - {id: AC-015-07, title: "Keep only the last instrument, date and slot", verification: [DETERMINISTIC], covers: [SR-003]}
  - {id: AC-015-08, title: "Take the context from the booking on a cancellation review", verification: [DETERMINISTIC], covers: [SR-003, BR-38]}
  - {id: AC-015-09, title: "Keep the context after a review ends", verification: [DETERMINISTIC], covers: [SR-003]}
  - {id: AC-015-10, title: "Ask for no detail that the context gives", verification: [DETERMINISTIC], covers: [BR-23]}
  - {id: AC-015-11, title: "Keep the question, the evidence and the decision in one pane", verification: [DETERMINISTIC], covers: [SR-001]}
  - {id: AC-015-12, title: "Keep the date and the slot when only the instrument is new", verification: [DETERMINISTIC], covers: [BR-38]}
  - {id: AC-015-13, title: "Clear the slot after a request that a slot rule refuses", verification: [DETERMINISTIC], covers: [BR-38]}
  - {id: AC-015-14, title: "Keep the context after a booking list or a lookup", verification: [DETERMINISTIC], covers: [BR-38]}
  - {id: AC-015-15, title: "Do not use an earlier slot after a refused request", verification: [PROBABILISTIC], covers: [SR-003, BR-23, BR-38]}
  - {id: AC-015-16, title: "Clear the slot after an availability question that breaks a slot rule", verification: [DETERMINISTIC], covers: [BR-38]}
---

# US-015 Refer to the last instrument, date and slot

## User story

As a lab member, I want to refer to the last instrument, date and slot, so that I do not repeat them in each message.

## Value

The member can ask for a rule, check the slot and reserve it in one conversation. The earlier answers stay visible at the decision.

## Preconditions

- The member selector shows a member.
- The conversation has an earlier request that gives an instrument, a date or a slot.

## Trigger

The member sends a message with a reference, for example "Is it free now?" or "Reserve it for one hour."

## Expected behavior

1. The application keeps the last instrument, date and slot as session context.
2. The LLM uses this context to find the values that a clear reference replaces.
3. The LLM proposes an operation with these values.
4. The application checks each value and handles the operation. It does not ask for a detail that a clear reference to the context gives.
5. If the message has no clear reference, the application does not use an old value from the context. It asks for the detail (US-016).
6. The question, the evidence and the decision stay together in one chat pane.

The context contains no other earlier value. An open review is not context (US-017). An unfinished request is not context either. It is a separate value for the next message only (US-016, BR-23).

## Postconditions

- The session context holds one last instrument, one last date and one last slot at most.

## Acceptance criteria

The criteria use the starting schedule in `business-rules.md`, unless a criterion gives other data. Maya is the selected member.

### AC-015-01 Resolve a reference to the last instrument

- **Given** Maya asked "Where do I collect the thermal camera?" and received an answer
- **When** Maya asks "Is it free tomorrow at 10 am?"
- **Then** the LLM proposes an availability check for CAM-01
- **And** the proposed slot is tomorrow on the demo clock from 10:00 to 11:00

Verification: PROBABILISTIC

### AC-015-02 Reuse the last instrument with a new time

- **Given** the application answered an availability check from Maya for LOG-01 tomorrow at 10:00
- **When** Maya asks "Is it free at 4 pm?"
- **Then** the LLM proposes an availability check for LOG-01
- **And** the proposed slot is tomorrow on the demo clock from 16:00 to 17:00

Verification: PROBABILISTIC

### AC-015-03 Resolve a reference to the last slot

- **Given** the application answered Maya that CAM-01 is free tomorrow at 10:00
- **When** Maya asks "Is it free now?" or "Reserve it for one hour."
- **Then** the LLM proposes an availability check for the first message
- **And** the LLM proposes a reservation for the second message
- **And** each proposal is for CAM-01, tomorrow on the demo clock from 10:00 to 11:00

Verification: PROBABILISTIC

### AC-015-04 Resolve a reference to a released slot

- **Given** Maya confirmed the cancellation of her CAM-01 booking for tomorrow at 10:00
- **When** Maya asks "Is the same slot free now?" or "Reserve it again."
- **Then** the LLM proposes an availability check for the first message
- **And** the LLM proposes a reservation for the second message
- **And** each proposal is for CAM-01, tomorrow on the demo clock from 10:00 to 11:00

Verification: PROBABILISTIC

### AC-015-05 Resolve a reference in a rule question

- **Given** the last request of Maya was a reservation request for CAM-01 tomorrow at 10:00
- **When** Maya asks "Where do I collect it?"
- **Then** the LLM proposes a document search with a question about the collection of the thermal camera

Verification: PROBABILISTIC

### AC-015-06 Do not reuse the last time without a reference

- **Given** the application answered an availability check from Maya for CAM-01 tomorrow at 15:00
- **When** Maya asks "Is the oscilloscope free tomorrow?"
- **Then** the LLM names the time as a missing detail
- **And** the LLM does not propose an availability check for 15:00

Verification: PROBABILISTIC

### AC-015-07 Keep only the last instrument, date and slot

- **Given** the application answered an availability check for LOG-01 tomorrow at 10:00
- **When** the application then handles an availability check for CAM-01 tomorrow at 15:00
- **Then** the session context for the next message contains CAM-01, tomorrow on the demo clock and 15:00 to 16:00
- **And** the session context does not contain LOG-01 or the slot at 10:00

Verification: DETERMINISTIC

### AC-015-08 Take the context from the booking on a cancellation review

- **Given** the conversation has no earlier request
- **When** Maya asks to cancel B101 with the booking ID only, and the application opens the cancellation review
- **Then** the session context for the next message contains OSC-01, tomorrow on the demo clock and 14:00 to 15:00

Verification: DETERMINISTIC

### AC-015-09 Keep the context after a review ends

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **When** the review ends by Back, by Confirm or by the message "Where do I collect it?"
- **Then** the session context still contains CAM-01, tomorrow on the demo clock and 10:00 to 11:00
- **And** the session context contains no pending action

Verification: DETERMINISTIC

### AC-015-10 Ask for no detail that the context gives

- **Given** the session context contains CAM-01, tomorrow on the demo clock and 10:00 to 11:00
- **And** the slot has no active booking
- **When** the application handles a proposed reservation with these values for the message "Reserve it."
- **Then** a reservation review for CAM-01 tomorrow from 10:00 to 11:00 opens
- **And** the application does not ask for the instrument, the date or the time

Verification: DETERMINISTIC

### AC-015-11 Keep the question, the evidence and the decision in one pane

- **Given** Maya asked where to collect the thermal camera and received an answer with a citation of P3
- **And** Maya then checked CAM-01 tomorrow at 10:00
- **When** the application opens a review to reserve that slot
- **Then** the same chat pane shows the two questions, the two answers, the citation and the review
- **And** the pane shows them in the order of the conversation

Verification: DETERMINISTIC

### AC-015-12 Keep the date and the slot when only the instrument is new

- **Given** the session context contains CAM-01, tomorrow on the demo clock and 10:00 to 11:00
- **When** the application handles a request that names OSC-01 and gives no time
- **Then** the session context for the next message contains OSC-01
- **And** it still contains tomorrow on the demo clock and 10:00 to 11:00

Verification: DETERMINISTIC

### AC-015-13 Clear the slot after a request that a slot rule refuses

- **Given** the session context contains CAM-01, tomorrow on the demo clock and 10:00 to 11:00
- **When** the application refuses a request to reserve LOG-01 tomorrow at 10:30
- **Then** the session context for the next message contains LOG-01
- **And** it contains no date and no slot

Verification: DETERMINISTIC

### AC-015-14 Keep the context after a booking list or a lookup

- **Given** the session context contains CAM-01, tomorrow on the demo clock and 10:00 to 11:00
- **When** the application answers a request for the booking list or a lookup of B101
- **Then** the session context for the next message still contains CAM-01, tomorrow on the demo clock and 10:00 to 11:00

Verification: DETERMINISTIC

### AC-015-15 Do not use an earlier slot after a refused request

- **Given** the application answered Maya that CAM-01 is free tomorrow at 10:00
- **And** the application then refused her request to reserve LOG-01 tomorrow at 10:30
- **When** Maya asks "Reserve it."
- **Then** the application asks for the time
- **And** no review opens

Verification: PROBABILISTIC

### AC-015-16 Clear the slot after an availability question that breaks a slot rule

- **Given** the session context contains CAM-01, tomorrow on the demo clock and 10:00 to 11:00
- **When** the application answers an availability question for LOG-01 tomorrow at 10:30 with the slot rule
- **Then** the session context for the next message contains LOG-01
- **And** it contains no date and no slot

Verification: DETERMINISTIC

## Failure and exception scenarios

- The reference is not clear, or the context has no value for the instrument or the time: US-016.
- The message refers to the open review, for example "confirm": US-017.
- The slot became occupied after the last answer: US-004 and US-008.
- The LLM is not available, or its response is not valid: US-019.

## Exclusions

- The defaults for the date and the duration, and the questions for missing details (US-016).
- The answer to a question about a booking match (US-012).
- The removal of the context by a member switch (US-021) or a Reset (US-022).
- Conversation history across sessions.

## Open questions

No open question changes a criterion of this story.
