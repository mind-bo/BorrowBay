---
id: US-028
title: See how an answer was found
epic: EPIC-08
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: derived
source_requirements: [SR-001, SR-013, SR-015]
acceptance_cases: []
business_rules: [BR-20, BR-47, BR-49, BR-50, BR-51]
nfrs: [NFR-03, NFR-09, NFR-10]
constraints: [ARC-02]
entities: [Lab document, Passage, Answer evidence, Session]
transitions: []
screens: [15-answer-evidence, 15b-answer-evidence-fallback]
journeys: [UJ-02]
ai_capabilities: []
depends_on:
  - {id: US-026, reason: "The evidence shows the searches and the candidate passages of the library search"}
  - {id: US-027, reason: "The evidence shows the checked statements and the number of removed statements"}
open_questions: []
acceptance_criteria:
  - {id: AC-028-01, title: "Open and close the evidence by keyboard and pointer", verification: [DETERMINISTIC], covers: [BR-50, NFR-09]}
  - {id: AC-028-02, title: "Show the searches and the candidate passages", verification: [DETERMINISTIC], covers: [SR-001, BR-50]}
  - {id: AC-028-03, title: "Show each statement with its sources and the number of removed statements", verification: [DETERMINISTIC], covers: [SR-013, BR-49, BR-50]}
  - {id: AC-028-04, title: "Name a fallback in plain words", verification: [DETERMINISTIC], covers: [BR-50, BR-51]}
  - {id: AC-028-05, title: "Show no protected content in the evidence", verification: [DETERMINISTIC], covers: [SR-015, BR-47, BR-50, NFR-03]}
  - {id: AC-028-06, title: "Show the evidence for each rule answer and for no other reply", verification: [DETERMINISTIC], covers: [BR-50]}
  - {id: AC-028-07, title: "Remove the evidence with the conversation", verification: [DETERMINISTIC], covers: [BR-20, BR-50]}
---

# US-028 See how an answer was found

## User story

As a lab member, I want to see how the application found an answer, so that I can judge if it looked in the right place.

## Value

The member sees the searches, the passages and the result of the check. This also helps when the answer is the fixed sentence.

## Preconditions

- The conversation contains a rule answer or the fixed sentence.

## Trigger

The member selects "How this answer was found" below the answer.

## Expected behavior

1. Each rule answer has a closed part with this name (BR-50).
2. When the member opens it, the part shows the searches, the candidate passages in their order and which of them the LLM received.
3. The part shows each statement of the answer with its sources, and the number of removed statements.
4. If the search or the plan used a fallback (BR-51), the part says so in plain words.
5. The member can close the part again.

C-16 of the contract gives the fields. The words on the screen are sample text.

## Postconditions

- The answer and its citations are the same as before.
- The request log is the same as before.

## Acceptance criteria

The user approved the scope on 2026-12-27 (Q-91). The text of each criterion, the sizes and the limits are working choices under that approval. Maya is the selected member.

### AC-028-01 Open and close the evidence by keyboard and pointer

- **Given** the conversation shows a new rule answer
- **When** Maya uses the keyboard or the pointer to select the control of the evidence, and then selects it again
- **Then** the evidence is closed before the first selection
- **And** it is open after the first selection and closed after the second selection
- **And** the control tells a screen reader if the evidence is open or closed

Verification: DETERMINISTIC

### AC-028-02 Show the searches and the candidate passages

- **Given** the application made one to three searches for an answer
- **When** Maya opens the evidence
- **Then** the evidence shows the text of each search
- **And** it shows a maximum of 12 candidate passages, each with its passage ID, title and section, in the final order
- **And** it shows which of these passages the LLM received

Verification: DETERMINISTIC

### AC-028-03 Show each statement with its sources and the number of removed statements

- **Given** the check removed one or more statements of an answer, and other statements stayed
- **When** Maya opens the evidence
- **Then** the evidence shows each statement of the shown answer with the IDs of its sources
- **And** it shows the number of the removed statements
- **And** it does not show the text of a removed statement

Verification: DETERMINISTIC

### AC-028-04 Name a fallback in plain words

- **Given** the plan failed, or the embedding or the reranking was not available for an answer
- **When** Maya opens the evidence
- **Then** the evidence says in plain words which step the application did without
- **And** it does not show an internal code or the cause of the failure

Verification: DETERMINISTIC

### AC-028-05 Show no protected content in the evidence

- **Given** the library also has member notes and old versions of documents that have the topic of a question
- **When** Maya opens the evidence of the answer to this question
- **Then** the evidence names no document that is not approved or not current, and shows no passage of it
- **And** it shows no member ID, no member name from the application and no booking
- **And** it shows no prompt, no reasoning text of the LLM and no key

Verification: DETERMINISTIC

### AC-028-06 Show the evidence for each rule answer and for no other reply

- **Given** the conversation has an answer with citations, a fixed not-found sentence, an availability answer, a booking list, a review, a refusal and an error
- **When** Maya looks at each reply
- **Then** the answer with citations and the fixed sentence have the control of the evidence
- **And** no other reply has this control

Verification: DETERMINISTIC

### AC-028-07 Remove the evidence with the conversation

- **Given** the conversation shows a rule answer with its evidence
- **And** the operator knows the content of the request log
- **When** the demo operator changes the member, confirms a Reset or loads the page again
- **Then** the application shows no evidence of the earlier answer
- **And** the request log has the same content as before

Verification: DETERMINISTIC

## Failure and exception scenarios

- The answer is the fixed sentence because no passage matched: the evidence shows the searches and no candidate.
- The turn ended with an error: the error has no evidence. US-019 and US-027 give the error.

## Exclusions

- The full text of a candidate passage. A citation shows the passage of a source (US-002, US-027).
- An export of the evidence. The request log (US-024) keeps the cited sources only.
- The evidence of an answer from an earlier conversation.
- A control to change the search.

## Open questions

No open question changes a criterion of this story.
