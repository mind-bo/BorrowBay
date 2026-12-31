---
id: US-012
title: Review the cancellation of one own booking
epic: EPIC-04
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-003, SR-032, SR-040, SR-047, SR-048, SR-049, SR-052, SR-072, SR-076]
acceptance_cases: [U3, U10]
business_rules: [BR-06, BR-08, BR-11, BR-15, BR-21, BR-22, BR-30, BR-34, BR-36]
nfrs: [NFR-03, NFR-04, NFR-06, NFR-09, NFR-10, NFR-11]
constraints: [ARC-03]
entities: [Member, Instrument, Booking, Session, Pending action]
transitions: ["Active booking -> Cancellation review", "Cancellation review -> Active booking"]
screens: [07d-already-closed, 09-cancel-review, 09c-cancel-back, 09d-which-instrument, 10-occupied, 10e-no-active-match, 14-read-failure]
journeys: [UJ-01, UJ-04, UJ-05]
ai_capabilities: [AI-01, AI-02]
depends_on: []
open_questions: []
acceptance_criteria:
  - {id: AC-012-01, title: "Interpret a cancel request by ID or by instrument", verification: [PROBABILISTIC], covers: [NFR-11, U3, U10]}
  - {id: AC-012-02, title: "Interpret the answer to the question", verification: [PROBABILISTIC], covers: [NFR-11]}
  - {id: AC-012-03, title: "Open a review for one matching booking", verification: [DETERMINISTIC], covers: [SR-047]}
  - {id: AC-012-04, title: "Use the time in the request to find one booking", verification: [DETERMINISTIC], covers: [SR-047]}
  - {id: AC-012-05, title: "Match only the active bookings of the selected member", verification: [DETERMINISTIC], covers: [SR-047, BR-06]}
  - {id: AC-012-06, title: "Show the exact change and the booking ID on the review", verification: [DETERMINISTIC], covers: [SR-032, SR-049, SR-076]}
  - {id: AC-012-07, title: "Keep the booking active while the review is open", verification: [DETERMINISTIC], covers: [BR-08]}
  - {id: AC-012-08, title: "Ask which booking when two camera bookings match", verification: [DETERMINISTIC], covers: [SR-048, BR-15]}
  - {id: AC-012-09, title: "Ask which booking when the request gives no instrument", verification: [DETERMINISTIC], covers: [SR-048, BR-15]}
  - {id: AC-012-10, title: "Continue the same request after the answer", verification: [DETERMINISTIC], covers: [SR-047, SR-048, BR-15]}
  - {id: AC-012-11, title: "Reveal nothing about the booking of another member", verification: [DETERMINISTIC], covers: [SR-072, BR-06, NFR-03, BR-30]}
  - {id: AC-012-12, title: "Refuse to cancel an own booking that is already cancelled", verification: [DETERMINISTIC], covers: [SR-052, U10]}
  - {id: AC-012-13, title: "Keep the booking after Back", verification: [DETERMINISTIC], covers: [SR-040, BR-08, BR-22]}
  - {id: AC-012-14, title: "Close the review after Back and state the reason", verification: [DETERMINISTIC], covers: [SR-040, BR-11, SR-076]}
  - {id: AC-012-15, title: "Cancel nothing for a Confirm that arrives after Back", verification: [DETERMINISTIC], covers: [BR-08, BR-11, BR-36]}
  - {id: AC-012-16, title: "Say that no active booking matches", verification: [DETERMINISTIC], covers: [SR-047, BR-30]}
  - {id: AC-012-17, title: "Say that the schedule cannot be read", verification: [DETERMINISTIC], covers: [BR-34]}
  - {id: AC-012-18, title: "Interpret a cancel request that refers to the last booking", verification: [PROBABILISTIC], covers: [SR-003, NFR-11]}
  - {id: AC-012-19, title: "Change nothing for a repeated Back", verification: [DETERMINISTIC], covers: [BR-36]}
---

# US-012 Review the cancellation of one own booking

## User story

As a lab member, I want to review a cancellation before it is saved, so that I do not cancel the wrong booking.

## Value

A member can have two bookings of the same instrument. The question and the review identify exactly one booking before a change is possible.

## Preconditions

- The member selector shows a member.

## Trigger

The member asks to cancel a booking, for example "Cancel my camera booking." or "Cancel booking B101."

## Expected behavior

1. The LLM proposes a cancellation with a booking ID or with details that identify the booking.
2. The application compares these details with the active bookings of the selected member.
3. If one booking matches, the application opens a cancellation review. The member does not have to give the time.
4. If two or more bookings match, the application asks which one. It opens the review after the answer.
5. The review shows the action, member, instrument, date, time range, lab time zone and booking ID.
6. The review says that the booking is not cancelled yet. It offers Back and Confirm.
7. Back closes the review. The booking stays active.

If the member asks to cancel an own booking that is already cancelled, no review opens. The answer gives the reason.

## Postconditions

- The schedule is the same as before the request.
- After one match, a cancellation review is open until it ends.
- After Back, no review is open. The last instrument, date and slot stay available as context (US-015).

## Acceptance criteria

The criteria use the starting schedule in `business-rules.md`, unless a criterion gives other data. Maya is the selected member.

### AC-012-01 Interpret a cancel request by ID or by instrument

- **Given** the conversation has no earlier request
- **When** Maya asks "Cancel booking B101." or "Cancel my oscilloscope booking."
- **Then** the LLM proposes a cancellation
- **And** the proposal for the first request contains the booking ID B101
- **And** the proposal for the second request identifies OSC-01 as the instrument of the booking

Verification: PROBABILISTIC

### AC-012-02 Interpret the answer to the question

- **Given** Maya has active bookings for CAM-01 at 10:00 and at 15:00
- **And** Maya asked "Cancel my camera booking."
- **And** the application asked "Which one, 10:00 or 15:00?"
- **When** Maya answers "10:00"
- **Then** the LLM proposes a cancellation that identifies the CAM-01 booking at 10:00

Verification: PROBABILISTIC

### AC-012-03 Open a review for one matching booking

- **Given** B101 is the only active booking of Maya for OSC-01
- **When** the application handles a request from Maya to cancel the OSC-01 booking, without a time
- **Then** a cancellation review for B101 opens
- **And** the application does not ask which booking

Verification: DETERMINISTIC

### AC-012-04 Use the time in the request to find one booking

- **Given** Maya has active bookings for CAM-01 at 10:00 and at 15:00
- **When** the application handles a request from Maya to cancel the CAM-01 booking at 10:00
- **Then** a cancellation review for the booking at 10:00 opens
- **And** the application does not ask which booking

Verification: DETERMINISTIC

### AC-012-05 Match only the active bookings of the selected member

- **Given** Maya has the active booking B102 for CAM-01 at 15:00
- **And** Maya has a cancelled booking for CAM-01 at 10:00
- **And** Leo has an active booking for CAM-01 at 11:00
- **When** the application handles a request from Maya to cancel the CAM-01 booking, without a time
- **Then** a cancellation review for B102 opens
- **And** the application does not ask which booking

Verification: DETERMINISTIC

### AC-012-06 Show the exact change and the booking ID on the review

- **Given** Maya has the active booking B101
- **When** the application handles a request from Maya to cancel B101
- **Then** the review shows that the action is a cancellation and that the member is Maya
- **And** the review shows the name "Oscilloscope" and the ID OSC-01
- **And** the review shows tomorrow on the demo clock, 14:00 to 15:00 and the lab time zone
- **And** the review shows the booking ID B101

Verification: DETERMINISTIC

### AC-012-07 Keep the booking active while the review is open

- **Given** the schedule contains B101, B102 and B201 as active bookings
- **When** the application opens a cancellation review for B101
- **Then** B101, B102 and B201 stay active with the same data
- **And** the review says that the booking is not cancelled yet
- **And** the review offers Back and Confirm

Verification: DETERMINISTIC

### AC-012-08 Ask which booking when two camera bookings match

- **Given** Maya has active bookings for CAM-01 at 10:00 and at 15:00
- **When** the application handles a request from Maya to cancel the CAM-01 booking, without a time
- **Then** the application asks "Which one, 10:00 or 15:00?"
- **And** no review opens before Maya answers
- **And** the two bookings stay active

Verification: DETERMINISTIC

### AC-012-09 Ask which booking when the request gives no instrument

- **Given** Maya has the active bookings B101 for OSC-01 and B102 for CAM-01
- **When** the application handles a request from Maya to cancel a booking, without other details
- **Then** the application asks which booking
- **And** no review opens before Maya answers

Verification: DETERMINISTIC

### AC-012-10 Continue the same request after the answer

- **Given** the application asked Maya "Which one, 10:00 or 15:00?" for her CAM-01 bookings
- **When** the application handles the answer for 10:00
- **Then** a cancellation review for the booking at 10:00 opens
- **And** the review shows the booking ID of that booking
- **And** the two bookings stay active

Verification: DETERMINISTIC

### AC-012-11 Reveal nothing about the booking of another member

- **Given** Leo has the active booking B201 for LOG-01 at 16:00
- **When** the application handles a request from Maya to cancel B201
- **Then** no review opens
- **And** B201 stays active with the same data
- **And** the answer contains no name, instrument, time or status of B201
- **And** the answer does not say that B201 is the booking of another member
- **And** the answer is the same as for a cancel request with the ID B999, which does not exist, except for the ID
- **And** the answer says that Maya has no active booking with the ID in the request, and asks for another ID

Verification: DETERMINISTIC

### AC-012-12 Refuse to cancel an own booking that is already cancelled

- **Given** Maya cancelled B101
- **When** the application handles a new request from Maya to cancel B101
- **Then** the answer says that B101 is already cancelled and that nothing changed
- **And** no review opens
- **And** B101 stays cancelled
- **And** B102 and B201 stay active with the same data

Verification: DETERMINISTIC

### AC-012-13 Keep the booking after Back

- **Given** Maya has an open cancellation review for B101
- **When** Maya selects Back
- **Then** B101 stays active with the same data
- **And** B102 and B201 stay active with the same data

Verification: DETERMINISTIC

### AC-012-14 Close the review after Back and state the reason

- **Given** Maya has an open cancellation review for B101
- **When** Maya selects Back
- **Then** the conversation says that the review is closed, because Maya selected Back
- **And** the closed review says that B101 is still active
- **And** the closed review shows the name "Oscilloscope", the ID OSC-01, tomorrow on the demo clock, 14:00 to 15:00 and the lab time zone
- **And** the closed review has no Back and no Confirm

Verification: DETERMINISTIC

### AC-012-15 Cancel nothing for a Confirm that arrives after Back

- **Given** Maya selected Back on a cancellation review for B101
- **When** the application receives a Confirm request for the closed review
- **Then** B101 stays active with the same data
- **And** the application says that the review is closed

Verification: DETERMINISTIC

### AC-012-16 Say that no active booking matches

- **Given** Maya has no active booking for LOG-01, and Leo has B201 for LOG-01
- **When** the application handles a request from Maya to cancel the LOG-01 booking
- **Then** the application says that Maya has no active booking that matches
- **And** the answer contains no data about B201
- **And** no review opens

Verification: DETERMINISTIC

### AC-012-17 Say that the schedule cannot be read

- **Given** the application cannot read the schedule
- **When** the application handles a request from Maya to cancel B101
- **Then** the application says that it cannot read the schedule
- **And** no review opens
- **And** the application offers Retry

Verification: DETERMINISTIC

### AC-012-18 Interpret a cancel request that refers to the last booking

- **Given** Maya has the active booking B102 for CAM-01 at 15:00
- **And** Maya then confirmed a reservation of CAM-01 for tomorrow at 10:00
- **When** Maya asks "Cancel it."
- **Then** the LLM proposes a cancellation that identifies the CAM-01 booking at 10:00
- **And** a cancellation review for that booking opens
- **And** the application does not ask which booking

Verification: PROBABILISTIC

### AC-012-19 Change nothing for a repeated Back

- **Given** Maya selected Back on a cancellation review for B101
- **When** the application receives the Back request for the same review again
- **Then** the application says that the review is closed
- **And** B101 stays active with the same data

Verification: DETERMINISTIC

## Failure and exception scenarios

- The booking is no longer active when the member selects Confirm: US-014.
- The member sends a new message while the review is open: US-017.
- The LLM is not available, or its response is not valid: US-019.
- The member selects Back while the LLM is not available: US-019.

## Exclusions

- The result of Confirm (US-013).
- A lookup by booking ID (US-006).
- A rule question about the cancellation terms in P1 (US-001).
- The record of a closed review in general (US-017).
- The end of a review by a new message (US-017), a member switch (US-021) or a Reset (US-022).
- A cancellation of two or more bookings at one time.
- A time limit check for P1 (BR-21).

## Open questions

No open question changes a criterion of this story.
