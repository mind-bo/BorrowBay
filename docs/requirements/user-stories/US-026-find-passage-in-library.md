---
id: US-026
title: Find the right passage in the document library
epic: EPIC-08
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: derived
source_requirements: [SR-011, SR-015, SR-074]
acceptance_cases: []
business_rules: [BR-16, BR-45, BR-47, BR-51]
nfrs: [NFR-03, NFR-09, NFR-10, NFR-13]
constraints: [ARC-02, ARC-05]
entities: [Lab document, Passage]
transitions: []
screens: [04b-library-citations, 15b-answer-evidence-fallback]
journeys: [UJ-02]
ai_capabilities: []
depends_on:
  - {id: US-001, reason: "The search finds the passages for a cited rule answer"}
open_questions: []
acceptance_criteria:
  - {id: AC-026-01, title: "Index only approved and current documents", verification: [DETERMINISTIC], covers: [SR-011, SR-015, BR-16, BR-47]}
  - {id: AC-026-02, title: "Split a document into passages that keep their place", verification: [DETERMINISTIC], covers: [BR-47]}
  - {id: AC-026-03, title: "Rebuild the same passages from the same library", verification: [DETERMINISTIC], covers: [BR-47]}
  - {id: AC-026-04, title: "Find an exact identifier or value by full text", verification: [DETERMINISTIC], covers: [SR-011, BR-45, ARC-05]}
  - {id: AC-026-05, title: "Combine two ranked lists", verification: [DETERMINISTIC], covers: [BR-45, ARC-05]}
  - {id: AC-026-06, title: "Continue with full text when embedding is not available", verification: [DETERMINISTIC], covers: [BR-51]}
  - {id: AC-026-07, title: "Continue with the combined order when reranking is not available", verification: [DETERMINISTIC], covers: [BR-51]}
  - {id: AC-026-08, title: "Do not use an outdated vector", verification: [DETERMINISTIC], covers: [BR-47, BR-51]}
  - {id: AC-026-09, title: "Find the evidence for a question in other words than the document", verification: [PROBABILISTIC], covers: [SR-011, NFR-13]}
  - {id: AC-026-10, title: "Send only search texts, question and approved passages to the hosted services", verification: [DETERMINISTIC], covers: [SR-074, BR-45, NFR-03, ARC-02]}
---

# US-026 Find the right passage in the document library

## User story

As a lab member, I want the application to find the right passage in the full document library, so that I get an answer when I do not know the document or its words.

## Value

The library is too large to read or to give to the LLM. The member asks in own words, and the application finds the few passages that matter.

## Preconditions

- The member selector shows a member.
- The document library and its search index are available to the application.

## Trigger

The member sends a question about a lab rule, an instrument or a procedure.

## Expected behavior

1. Before the first question, the application splits the approved and current documents into passages and builds the search index (BR-47).
2. For a question, the application makes a full-text search and a vector search, and it combines the two ranked lists.
3. A reranking model sets the final order of the best passages. For one search, two of the eight places stay for the best results of the full-text search. For several searches, each has its own order, and the application takes from them in turn.
4. The LLM receives a maximum of eight passages (BR-45).
5. If the embedding or the reranking is not available, the search continues without it (BR-51).

C-13 and C-14 of the contract give the sizes, the index and the order of the steps.

## Postconditions

- The index has the same content as before the question.
- The schedule is the same as before the question.

## Acceptance criteria

The user approved the scope on 2026-12-27 (Q-91). The text of each criterion, the sizes and the limits are working choices under that approval. "Hosted service" means the LLM, the embedding or the reranking.

### AC-026-01 Index only approved and current documents

- **Given** the library has current approved documents, the member notes N1, N2 and N3, and old versions of approved documents
- **When** the application builds the search index and then answers questions about the topics of the notes and of the old versions
- **Then** the index contains no passage of a note and no passage of an old version
- **And** no request to a hosted service contains a text that only a note or an old version has
- **And** no citation names a note or an old version

Verification: DETERMINISTIC

### AC-026-02 Split a document into passages that keep their place

- **Given** the library has a long document with headings, paragraphs and a table that is longer than one passage
- **When** the application splits the document into passages
- **Then** each passage has its passage ID and the title, the section and the version of the document
- **And** no passage has more than 320 words
- **And** no passage has text from two sections
- **And** each part of the split table starts with the header row of the table

Verification: DETERMINISTIC

### AC-026-03 Rebuild the same passages from the same library

- **Given** the application built the passages of the library
- **When** the application builds them again from the same library, and then from a library in which one document changed
- **Then** the first build gives the same passages with the same passage IDs
- **And** the second build changes only passages of the changed document

Verification: DETERMINISTIC

### AC-026-04 Find an exact identifier or value by full text

- **Given** a current document has a passage with an instrument ID, a part number or a value with its unit
- **When** a member asks a question that contains this ID, part number or value
- **Then** the result of the full-text search contains a passage with the same ID, part number or value

Verification: DETERMINISTIC

### AC-026-05 Combine two ranked lists

- **Given** the full-text search and the vector search each returned a ranked list of passages
- **When** the application combines the two lists
- **Then** the score of each passage is the sum of 1 / (60 + rank) over the lists that contain it
- **And** the passage with the highest score is first
- **And** passages with the same score are in the order of their passage IDs
- **And** the combined list has a maximum of 30 passages

Verification: DETERMINISTIC

### AC-026-06 Continue with full text when embedding is not available

- **Given** the embedding fails, gives no result in 10 seconds or has no usable stored vector
- **When** Maya sends a rule question that an approved document answers
- **Then** the application searches with the full text only, and Maya gets a reply without an LLM error
- **And** the server console names the fallback
- **And** the evidence of the answer names the fallback, as soon as the evidence of US-028 exists

Verification: DETERMINISTIC

### AC-026-07 Continue with the combined order when reranking is not available

- **Given** the reranking fails or gives no result in 10 seconds
- **When** Maya sends a rule question that an approved document answers
- **Then** the LLM receives the first eight passages of the combined order, and Maya gets a reply without an LLM error
- **And** the server console names the fallback
- **And** the evidence of the answer names the fallback, as soon as the evidence of US-028 exists

Verification: DETERMINISTIC

### AC-026-08 Do not use an outdated vector

- **Given** a stored vector belongs to another text of the passage or to another embedding model
- **When** the application starts and then searches the library
- **Then** the vector search does not use this vector
- **And** the server console gives the number of the vectors that are not used
- **And** the full-text search can still find the passage

Verification: DETERMINISTIC

### AC-026-09 Find the evidence for a question in other words than the document

- **Given** the search questions of the large question set, also questions in other words than the documents, and the passages that each question needs (Q-100)
- **When** the application searches the library for each question
- **Then** all passages that the question needs are among the passages that the LLM receives
- **And** the share of the questions with this result reaches the target in `docs/plan/05-test-strategy.md` section 4

Verification: PROBABILISTIC

### AC-026-10 Send only search texts, question and approved passages to the hosted services

- **Given** Maya has bookings and earlier messages in the conversation
- **When** Maya sends a rule question, and the application searches the library and composes the answer
- **Then** each request for an embedding contains only the search texts
- **And** each request for a reranking contains only the question or one search text, and approved passages
- **And** the request to compose the answer contains a maximum of eight passages, and all are approved and current
- **And** no request contains a member ID or a member name from the application, a booking or an earlier message

Verification: DETERMINISTIC

## Failure and exception scenarios

- No approved passage answers the question: US-003.
- The search index cannot be read: the turn ends with an error and Retry (BR-51). US-019 gives the behavior of Retry.
- The LLM is not available: US-019.

## Exclusions

- The text of the answer, the check of its statements and the split of a question into searches (US-027).
- The view of the searches and the candidates (US-028).
- Upload and change of documents by a member.
- The choice of the search mode by a member. The other modes exist for a comparison only.

## Open questions

No open question changes a criterion of this story.
