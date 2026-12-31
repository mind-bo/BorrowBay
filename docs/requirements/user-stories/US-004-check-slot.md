---
id: US-004
title: Check if a slot is free
epic: EPIC-02
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-005, SR-020, SR-021, SR-022, SR-023, SR-024, SR-076]
acceptance_cases: [U6]
business_rules: [BR-04, BR-05, BR-07, BR-23, BR-26, BR-27, BR-34, BR-46]
nfrs: [NFR-03, NFR-06, NFR-09, NFR-10, NFR-11]
constraints: [ARC-03, ARC-06]
entities: [Member, Instrument, Booking]
transitions: []
screens: [01-reservation-review, 06-availability, 11b-slot-rules, 14-read-failure]
journeys: [UJ-01, UJ-03]
ai_capabilities: [AI-01, AI-02]
depends_on: []
open_questions: []
acceptance_criteria:
  - {id: AC-004-01, title: "Interpret an availability question by name or ID", verification: [PROBABILISTIC], covers: [SR-005, NFR-11]}
  - {id: AC-004-02, title: "Show a free slot", verification: [DETERMINISTIC], covers: [SR-022, BR-05, SR-076]}
  - {id: AC-004-03, title: "Show a slot of another member as occupied only", verification: [DETERMINISTIC], covers: [SR-022, SR-023, BR-07, NFR-03, U6]}
  - {id: AC-004-04, title: "Show the booking ID of an own booking", verification: [DETERMINISTIC], covers: [SR-022, SR-024]}
  - {id: AC-004-05, title: "Check the first and the last slot of the day", verification: [DETERMINISTIC], covers: [SR-022, BR-04]}
  - {id: AC-004-06, title: "Compare the instrument and the start time", verification: [DETERMINISTIC], covers: [BR-05]}
  - {id: AC-004-07, title: "Check the schedule again for a repeated question", verification: [DETERMINISTIC], covers: [SR-021, BR-05]}
  - {id: AC-004-08, title: "Keep the schedule unchanged", verification: [DETERMINISTIC], covers: [SR-020]}
  - {id: AC-004-09, title: "Give the slot rule for a slot outside the slot rules", verification: [DETERMINISTIC], covers: [SR-022, BR-26]}
  - {id: AC-004-10, title: "Do not list all free hours", verification: [PROBABILISTIC], covers: [BR-27]}
  - {id: AC-004-11, title: "Say that the schedule cannot be read", verification: [DETERMINISTIC], covers: [BR-34]}
  - {id: AC-004-12, title: "Interpret an availability question for an occupied slot", verification: [PROBABILISTIC], covers: [NFR-11, U6]}
  - {id: AC-004-13, title: "Give the slot rule before a question for the time", verification: [DETERMINISTIC], covers: [BR-26, BR-46]}
  - {id: AC-004-14, title: "Handle the same message again after a read failure", verification: [DETERMINISTIC], covers: [BR-34]}
---

# US-004 Check if a slot is free

## User story

As a lab member, I want to know if an instrument is free at a given hour, so that I can select a time for my work.

## Value

The member learns the current state of a slot before a reservation request. The answer does not reveal who booked an occupied slot.

## Preconditions

- The member selector shows a member.
- The request gives an instrument and a start time, or a clear reference to the context gives them (US-015, US-016).

## Trigger

The member asks if an instrument is free at a start time.

## Expected behavior

1. The LLM proposes an availability check for one instrument and one slot.
2. The application checks the values and reads the schedule at that time.
3. The answer starts with the state: free, occupied, or occupied by the member's own booking with its ID.
4. The answer shows the instrument name and ID, the date, the time range and the lab time zone.

A request without a date or a duration uses the defaults in BR-23 (US-016).

## Postconditions

- The answer is in the conversation.
- The schedule is the same as before the question. The answer does not hold the slot.

## Acceptance criteria

The criteria use the starting schedule in `business-rules.md`, unless a criterion gives other data. Maya is the selected member.

### AC-004-01 Interpret an availability question by name or ID

- **Given** the conversation has no earlier request
- **When** Maya asks "Is the logic analyzer free tomorrow at 10 am?" or "Is LOG-01 free tomorrow at 10 am?"
- **Then** the LLM proposes an availability check for LOG-01
- **And** the proposed slot is tomorrow on the demo clock from 10:00 to 11:00

Verification: PROBABILISTIC

### AC-004-02 Show a free slot

- **Given** LOG-01 has no active booking at 10:00
- **When** the application handles an availability check for LOG-01 tomorrow at 10:00
- **Then** the answer starts with the state "free"
- **And** the answer shows the name "Logic analyzer" and the ID LOG-01
- **And** the answer shows tomorrow on the demo clock, 10:00 to 11:00 and the lab time zone

Verification: DETERMINISTIC

### AC-004-03 Show a slot of another member as occupied only

- **Given** Leo has the active booking B201 for LOG-01 at 16:00
- **When** the application handles an availability check from Maya for LOG-01 tomorrow at 16:00
- **Then** the answer starts with the state "occupied"
- **And** the answer shows the instrument, the date, 16:00 to 17:00 and the lab time zone
- **And** the answer does not contain the name Leo, the ID B201 or other data about Leo

Verification: DETERMINISTIC

### AC-004-04 Show the booking ID of an own booking

- **Given** Maya has the active booking B102 for CAM-01 at 15:00
- **When** the application handles an availability check from Maya for CAM-01 tomorrow at 15:00
- **Then** the answer starts with the state "occupied" and the ID B102 of her booking
- **And** the answer shows the instrument, the date, 15:00 to 16:00 and the lab time zone

Verification: DETERMINISTIC

### AC-004-05 Check the first and the last slot of the day

- **Given** OSC-01 has no active booking at 08:00 or at 17:00
- **When** the application handles an availability check for OSC-01 at each of these start times
- **Then** the first answer says that OSC-01 is free from 08:00 to 09:00
- **And** the second answer says that OSC-01 is free from 17:00 to 18:00

Verification: DETERMINISTIC

### AC-004-06 Compare the instrument and the start time

- **Given** B101 occupies OSC-01 from 14:00 to 15:00
- **And** B102 occupies CAM-01 from 15:00 to 16:00
- **When** the application handles availability checks for OSC-01 at 13:00, OSC-01 at 15:00 and CAM-01 at 14:00
- **Then** each answer says that the slot is free

Verification: DETERMINISTIC

### AC-004-07 Check the schedule again for a repeated question

- **Given** the application answered Maya that LOG-01 is free tomorrow at 10:00
- **And** the schedule then received an active booking of Leo for that slot
- **When** the application handles a new availability check from Maya for the same slot
- **Then** the new answer says that the slot is occupied

Verification: DETERMINISTIC

### AC-004-08 Keep the schedule unchanged

- **Given** the schedule contains B101, B102 and B201 as active bookings
- **When** the application answers an availability check for a free slot or an occupied slot
- **Then** B101, B102 and B201 stay active with the same data
- **And** the schedule contains no new booking
- **And** no review opens

Verification: DETERMINISTIC

### AC-004-09 Give the slot rule for a slot outside the slot rules

- **Given** OSC-01 has no active booking on the booking day at 10:00, 11:00 or 17:00
- **When** the application handles separate checks for OSC-01 at these times:
  - tomorrow at 10:30
  - tomorrow at 18:00
  - the day after tomorrow at 10:00
  - tomorrow from 10:00 to 12:00
- **Then** each answer says that slots are one hour, on the hour from 08:00 to 17:00, for tomorrow only
- **And** no answer says that OSC-01 is free

Verification: DETERMINISTIC

### AC-004-10 Do not list all free hours

- **Given** the conversation has no earlier request
- **When** Maya asks "When is the oscilloscope free tomorrow?"
- **Then** the application asks for the time
- **And** the application shows no list of free hours

Verification: PROBABILISTIC

### AC-004-11 Say that the schedule cannot be read

- **Given** the application cannot read the schedule
- **When** the application handles an availability check from Maya for LOG-01 tomorrow at 10:00
- **Then** the application says that it cannot read the schedule
- **And** the answer does not say that LOG-01 is free or occupied
- **And** the application offers Retry

Verification: DETERMINISTIC

### AC-004-12 Interpret an availability question for an occupied slot

- **Given** the conversation has no earlier request
- **When** Maya asks "Is LOG-01 free tomorrow at 4 pm?"
- **Then** the LLM proposes an availability check for LOG-01
- **And** the proposed slot is tomorrow on the demo clock from 16:00 to 17:00

Verification: PROBABILISTIC

### AC-004-13 Give the slot rule before a question for the time

- **Given** the session context contains no slot
- **When** the application handles an availability request for OSC-01 the day after tomorrow, with the time named as missing
- **Then** the answer gives the slot rule and does not say that OSC-01 is free
- **And** the application does not ask for the time

Verification: DETERMINISTIC

### AC-004-14 Handle the same message again after a read failure

- **Given** a message of Maya ended with the statement that the application cannot read the schedule
- **And** the application can read the schedule again
- **When** Maya selects Retry
- **Then** the application handles the same message again, and Maya does not type it
- **And** the conversation shows the message one time only

Verification: DETERMINISTIC

## Failure and exception scenarios

- The instrument or the time is missing: US-016.
- The LLM is not available, or its response is not valid: US-019.
- A slot becomes free after a cancellation: US-013.
- The question names an unknown instrument: US-020.
- AC-004-14 applies to Retry after a read failure for each type of request (US-005, US-006, US-008, US-012).

## Exclusions

- A reservation of the slot (US-007) and the refusals of a reservation request (US-008).
- A calendar or a slot picker.

## Open questions

No open question changes a criterion of this story.
