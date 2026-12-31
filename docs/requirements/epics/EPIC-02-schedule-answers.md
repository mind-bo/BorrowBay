# EPIC-02 Schedule answers

Structure approved by the user on 2026-12-24.

## Outcome

A member learns if a slot is free and sees only the member's own bookings.

## In scope

Availability of one slot. The list of own active bookings. A lookup by booking ID.

## Out of scope

A calendar or slot picker. Data about other members.

The product exclusions in `source-analysis.md` section 8 also apply.

## Stories

The files are in `../user-stories/`. "Open questions" lists the open questions that can affect the story.

| ID | Title | Source requirements | Business rules | Open questions |
|---|---|---|---|---|
| US-004 | Check if a slot is free | SR-005, SR-020, SR-021, SR-022, SR-023, SR-024, SR-076 | BR-04, BR-05, BR-07, BR-23, BR-26, BR-27, BR-34, BR-46 | - |
| US-005 | List my active bookings | SR-020, SR-021, SR-025, SR-027, SR-076 | BR-06, BR-34, BR-35 | - |
| US-006 | Look up one of my bookings by ID | SR-020, SR-021, SR-026, SR-027, SR-076 | BR-06, BR-30, BR-34 | - |

## Source points replaced or extended

The PRD and the domain model do not change. For these points, the rule in this backlog applies.

| Source | The source says | This backlog says | Rule | Stories |
|---|---|---|---|---|
| SRC-03 §5 | No answer for an availability question outside the slot rules | The answer gives the slot rule | BR-26 | US-004 |
| SRC-01 "find a free hour" | A search for a free hour can mean a list of hours | One question covers one slot | BR-27 | US-004 |
| SRC-03 §4 | No list order, and no reply for an own cancelled booking | Order of the start times, and then of the instrument IDs. A lookup finds active bookings only | BR-30, BR-35 | US-005, US-006 |
| SRC-03 §5 | No storage failure | The application says that it cannot read the schedule and offers Retry | BR-34 | US-004, US-005, US-006 |
| SRC-03 §5 | No place for a storage failure on the screen | An alert in the position of the reply (Q-72) | BR-34 | US-004, US-005, US-006 |
