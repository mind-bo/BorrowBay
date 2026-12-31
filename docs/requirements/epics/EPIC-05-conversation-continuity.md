# EPIC-05 Conversation continuity

Structure approved by the user on 2026-12-24.

## Outcome

A member continues one conversation through references, missing details, replaced reviews and LLM failures.

## In scope

Session context, questions for missing details, the end of a review by a new message, the waiting state, failures and the operation check.

## Out of scope

Conversation history across sessions. More agents.

The product exclusions in `source-analysis.md` section 8 also apply.

## Stories

The files are in `../user-stories/`. "Open questions" lists the open questions that can affect the story.

| ID | Title | Source requirements | Business rules | Open questions |
|---|---|---|---|---|
| US-015 | Refer to the last instrument, date and slot | SR-001, SR-003 | BR-23, BR-38 | - |
| US-016 | Supply a missing instrument or time | SR-004 | BR-23, BR-39, BR-46 | - |
| US-017 | Send a new message while a review is open | SR-043, SR-044, SR-045 | BR-08, BR-10, BR-11, BR-36, BR-38, BR-42 | - |
| US-018 | See that a request is in progress | SR-010 | - | - |
| US-019 | Retry after an LLM failure | SR-006, SR-007, SR-014, SR-042 | BR-11, BR-22, BR-28, BR-29, BR-31, BR-32, BR-34, BR-40, BR-41 | - |
| US-020 | Run only one checked operation for each message | SR-002, SR-008, SR-009 | BR-08, BR-19, BR-28, BR-29 | - |

## Source points replaced or extended

The PRD and the domain model do not change. For these points, the rule in this backlog applies.

| Source | The source says | This backlog says | Rule | Stories |
|---|---|---|---|---|
| SRC-03 §4 | The LLM returns one operation or names the missing details | The LLM can also report that a message fits no operation or requests two or more. The application then runs none | BR-28, BR-29 | US-020, US-019 |
| SRC-03 §5 | No timeout value and no limit for Retry | 30 seconds for each LLM call. Retry has no limit. US-027 has the limit for a full turn | BR-32 | US-019 |
| SRC-01 "What the first release covers" | Three instruments | 12 instruments. The reply for an unknown instrument and the question for a missing instrument give the full list (Q-93) | BR-29, BR-39 | US-016, US-020 |
| SRC-03 §4 | A rule question has two LLM calls | A maximum of four LLM calls (Q-97) | BR-51 | US-018, US-019 |
| SRC-03 §5 | No rule for a late reply, an earlier error or an empty answer | The application discards a late reply. An earlier error loses Retry. An answer is not valid if it is empty, or if a statement names no passage or a passage that the LLM did not receive | BR-31, BR-40, BR-41 | US-019 |
| SRC-03 §3 and §5 | No list of the requests that set the context | A request that names an instrument or a valid slot sets that value | BR-38 | US-015 |
| SRC-03 §5 | No rule for two missing details | One question for the two details | BR-39 | US-016 |
| SRC-05 `02-start` | Send is available with an empty input | Send with an empty input sends nothing | BR-42 | US-017 |
| SRC-04 D04 and D05, SRC-06, SRC-07, SRC-05 `12-replaced-review` | A new request closes the review | Each new message closes the review | BR-11 | US-017 |
| SRC-03 §5 | No rule for the context after a refused request or a cancellation review | A refused request, or an availability question that breaks a slot rule, clears the last date and slot. A cancellation review sets the context when it opens | BR-38 | US-015 |
| SRC-03 §5 | An answer to a question continues the request, without a lifetime | The unfinished request waits for the next message only (Q-68) | BR-23 | US-015, US-016 |
| SRC-03 §4 | A document search has a question only | It can also name one instrument, which sets the context (Q-69) | BR-38 | US-015 |
| SRC-03 §5 | No rule for the context of a Retry | Retry restores the context from before the failed attempt (Q-74) | BR-34 | US-019 |
