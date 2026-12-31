# EPIC-04 Cancellations

Structure approved by the user on 2026-12-24.

## Outcome

A member cancels exactly one own booking and releases its slot.

## In scope

The match of one own booking, the question when two or more match, the cancellation review, Confirm and Back.

## Out of scope

A cancellation of two or more bookings at one time. A time limit check for policy P1 (BR-21).

The product exclusions in `source-analysis.md` section 8 also apply.

## Stories

The files are in `../user-stories/`. "Open questions" lists the open questions that can affect the story.

| ID | Title | Source requirements | Business rules | Open questions |
|---|---|---|---|---|
| US-012 | Review the cancellation of one own booking | SR-003, SR-032, SR-040, SR-047, SR-048, SR-049, SR-052, SR-072, SR-076 | BR-06, BR-08, BR-11, BR-15, BR-21, BR-22, BR-30, BR-34, BR-36 | - |
| US-013 | Confirm a cancellation and release the slot | SR-041, SR-050, SR-051, SR-053, SR-075, SR-076 | BR-06, BR-08, BR-11, BR-12, BR-13, BR-14, BR-34, BR-36 | - |
| US-014 | Learn at Confirm that the booking is no longer active | SR-050, SR-052 | BR-08, BR-11, BR-22, BR-36 | - |

## Source points replaced or extended

The PRD and the domain model do not change. For these points, the rule in this backlog applies.

| Source | The source says | This backlog says | Rule | Stories |
|---|---|---|---|---|
| SRC-03 §3 | No description of the result of a repeated Confirm of a cancellation | The same cancellation result | BR-12 | US-013 |
| SRC-03 §3 | No message for a Confirm of a review that is not open | The application says that the review is closed | BR-36 | US-012, US-013, US-014 |
| SRC-03 §5 | No reply for a cancel request without a match | The same answer as for an unknown ID | BR-30 | US-012 |
| SRC-03 §5 | No storage failure | The application says what failed and offers Retry | BR-34 | US-012, US-013 |
| SRC-03 §3 | A repeated Confirm shows the same result | If another booking has the slot, the result does not give the state of the slot | BR-12 | US-013 |
| SRC-03 §4 | Details that identify the booking, without a rule for details that differ | All details in the request must match (Q-66) | BR-30 | US-012 |
