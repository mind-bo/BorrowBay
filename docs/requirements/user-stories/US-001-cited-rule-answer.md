---
id: US-001
title: Get a cited answer to a rule question
epic: EPIC-01
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-011, SR-012, SR-013, SR-014, SR-016, SR-017, SR-018, SR-019, SR-020, SR-074]
acceptance_cases: [U1, U4]
business_rules: [BR-16, BR-17, BR-18, BR-21, BR-24, BR-45, BR-47]
nfrs: [NFR-09, NFR-10, NFR-11, NFR-12]
constraints: [ARC-02, ARC-03, ARC-05]
entities: [Lab document, Booking]
transitions: []
screens: [01-reservation-review, 04-citations, 05-rule-answers]
journeys: [UJ-01, UJ-02]
ai_capabilities: [AI-01, AI-04]
depends_on: []
open_questions: []
acceptance_criteria:
  - {id: AC-001-01, title: "Explain the cancellation terms", verification: [PROBABILISTIC], covers: [SR-016, BR-21]}
  - {id: AC-001-02, title: "Give the oscilloscope limit and the one-hour offer", verification: [PROBABILISTIC], covers: [SR-017, BR-18, U1]}
  - {id: AC-001-03, title: "Give the camera collection point", verification: [PROBABILISTIC], covers: [SR-018, U4]}
  - {id: AC-001-04, title: "List only the supported camera accessories", verification: [PROBABILISTIC], covers: [SR-019]}
  - {id: AC-001-05, title: "Answer two rule topics in one message", verification: [PROBABILISTIC], covers: [SR-018, SR-019]}
  - {id: AC-001-06, title: "Support each statement with the retrieved passages", verification: [PROBABILISTIC], covers: [SR-074, BR-24, NFR-12]}
  - {id: AC-001-07, title: "Search only the approved documents", verification: [DETERMINISTIC], covers: [SR-011, SR-074, BR-16, ARC-05, BR-47]}
  - {id: AC-001-08, title: "Show a maximum of four ranked citations", verification: [DETERMINISTIC], covers: [SR-012, BR-17]}
  - {id: AC-001-09, title: "Identify the source of each citation", verification: [DETERMINISTIC], covers: [SR-013, BR-17]}
  - {id: AC-001-10, title: "Keep the schedule unchanged", verification: [DETERMINISTIC], covers: [SR-020, U4]}
  - {id: AC-001-11, title: "Cite only the passages that support the answer", verification: [PROBABILISTIC], covers: [SR-012, BR-17]}
  - {id: AC-001-12, title: "Answer the supported part of a question", verification: [PROBABILISTIC], covers: [BR-24, NFR-12, BR-45]}
  - {id: AC-001-13, title: "Answer all parts of a question that needs three sources", verification: [PROBABILISTIC], covers: [BR-17, BR-24, NFR-12, BR-45]}
  - {id: AC-001-14, title: "Give the LLM only the selected passages", verification: [DETERMINISTIC], covers: [SR-012, BR-45]}
  - {id: AC-001-15, title: "Show citations only for the passages that the LLM names", verification: [DETERMINISTIC], covers: [SR-012, BR-17]}
  - {id: AC-001-16, title: "Give the fixed sentence when passages match but do not answer", verification: [PROBABILISTIC], covers: [SR-014, BR-24]}
---

# US-001 Get a cited answer to a rule question

## User story

As a lab member, I want an answer to a rule question with its approved source, so that I can follow the lab rules.

## Value

The member gets the rule and its evidence in the same conversation. The member does not search the lab documents.

## Preconditions

- The member selector shows a member.
- The approved and current documents are available to the application. P1, P2, P3 and M1 are four of them (BR-16, BR-47).

## Trigger

The member sends a question about a lab rule or an instrument, for example about cancellation, booking length, camera collection or camera accessories.

## Expected behavior

1. The LLM proposes a document search for the question.
2. The application searches the approved and current documents, and ranks the matching passages (BR-45, BR-47).
3. The LLM composes the answer from the retrieved passages only. It writes statements, and it names the passages that support each statement.
4. The application shows the answer with one to four citations below it (BR-17).

The four topics in the table have one source each. US-026 and US-027 give the behavior for the other documents and for a question that needs several documents.

| Topic | Expected content | Source |
|---|---|---|
| Cancellation | Any time before the slot starts. No penalty. The slot becomes available immediately. Only the member who made the booking can cancel it | P1 |
| Oscilloscope limit | Two hours. BorrowBay offers one-hour bookings only | P2 |
| Camera collection | Front desk, lab badge | P3 |
| Camera accessories | Tripod mount, USB-C cable, close-up lens | M1 |

## Postconditions

- The answer and its citations are in the conversation.
- The schedule is the same as before the question.

## Acceptance criteria

### AC-001-01 Explain the cancellation terms

- **Given** Maya is the selected member
- **When** Maya asks "What is the cancellation policy?"
- **Then** the answer says that a member can cancel at any time before the slot starts
- **And** the answer says that there is no penalty
- **And** the answer has a citation of P1
- **And** the answer says that the slot becomes available immediately
- **And** the answer says that only the member who made the booking can cancel it

Verification: PROBABILISTIC

### AC-001-02 Give the oscilloscope limit and the one-hour offer

- **Given** Maya is the selected member
- **When** Maya asks "How long can I book the oscilloscope?"
- **Then** the answer says that the oscilloscope limit is two hours
- **And** the answer says that BorrowBay offers one-hour bookings only
- **And** the answer has a citation of P2

Verification: PROBABILISTIC

### AC-001-03 Give the camera collection point

- **Given** Maya is the selected member
- **When** Maya asks "Where do I collect the thermal camera?"
- **Then** the answer names the front desk
- **And** the answer tells the member to bring the lab badge
- **And** the answer has a citation of P3

Verification: PROBABILISTIC

### AC-001-04 List only the supported camera accessories

- **Given** Maya is the selected member
- **When** Maya asks "Which camera accessories are supported?"
- **Then** the answer lists a tripod mount, a USB-C cable and a close-up lens
- **And** the answer names no other accessory as supported
- **And** the answer has a citation of M1

Verification: PROBABILISTIC

### AC-001-05 Answer two rule topics in one message

- **Given** Maya is the selected member
- **When** Maya asks "Which accessories work with the thermal camera, and where do I collect it?"
- **Then** the answer lists the three accessories in AC-001-04
- **And** the answer names the front desk and the lab badge
- **And** the answer has a citation of M1 and a citation of P3

Verification: PROBABILISTIC

### AC-001-06 Support each statement with the retrieved passages

- **Given** the application retrieved approved passages that answer a rule question
- **When** the LLM composes the answer
- **Then** the cited passages support each statement about a lab rule in the answer

Verification: PROBABILISTIC

### AC-001-07 Search only the approved documents

- **Given** the LLM proposed a document search for a rule question
- **When** the application searches the documents
- **Then** each retrieved passage comes from an approved and current document
- **And** the LLM receives no document text except the retrieved passages

Verification: DETERMINISTIC

### AC-001-08 Show a maximum of four ranked citations

- **Given** the LLM composed an answer whose statements name passages
- **When** the application shows the answer
- **Then** a maximum of four citations is below the answer
- **And** the citations are in the order of the search
- **And** each citation belongs to a statement that the answer shows

Verification: DETERMINISTIC

### AC-001-09 Identify the source of each citation

- **Given** an answer has a citation of P1 and a citation of M1
- **When** the application shows the answer
- **Then** the citation of P1 shows the ID P1 and identifies the source as a policy
- **And** the citation of M1 shows the ID M1 and identifies the source as a manual

Verification: DETERMINISTIC

### AC-001-10 Keep the schedule unchanged

- **Given** the schedule contains B101, B102 and B201 as active bookings
- **When** the application answers a rule question about cancellation or camera collection
- **Then** B101, B102 and B201 stay active with the same data
- **And** the schedule contains no new booking
- **And** no review opens

Verification: DETERMINISTIC

### AC-001-11 Cite only the passages that support the answer

- **Given** a search retrieved a passage of P3 and a passage of M1 for the question "Where do I collect the thermal camera?"
- **When** the application shows the answer
- **Then** the answer has a citation of P3
- **And** the answer has no citation of M1

Verification: PROBABILISTIC

### AC-001-12 Answer the supported part of a question

- **Given** the approved documents give the collection point and do not say if a member can take a camera home
- **When** Maya asks "Where do I collect the thermal camera, and can I take it home overnight?"
- **Then** the answer names the front desk and the lab badge
- **And** the answer says that the rest is not in the lab documents
- **And** the answer has a citation of P3

Verification: PROBABILISTIC

### AC-001-13 Answer all parts of a question that needs three sources

- **Given** P1, P3 and M1 each answer one part of a question
- **When** Maya asks "What is the cancellation policy, where do I collect the thermal camera, and which accessories does it support?"
- **Then** the answer gives the cancellation terms of P1
- **And** the answer names the collection point of P3
- **And** the answer lists the accessories of M1
- **And** the answer has a citation of P1, a citation of P3 and a citation of M1
- **And** the answer does not ask Maya to send a part of the question again

Verification: PROBABILISTIC

### AC-001-14 Give the LLM only the selected passages

- **Given** more than eight approved passages match a question
- **When** the application completes the document search
- **Then** the LLM receives the text of the eight passages with the highest rank only
- **And** the LLM receives the ID, the source type, the title, the section, the scope and the effective date of each of these passages

Verification: DETERMINISTIC

### AC-001-15 Show citations only for the passages that the LLM names

- **Given** the search retrieved a passage of P3 and a passage of M1
- **And** the LLM composed an answer and named only P3 as its source
- **When** the application shows the answer
- **Then** the answer has a citation of P3 and no citation of M1

Verification: DETERMINISTIC

### AC-001-16 Give the fixed sentence when passages match but do not answer

- **Given** passages of P1, P3 and M1 match the question, and none of them answers it
- **When** Maya asks "Can I cancel the insurance for the thermal camera and its accessories at the front desk?"
- **Then** the answer is "I couldn’t find that in the lab documents."
- **And** the answer does not ask Maya to send a new question

Verification: PROBABILISTIC

## Failure and exception scenarios

- No approved passage answers the question: US-003.
- The LLM is not available, or its response is not valid, in one of the calls of the turn: US-019. A failure of the check of an answer: US-027.
- The embedding or the reranking is not available: US-026.
- The question refers to the last instrument, for example "Where do I collect it?": US-015.

## Exclusions

- The passage text below a citation (US-002).
- Bookings of two hours. An answer from P2 does not change the one-hour offer (BR-18).
- Answers from member note N1 (US-003).
- The search in the full library (US-026), the check of each statement (US-027) and the view of how an answer was found (US-028).

## Open questions

No open question changes a criterion of this story.
