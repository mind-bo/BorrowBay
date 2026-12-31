---
id: US-018
title: See that a request is in progress
epic: EPIC-05
actor: Lab member
status: APPROVED
priority: UNASSIGNED
derivation: explicit
source_requirements: [SR-010]
acceptance_cases: []
business_rules: []
nfrs: [NFR-09, NFR-10]
constraints: []
entities: [Session]
transitions: []
screens: [03-waiting, 13-model-unavailable, 13c-retrying]
journeys: [UJ-01, UJ-07]
ai_capabilities: []
depends_on: []
open_questions: []
acceptance_criteria:
  - {id: AC-018-01, title: "Show the message and a waiting state", verification: [DETERMINISTIC], covers: [SR-010]}
  - {id: AC-018-02, title: "Send no second message while the reply is pending", verification: [DETERMINISTIC], covers: [SR-010]}
  - {id: AC-018-03, title: "Let the member type while the reply is pending", verification: [DETERMINISTIC], covers: [SR-010]}
  - {id: AC-018-04, title: "Keep the waiting state until a rule question has its answer", verification: [DETERMINISTIC], covers: [SR-010]}
  - {id: AC-018-05, title: "End the waiting state when the reply arrives", verification: [DETERMINISTIC], covers: [SR-010]}
  - {id: AC-018-06, title: "End the waiting state when the request fails", verification: [DETERMINISTIC], covers: [SR-010]}
---

# US-018 See that a request is in progress

## User story

As a lab member, I want to see that my request is in progress, so that I do not send it again.

## Value

The member knows that the application received the message. The member can prepare the next message during the wait.

## Preconditions

- The member selector shows a member.
- No reply is pending.

## Trigger

The member sends a message.

## Expected behavior

1. The conversation shows the message of the member.
2. The pane shows a waiting state in the position of the reply.
3. Send is disabled while the reply is pending. The member can continue to type.
4. When the reply or an error arrives, it replaces the waiting state. Send is available again.

A rule question needs more than one LLM call in one turn. The reply is pending until the last call ends.

## Postconditions

- The conversation shows the reply or the error in the position of the waiting state.
- The member can send the next message.

## Acceptance criteria

Maya is the selected member.

### AC-018-01 Show the message and a waiting state

- **Given** no reply is pending
- **When** Maya sends "Is the thermal camera free tomorrow at 10 am?"
- **Then** the conversation shows the message
- **And** the pane shows a waiting state after the message while the reply is pending

Verification: DETERMINISTIC

### AC-018-02 Send no second message while the reply is pending

- **Given** Maya sent a message and the reply is pending
- **When** Maya types a second message and selects Send
- **Then** Send is disabled, and the application does not send the second message
- **And** the conversation does not show the second message

Verification: DETERMINISTIC

### AC-018-03 Let the member type while the reply is pending

- **Given** Maya sent a message and the reply is pending
- **When** Maya types text in the message input
- **Then** the message input accepts and shows the text

Verification: DETERMINISTIC

### AC-018-04 Keep the waiting state until a rule question has its answer

- **Given** Maya sent "Where do I collect the thermal camera?"
- **When** the first LLM call is complete and a later LLM call is still pending
- **Then** the pane still shows the waiting state
- **And** Send is still disabled

Verification: DETERMINISTIC

### AC-018-05 End the waiting state when the reply arrives

- **Given** Maya sent a message and the pane shows the waiting state
- **When** the reply arrives
- **Then** the reply replaces the waiting state
- **And** Send is available

Verification: DETERMINISTIC

### AC-018-06 End the waiting state when the request fails

- **Given** Maya sent a message and the pane shows the waiting state
- **When** the application shows an error because the LLM failed
- **Then** the error replaces the waiting state
- **And** Send is available

Verification: DETERMINISTIC

## Failure and exception scenarios

- The LLM is not available, or its response is not valid: US-019.
- The member selects Retry after a failure: US-019.
- The member changes while a reply is pending: US-021.
- The member selects Reset while a reply is pending: US-022.
- The member selects Send with an empty input: US-017.

## Exclusions

- A target for the response time. No source sets one. US-019 has the limit for one LLM call, and US-027 has the limit for a full turn.
- A display of the remaining time or of the internal steps while the reply is pending. US-028 shows how an answer was found, after the answer.
- A control to stop a pending request.
- A waiting state for Confirm and Back. These buttons do not wait for the LLM (US-019).

## Open questions

No open question changes a criterion of this story.
