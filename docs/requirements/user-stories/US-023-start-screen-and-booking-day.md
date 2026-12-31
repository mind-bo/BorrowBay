---
id: US-023
title: See the booking day and the bookable instruments
epic: EPIC-06
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-058, SR-062, SR-076]
acceptance_cases: []
business_rules: [BR-03, BR-04, BR-20]
nfrs: [NFR-08, NFR-09, NFR-10]
constraints: []
entities: [Instrument, Session]
transitions: []
screens: [02-start, 12b-member-switch, 12d-after-reset, 12e-chat-ended]
journeys: [UJ-08]
ai_capabilities: []
depends_on: []
open_questions: []
acceptance_criteria:
  - {id: AC-023-01, title: "Show the booking date and the date of the demo clock", verification: [DETERMINISTIC], covers: [SR-058, SR-062, BR-03]}
  - {id: AC-023-02, title: "Show the instruments that a member can book", verification: [DETERMINISTIC], covers: [SR-062, SR-076]}
  - {id: AC-023-03, title: "Show the slot rule", verification: [DETERMINISTIC], covers: [SR-062, BR-04]}
  - {id: AC-023-04, title: "Show example questions", verification: [DETERMINISTIC], covers: [SR-062]}
  - {id: AC-023-05, title: "Show the start content for each empty conversation", verification: [DETERMINISTIC], covers: [SR-062]}
  - {id: AC-023-06, title: "Remove the start content when the conversation starts", verification: [DETERMINISTIC], covers: [SR-062]}
  - {id: AC-023-07, title: "Keep the booking day when the computer date is different", verification: [DETERMINISTIC], covers: [SR-058, BR-03]}
  - {id: AC-023-08, title: "Use the lab time zone when the computer time zone is different", verification: [DETERMINISTIC], covers: [SR-058, BR-03]}
---

# US-023 See the booking day and the bookable instruments

## User story

As a lab member, I want to see the booking day and the instruments on the start screen, so that I know what to request.

## Value

The member knows the limits of a booking before the first request. The fixed clock gives the same booking day in each demo.

## Preconditions

- The conversation is empty.

## Trigger

One of these events occurs:

- The application starts, or the member loads the page again. BR-20 gives the effect of a reload.
- The demo operator changes the member (US-021).
- The demo operator confirms a Reset (US-022).

## Expected behavior

1. The pane shows the booking date. This date is the day after the date of the demo clock.
2. The pane shows the name and the ID of each of the 12 instruments that a member can book.
3. The pane shows the slot rule in BR-04 and the lab time zone.
4. The pane shows examples of questions.
5. The pane says that the data is sample data. It gives the date of the demo clock as today.
6. When the member sends the first message, the conversation replaces the start content.

The demo clock is fixed. The date and the time zone of the computer do not change the booking day.

## Postconditions

- The member can send a message.
- The schedule is the same as before.

## Acceptance criteria

The date of the demo clock is January 14, 2027 (BR-03).

### AC-023-01 Show the booking date and the date of the demo clock

- **Given** the conversation is empty
- **When** the pane shows the start content
- **Then** the start content shows the date of tomorrow on the demo clock as the booking day
- **And** the pane shows the date of the demo clock as today
- **And** the booking date is one day after the date of the demo clock
- **And** the pane gives January 15 as the booking day and January 14 as today
- **And** the pane says that the data is sample data

Verification: DETERMINISTIC

### AC-023-02 Show the instruments that a member can book

- **Given** the conversation is empty
- **When** the pane shows the start content
- **Then** the start content shows exactly the 12 instruments in the data of the application, each with its name and its ID
- **And** they are in the order of the data
- **And** they include the oscilloscope with OSC-01, the thermal camera with CAM-01 and the logic analyzer with LOG-01

Verification: DETERMINISTIC

### AC-023-03 Show the slot rule

- **Given** the conversation is empty
- **When** the pane shows the start content
- **Then** the start content says that a slot is one hour and starts on the hour
- **And** it gives 08:00 as the first start and 17:00 as the last start
- **And** it gives the lab time zone

Verification: DETERMINISTIC

### AC-023-04 Show example questions

- **Given** the conversation is empty
- **When** the pane shows the start content
- **Then** the start content shows examples of questions that the member can ask

Verification: DETERMINISTIC

### AC-023-05 Show the start content for each empty conversation

- **Given** the conversation contains messages
- **When** the demo operator changes the member or confirms a Reset
- **Then** the pane shows the booking date, the instruments, the slot rule and the example questions
- **And** the content is the same as on the first load

Verification: DETERMINISTIC

### AC-023-06 Remove the start content when the conversation starts

- **Given** the pane shows the start content
- **When** Maya sends "What have I booked?"
- **Then** the conversation shows the message
- **And** the pane does not show the start content

Verification: DETERMINISTIC

### AC-023-07 Keep the booking day when the computer date is different

- **Given** the date of the computer is different from the date of the demo clock
- **When** the pane shows the start content, and the member then opens a reservation review
- **Then** the start content shows the day after the date of the demo clock
- **And** the reservation review shows the same date

Verification: DETERMINISTIC

### AC-023-08 Use the lab time zone when the computer time zone is different

- **Given** the time zone of the computer is not America/New_York
- **And** B101 is active for Maya from 14:00 to 15:00 in lab time
- **When** the pane shows the start content, and Maya then looks up B101
- **Then** the start content shows tomorrow on the demo clock and the lab time zone
- **And** the lookup shows B101 tomorrow on the demo clock from 14:00 to 15:00

Verification: DETERMINISTIC

## Failure and exception scenarios

- The LLM is not available: the start content does not use the LLM. The first message has the result in US-019.
- The member requests a slot outside the slot rule: US-008.

## Exclusions

- The state of the slots. The start content does not say which slots are free.
- The notice after a member switch (US-021) or a Reset (US-022).
- The first selected member (US-021).
- A selection of an example question to send it. The examples are text.
- A control to change the demo clock or the lab time zone.
- The display of the weekday. The pane shows the date only (BR-03).

## Open questions

No open question changes a criterion of this story.
