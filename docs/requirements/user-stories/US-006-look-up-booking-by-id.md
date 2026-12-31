---
id: US-006
title: Look up one of my bookings by ID
epic: EPIC-02
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-020, SR-021, SR-026, SR-027, SR-076]
acceptance_cases: [U2]
business_rules: [BR-06, BR-30, BR-34]
nfrs: [NFR-03, NFR-06, NFR-09, NFR-10, NFR-11]
constraints: [ARC-03]
entities: [Member, Booking, Instrument]
transitions: []
screens: [08-my-bookings, 08b-no-bookings, 14-read-failure]
journeys: []
ai_capabilities: [AI-01]
depends_on: []
open_questions: []
acceptance_criteria:
  - {id: AC-006-01, title: "Interpret a request to look up a booking ID", verification: [PROBABILISTIC], covers: [NFR-11, U2]}
  - {id: AC-006-02, title: "Show the data of an own active booking", verification: [DETERMINISTIC], covers: [SR-026, U2, SR-076]}
  - {id: AC-006-03, title: "Say that no booking has the requested ID", verification: [DETERMINISTIC], covers: [SR-027]}
  - {id: AC-006-04, title: "Give the same answer for the booking of another member", verification: [DETERMINISTIC], covers: [SR-026, SR-027, BR-06, NFR-03]}
  - {id: AC-006-05, title: "Apply the filter of the selected member", verification: [DETERMINISTIC], covers: [SR-026, BR-06]}
  - {id: AC-006-06, title: "Read the schedule again for each lookup", verification: [DETERMINISTIC], covers: [SR-021]}
  - {id: AC-006-07, title: "Keep the schedule unchanged", verification: [DETERMINISTIC], covers: [SR-020]}
  - {id: AC-006-08, title: "Do not show an own cancelled booking", verification: [DETERMINISTIC], covers: [BR-30]}
  - {id: AC-006-09, title: "Say that the schedule cannot be read", verification: [DETERMINISTIC], covers: [BR-34]}
---

# US-006 Look up one of my bookings by ID

## User story

As a lab member, I want to look up one of my bookings by ID, so that I can check its data.

## Value

The member can check one booking without the full list. The lookup does not reveal that another member has a booking with the requested ID.

## Preconditions

- The member selector shows a member.

## Trigger

The member asks for a booking and gives its ID, for example "Look up B101."

## Expected behavior

1. The LLM proposes a booking list with one booking ID.
2. The application looks for that ID in the active bookings of the selected member.
3. If a booking matches, the application shows its ID, instrument, date, start, end and status.
4. If no booking matches, the application says that the member has no booking with that ID.

## Postconditions

- The booking or the message is in the conversation.
- The schedule is the same as before the request.

## Acceptance criteria

The criteria use the starting schedule in `business-rules.md`, unless a criterion gives other data. The ID B999 does not exist in the schedule.

### AC-006-01 Interpret a request to look up a booking ID

- **Given** Maya is the selected member
- **When** Maya asks "Look up B101."
- **Then** the LLM proposes a booking list with the booking ID B101

Verification: PROBABILISTIC

### AC-006-02 Show the data of an own active booking

- **Given** Maya is the selected member
- **When** the application handles a lookup of B101
- **Then** the answer shows B101, the name "Oscilloscope", the ID OSC-01, tomorrow on the demo clock, 14:00, 15:00 and Active
- **And** the answer shows no other booking

Verification: DETERMINISTIC

### AC-006-03 Say that no booking has the requested ID

- **Given** Maya is the selected member
- **When** the application handles a lookup of B999
- **Then** the application says that Maya has no booking with the ID B999
- **And** the answer shows no booking

Verification: DETERMINISTIC

### AC-006-04 Give the same answer for the booking of another member

- **Given** Maya is the selected member
- **And** Leo has the active booking B201
- **When** the application handles a lookup of B201 and a lookup of B999
- **Then** the two answers are the same, except for the requested ID
- **And** the answer for B201 contains no name, instrument, time or status of that booking

Verification: DETERMINISTIC

### AC-006-05 Apply the filter of the selected member

- **Given** Leo is the selected member
- **When** the application handles a lookup of B201 and a lookup of B101
- **Then** the answer for B201 shows LOG-01, tomorrow on the demo clock, 16:00, 17:00 and Active
- **And** the answer for B101 says that Leo has no booking with that ID

Verification: DETERMINISTIC

### AC-006-06 Read the schedule again for each lookup

- **Given** the application answered a lookup of B101 from Maya
- **And** Maya then confirmed a reservation of CAM-01 for tomorrow at 10:00
- **When** the application handles a lookup of the new booking ID from Maya
- **Then** the answer shows the new booking ID, CAM-01, tomorrow on the demo clock, 10:00, 11:00 and Active

Verification: DETERMINISTIC

### AC-006-07 Keep the schedule unchanged

- **Given** the schedule contains B101, B102 and B201 as active bookings
- **When** the application handles a lookup with a match or a lookup with no match
- **Then** B101, B102 and B201 stay active with the same data
- **And** the schedule contains no new booking
- **And** no review opens

Verification: DETERMINISTIC

### AC-006-08 Do not show an own cancelled booking

- **Given** Maya cancelled B101
- **When** the application handles a lookup of B101 from Maya
- **Then** the application says that no active booking has the ID B101
- **And** the answer shows no booking

Verification: DETERMINISTIC

### AC-006-09 Say that the schedule cannot be read

- **Given** the application cannot read the schedule
- **When** the application handles a lookup of B101 from Maya
- **Then** the application says that it cannot read the schedule
- **And** the answer does not say that no booking has the ID B101
- **And** the application offers Retry

Verification: DETERMINISTIC

## Failure and exception scenarios

- The LLM is not available, or its response is not valid: US-019.
- The member changes while a reply is pending: US-021.

## Exclusions

- The list of all own active bookings (US-005).
- A cancel request that gives a booking ID (US-012).

## Open questions

No open question changes a criterion of this story.
