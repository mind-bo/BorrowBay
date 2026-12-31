---
id: US-019
title: Retry after an LLM failure
epic: EPIC-05
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: mixed
source_requirements: [SR-006, SR-007, SR-014, SR-042]
acceptance_cases: [U14]
business_rules: [BR-11, BR-22, BR-28, BR-29, BR-31, BR-32, BR-34, BR-40, BR-41]
nfrs: [NFR-04, NFR-05, NFR-06, NFR-09, NFR-10]
constraints: [ARC-01, ARC-02, ARC-03]
entities: [Member, Booking, Session, Pending action]
transitions: []
screens: [13-model-unavailable, 13b-invalid-reply, 13c-retrying, 14d-no-answer-message]
journeys: [UJ-07]
ai_capabilities: []
depends_on:
  - {id: US-018, reason: "An error replaces the waiting state, and Retry shows it again"}
open_questions: []
acceptance_criteria:
  - {id: AC-019-01, title: "Show an error and Retry when the LLM is not available", verification: [DETERMINISTIC], covers: [SR-006, NFR-05, U14]}
  - {id: AC-019-02, title: "Show an error and Retry after a timeout", verification: [DETERMINISTIC], covers: [SR-006, NFR-05, BR-32]}
  - {id: AC-019-03, title: "Show an error and Retry for a response that is not valid", verification: [DETERMINISTIC], covers: [SR-007, NFR-05, NFR-06]}
  - {id: AC-019-04, title: "Show an error and Retry when the compose call fails", verification: [DETERMINISTIC], covers: [SR-006, NFR-05]}
  - {id: AC-019-05, title: "Keep the schedule unchanged after a failure", verification: [DETERMINISTIC], covers: [SR-006, SR-007, BR-22, NFR-05, U14]}
  - {id: AC-019-06, title: "Repeat the same message with Retry", verification: [DETERMINISTIC], covers: [SR-006, SR-007]}
  - {id: AC-019-07, title: "Keep the earlier review closed when the new message fails", verification: [DETERMINISTIC], covers: [BR-11, BR-22]}
  - {id: AC-019-08, title: "Confirm a reservation while the LLM is not available", verification: [DETERMINISTIC], covers: [SR-042, NFR-04]}
  - {id: AC-019-09, title: "Confirm a cancellation while the LLM is not available", verification: [DETERMINISTIC], covers: [SR-042, NFR-04]}
  - {id: AC-019-10, title: "Use Back while the LLM is not available", verification: [DETERMINISTIC], covers: [SR-042, BR-22, NFR-04]}
  - {id: AC-019-11, title: "Show an error for an empty answer from the compose call", verification: [DETERMINISTIC], covers: [SR-007, BR-41]}
  - {id: AC-019-12, title: "Offer Retry again after a failed Retry", verification: [DETERMINISTIC], covers: [SR-006, BR-32]}
  - {id: AC-019-13, title: "Remove Retry from an earlier error", verification: [DETERMINISTIC], covers: [BR-40]}
  - {id: AC-019-14, title: "Discard a reply that arrives after the timeout", verification: [DETERMINISTIC], covers: [BR-31]}
  - {id: AC-019-15, title: "Show an error for an answer that names no passage", verification: [DETERMINISTIC], covers: [SR-007, NFR-06, BR-41]}
  - {id: AC-019-16, title: "Show an error for an answer that names a passage that the search did not return", verification: [DETERMINISTIC], covers: [SR-007, NFR-06, BR-41]}
  - {id: AC-019-17, title: "Accept the fixed sentence without a named passage", verification: [DETERMINISTIC], covers: [SR-014, BR-41]}
---

# US-019 Retry after an LLM failure

## User story

As a lab member, I want to retry a message after an LLM failure, so that I can continue with the same bookings.

## Value

A failure of the external LLM does not change a booking. The member can still complete or leave an open review.

## Preconditions

- The member selector shows a member.

## Trigger

One of these events occurs:

- The LLM API times out or is not available while the application handles a message.
- The LLM response is not valid.
- The member selects Confirm or Back while the LLM is not available.

## Expected behavior

1. The application shows an error in the position of the reply.
2. The error says that the bookings did not change. It offers Retry.
3. When the member selects Retry, the application handles the same message again, with the context from before the failed attempt (BR-34). The member does not type it again.
4. During the retry, the pane shows the waiting state (US-018).

This behavior applies to each LLM call. A rule question has more than one call. The first call proposes the search, and the compose call writes the answer and names its passages. BR-41 says when this answer is not valid. A failure of the call that plans the searches is not an error for the member. US-027 gives its behavior, and also the behavior when the check of an answer fails.

Confirm and Back do not use the LLM. They give their usual results while the LLM is not available.

## Postconditions

- After a failure, the schedule is the same as before the message.
- After a failure, no review is open. The message closed an earlier review before the failure (US-017).

## Acceptance criteria

The criteria use the starting schedule in `business-rules.md`, unless a criterion gives other data. Maya is the selected member.

### AC-019-01 Show an error and Retry when the LLM is not available

- **Given** the LLM API is not available
- **When** Maya sends "Is the thermal camera free tomorrow at 10 am?"
- **Then** the conversation shows an error in the position of the reply
- **And** the error says that the bookings did not change
- **And** the error offers Retry

Verification: DETERMINISTIC

### AC-019-02 Show an error and Retry after a timeout

- **Given** Maya sent a message and the reply is pending
- **When** an LLM call gives no response for 30 seconds
- **Then** the conversation shows an error in the position of the reply
- **And** the error says that the bookings did not change
- **And** the error offers Retry

Verification: DETERMINISTIC

### AC-019-03 Show an error and Retry for a response that is not valid

- **Given** Maya sent a message and the reply is pending
- **When** the LLM response contains no operation from SRC-03 §4, names no missing detail and gives no result in BR-28 or BR-29
- **Then** the conversation shows an error in the position of the reply
- **And** the error says that the bookings did not change
- **And** the error offers Retry
- **And** no review opens

Verification: DETERMINISTIC

### AC-019-04 Show an error and Retry when the compose call fails

- **Given** Maya sent "Where do I collect the thermal camera?"
- **And** the first LLM call proposed a document search
- **When** the compose call times out or the LLM API is not available
- **Then** the conversation shows an error that offers Retry
- **And** the error says that the bookings did not change
- **And** the conversation does not show "I couldn’t find that in the lab documents."

Verification: DETERMINISTIC

### AC-019-05 Keep the schedule unchanged after a failure

- **Given** the schedule contains B101, B102 and B201 as active bookings
- **When** Maya sends "Reserve the thermal camera tomorrow at 10 am." and the LLM fails as in AC-019-01 to AC-019-03
- **Then** the schedule contains no new booking
- **And** B101, B102 and B201 stay active with the same data

Verification: DETERMINISTIC

### AC-019-06 Repeat the same message with Retry

- **Given** the message "Is LOG-01 free tomorrow at 10 am?" ended with an error that offers Retry
- **And** the LLM is available again
- **When** Maya selects Retry
- **Then** the application handles the same message again, and Maya does not type it
- **And** the waiting state replaces the error while the reply is pending
- **And** the conversation shows the message one time only

Verification: DETERMINISTIC

### AC-019-07 Keep the earlier review closed when the new message fails

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **And** the LLM API is not available
- **When** Maya sends "Where do I collect it?" and the conversation shows the error
- **Then** the review stays closed and has no Back and no Confirm
- **And** the schedule contains no new booking

Verification: DETERMINISTIC

### AC-019-08 Confirm a reservation while the LLM is not available

- **Given** Maya has an open review to reserve CAM-01 tomorrow at 10:00
- **And** the slot has no active booking
- **And** the LLM API is not available
- **When** Maya selects Confirm
- **Then** the schedule contains one new active booking for Maya and CAM-01 at 10:00
- **And** the result shows the new booking ID and no LLM error

Verification: DETERMINISTIC

### AC-019-09 Confirm a cancellation while the LLM is not available

- **Given** Maya has an open cancellation review for B101
- **And** the LLM API is not available
- **When** Maya selects Confirm
- **Then** B101 is cancelled
- **And** the result shows the cancellation status and no LLM error

Verification: DETERMINISTIC

### AC-019-10 Use Back while the LLM is not available

- **Given** Maya has an open review to reserve CAM-01 at 10:00 or to cancel B101
- **And** the LLM API is not available
- **When** Maya selects Back
- **Then** the review is closed, and the conversation shows no LLM error
- **And** the schedule contains no new booking
- **And** B101 stays active with the same data

Verification: DETERMINISTIC

### AC-019-11 Show an error for an empty answer from the compose call

- **Given** Maya sent "Where do I collect the thermal camera?"
- **And** the first LLM call proposed a document search
- **When** the compose call gives an empty answer
- **Then** the conversation shows an error that offers Retry
- **And** the error says that the bookings did not change
- **And** the conversation shows no rule answer and no citation

Verification: DETERMINISTIC

### AC-019-12 Offer Retry again after a failed Retry

- **Given** a message of Maya ended with an error, and the LLM API is not available
- **When** Maya selects Retry three times, each time after the error appears again
- **Then** the conversation shows the error with Retry after each attempt

Verification: DETERMINISTIC

### AC-019-13 Remove Retry from an earlier error

- **Given** a message of Maya ended with an error that offers Retry
- **When** Maya sends a new message
- **Then** the earlier error stays in the conversation without Retry

Verification: DETERMINISTIC

### AC-019-14 Discard a reply that arrives after the timeout

- **Given** Maya sent "Reserve the thermal camera tomorrow at 10 am.", and the conversation shows the error after a timeout
- **When** the LLM response to that message arrives
- **Then** the conversation still shows the error with Retry
- **And** no review opens

Verification: DETERMINISTIC

### AC-019-15 Show an error for an answer that names no passage

- **Given** Maya sent "Where do I collect the thermal camera?"
- **And** the search retrieved a passage of P3
- **When** the compose call gives an answer that is not the fixed not-found sentence and names no passage
- **Then** the conversation shows an error that offers Retry
- **And** the error says that the bookings did not change
- **And** the conversation shows no rule answer and no citation

Verification: DETERMINISTIC

### AC-019-16 Show an error for an answer that names a passage that the search did not return

- **Given** Maya sent "Where do I collect the thermal camera?"
- **And** the search retrieved a passage of P3 and a passage of M1
- **When** the compose call gives an answer that names P3 and P2
- **Then** the conversation shows an error that offers Retry
- **And** the error says that the bookings did not change
- **And** the conversation shows no rule answer and no citation

Verification: DETERMINISTIC

### AC-019-17 Accept the fixed sentence without a named passage

- **Given** the search retrieved a passage that does not answer the question of Maya
- **When** the compose call gives the fixed sentence "I couldn’t find that in the lab documents." and names no passage
- **Then** the conversation shows the fixed sentence
- **And** the conversation shows no error

Verification: DETERMINISTIC

## Failure and exception scenarios

- The slot is taken at Confirm while the LLM is not available: US-010.
- The booking is no longer active at Confirm while the LLM is not available: US-014.
- The LLM proposes one of the five operations with a value that has a correct form but is not permitted, for example an unknown instrument: US-020. A value without a correct form, for example the time 25:00, makes the response not valid (BR-41).
- The local application does not answer: BR-34.
- The full turn takes longer than its limit: US-027.
- The embedding or the reranking is not available: US-026. This is not an LLM failure.
- The member sends a new message after the error and does not select Retry: US-018 makes Send available.

## Exclusions

- Answers without the LLM. The application gives no rule answer and no schedule answer to a message while the LLM is not available.
- An automatic retry. The member selects Retry.
- The request log entry for a failed turn (US-024).
- A failure of the schedule storage (US-004 to US-006, US-008, US-009, US-012, US-013, US-022).

## Open questions

No open question changes a criterion of this story.
