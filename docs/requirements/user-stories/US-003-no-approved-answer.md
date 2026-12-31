---
id: US-003
title: Learn that no approved document answers
epic: EPIC-01
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-014, SR-015]
acceptance_cases: [U13]
business_rules: [BR-16, BR-24]
nfrs: [NFR-09, NFR-10, NFR-12]
constraints: [ARC-03]
entities: [Lab document]
transitions: []
screens: [05-rule-answers]
journeys: [UJ-02]
ai_capabilities: [AI-04]
depends_on:
  - {id: US-001, reason: "The fixed sentence is the other result of the same document search"}
open_questions: []
acceptance_criteria:
  - {id: AC-003-01, title: "Find that the retrieved passages do not answer", verification: [PROBABILISTIC], covers: [SR-014, BR-24, U13]}
  - {id: AC-003-02, title: "Show the fixed sentence when no passage matches", verification: [DETERMINISTIC], covers: [SR-014, BR-24]}
  - {id: AC-003-03, title: "Show no citation with the fixed sentence", verification: [DETERMINISTIC], covers: [SR-014]}
  - {id: AC-003-04, title: "Exclude member note N1", verification: [DETERMINISTIC], covers: [SR-015, BR-16]}
---

# US-003 Learn that no approved document answers

## User story

As a lab member, I want to know when no approved document answers my question, so that I do not follow an invented rule.

## Value

The member can trust each rule answer, because the application does not replace a missing rule with an assumption.

## Preconditions

- The member selector shows a member.
- The approved and current documents are available to the application.

## Trigger

The member sends a rule question that no approved passage answers.

## Expected behavior

1. The application searches the approved and current documents only.
2. If no approved passage answers the question, the answer is the fixed sentence in SR-014. The application prints it (BR-24).
3. The answer has no citation.

A passage can match the question and still not answer it. The answer is then the same fixed sentence.

## Postconditions

- The fixed sentence is in the conversation.
- The schedule is the same as before the question (US-001, AC-001-10).

## Acceptance criteria

### AC-003-01 Find that the retrieved passages do not answer

- **Given** the approved documents do not say if a member can take a camera home
- **When** the member asks "Can I take the thermal camera home overnight?"
- **Then** the answer is "I couldn’t find that in the lab documents."
- **And** the answer contains no other statement

Verification: PROBABILISTIC

### AC-003-02 Show the fixed sentence when no passage matches

- **Given** the search returns no passage for the question
- **When** the application completes the document search
- **Then** the answer is "I couldn’t find that in the lab documents."
- **And** the application makes no LLM call to compose an answer

Verification: DETERMINISTIC

### AC-003-03 Show no citation with the fixed sentence

- **Given** the search retrieved a passage for the question
- **And** the LLM found that the passage does not answer the question
- **When** the application shows the fixed sentence
- **Then** no citation is below the answer

Verification: DETERMINISTIC

### AC-003-04 Exclude member note N1

- **Given** the application stores member note N1 with the text in `business-rules.md` as not approved
- **When** the application searches the documents for "Can I take the thermal camera home overnight?"
- **Then** the retrieved passages contain no text from N1
- **And** the LLM receives no text from N1
- **And** no citation shows the ID N1

Verification: DETERMINISTIC

## Failure and exception scenarios

- The LLM is not available, or its response is not valid: US-019.
- The check of the answer removes each statement: US-027.

## Exclusions

- A booking lookup with no match (US-005, US-006).
- A message that fits no operation (US-020).

## Open questions

No open question changes a criterion of this story.
