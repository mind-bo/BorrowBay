---
id: US-016
title: Supply a missing instrument or time
epic: EPIC-05
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-004]
acceptance_cases: []
business_rules: [BR-23, BR-39, BR-46]
nfrs: [NFR-06, NFR-09, NFR-10, NFR-11]
constraints: [ARC-03]
entities: [Member, Instrument, Session]
transitions: []
screens: [06-availability, 06b-missing-details]
journeys: [UJ-03]
ai_capabilities: [AI-01, AI-02, AI-03]
depends_on:
  - {id: US-004, reason: "The answer to a question can complete an availability check"}
  - {id: US-007, reason: "The answer to a question can complete a reservation request"}
open_questions: []
acceptance_criteria:
  - {id: AC-016-01, title: "Name a missing time", verification: [PROBABILISTIC], covers: [SR-004, BR-23, NFR-11]}
  - {id: AC-016-02, title: "Name a missing instrument", verification: [PROBABILISTIC], covers: [SR-004, BR-23, NFR-11]}
  - {id: AC-016-03, title: "Do not guess an instrument from an unclear reference", verification: [PROBABILISTIC], covers: [SR-004, BR-23, NFR-11]}
  - {id: AC-016-04, title: "Do not name the date or the duration as missing", verification: [PROBABILISTIC], covers: [BR-23, NFR-11]}
  - {id: AC-016-05, title: "Use tomorrow and one hour for an availability check", verification: [DETERMINISTIC], covers: [BR-23]}
  - {id: AC-016-06, title: "Use tomorrow and one hour for a reservation request", verification: [DETERMINISTIC], covers: [BR-23]}
  - {id: AC-016-07, title: "Ask for a missing time before a lookup", verification: [DETERMINISTIC], covers: [SR-004, BR-23]}
  - {id: AC-016-08, title: "Ask for a missing instrument before a lookup", verification: [DETERMINISTIC], covers: [SR-004, BR-23, BR-39]}
  - {id: AC-016-09, title: "Ask one question for a missing instrument and time", verification: [DETERMINISTIC], covers: [SR-004, BR-39]}
  - {id: AC-016-10, title: "Interpret the answer as a part of the same request", verification: [PROBABILISTIC], covers: [SR-004, NFR-11]}
  - {id: AC-016-11, title: "Complete the same request after the answer", verification: [DETERMINISTIC], covers: [SR-004]}
  - {id: AC-016-12, title: "Ask for the time when the context has an earlier time", verification: [DETERMINISTIC], covers: [SR-004, BR-23]}
  - {id: AC-016-13, title: "Ask for the instrument when the context has an earlier instrument", verification: [DETERMINISTIC], covers: [SR-004, BR-23, BR-39]}
---

# US-016 Supply a missing instrument or time

## User story

As a lab member, I want the application to ask for a missing instrument or time, so that I do not repeat the full request.

## Value

The member can write a short request. The application asks only for a detail that it needs, and it does not guess.

## Preconditions

- The member selector shows a member.

## Trigger

The member sends an availability or reservation request that does not give each detail. An example is "Is the oscilloscope free tomorrow?"

## Expected behavior

1. The LLM proposes an operation, or it names the missing details.
2. If the request gives no date or no duration, the application uses tomorrow and one hour. It does not ask.
3. If the instrument or the time is missing, the application uses the context only if the reference is clear (US-015). If the reference is not clear, the application asks for that detail. It asks also when the context has an old value. A question for the instrument gives the list of all instruments (BR-39).
4. The application does not read the schedule and does not open a review before it has the instrument and the time.
5. The answer of the member continues the same request. The member does not repeat the other details. The question waits for the next message only (BR-23).

A cancel request does not use these defaults or these questions. US-012 gives its behavior.

## Postconditions

- After a question, no review is open and the schedule is the same as before the request.
- After the answer, the application handles the request as an availability check (US-004) or a reservation request (US-007, US-008).

## Acceptance criteria

The criteria use the starting schedule in `business-rules.md`, unless a criterion gives other data. Maya is the selected member.

### AC-016-01 Name a missing time

- **Given** the conversation has no earlier request
- **When** Maya asks "Is the oscilloscope free tomorrow?" or "Reserve the oscilloscope."
- **Then** the LLM names the time as a missing detail
- **And** the LLM does not name the instrument as a missing detail

Verification: PROBABILISTIC

### AC-016-02 Name a missing instrument

- **Given** the conversation has no earlier request
- **When** Maya asks "Is it free tomorrow at 10 am?" or "Reserve a slot at 10 am."
- **Then** the LLM names the instrument as a missing detail
- **And** the LLM does not name the time as a missing detail

Verification: PROBABILISTIC

### AC-016-03 Do not guess an instrument from an unclear reference

- **Given** the last request of Maya was an availability check for CAM-01 tomorrow at 10:00
- **When** Maya asks "Reserve a different instrument at 10 am."
- **Then** the LLM names the instrument as a missing detail
- **And** the LLM does not propose a reservation

Verification: PROBABILISTIC

### AC-016-04 Do not name the date or the duration as missing

- **Given** the conversation has no earlier request
- **When** Maya asks "Is the logic analyzer free at 10 am?" or "Reserve the logic analyzer at 10 am."
- **Then** the LLM proposes an availability check for the first message
- **And** the LLM proposes a reservation for the second message
- **And** each proposal is for LOG-01 at 10:00
- **And** the LLM does not name the date or the duration as a missing detail

Verification: PROBABILISTIC

### AC-016-05 Use tomorrow and one hour for an availability check

- **Given** LOG-01 has no active booking at 10:00
- **When** the application handles an availability check for LOG-01 at 10:00, without a date and a duration
- **Then** the answer shows tomorrow on the demo clock and 10:00 to 11:00
- **And** the application does not ask for the date or the duration

Verification: DETERMINISTIC

### AC-016-06 Use tomorrow and one hour for a reservation request

- **Given** LOG-01 has no active booking at 10:00
- **When** the application handles a reservation request for LOG-01 at 10:00, without a date and a duration
- **Then** a reservation review for LOG-01 opens
- **And** the review shows tomorrow on the demo clock and 10:00 to 11:00
- **And** the application does not ask for the date or the duration

Verification: DETERMINISTIC

### AC-016-07 Ask for a missing time before a lookup

- **Given** the session context contains no slot
- **When** the application handles an availability or reservation request for OSC-01 with the time named as missing
- **Then** the application asks for the time
- **And** the application does not ask for the instrument, the date or the duration
- **And** the conversation shows no availability answer for OSC-01
- **And** no review opens

Verification: DETERMINISTIC

### AC-016-08 Ask for a missing instrument before a lookup

- **Given** the session context contains no instrument
- **When** the application handles an availability or reservation request for 10:00 with the instrument named as missing
- **Then** the application asks for the instrument
- **And** the question gives the list of the 12 instruments, each with its name and its ID
- **And** the application does not ask for the time, the date or the duration
- **And** the conversation shows no availability answer
- **And** no review opens

Verification: DETERMINISTIC

### AC-016-09 Ask one question for a missing instrument and time

- **Given** the session context contains no instrument and no slot
- **When** the application handles a reservation request with the instrument and the time named as missing
- **Then** the application asks one question for the instrument and the time
- **And** the question gives the list of the 12 instruments, each with its name and its ID
- **And** the application does not ask for the date or the duration
- **And** no review opens

Verification: DETERMINISTIC

### AC-016-10 Interpret the answer as a part of the same request

- **Given** Maya asked "Is the oscilloscope free tomorrow?" or "Reserve the oscilloscope."
- **And** the application asked for the time
- **When** Maya answers "10 am"
- **Then** the LLM proposes an availability check after the first request
- **And** the LLM proposes a reservation after the second request
- **And** each proposal is for OSC-01 at 10:00

Verification: PROBABILISTIC

### AC-016-11 Complete the same request after the answer

- **Given** Maya asked to reserve OSC-01, and the application asked for the time
- **And** OSC-01 has no active booking at 10:00
- **When** the application handles the reservation that the LLM proposes for the answer "10 am"
- **Then** a reservation review for OSC-01 tomorrow from 10:00 to 11:00 opens
- **And** the application does not ask for the instrument again

Verification: DETERMINISTIC

### AC-016-12 Ask for the time when the context has an earlier time

- **Given** the session context contains CAM-01, tomorrow on the demo clock and 15:00 to 16:00
- **When** the application handles an availability or reservation request for OSC-01 with the time named as missing
- **Then** the application asks for the time
- **And** the conversation shows no answer for OSC-01 at 15:00
- **And** no review opens

Verification: DETERMINISTIC

### AC-016-13 Ask for the instrument when the context has an earlier instrument

- **Given** the session context contains CAM-01, tomorrow on the demo clock and 15:00 to 16:00
- **When** the application handles an availability or reservation request for 10:00 with the instrument named as missing
- **Then** the application asks for the instrument
- **And** the question gives the list of the 12 instruments, each with its name and its ID
- **And** the conversation shows no answer for CAM-01 at 10:00
- **And** no review opens

Verification: DETERMINISTIC

## Failure and exception scenarios

- The answer does not give the missing detail: the detail is still missing, and AC-016-07 to AC-016-09 apply.
- The context gives the missing detail with a clear reference: US-015.
- The request gives another date or duration: US-008. The defaults do not replace a value in the request.
- The answer gives a time outside the slot rules for a reservation: US-008.
- The LLM is not available, or its response is not valid: US-019.
- The answer gives a time outside the slot rules for an availability check: US-004.
- The answer names an unknown instrument: US-020.
- The application cannot read the schedule: US-004, US-008.
- The request breaks a slot rule and also has a missing detail: US-004 and US-008. The reason for the slot rule comes first (BR-46).

## Exclusions

- The question about which booking to cancel (US-012).
- Questions for a rule question or a booking list. These operations need no instrument and no time.
- A list of free times in the question.

## Open questions

No open question changes a criterion of this story.
