---
id: US-009
title: Confirm a reservation one time
epic: EPIC-03
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-034, SR-036, SR-037, SR-038, SR-041, SR-046, SR-063, SR-076]
acceptance_cases: [U5, U8, U15]
business_rules: [BR-02, BR-08, BR-11, BR-12, BR-13, BR-34, BR-36]
nfrs: [NFR-01, NFR-04, NFR-09, NFR-10]
constraints: [ARC-03, ARC-04]
entities: [Member, Instrument, Booking, Session, Pending action]
transitions: ["Reservation review -> Active booking"]
screens: [07-saved, 07b-confirm-again, 07d-already-closed, 10d-rebooked, 14b-save-failure, 14e-no-answer-confirm]
journeys: [UJ-01, UJ-06]
ai_capabilities: []
depends_on:
  - {id: US-007, reason: "Confirm applies the change on an open reservation review"}
open_questions: []
acceptance_criteria:
  - {id: AC-009-01, title: "Create one active booking", verification: [DETERMINISTIC], covers: [SR-034, SR-038, BR-02, BR-08, U5]}
  - {id: AC-009-02, title: "Show the saved booking", verification: [DETERMINISTIC], covers: [SR-038, U5, SR-076]}
  - {id: AC-009-03, title: "Save the full booking record", verification: [DETERMINISTIC], covers: [SR-063, BR-02]}
  - {id: AC-009-04, title: "Apply only the change on the review", verification: [DETERMINISTIC], covers: [SR-041]}
  - {id: AC-009-05, title: "Remove the buttons after the booking is saved", verification: [DETERMINISTIC], covers: [BR-11, BR-12]}
  - {id: AC-009-06, title: "Create no duplicate for a second press", verification: [DETERMINISTIC], covers: [SR-036, SR-037, BR-12, U8]}
  - {id: AC-009-07, title: "Create no duplicate for a repeated request", verification: [DETERMINISTIC], covers: [SR-036, SR-037, BR-12, U8]}
  - {id: AC-009-08, title: "Give a new ID to a new booking of a released slot", verification: [DETERMINISTIC], covers: [SR-046, BR-13, U15]}
  - {id: AC-009-09, title: "Say that nothing changed when the booking is not saved", verification: [DETERMINISTIC], covers: [BR-34]}
  - {id: AC-009-10, title: "Save one booking after Retry", verification: [DETERMINISTIC], covers: [BR-12, BR-34]}
  - {id: AC-009-11, title: "Say that an earlier review is closed", verification: [DETERMINISTIC], covers: [BR-12, BR-36]}
---

# US-009 Confirm a reservation one time

## User story

As a lab member, I want to confirm a reservation one time, so that I have one booking and its ID.

## Value

The member gets proof of the booking. A second Confirm by accident does not create a second booking.

## Preconditions

- A reservation review of the selected member is open (US-007).
- The slot has no active booking.

## Trigger

The member selects Confirm on the review.

## Expected behavior

1. The application checks the member, the slot rules and the schedule again.
2. The application saves one active booking with a new ID.
3. A block with the saved booking and its ID replaces the review. The block has no buttons.
4. A second Confirm of the same review shows the same booking ID and saves nothing.

A second Confirm is one of these events:

- A second press arrives before the block changes.
- The application receives a repeated request for the same review.

## Postconditions

- The schedule contains exactly one new active booking.
- No review is open.

## Acceptance criteria

The criteria use the starting schedule in `business-rules.md`, unless a criterion gives other data. Maya is the selected member.

### AC-009-01 Create one active booking

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **And** the slot has no active booking
- **When** Maya selects Confirm
- **Then** the schedule contains exactly one new booking
- **And** the new booking is active for Maya and CAM-01, tomorrow on the demo clock from 10:00 to 11:00

Verification: DETERMINISTIC

### AC-009-02 Show the saved booking

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **And** the slot has no active booking
- **When** Maya selects Confirm
- **Then** the result says that the slot is booked for Maya
- **And** the result shows the same booking ID as the schedule
- **And** the result shows the name "Thermal camera", the ID CAM-01, tomorrow on the demo clock, 10:00 to 11:00 and the lab time zone

Verification: DETERMINISTIC

### AC-009-03 Save the full booking record

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **When** the application saves the confirmed reservation
- **Then** the booking record contains a booking ID that no other booking has
- **And** the booking record contains the equipment ID, member ID, start, end and status

Verification: DETERMINISTIC

### AC-009-04 Apply only the change on the review

- **Given** the schedule contains B101, B102 and B201 as active bookings
- **And** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **When** Maya selects Confirm
- **Then** B101, B102 and B201 stay active with the same data

Verification: DETERMINISTIC

### AC-009-05 Remove the buttons after the booking is saved

- **Given** Maya has an open reservation review with Back and Confirm
- **When** Maya selects Confirm and the application saves the booking
- **Then** the block of the saved booking has no Back and no Confirm

Verification: DETERMINISTIC

### AC-009-06 Create no duplicate for a second press

- **Given** Maya selected Confirm on a reservation review
- **And** the review still shows its buttons
- **When** Maya selects Confirm again on the same review
- **Then** the schedule contains exactly one booking from that review
- **And** the application says that the slot is already booked
- **And** the application shows the ID of that booking

Verification: DETERMINISTIC

### AC-009-07 Create no duplicate for a repeated request

- **Given** the application saved a booking from a review of Maya and showed its ID
- **When** the application receives the Confirm request for the same review again
- **Then** the schedule contains exactly one booking from that review
- **And** the application shows the same booking ID

Verification: DETERMINISTIC

### AC-009-08 Give a new ID to a new booking of a released slot

- **Given** Maya cancelled B101 for OSC-01 at 14:00
- **And** Maya has an open review to reserve OSC-01 tomorrow at 14:00
- **When** Maya selects Confirm
- **Then** the schedule contains a new active booking for that slot with an ID that is not B101
- **And** B101 stays cancelled with the same ID

Verification: DETERMINISTIC

### AC-009-09 Say that nothing changed when the booking is not saved

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **And** the application cannot save a change to the schedule
- **When** Maya selects Confirm
- **Then** the application says that nothing changed
- **And** the schedule contains no new booking
- **And** the application offers Retry
- **And** the review stays open with Back and Confirm

Verification: DETERMINISTIC

### AC-009-10 Save one booking after Retry

- **Given** a Confirm of Maya to reserve CAM-01 tomorrow at 10:00 was not saved, and the application offers Retry
- **And** the application can save a change again, and the slot has no active booking
- **When** Maya selects Retry
- **Then** the schedule contains exactly one new active booking for Maya and CAM-01 at 10:00
- **And** the application shows the ID of that booking

Verification: DETERMINISTIC

### AC-009-11 Say that an earlier review is closed

- **Given** Maya confirmed a reservation of CAM-01 at 10:00 and then a reservation of LOG-01 at 11:00
- **When** the application receives the Confirm request for the review of CAM-01 again
- **Then** the application says that the review is closed
- **And** the schedule contains exactly one booking from each review

Verification: DETERMINISTIC

## Failure and exception scenarios

- Another member booked the slot during the review: US-010.
- The member selects Confirm while the LLM is not available: US-019.
- A Confirm arrives for a review that a new message closed: US-017.
- A Confirm arrives for a review that a member switch closed: US-021.

## Exclusions

- The content of the review (US-007) and its end by Back (US-011).
- A repeated Confirm of a cancellation (US-013).
- The request log entry for each Confirm (US-024).
- The format of a booking ID, and the use of an earlier ID after a Reset (BR-13).

## Open questions

No open question changes a criterion of this story.
