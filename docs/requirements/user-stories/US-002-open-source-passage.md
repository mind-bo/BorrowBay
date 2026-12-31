---
id: US-002
title: Open the source passage of an answer
epic: EPIC-01
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-012, SR-013]
acceptance_cases: []
business_rules: [BR-17]
nfrs: [NFR-09, NFR-10]
constraints: []
entities: [Lab document]
transitions: []
screens: [04-citations, 05-rule-answers]
journeys: [UJ-02]
ai_capabilities: []
depends_on:
  - {id: US-001, reason: "A source passage belongs to a citation of a rule answer"}
open_questions: []
acceptance_criteria:
  - {id: AC-002-01, title: "Show the approved passage", verification: [DETERMINISTIC], covers: [SR-012, SR-013, BR-17]}
  - {id: AC-002-02, title: "Keep the source type and ID with the open passage", verification: [DETERMINISTIC], covers: [SR-013, BR-17]}
  - {id: AC-002-03, title: "Open each of two sources independently", verification: [DETERMINISTIC], covers: [SR-012]}
  - {id: AC-002-04, title: "Close an open passage", verification: [DETERMINISTIC], covers: [SR-012]}
---

# US-002 Open the source passage of an answer

## User story

As a lab member, I want to open the source passage of an answer, so that I can compare the answer with the approved text.

## Value

The LLM composes the answer. The passage is the approved text, so the member can check the answer against it.

## Preconditions

- The conversation contains a rule answer with one to four citations.

## Trigger

The member selects a citation below the answer.

## Expected behavior

1. The application shows the passage below the selected citation.
2. The passage stays with its source type and source ID.
3. The member can close the passage again.

## Postconditions

- The answer text is the same as before.

## Acceptance criteria

### AC-002-01 Show the approved passage

- **Given** an answer has a closed citation of P1, P2, P3 or M1
- **When** the member selects the citation
- **Then** the application shows the passage below that citation
- **And** the passage has the same words as the approved text that `business-rules.md` names for that document

Verification: DETERMINISTIC

### AC-002-02 Keep the source type and ID with the open passage

- **Given** an answer has a closed citation
- **When** the member opens the citation
- **Then** the source type and the source ID stay visible with the passage

Verification: DETERMINISTIC

### AC-002-03 Open each of two sources independently

- **Given** an answer has a closed citation of M1 and a closed citation of P3
- **When** the member opens the citation of M1
- **Then** the application shows the passage of M1
- **And** the citation of P3 stays closed

Verification: DETERMINISTIC

### AC-002-04 Close an open passage

- **Given** the passage of a citation is open
- **When** the member selects the citation again
- **Then** the application hides the passage
- **And** the citation stays below the answer

Verification: DETERMINISTIC

## Failure and exception scenarios

- An answer without an approved source has no citation to open: US-003.

## Exclusions

- The number, the rank and the identification of the citations (US-001).
- The title, the section and the version in an open citation (US-027).
- A view of the full document. The citation shows the passage only.

## Open questions

No open question changes a criterion of this story.
