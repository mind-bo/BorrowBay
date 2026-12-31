---
id: US-007
title: Review a reservation before it is saved
epic: EPIC-03
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: explicit
source_requirements: [SR-005, SR-028, SR-031, SR-032, SR-033, SR-076]
acceptance_cases: [U5]
business_rules: [BR-02, BR-08, BR-09, BR-23]
nfrs: [NFR-06, NFR-09, NFR-10, NFR-11]
constraints: [ARC-03]
entities: [Member, Instrument, Booking, Session, Pending action]
transitions: ["Free slot -> Reservation review"]
screens: [01-reservation-review]
journeys: [UJ-01]
ai_capabilities: [AI-01, AI-02]
depends_on: []
open_questions: []
acceptance_criteria:
  - {id: AC-007-01, title: "Interpret a reservation request by name or ID", verification: [PROBABILISTIC], covers: [SR-005, SR-028, NFR-11, U5]}
  - {id: AC-007-02, title: "Open a review for each instrument", verification: [DETERMINISTIC], covers: [SR-028, SR-031, BR-02]}
  - {id: AC-007-03, title: "Show the exact change on the review", verification: [DETERMINISTIC], covers: [SR-032, BR-02, SR-076]}
  - {id: AC-007-04, title: "Open the review for the selected member", verification: [DETERMINISTIC], covers: [SR-031, SR-032]}
  - {id: AC-007-05, title: "Check only the requested instrument and hour", verification: [DETERMINISTIC], covers: [SR-031]}
  - {id: AC-007-06, title: "Say that the slot is not booked yet", verification: [DETERMINISTIC], covers: [BR-08, SR-033]}
  - {id: AC-007-07, title: "Save nothing when the review opens", verification: [DETERMINISTIC], covers: [BR-08]}
  - {id: AC-007-08, title: "Keep the slot free during the review", verification: [DETERMINISTIC], covers: [BR-09]}
  - {id: AC-007-09, title: "Let another member book the slot during the review", verification: [DETERMINISTIC], covers: [SR-033, BR-09]}
---

# US-007 Review a reservation before it is saved

## User story

As a lab member, I want to review a reservation before it is saved, so that I can find a wrong instrument or time.

## Value

The LLM interprets the message and can propose a wrong slot. The review shows the exact change, and only the member can confirm it.

## Preconditions

- The member selector shows a member.
- The request gives an instrument and a start time, or a clear reference to the context gives them (US-015, US-016).
- The slot obeys the slot rules and is free. US-008 owns the other cases.

## Trigger

The member asks to reserve an instrument at a start time.

## Expected behavior

1. The LLM proposes a reservation of one instrument and one slot.
2. The application checks the member, the slot rules and the schedule.
3. The application opens a review with the action, member, instrument, date, time range and lab time zone.
4. The review says that the slot is not booked yet. It offers Back and Confirm.

A request without a date or a duration uses the defaults in BR-23 (US-016).

## Postconditions

- One reservation review is open.
- The schedule is the same as before the request. The review does not hold the slot.

## Acceptance criteria

The criteria use the starting schedule in `business-rules.md`, unless a criterion gives other data. Maya is the selected member, unless a criterion names another member.

### AC-007-01 Interpret a reservation request by name or ID

- **Given** the conversation has no earlier request
- **When** Maya asks "Reserve the thermal camera tomorrow at 10 am." or "Reserve CAM-01 tomorrow at 10 am."
- **Then** the LLM proposes a reservation of CAM-01
- **And** the proposed slot is tomorrow on the demo clock from 10:00 to 11:00

Verification: PROBABILISTIC

### AC-007-02 Open a review for each instrument

- **Given** none of the 12 instruments has an active booking at 10:00
- **When** the application handles a separate request to reserve each instrument tomorrow at 10:00
- **Then** each request opens a reservation review
- **And** each review is for the requested instrument from 10:00 to 11:00

Verification: DETERMINISTIC

### AC-007-03 Show the exact change on the review

- **Given** CAM-01 has no active booking at 10:00
- **When** the application handles a request from Maya to reserve CAM-01 tomorrow at 10:00
- **Then** the review shows that the action is a reservation and that the member is Maya
- **And** the review shows the name "Thermal camera" and the ID CAM-01
- **And** the review shows tomorrow on the demo clock, 10:00 to 11:00 and the lab time zone

Verification: DETERMINISTIC

### AC-007-04 Open the review for the selected member

- **Given** Leo is the selected member
- **When** the application handles a request to reserve CAM-01 tomorrow at 10:00
- **Then** the review shows Leo as the member

Verification: DETERMINISTIC

### AC-007-05 Check only the requested instrument and hour

- **Given** B101 occupies OSC-01 from 14:00 to 15:00
- **And** Maya also has B102 for CAM-01 from 15:00 to 16:00
- **When** the application handles separate requests from Maya to reserve OSC-01 tomorrow at 13:00 and at 15:00
- **Then** each request opens a reservation review

Verification: DETERMINISTIC

### AC-007-06 Say that the slot is not booked yet

- **Given** CAM-01 has no active booking at 10:00
- **When** the application opens a review to reserve CAM-01 tomorrow at 10:00
- **Then** the review says that the slot is not booked yet
- **And** the review offers Back and Confirm
- **And** the review says that other members can still book the slot

Verification: DETERMINISTIC

### AC-007-07 Save nothing when the review opens

- **Given** the schedule contains B101, B102 and B201 as active bookings
- **When** the application opens a review to reserve CAM-01 tomorrow at 10:00
- **Then** B101, B102 and B201 stay active with the same data
- **And** the schedule contains no new booking

Verification: DETERMINISTIC

### AC-007-08 Keep the slot free during the review

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **When** the application handles an availability check from Leo for that slot
- **Then** the answer says that the slot is free

Verification: DETERMINISTIC

### AC-007-09 Let another member book the slot during the review

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **And** Leo has an open review to reserve the same slot
- **When** Leo selects Confirm before Maya
- **Then** the schedule contains an active booking of Leo for that slot

Verification: DETERMINISTIC

## Failure and exception scenarios

- The slot is occupied, or the request does not obey the slot rules: US-008.
- The instrument or the time is missing: US-016.
- Another member books the slot before the member selects Confirm: US-010.
- The LLM is not available, or its response is not valid: US-019.
- The application cannot read the schedule: US-008.

## Exclusions

- The result of Confirm (US-009) and of Back (US-011).
- The end of a review by a new message (US-017), a member switch (US-021) or a Reset (US-022).
- The review of a cancellation (US-012).
- A hold on the slot. The review does not expire (SRC-03 §3).
- Two sessions in the interface at the same time. AC-007-08 and AC-007-09 check the booking rule only.

## Open questions

No open question changes a criterion of this story.
