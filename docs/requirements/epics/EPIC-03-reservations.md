# EPIC-03 Reservations

Structure approved by the user on 2026-12-24.

## Outcome

A member reviews and confirms one slot, with no duplicate and no silent change.

## In scope

The reservation review, the refusals before a review, Confirm, a conflict at Confirm and Back.

## Out of scope

Bookings longer than one hour, other days, staff approvals and a hold on a slot during a review.

The product exclusions in `source-analysis.md` section 8 also apply.

## Stories

The files are in `../user-stories/`. "Open questions" lists the open questions that can affect the story.

| ID | Title | Source requirements | Business rules | Open questions |
|---|---|---|---|---|
| US-007 | Review a reservation before it is saved | SR-005, SR-028, SR-031, SR-032, SR-033, SR-076 | BR-02, BR-08, BR-09, BR-23 | - |
| US-008 | Learn why a reservation request cannot continue | SR-029, SR-030, SR-031, SR-039, SR-073, SR-076 | BR-01, BR-03, BR-04, BR-07, BR-18, BR-22, BR-34, BR-37, BR-46 | - |
| US-009 | Confirm a reservation one time | SR-034, SR-036, SR-037, SR-038, SR-041, SR-046, SR-063, SR-076 | BR-02, BR-08, BR-11, BR-12, BR-13, BR-34, BR-36 | - |
| US-010 | Learn at Confirm that the slot is taken | SR-034, SR-035, SR-039, SR-076 | BR-01, BR-07, BR-08, BR-11, BR-22, BR-36 | - |
| US-011 | Leave a reservation review with Back | SR-040, SR-076 | BR-08, BR-11, BR-22, BR-36 | - |

## Source points replaced or extended

The PRD and the domain model do not change. For these points, the rule in this backlog applies.

| Source | The source says | This backlog says | Rule | Stories |
|---|---|---|---|---|
| SRC-05 `11-refusals` | The answers for another day and for two hours give a part of the reason | The answer gives the full reason in SR-030, and each reason that applies | SR-030, BR-37 | US-008 |
| SRC-03 §3 | No message for a Confirm of a review that is not open | The application says that the review is closed | BR-36 | US-009, US-010, US-011 |
| SRC-05 | `B103` as a sample booking ID | Each ID is unique in the current schedule. The format is free | BR-13 | US-009 |
| SRC-03 §5 | No storage failure | The application says what failed and offers Retry | BR-34 | US-008, US-009 |
| SRC-03 §3 | Only the ID of the open review is accepted, without a message for a late Back | A late Back changes nothing, and the application says that the review is closed | BR-36 | US-011 |
| SRC-03 §5 | No order for a slot rule and a missing detail | The reason for the slot rule comes first | BR-46 | US-008 |
| SRC-03 §2 | Each rejection by the index means that the slot is taken | Only the unique index for active slots or the availability check means this. Each other error is a storage failure (Q-72) | BR-34 | US-009 |
| SRC-01 "What the first release covers" | Three instruments | 12 instruments, with the same slots (Q-93) | BR-29 | US-007 |
| SRC-03 §3 | The application keeps the result of the last confirmed action | It keeps the action and the booking ID, and builds the result again from the schedule (Q-71) | BR-12 | US-009 |
