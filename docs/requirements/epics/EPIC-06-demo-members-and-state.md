# EPIC-06 Demo members and state

Structure approved by the user on 2026-12-24.

## Outcome

A demo operator changes the member and restores the starting schedule, with no data left from the earlier state.

## In scope

The member selector, the start screen, the demo clock and Reset.

## Out of scope

Real sign-in. The creation of members or instruments.

The product exclusions in `source-analysis.md` section 8 also apply.

## Stories

The files are in `../user-stories/`. "Open questions" lists the open questions that can affect the story.

| ID | Title | Source requirements | Business rules | Open questions |
|---|---|---|---|---|
| US-021 | Change the demo member | SR-054, SR-055, SR-056, SR-057, SR-071 | BR-06, BR-08, BR-11, BR-12, BR-19, BR-31, BR-36, BR-44 | - |
| US-022 | Reset the demo | SR-059, SR-060, SR-061 | BR-01, BR-08, BR-11, BR-12, BR-13, BR-20, BR-31, BR-34, BR-36, BR-44 | - |
| US-023 | See the booking day and the bookable instruments | SR-058, SR-062, SR-076 | BR-03, BR-04, BR-20 | - |

## Source points replaced or extended

The PRD and the domain model do not change. For these points, the rule in this backlog applies.

| Source | The source says | This backlog says | Rule | Stories |
|---|---|---|---|---|
| SRC-05, SRC-06 | January 15 is a sample date without a year | The demo clock date is January 14, 2027 | BR-03 | US-023 |
| SRC-05 `02-start` | Three instruments | The start screen shows 12 instruments (Q-93) | BR-29 | US-023 |
| SRC-05 defaults | Send is disabled while a reply is pending | Send is available immediately after a member switch or a Reset. The application discards the late reply | BR-31 | US-021, US-022 |
| SRC-03 §5 | Reset restores the bookings and clears the session | Reset also selects Maya, clears the input and keeps the log | BR-20, BR-44 | US-022 |
| SRC-03 §5 | No storage failure | The application says that nothing changed and offers Retry | BR-34 | US-022 |
| SRC-03 §5 | No rule for the review and the Retry after a storage failure | Retry does the same Reset again and creates no log entry | BR-34, BR-25 | US-022, US-024 |
| SRC-03 §3 and §5 | No rule for two sessions, a page reload or a restart | A Reset ends the reviews of all sessions. A reload starts a new session, and the bookings stay (Q-70, Q-75) | BR-11, BR-20 | US-022, US-023 |
