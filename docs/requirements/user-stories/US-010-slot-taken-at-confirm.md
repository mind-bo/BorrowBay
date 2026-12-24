---
id: US-010
title: Learn at Confirm that the slot is taken
epic: EPIC-03
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-034, SR-035, SR-039, SR-076]
acceptance_cases: [U9]
business_rules: [BR-01, BR-07, BR-08, BR-11, BR-22, BR-36]
nfrs: [NFR-01, NFR-02, NFR-03, NFR-09, NFR-10]
constraints: [ARC-03, ARC-04]
entities: [Member, Instrument, Booking, Session, Pending action]
transitions: ["Reservation review -> Review ends"]
screens: [10b-taken-at-confirm]
journeys: [UJ-05]
ai_capabilities: []
depends_on:
  - {id: US-007, reason: "The conflict occurs on an open reservation review"}
  - {id: US-009, reason: "The conflict is the other result of Confirm"}
open_questions: []
acceptance_criteria:
  - {id: AC-010-01, title: "Explain that the slot was taken", verification: [DETERMINISTIC], covers: [SR-039, SR-076]}
  - {id: AC-010-02, title: "Save nothing after a conflict", verification: [DETERMINISTIC], covers: [SR-034, SR-035, BR-01, BR-08, BR-22]}
  - {id: AC-010-03, title: "Show no data about the other member", verification: [DETERMINISTIC], covers: [BR-07, NFR-03]}
  - {id: AC-010-04, title: "Let exactly one of two members book the slot", verification: [DETERMINISTIC], covers: [SR-035, BR-01, NFR-01, NFR-02, U9]}
  - {id: AC-010-05, title: "End the review and remove its buttons", verification: [DETERMINISTIC], covers: [BR-11]}
  - {id: AC-010-06, title: "Save nothing for a Confirm of the ended review", verification: [DETERMINISTIC], covers: [SR-034, BR-08, BR-11, BR-36]}
---

# US-010 Learn at Confirm that the slot is taken

## User story

As a lab member, I want to know that another member took the slot before I confirmed, so that I can ask for another time.

## Value

An open review does not hold the slot. The member learns that no booking exists and does not go to the lab without a reservation.

## Preconditions

- A reservation review of the selected member is open (US-007).
- Another member booked the slot after the review opened.

## Trigger

The member selects Confirm on the review.

## Expected behavior

1. The application checks the schedule again and finds an active booking for the slot.
2. The application saves nothing.
3. The application says that the slot was taken before the Confirm, and asks for another time.
4. The review ends and has no buttons.

If two members confirm the same free slot at the same time, exactly one Confirm succeeds.

## Postconditions

- The schedule is the same as before the Confirm.
- No review is open.
- The member can send a request for a different slot.

## Acceptance criteria

The criteria use the starting schedule in `business-rules.md`, unless a criterion gives other data.

### AC-010-01 Explain that the slot was taken

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **And** Leo then booked that slot
- **When** Maya selects Confirm
- **Then** the application says that nothing is booked, because the slot was taken before the Confirm
- **And** the message shows the name "Thermal camera", the ID CAM-01, tomorrow on the demo clock, 10:00 to 11:00 and the lab time zone
- **And** the application asks for another time

Verification: DETERMINISTIC

### AC-010-02 Save nothing after a conflict

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **And** Leo then booked that slot
- **When** Maya selects Confirm
- **Then** the schedule contains no new booking of Maya
- **And** the booking of Leo is the only active booking for that slot
- **And** all other bookings stay the same

Verification: DETERMINISTIC

### AC-010-03 Show no data about the other member

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **And** Leo then booked that slot
- **When** the application shows the conflict message to Maya
- **Then** the message does not contain the name Leo, the booking ID or other data about Leo

Verification: DETERMINISTIC

### AC-010-04 Let exactly one of two members book the slot

- **Given** Maya and Leo each have an open review to reserve CAM-01 tomorrow at 10:00
- **And** the slot has no active booking
- **When** the application receives the two Confirms at the same time
- **Then** the schedule contains exactly one active booking for that slot
- **And** exactly one Confirm gives a saved booking ID
- **And** the other Confirm gives the message that the slot is taken

Verification: DETERMINISTIC

### AC-010-05 End the review and remove its buttons

- **Given** Maya has an open review for a slot that Leo then booked
- **When** Maya selects Confirm
- **Then** the review ends
- **And** the conversation shows no Back and no Confirm for that review

Verification: DETERMINISTIC

### AC-010-06 Save nothing for a Confirm of the ended review

- **Given** a conflict at Confirm ended the review of Maya
- **And** the slot has no active booking now
- **When** the application receives the Confirm request for the ended review again
- **Then** the schedule contains no new booking
- **And** the application says that the review is closed

Verification: DETERMINISTIC

## Failure and exception scenarios

- The slot is occupied before a review opens: US-008.
- The booking of a cancellation review is no longer active at Confirm: US-014.
- The member selects Confirm while the LLM is not available: US-019.
- The application cannot read or save the schedule at Confirm: US-009.

## Exclusions

- A second Confirm of a saved reservation (US-009).
- A proposal of free times. The application asks for another time only.
- Two sessions in the interface at the same time. The criteria check the booking rule for two members.

## Open questions

No open question changes a criterion of this story.
