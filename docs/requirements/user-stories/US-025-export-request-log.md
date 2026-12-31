---
id: US-025
title: Export the request log
epic: EPIC-07
actor: Demo operator
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-065, SR-066]
acceptance_cases: []
business_rules: [BR-08, BR-25, BR-33]
nfrs: [NFR-07]
constraints: [ARC-02]
entities: [Request log entry]
transitions: []
screens: []
journeys: []
ai_capabilities: []
depends_on:
  - {id: US-024, reason: "The export contains the entries that the application records for each turn"}
open_questions: []
acceptance_criteria:
  - {id: AC-025-01, title: "Give the log as JSON", verification: [DETERMINISTIC], covers: [SR-065, SR-066]}
  - {id: AC-025-02, title: "Export each entry one time", verification: [DETERMINISTIC], covers: [SR-065, NFR-07]}
  - {id: AC-025-03, title: "Export the five data items of each entry", verification: [DETERMINISTIC], covers: [SR-065, NFR-07]}
  - {id: AC-025-04, title: "Change no booking and create no log entry", verification: [DETERMINISTIC], covers: [BR-08, BR-25]}
  - {id: AC-025-05, title: "Write a JSON file to the project folder", verification: [DETERMINISTIC], covers: [SR-065, SR-066, BR-33]}
  - {id: AC-025-06, title: "Export an empty log as an empty list", verification: [DETERMINISTIC], covers: [BR-33]}
---

# US-025 Export the request log

## User story

As a demo operator, I want to export the request log as JSON, so that I can deliver it as release evidence.

## Value

A reader can trace the turns of a demo without access to the application.

## Preconditions

- The demo operator has access to the computer that runs the application.

## Trigger

The demo operator runs the local export command.

## Expected behavior

1. The command writes the entries of the request log as a JSON file to the project folder. The file is `request-log.json` (BR-33).
2. Each entry in the export has the request ID, source IDs, proposed operation, decision and affected record IDs.
3. The export does not change the bookings. It is not a turn, and thus it creates no log entry.

## Postconditions

- The project folder contains a JSON file with the log entries.
- The schedule is the same as before the export.

## Acceptance criteria

### AC-025-01 Give the log as JSON

- **Given** the request log contains entries
- **When** the operator exports the log
- **Then** the full content of the export is valid JSON

Verification: DETERMINISTIC

### AC-025-02 Export each entry one time

- **Given** the log contains entries for messages, a Confirm, a Back and a turn that ended in an LLM failure
- **When** the operator exports the log
- **Then** the export contains each request ID in the log exactly one time
- **And** the export contains no other request ID

Verification: DETERMINISTIC

### AC-025-03 Export the five data items of each entry

- **Given** the log contains an entry for a rule answer that cites P3
- **And** the log contains an entry for a Confirm that cancelled B101
- **When** the operator exports the log
- **Then** each entry has its request ID, source IDs, proposed operation, decision and affected record IDs
- **And** these data are the same as in the log
- **And** the entry for the rule answer contains the source ID P3
- **And** the entry for the Confirm contains the affected record ID B101

Verification: DETERMINISTIC

### AC-025-04 Change no booking and create no log entry

- **Given** the schedule contains B101, B102 and B201 as active bookings
- **When** the operator exports the log
- **Then** B101, B102 and B201 stay active with the same data
- **And** the log contains no entry for the export

Verification: DETERMINISTIC

### AC-025-05 Write a JSON file to the project folder

- **Given** the request log contains entries
- **When** the operator runs the local export command
- **Then** the project folder contains a JSON file with these entries
- **And** the chat pane has no control for the export

Verification: DETERMINISTIC

### AC-025-06 Export an empty log as an empty list

- **Given** the request log contains no entries
- **When** the operator runs the local export command
- **Then** the JSON file contains an empty list

Verification: DETERMINISTIC

## Failure and exception scenarios

- The operator exports the log after a Reset: the export contains the entries from before the Reset, because the log keeps them (US-024).

## Exclusions

- The creation and the content of the log entries (US-024).
- A format other than JSON.
- An import, an analysis or a filter of the log.
- The other release evidence: the results of the acceptance cases, the diagram and the recording (SR-069).
- The name of the command. A criterion for the name of the file and for a file from an earlier export. BR-33 gives both.

## Open questions

No open question changes a criterion of this story.
