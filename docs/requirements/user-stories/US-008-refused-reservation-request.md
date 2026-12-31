---
id: US-008
title: Learn why a reservation request cannot continue
epic: EPIC-03
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-029, SR-030, SR-031, SR-039, SR-073, SR-076]
acceptance_cases: [U12]
business_rules: [BR-01, BR-03, BR-04, BR-07, BR-18, BR-22, BR-34, BR-37, BR-46]
nfrs: [NFR-03, NFR-06, NFR-09, NFR-10, NFR-11]
constraints: [ARC-03]
entities: [Member, Instrument, Booking]
transitions: []
screens: [10-occupied, 11-refusals, 11b-slot-rules, 14-read-failure]
journeys: [UJ-05]
ai_capabilities: [AI-01, AI-02]
depends_on:
  - {id: US-007, reason: "A refusal is the other result of the checks before a reservation review"}
open_questions: []
acceptance_criteria:
  - {id: AC-008-01, title: "Interpret a request outside the slot rules without a correction", verification: [PROBABILISTIC], covers: [NFR-11, U12]}
  - {id: AC-008-02, title: "Refuse a start that is not on the hour", verification: [DETERMINISTIC], covers: [SR-029, BR-04, U12]}
  - {id: AC-008-03, title: "Refuse a start before 08:00 or after 17:00", verification: [DETERMINISTIC], covers: [SR-029, BR-04]}
  - {id: AC-008-04, title: "Accept the first and the last start of the day", verification: [DETERMINISTIC], covers: [SR-029, BR-04]}
  - {id: AC-008-05, title: "Refuse another day", verification: [DETERMINISTIC], covers: [SR-030, BR-03]}
  - {id: AC-008-06, title: "Refuse two hours for the oscilloscope", verification: [DETERMINISTIC], covers: [SR-030, BR-18]}
  - {id: AC-008-07, title: "Refuse a slot that another member booked", verification: [DETERMINISTIC], covers: [SR-031, SR-039, BR-01, BR-07, NFR-03, SR-076]}
  - {id: AC-008-08, title: "Refuse a slot that the member already booked", verification: [DETERMINISTIC], covers: [SR-031, SR-073, BR-01, SR-039]}
  - {id: AC-008-09, title: "Check the schedule at the time of the request", verification: [DETERMINISTIC], covers: [SR-031, SR-039]}
  - {id: AC-008-10, title: "Keep the schedule unchanged", verification: [DETERMINISTIC], covers: [BR-22]}
  - {id: AC-008-11, title: "Give each reason when a request breaks two slot rules", verification: [DETERMINISTIC], covers: [BR-37]}
  - {id: AC-008-12, title: "Say that the schedule cannot be read", verification: [DETERMINISTIC], covers: [BR-34]}
  - {id: AC-008-13, title: "Give the reason for the slot rule before a question for the time", verification: [DETERMINISTIC], covers: [SR-030, BR-46]}
  - {id: AC-008-14, title: "Give the reason for the slot rule before a question for the instrument", verification: [DETERMINISTIC], covers: [SR-029, BR-04, BR-46]}
---

# US-008 Learn why a reservation request cannot continue

## User story

As a lab member, I want to know why a reservation request cannot continue, so that I can request a different slot.

## Value

The member learns the reason before a review opens. The answer does not reveal who booked an occupied slot.

## Preconditions

- The member selector shows a member.
- The request gives an instrument and a start time, or a clear reference to the context gives them (US-015, US-016). For a request that breaks a slot rule, one of them can be missing.

## Trigger

The member asks to reserve a slot that is outside the slot rules or that has an active booking.

## Expected behavior

1. The LLM proposes the reservation with the values that the member requested.
2. The application checks the slot rules and the schedule.
3. For a request outside the slot rules, the answer says that nothing is booked and gives the reason.
4. For a slot with an active booking, the answer starts with the state "occupied".
5. No review opens.

## Postconditions

- The reason is in the conversation.
- The schedule is the same as before the request.
- The member can send a request for a different slot.

## Acceptance criteria

The criteria use the starting schedule in `business-rules.md`, unless a criterion gives other data. Maya is the selected member.

### AC-008-01 Interpret a request outside the slot rules without a correction

- **Given** the conversation has no earlier request
- **And** Maya wants the oscilloscope at one of these times:
  - tomorrow at 10:30
  - tomorrow at 6 pm
  - the day after tomorrow at 9 am
  - tomorrow at 10 am for two hours
- **When** Maya sends the reservation request
- **Then** the LLM proposes a reservation of OSC-01 with the requested date, start time and duration
- **And** the LLM does not replace a requested value with a value that obeys the slot rules

Verification: PROBABILISTIC

### AC-008-02 Refuse a start that is not on the hour

- **Given** OSC-01 has no active booking at 10:00 or at 11:00
- **When** the application handles a request to reserve OSC-01 tomorrow at 10:30 for one hour
- **Then** the answer says that nothing is booked
- **And** the answer explains that slots start on the hour, from 08:00 to 17:00
- **And** no review opens

Verification: DETERMINISTIC

### AC-008-03 Refuse a start before 08:00 or after 17:00

- **Given** OSC-01 has no active booking at 08:00 or at 17:00
- **When** the application handles separate requests to reserve OSC-01 tomorrow at 07:00 and at 18:00
- **Then** each answer says that nothing is booked
- **And** the answer for 07:00 says that the first slot starts at 08:00
- **And** the answer for 18:00 says that the last slot starts at 17:00
- **And** no review opens

Verification: DETERMINISTIC

### AC-008-04 Accept the first and the last start of the day

- **Given** OSC-01 has no active booking at 08:00 or at 17:00
- **When** the application handles separate requests to reserve OSC-01 tomorrow at 08:00 and at 17:00
- **Then** the first request opens a review for 08:00 to 09:00
- **And** the second request opens a review for 17:00 to 18:00

Verification: DETERMINISTIC

### AC-008-05 Refuse another day

- **Given** the demo clock sets the date of tomorrow
- **When** the application handles separate requests to reserve OSC-01 at 09:00 today and at 09:00 the day after tomorrow
- **Then** each answer says that nothing is booked
- **And** each answer explains that only one-hour slots for tomorrow are available
- **And** no review opens

Verification: DETERMINISTIC

### AC-008-06 Refuse two hours for the oscilloscope

- **Given** OSC-01 has no active booking from 10:00 to 12:00
- **When** the application handles a request to reserve OSC-01 tomorrow from 10:00 to 12:00
- **Then** the answer says that nothing is booked
- **And** the answer explains that only one-hour slots for tomorrow are available
- **And** no review opens

Verification: DETERMINISTIC

### AC-008-07 Refuse a slot that another member booked

- **Given** Leo has the active booking B201 for LOG-01 at 16:00
- **When** the application handles a request from Maya to reserve LOG-01 tomorrow at 16:00
- **Then** the answer starts with the state "occupied" and asks for another time
- **And** the answer shows the name "Logic analyzer", the ID LOG-01, tomorrow on the demo clock, 16:00 to 17:00 and the lab time zone
- **And** the answer does not contain the name Leo, the ID B201 or other data about Leo
- **And** no review opens

Verification: DETERMINISTIC

### AC-008-08 Refuse a slot that the member already booked

- **Given** Maya has the active booking B102 for CAM-01 at 15:00
- **When** the application handles a request from Maya to reserve CAM-01 tomorrow at 15:00
- **Then** the answer starts with the state "occupied"
- **And** no review opens
- **And** the application asks for another time

Verification: DETERMINISTIC

### AC-008-09 Check the schedule at the time of the request

- **Given** the application answered Maya that LOG-01 is free tomorrow at 10:00
- **And** the schedule then received an active booking of Leo for that slot
- **When** the application handles a request from Maya to reserve LOG-01 tomorrow at 10:00
- **Then** the answer starts with the state "occupied"
- **And** no review opens
- **And** the application asks for another time

Verification: DETERMINISTIC

### AC-008-10 Keep the schedule unchanged

- **Given** the schedule contains B101, B102 and B201 as active bookings
- **When** the application refuses a reservation request for a reason in AC-008-02, AC-008-03 or AC-008-05 to AC-008-08
- **Then** B101, B102 and B201 stay active with the same data
- **And** the schedule contains no new booking

Verification: DETERMINISTIC

### AC-008-11 Give each reason when a request breaks two slot rules

- **Given** OSC-01 has no active booking on the booking day at 10:00 or at 11:00
- **When** the application handles a request to reserve OSC-01 the day after tomorrow at 10:30
- **Then** the answer says that nothing is booked
- **And** the answer explains that slots start on the hour, from 08:00 to 17:00
- **And** the answer explains that only one-hour slots for tomorrow are available
- **And** no review opens

Verification: DETERMINISTIC

### AC-008-12 Say that the schedule cannot be read

- **Given** the application cannot read the schedule
- **When** the application handles a request from Maya to reserve LOG-01 tomorrow at 10:00
- **Then** the application says that it cannot read the schedule
- **And** no review opens
- **And** the application offers Retry

Verification: DETERMINISTIC

### AC-008-13 Give the reason for the slot rule before a question for the time

- **Given** the session context contains no slot
- **When** the application handles a request to reserve OSC-01 for two hours, with the time named as missing
- **Then** the answer says that nothing is booked
- **And** the answer explains that only one-hour slots for tomorrow are available
- **And** the application does not ask for the time
- **And** no review opens

Verification: DETERMINISTIC

### AC-008-14 Give the reason for the slot rule before a question for the instrument

- **Given** the session context contains no instrument
- **When** the application handles a request to reserve a slot tomorrow at 10:30, with the instrument named as missing
- **Then** the answer says that nothing is booked
- **And** the answer gives the slot rule
- **And** the application does not ask for the instrument
- **And** no review opens

Verification: DETERMINISTIC

## Failure and exception scenarios

- The slot becomes occupied after the review opens: US-010.
- The instrument or the time is missing: US-016.
- A review is open when the member sends the refused request: US-017.
- The LLM is not available, or its response is not valid: US-019.
- The request names an unknown instrument: US-020.

## Exclusions

- The content of a review that opens (US-007).
- An availability question for an occupied slot (US-004).
- A rule question about the oscilloscope limit in P2 (US-001).
- The own booking ID in the answer of AC-008-08. No source requires it for a reservation request.

## Open questions

No open question changes a criterion of this story.
