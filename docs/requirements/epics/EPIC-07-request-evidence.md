# EPIC-07 Request evidence

Structure approved by the user on 2026-12-24.

## Outcome

A demo operator can trace each turn and export the record.

## In scope

The content and the frequency of log entries. The JSON export.

## Out of scope

Analysis of the log. A log view in the chat pane. The view of how an answer was found is in EPIC-08.

The product exclusions in `source-analysis.md` section 8 also apply.

## Stories

The files are in `../user-stories/`. "Open questions" lists the open questions that can affect the story.

| ID | Title | Source requirements | Business rules | Open questions |
|---|---|---|---|---|
| US-024 | Record each turn in the request log | SR-064 | BR-20, BR-25, BR-43 | - |
| US-025 | Export the request log | SR-065, SR-066 | BR-08, BR-25, BR-33 | - |

## Source points replaced or extended

The PRD and the domain model do not change. For these points, the rule in this backlog applies.

| Source | The source says | This backlog says | Rule | Stories |
|---|---|---|---|---|
| SRC-03 §5 | No log entry for a Retry | Each Retry creates one entry | BR-25 | US-024 |
| SRC-03 §5 | No values for items that do not apply | The item is empty. The entry contains only cited sources and changed bookings | BR-25 | US-024 |
| SRC-03 §5 | The source IDs are document IDs | They are passage IDs. A short document is one passage with the document ID (Q-94) | BR-25 | US-024 |
| SRC-03 §5 | No rule for a log failure | A turn still has its usual result, and a Confirm saves its change | BR-43 | US-024 |
| SRC-03 §5 | JSON is the format, without a method or a location | A local command writes a JSON file to the project folder | BR-33 | US-025 |
| SRC-03 §5 | No decision value for a failed turn, and no proposed operation for a Confirm | The decision says that the turn failed and that the bookings did not change. After a failure of a later LLM call, the proposed operation is the document search. The proposed operation of a Confirm is empty | BR-25 | US-024 |
| SRC-04 D01, D04 and D07 | Two components write the log | Only the orchestrator writes it, to a separate file, with the codes in C-07 of the contract (Q-77) | BR-25, BR-43 | US-024 |
| SRC-03 §5 | No name of the export file | `request-log.json`. A new export overwrites it (Q-77) | BR-33 | US-025 |
