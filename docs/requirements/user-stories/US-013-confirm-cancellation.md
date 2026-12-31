---
id: US-013
title: Confirm a cancellation and release the slot
epic: EPIC-04
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-041, SR-050, SR-051, SR-053, SR-075, SR-076]
acceptance_cases: [U3]
business_rules: [BR-06, BR-08, BR-11, BR-12, BR-13, BR-14, BR-34, BR-36]
nfrs: [NFR-01, NFR-03, NFR-04, NFR-09, NFR-10]
constraints: [ARC-03, ARC-04, ARC-06]
entities: [Member, Instrument, Booking, Session, Pending action]
transitions: ["Cancellation review -> Cancelled"]
screens: [07d-already-closed, 09b-cancelled, 14b-save-failure, 14e-no-answer-confirm]
journeys: [UJ-01, UJ-06]
ai_capabilities: []
depends_on:
  - {id: US-012, reason: "Confirm applies the change on an open cancellation review"}
open_questions: []
acceptance_criteria:
  - {id: AC-013-01, title: "Cancel only the booking on the review", verification: [DETERMINISTIC], covers: [SR-041, SR-050, BR-08, BR-14, U3]}
  - {id: AC-013-02, title: "Keep the other booking of the same instrument", verification: [DETERMINISTIC], covers: [SR-050, BR-14]}
  - {id: AC-013-03, title: "Show the cancellation result", verification: [DETERMINISTIC], covers: [SR-051, SR-075, SR-076]}
  - {id: AC-013-04, title: "Release the slot immediately", verification: [DETERMINISTIC], covers: [SR-051, BR-14]}
  - {id: AC-013-05, title: "Remove the booking from the active list", verification: [DETERMINISTIC], covers: [SR-051]}
  - {id: AC-013-06, title: "Keep the record of the cancelled booking", verification: [DETERMINISTIC], covers: [SR-053, BR-13]}
  - {id: AC-013-07, title: "Cancel no booking of another member", verification: [DETERMINISTIC], covers: [SR-050, BR-06, NFR-03]}
  - {id: AC-013-08, title: "Remove the buttons after the cancellation is saved", verification: [DETERMINISTIC], covers: [BR-11, BR-12]}
  - {id: AC-013-09, title: "Change nothing for a repeated Confirm", verification: [DETERMINISTIC], covers: [BR-12]}
  - {id: AC-013-10, title: "Keep a later booking of the slot after a repeated Confirm", verification: [DETERMINISTIC], covers: [BR-12, BR-13]}
  - {id: AC-013-11, title: "Say that nothing changed when the cancellation is not saved", verification: [DETERMINISTIC], covers: [BR-34]}
  - {id: AC-013-12, title: "Save the cancellation after Retry", verification: [DETERMINISTIC], covers: [BR-34]}
  - {id: AC-013-13, title: "Say that an earlier review is closed", verification: [DETERMINISTIC], covers: [BR-36]}
---

# US-013 Confirm a cancellation and release the slot

## User story

As a lab member, I want to confirm the cancellation of one booking, so that its slot is free and my other bookings stay active.

## Value

The member releases a slot that is not necessary. Other members can book the slot immediately.

## Preconditions

- A cancellation review of the selected member is open (US-012).
- The booking on the review is active.

## Trigger

The member selects Confirm on the review.

## Expected behavior

1. The application checks the owner and the status of the booking again.
2. The application changes the status of that booking to Cancelled. It changes no other booking.
3. A block with the cancellation result replaces the review. The block has no buttons.
4. The slot is free immediately, and the booking is not in the active list.
5. A second Confirm of the same review shows the same cancellation result and changes nothing.

A second Confirm is one of these events:

- A second press arrives before the block changes.
- The application receives a repeated request for the same review.

## Postconditions

- The booking is cancelled and keeps its ID.
- All other bookings are the same as before the Confirm.
- No review is open.
- The last instrument, date and slot stay available as context (US-015).

## Acceptance criteria

The criteria use the starting schedule in `business-rules.md`, unless a criterion gives other data. Maya is the selected member.

### AC-013-01 Cancel only the booking on the review

- **Given** the schedule contains B101, B102 and B201 as active bookings
- **And** Maya has an open cancellation review for B101
- **When** Maya selects Confirm
- **Then** B101 is cancelled
- **And** B102 and B201 stay active with the same data
- **And** the schedule contains no new booking

Verification: DETERMINISTIC

### AC-013-02 Keep the other booking of the same instrument

- **Given** Maya has an active booking for CAM-01 at 10:00 and the active booking B102 for CAM-01 at 15:00
- **And** Maya has an open cancellation review for the booking at 10:00
- **When** Maya selects Confirm
- **Then** the booking at 10:00 is cancelled
- **And** B102 stays active with the same data

Verification: DETERMINISTIC

### AC-013-03 Show the cancellation result

- **Given** Maya has an open cancellation review for B101
- **When** Maya selects Confirm and the application saves the cancellation
- **Then** the result says that B101 is cancelled
- **And** the result says that the slot is free
- **And** the result shows the name "Oscilloscope", the ID OSC-01, tomorrow on the demo clock, 14:00 to 15:00 and the lab time zone

Verification: DETERMINISTIC

### AC-013-04 Release the slot immediately

- **Given** Maya confirmed the cancellation of B101
- **When** the application handles an availability check for OSC-01 tomorrow at 14:00
- **Then** the answer says that the slot is free

Verification: DETERMINISTIC

### AC-013-05 Remove the booking from the active list

- **Given** Maya confirmed the cancellation of B101
- **When** the application handles a request from Maya for the booking list
- **Then** the list contains exactly B102

Verification: DETERMINISTIC

### AC-013-06 Keep the record of the cancelled booking

- **Given** Maya has an open cancellation review for B101
- **When** Maya selects Confirm
- **Then** the schedule still contains a booking with the ID B101 and the status Cancelled
- **And** the member, instrument, start and end of B101 are the same as before

Verification: DETERMINISTIC

### AC-013-07 Cancel no booking of another member

- **Given** Maya is the selected member
- **And** Leo has the active booking B201
- **When** the application receives a Confirm from Maya for a cancellation of B201
- **Then** B201 stays active with the same data
- **And** the answer contains no name, instrument or time of B201

Verification: DETERMINISTIC

### AC-013-08 Remove the buttons after the cancellation is saved

- **Given** Maya has an open cancellation review with Back and Confirm
- **When** Maya selects Confirm and the application saves the cancellation
- **Then** the review ends
- **And** the block with the result has no Back and no Confirm

Verification: DETERMINISTIC

### AC-013-09 Change nothing for a repeated Confirm

- **Given** Maya confirmed the cancellation of B101
- **When** a second press or a repeated request sends the Confirm of the same review again
- **Then** B101 stays cancelled
- **And** B102 and B201 stay active with the same data
- **And** the application shows the same cancellation result for B101

Verification: DETERMINISTIC

### AC-013-10 Keep a later booking of the slot after a repeated Confirm

- **Given** Maya confirmed the cancellation of B101 for OSC-01 at 14:00
- **And** Leo then booked OSC-01 tomorrow at 14:00
- **When** the application receives the Confirm request for the cancellation of B101 again
- **Then** the booking of Leo stays active with the same data
- **And** B101 stays cancelled
- **And** the application says that B101 is cancelled and does not say that the slot is free

Verification: DETERMINISTIC

### AC-013-11 Say that nothing changed when the cancellation is not saved

- **Given** Maya has an open cancellation review for B101
- **And** the application cannot save a change to the schedule
- **When** Maya selects Confirm
- **Then** the application says that nothing changed
- **And** B101 stays active with the same data
- **And** the application offers Retry
- **And** the review stays open with Back and Confirm

Verification: DETERMINISTIC

### AC-013-12 Save the cancellation after Retry

- **Given** a Confirm of Maya to cancel B101 was not saved, and the application offers Retry
- **And** the application can save a change again
- **When** Maya selects Retry
- **Then** B101 is cancelled
- **And** B102 and B201 stay active with the same data

Verification: DETERMINISTIC

### AC-013-13 Say that an earlier review is closed

- **Given** Maya confirmed the cancellation of B101 and then the cancellation of B102
- **When** the application receives the Confirm request for the review of B101 again
- **Then** the application says that the review is closed
- **And** B101 and B102 stay cancelled, and B201 stays active

Verification: DETERMINISTIC

## Failure and exception scenarios

- The booking is no longer active at Confirm: US-014.
- The member selects Confirm while the LLM is not available: US-019.
- A Confirm arrives for a review that a new message closed: US-017.
- A Confirm arrives for a review that a member switch closed: US-021.

## Exclusions

- The match of the booking, the content of the review and Back (US-012).
- A new booking of the released slot and its new ID (US-009).
- The return of a cancelled starting booking after a Reset (US-022).
- The request log entry for each Confirm (US-024).
- A cancellation of B201 through the interface. US-012 opens no review for it. AC-013-07 is a check of the booking operation without the interface.

## Open questions

No open question changes a criterion of this story.
