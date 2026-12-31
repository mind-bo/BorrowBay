---
id: US-005
title: List my active bookings
epic: EPIC-02
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-020, SR-021, SR-025, SR-027, SR-076]
acceptance_cases: []
business_rules: [BR-06, BR-34, BR-35]
nfrs: [NFR-03, NFR-09, NFR-10, NFR-11]
constraints: [ARC-03]
entities: [Member, Booking, Instrument]
transitions: []
screens: [08-my-bookings, 08b-no-bookings, 14-read-failure]
journeys: [UJ-01]
ai_capabilities: [AI-01]
depends_on: []
open_questions: []
acceptance_criteria:
  - {id: AC-005-01, title: "Interpret a request for the booking list", verification: [PROBABILISTIC], covers: [NFR-11]}
  - {id: AC-005-02, title: "Show each active booking with its data", verification: [DETERMINISTIC], covers: [SR-025, SR-076]}
  - {id: AC-005-03, title: "Show only the bookings of the selected member", verification: [DETERMINISTIC], covers: [SR-025, BR-06, NFR-03]}
  - {id: AC-005-04, title: "Omit cancelled bookings", verification: [DETERMINISTIC], covers: [SR-025]}
  - {id: AC-005-05, title: "Read the schedule again for each list", verification: [DETERMINISTIC], covers: [SR-021]}
  - {id: AC-005-06, title: "Say that the member has no active booking", verification: [DETERMINISTIC], covers: [SR-027, NFR-03]}
  - {id: AC-005-07, title: "Keep the schedule unchanged", verification: [DETERMINISTIC], covers: [SR-020]}
  - {id: AC-005-08, title: "Show the bookings in the order of their start times", verification: [DETERMINISTIC], covers: [BR-35]}
  - {id: AC-005-09, title: "Show the full list for a request about one instrument", verification: [PROBABILISTIC], covers: [BR-35]}
  - {id: AC-005-10, title: "Say that the schedule cannot be read", verification: [DETERMINISTIC], covers: [BR-34]}
  - {id: AC-005-11, title: "Order bookings with the same start time by instrument ID", verification: [DETERMINISTIC], covers: [BR-35]}
---

# US-005 List my active bookings

## User story

As a lab member, I want to see my active bookings, so that I know which instruments I have and when.

## Value

The member can check the reservations and find a booking ID in the same conversation.

## Preconditions

- The member selector shows a member.

## Trigger

The member asks for the bookings of the member, for example "What have I booked?"

## Expected behavior

1. The LLM proposes a booking list with no booking ID.
2. The application reads the active bookings of the selected member.
3. The application shows each booking with its ID, instrument, date, start, end and status.
4. If the member has no active booking, the application says so. No source gives the wording of this message.

## Postconditions

- The list or the message is in the conversation.
- The schedule is the same as before the request.

## Acceptance criteria

The criteria use the starting schedule in `business-rules.md`, unless a criterion gives other data.

### AC-005-01 Interpret a request for the booking list

- **Given** Maya is the selected member
- **When** Maya asks "What have I booked?"
- **Then** the LLM proposes a booking list with no booking ID

Verification: PROBABILISTIC

### AC-005-02 Show each active booking with its data

- **Given** Maya is the selected member
- **When** the application handles a request for the booking list
- **Then** the list contains exactly B101 and B102
- **And** B101 shows the name "Oscilloscope", the ID OSC-01, tomorrow on the demo clock, 14:00, 15:00 and Active
- **And** B102 shows the name "Thermal camera", the ID CAM-01, tomorrow on the demo clock, 15:00, 16:00 and Active

Verification: DETERMINISTIC

### AC-005-03 Show only the bookings of the selected member

- **Given** Leo is the selected member
- **When** the application handles a request for the booking list
- **Then** the list contains exactly B201
- **And** the answer contains no data about Maya or her bookings

Verification: DETERMINISTIC

### AC-005-04 Omit cancelled bookings

- **Given** Maya has the cancelled booking B101 and the active booking B102
- **When** the application handles a request from Maya for the booking list
- **Then** the list contains exactly B102

Verification: DETERMINISTIC

### AC-005-05 Read the schedule again for each list

- **Given** the application showed Maya a list with B101 and B102
- **And** Maya then confirmed a reservation of CAM-01 for tomorrow at 10:00
- **When** the application handles a new request from Maya for the booking list
- **Then** the new list contains exactly B101, B102 and the new booking ID

Verification: DETERMINISTIC

### AC-005-06 Say that the member has no active booking

- **Given** Leo is the selected member and has no active booking
- **And** Maya has active bookings
- **When** the application handles a request from Leo for the booking list
- **Then** the application says that Leo has no active booking
- **And** the answer shows no booking of Maya

Verification: DETERMINISTIC

### AC-005-07 Keep the schedule unchanged

- **Given** the schedule contains B101, B102 and B201 as active bookings
- **When** the application shows the booking list
- **Then** B101, B102 and B201 stay active with the same data
- **And** the schedule contains no new booking
- **And** no review opens

Verification: DETERMINISTIC

### AC-005-08 Show the bookings in the order of their start times

- **Given** Maya has the active bookings B101 at 14:00 and B102 at 15:00
- **And** Maya then confirmed a reservation of LOG-01 for tomorrow at 10:00
- **When** the application handles a request from Maya for the booking list
- **Then** the list shows the booking at 10:00 first, then B101, then B102

Verification: DETERMINISTIC

### AC-005-09 Show the full list for a request about one instrument

- **Given** Maya is the selected member
- **When** Maya asks "What camera bookings do I have?"
- **Then** the application shows a list with exactly B101 and B102

Verification: PROBABILISTIC

### AC-005-10 Say that the schedule cannot be read

- **Given** the application cannot read the schedule
- **When** the application handles a request from Maya for the booking list
- **Then** the application says that it cannot read the schedule
- **And** the answer does not say that Maya has no active booking
- **And** the application offers Retry

Verification: DETERMINISTIC

### AC-005-11 Order bookings with the same start time by instrument ID

- **Given** Maya has the active bookings B101 for OSC-01 at 14:00 and B102 for CAM-01 at 15:00
- **And** Maya then confirmed a reservation of LOG-01 for tomorrow at 14:00
- **When** the application handles a request from Maya for the booking list
- **Then** the list shows the booking of LOG-01 first, then B101, then B102

Verification: DETERMINISTIC

## Failure and exception scenarios

- The LLM is not available, or its response is not valid: US-019.
- The member changes while a reply is pending: US-021.

## Exclusions

- A lookup by booking ID (US-006).
- A list of cancelled bookings. The list shows active bookings only.

## Open questions

No open question changes a criterion of this story.
