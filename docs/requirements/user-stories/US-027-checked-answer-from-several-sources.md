---
id: US-027
title: Get a checked answer from several sources
epic: EPIC-08
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: derived
source_requirements: [SR-012, SR-013, SR-014, SR-074]
acceptance_cases: []
business_rules: [BR-17, BR-22, BR-24, BR-32, BR-41, BR-45, BR-47, BR-48, BR-49, BR-51]
nfrs: [NFR-05, NFR-06, NFR-09, NFR-10, NFR-13, NFR-14]
constraints: [ARC-01, ARC-03]
entities: [Lab document, Passage]
transitions: []
screens: [04b-library-citations, 05b-checked-answer]
journeys: [UJ-02]
ai_capabilities: [AI-04, AI-05, AI-06]
depends_on:
  - {id: US-001, reason: "A checked answer is a cited rule answer with one more step"}
  - {id: US-002, reason: "A citation of the library opens in the same way as each other citation"}
  - {id: US-026, reason: "The answer uses the passages that the library search finds"}
open_questions: []
acceptance_criteria:
  - {id: AC-027-01, title: "Use one to three searches", verification: [DETERMINISTIC], covers: [BR-51]}
  - {id: AC-027-02, title: "Answer each part of a question that needs several documents", verification: [PROBABILISTIC], covers: [BR-24, BR-45, NFR-13]}
  - {id: AC-027-03, title: "Apply the rule for the instrument before the general rule", verification: [PROBABILISTIC], covers: [BR-48, NFR-13]}
  - {id: AC-027-04, title: "Apply the stricter safety rule", verification: [PROBABILISTIC], covers: [BR-48, NFR-13]}
  - {id: AC-027-05, title: "Remove a statement that the check does not support", verification: [DETERMINISTIC], covers: [BR-49, NFR-06]}
  - {id: AC-027-06, title: "Give the fixed sentence if no statement is left", verification: [DETERMINISTIC], covers: [SR-014, BR-49]}
  - {id: AC-027-07, title: "Show an error with Retry if the check fails", verification: [DETERMINISTIC], covers: [BR-22, BR-49, NFR-05]}
  - {id: AC-027-08, title: "Give correct and complete answers, and the fixed sentence where no document answers", verification: [PROBABILISTIC], covers: [SR-014, SR-074, BR-24, NFR-13]}
  - {id: AC-027-09, title: "Make at most four LLM calls, and end the turn after 90 seconds with the LLM error and Retry", verification: [DETERMINISTIC], covers: [BR-32, BR-51, NFR-05, NFR-14]}
  - {id: AC-027-10, title: "Open a citation and see title, section, version and passage", verification: [DETERMINISTIC], covers: [SR-013, BR-17, BR-47]}
---

# US-027 Get a checked answer from several sources

## User story

As a lab member, I want one checked answer when my question needs several documents, so that I do not ask each part separately or compare the rules myself.

## Value

The answer names the rule that applies to the instrument. The application removes a statement that its source does not support, so the member can trust each statement.

## Preconditions

- The member selector shows a member.
- The document library and its search index are available to the application.

## Trigger

The member sends a rule question. It can have several parts, or several documents can have a rule for it.

## Expected behavior

1. The LLM splits the question into one to three searches (BR-51).
2. The application searches the library for each of them (US-026).
3. The LLM composes statements, and each statement names its passages (BR-24). BR-48 says which rule applies if two documents differ.
4. An LLM call checks each statement against the passages that it names (BR-49).
5. The application removes each statement that the check does not support, and shows the rest with its citations (BR-17).
6. The member can open a citation and see the place of the passage in its document.

The number of LLM calls is fixed. The LLM starts no search and no second round by itself.

## Postconditions

- The answer contains only statements that passed the check, and the sentence for the rest if one applies.
- The schedule is the same as before the question.

## Acceptance criteria

The user approved the scope on 2026-12-27 (Q-91). The text of each criterion, the sizes and the limits are working choices under that approval. Maya is the selected member.

### AC-027-01 Use one to three searches

- **Given** Maya sent a rule question
- **When** the LLM plans one, two or three searches, or the plan fails or is not valid
- **Then** the application makes each planned search, and never more than three
- **And** after a plan that failed or is not valid, the application makes one search with the question
- **And** a failed plan gives no LLM error

Verification: DETERMINISTIC

### AC-027-02 Answer each part of a question that needs several documents

- **Given** the questions of the large question set that need two or more documents (Q-100)
- **When** a member asks each question
- **Then** the answer answers each part of the question
- **And** each part has a citation of a passage that supports it
- **And** the share of the questions with this result reaches the target in `docs/plan/05-test-strategy.md` section 4

Verification: PROBABILISTIC

### AC-027-03 Apply the rule for the instrument before the general rule

- **Given** the questions of the large question set for which a rule for one instrument differs from a rule for the full lab (Q-100)
- **When** a member asks each question
- **Then** the answer applies the rule for the instrument
- **And** the answer says which rule applies and to which instrument
- **And** the share of the questions with this result reaches the target in `docs/plan/05-test-strategy.md` section 4

Verification: PROBABILISTIC

### AC-027-04 Apply the stricter safety rule

- **Given** the questions of the large question set for which two current documents have a safety rule, and one is stricter (Q-100)
- **When** a member asks each question
- **Then** the answer applies the stricter safety rule
- **And** the answer says that the stricter rule applies
- **And** the share of the questions with this result reaches the target in `docs/plan/05-test-strategy.md` section 4

Verification: PROBABILISTIC

### AC-027-05 Remove a statement that the check does not support

- **Given** the LLM composed two statements, and each names a different passage
- **And** the check supports the first statement and does not support the second statement
- **When** the application shows the answer
- **Then** the answer contains the first statement and its citation
- **And** the answer does not contain the second statement or its citation
- **And** the answer ends with "I couldn’t confirm the rest in the lab documents."
- **And** the answer does not contain "The rest is not in the lab documents."

Verification: DETERMINISTIC

### AC-027-06 Give the fixed sentence if no statement is left

- **Given** the LLM composed one or more statements, and the check supports none of them
- **When** the application shows the answer
- **Then** the answer is "I couldn’t find that in the lab documents."
- **And** the answer has no citation and no other sentence

Verification: DETERMINISTIC

### AC-027-07 Show an error with Retry if the check fails

- **Given** the schedule contains B101, B102 and B201 as active bookings
- **And** the LLM composed an answer to a question of Maya
- **When** the check of the answer times out, is not available or gives a result that is not valid
- **Then** the conversation shows an error that offers Retry
- **And** the error says that the bookings did not change
- **And** the conversation shows no part of the unchecked answer
- **And** B101, B102 and B201 stay active with the same data

Verification: DETERMINISTIC

### AC-027-08 Give correct and complete answers, and the fixed sentence where no document answers

- **Given** all questions of the large question set, with and without an answer in the library (Q-100)
- **When** a member asks each question
- **Then** the answer to a question with an answer has all facts that are needed, no wrong fact and no statement without support
- **And** the answer to a question without an answer is the fixed sentence
- **And** the share of the questions with the correct result reaches the targets in `docs/plan/05-test-strategy.md` section 4

Verification: PROBABILISTIC

### AC-027-09 Make at most four LLM calls, and end the turn after 90 seconds with the LLM error and Retry

- **Given** Maya sent a rule question
- **When** the application handles the question, and the turn has no reply 90 seconds after its start
- **Then** the application made a maximum of four LLM calls for the turn
- **And** the conversation shows the LLM error with Retry
- **And** the conversation shows no answer from this turn, also if a result arrives later
- **And** the bookings did not change

Verification: DETERMINISTIC

### AC-027-10 Open a citation and see title, section, version and passage

- **Given** an answer has a closed citation of a passage from a long document of the library
- **When** the member opens the citation
- **Then** the citation shows the title, the section and the version of the document
- **And** the citation shows the source type and the source ID
- **And** the passage has the same words as the stored passage

Verification: DETERMINISTIC

## Failure and exception scenarios

- The passages do not answer the question: US-003.
- The LLM is not available, or the composed answer is not valid: US-019.
- The embedding or the reranking is not available: US-026.
- The answer covers only a part of the question: BR-45 gives the sentence for the rest.

## Exclusions

- More than four citations. An answer that needs more sources is not valid (BR-41).
- A second round of searches and tools that the LLM starts by itself.
- The reasoning text of the LLM. The application does not show, store or log it.
- The choice of the LLM settings by a member.
- Checks of the LLM for a schedule answer. Schedule answers come from the schedule.

## Open questions

No open question changes a criterion of this story.
