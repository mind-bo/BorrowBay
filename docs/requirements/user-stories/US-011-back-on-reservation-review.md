---
id: US-011
title: Leave a reservation review with Back
epic: EPIC-03
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-040, SR-076]
acceptance_cases: [U7]
business_rules: [BR-08, BR-11, BR-22, BR-36]
nfrs: [NFR-04, NFR-09, NFR-10]
constraints: [ARC-03]
entities: [Member, Booking, Session, Pending action]
transitions: ["Reservation review -> Review ends"]
screens: [01-reservation-review, 07c-back, 07d-already-closed]
journeys: [UJ-04]
ai_capabilities: []
depends_on:
  - {id: US-007, reason: "Back closes an open reservation review"}
open_questions: []
acceptance_criteria:
  - {id: AC-011-01, title: "Save nothing after Back", verification: [DETERMINISTIC], covers: [SR-040, BR-08, BR-22, U7]}
  - {id: AC-011-02, title: "Close the review and state the reason", verification: [DETERMINISTIC], covers: [SR-040, BR-11, SR-076]}
  - {id: AC-011-03, title: "Save nothing for a Confirm that arrives after Back", verification: [DETERMINISTIC], covers: [BR-08, BR-11, BR-36]}
  - {id: AC-011-04, title: "Change nothing for a repeated Back", verification: [DETERMINISTIC], covers: [BR-36]}
---

# US-011 Leave a reservation review with Back

## User story

As a lab member, I want to leave a reservation review with Back, so that I do not book the wrong slot.

## Value

The member can reject a wrong instrument or time without a change to the schedule. The conversation shows that nothing was booked.

## Preconditions

- A reservation review of the selected member is open (US-007).

## Trigger

The member selects Back on the review.

## Expected behavior

1. The application closes the review and saves nothing.
2. The closed review stays in the conversation as a record. It says that the member selected Back and that nothing was booked.
3. The record still shows the instrument, date, time range and lab time zone. It has no buttons.

## Postconditions

- The schedule is the same as before Back.
- No review is open.
- The last instrument, date and slot stay available as context (US-015).

## Acceptance criteria

The criteria use the starting schedule in `business-rules.md`, unless a criterion gives other data. Maya is the selected member.

### AC-011-01 Save nothing after Back

- **Given** the schedule contains B101, B102 and B201 as active bookings
- **And** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **When** Maya selects Back
- **Then** the schedule contains no new booking
- **And** B101, B102 and B201 stay active with the same data

Verification: DETERMINISTIC

### AC-011-02 Close the review and state the reason

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **When** Maya selects Back
- **Then** the conversation says that the review is closed, because Maya selected Back
- **And** the closed review says that nothing was booked
- **And** the closed review shows the name "Thermal camera", the ID CAM-01, tomorrow on the demo clock, 10:00 to 11:00 and the lab time zone
- **And** the closed review has no Back and no Confirm

Verification: DETERMINISTIC

### AC-011-03 Save nothing for a Confirm that arrives after Back

- **Given** Maya selected Back on a review to reserve CAM-01 tomorrow at 10:00
- **And** the slot has no active booking
- **When** the application receives a Confirm request for the closed review
- **Then** the schedule contains no new booking
- **And** the application says that the review is closed

Verification: DETERMINISTIC

### AC-011-04 Change nothing for a repeated Back

- **Given** Maya selected Back on a review to reserve CAM-01 tomorrow at 10:00
- **When** the application receives the Back request for the same review again
- **Then** the application says that the review is closed
- **And** the schedule contains no new booking

Verification: DETERMINISTIC

## Failure and exception scenarios

- The member selects Back while the LLM is not available: US-019.
- Another member books the slot while the review is open: US-010 gives the result of Confirm. Back has the same result as in AC-011-01.

## Exclusions

- Back on a cancellation review (US-012).
- The record of a closed review in general (US-017).
- The end of a review by a new message (US-017), a member switch (US-021) or a Reset (US-022).
- The request log entry for each Back (US-024).

## Open questions

No open question changes a criterion of this story.
