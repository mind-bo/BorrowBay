---
id: US-014
title: Learn at Confirm that the booking is no longer active
epic: EPIC-04
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-050, SR-052]
acceptance_cases: [U10]
business_rules: [BR-08, BR-11, BR-22, BR-36]
nfrs: [NFR-01, NFR-03, NFR-04, NFR-09, NFR-10]
constraints: [ARC-03, ARC-04]
entities: [Member, Booking, Session, Pending action]
transitions: ["Cancellation review -> Review ends"]
screens: [10c-no-longer-active]
journeys: [UJ-05]
ai_capabilities: []
depends_on:
  - {id: US-012, reason: "The conflict occurs on an open cancellation review"}
  - {id: US-013, reason: "The conflict is the other result of Confirm"}
open_questions: []
acceptance_criteria:
  - {id: AC-014-01, title: "Explain that the booking is no longer active", verification: [DETERMINISTIC], covers: [SR-052, U10]}
  - {id: AC-014-02, title: "Change nothing after the second check fails", verification: [DETERMINISTIC], covers: [SR-050, SR-052, BR-08, BR-22, U10]}
  - {id: AC-014-03, title: "Keep the new booking of another member", verification: [DETERMINISTIC], covers: [SR-050, BR-22, NFR-03]}
  - {id: AC-014-04, title: "End the review and remove its buttons", verification: [DETERMINISTIC], covers: [BR-11]}
  - {id: AC-014-05, title: "Change nothing for a Confirm of the ended review", verification: [DETERMINISTIC], covers: [BR-08, BR-11, BR-36]}
---

# US-014 Learn at Confirm that the booking is no longer active

## User story

As a lab member, I want to know at Confirm that a booking is no longer active, so that I understand why nothing changed.

## Value

The member learns the current state of the booking. The application does not report a cancellation that did not occur.

## Preconditions

- A cancellation review of the selected member is open (US-012).
- The booking on the review became cancelled after the review opened.

## Trigger

The member selects Confirm on the review.

## Expected behavior

1. The application checks the owner and the status of the booking again. The booking is not active.
2. The application changes nothing.
3. The application says that the booking was no longer active at Confirm and that nothing changed.
4. The message tells the member how to see the active bookings (US-005).
5. The review ends and has no buttons.

## Postconditions

- The schedule is the same as before the Confirm.
- No review is open.

## Acceptance criteria

The criteria use the starting schedule in `business-rules.md`, unless a criterion gives other data. Maya is the selected member.

### AC-014-01 Explain that the booking is no longer active

- **Given** Maya has an open cancellation review for B101
- **And** B101 became cancelled after the review opened
- **When** Maya selects Confirm
- **Then** the application says that B101 was no longer active at Confirm
- **And** the application says that nothing changed
- **And** the message tells Maya how to see her active bookings

Verification: DETERMINISTIC

### AC-014-02 Change nothing after the second check fails

- **Given** Maya has an open cancellation review for B101
- **And** B101 became cancelled after the review opened
- **When** Maya selects Confirm
- **Then** B101 stays cancelled with the same data
- **And** B102 and B201 stay active with the same data
- **And** the schedule contains no new booking

Verification: DETERMINISTIC

### AC-014-03 Keep the new booking of another member

- **Given** Maya has an open cancellation review for B101
- **And** B101 became cancelled after the review opened
- **And** Leo then booked the same slot
- **When** Maya selects Confirm
- **Then** the booking of Leo stays active with the same data
- **And** the message contains no data about Leo or his booking

Verification: DETERMINISTIC

### AC-014-04 End the review and remove its buttons

- **Given** Maya has an open cancellation review for a booking that is no longer active
- **When** Maya selects Confirm
- **Then** the review ends
- **And** the conversation shows no Back and no Confirm for that review

Verification: DETERMINISTIC

### AC-014-05 Change nothing for a Confirm of the ended review

- **Given** the second check at Confirm failed and ended the cancellation review of Maya
- **When** the application receives the Confirm request for the ended review again
- **Then** all bookings stay the same
- **And** the application says that the review is closed

Verification: DETERMINISTIC

## Failure and exception scenarios

- The booking is already cancelled before a review opens: US-012.
- The slot of a reservation review is taken at Confirm: US-010.
- The member selects Confirm while the LLM is not available: US-019.
- The application cannot read or save the schedule at Confirm: US-013.

## Exclusions

- A second Confirm of a saved cancellation (US-013).
- A Confirm for the booking of another member (US-013).
- The answer to the request for the active bookings (US-005).
- Two sessions in the interface at the same time. The criteria check the booking rule only.

## Open questions

No open question changes a criterion of this story.
