# Dependencies

Status: corrected after the independent verification and the re-verification.

## Logical dependencies

Story A depends on story B if the main outcome of A cannot occur, or has no meaning, without the behavior of B. A dependency is not a build order.

| Story | Depends on | Reason |
|---|---|---|
| US-002 | US-001 | A source passage belongs to a citation of a rule answer |
| US-003 | US-001 | The fixed sentence is the other result of the same document search |
| US-008 | US-007 | A refusal is the other result of the checks before a reservation review |
| US-009 | US-007 | Confirm applies the change on an open reservation review |
| US-010 | US-007 | The conflict occurs on an open reservation review |
| US-010 | US-009 | The conflict is the other result of Confirm |
| US-011 | US-007 | Back closes an open reservation review |
| US-013 | US-012 | Confirm applies the change on an open cancellation review |
| US-014 | US-012 | The conflict occurs on an open cancellation review |
| US-014 | US-013 | The conflict is the other result of Confirm |
| US-015 | US-004 | An availability check supplies an instrument, a date and a slot for a later reference |
| US-015 | US-007 | A reservation review supplies an instrument, a date and a slot for a later reference |
| US-016 | US-004 | The answer to a question can complete an availability check |
| US-016 | US-007 | The answer to a question can complete a reservation request |
| US-017 | US-007 | A new message can close an open reservation review |
| US-017 | US-012 | A new message can close an open cancellation review |
| US-019 | US-018 | An error replaces the waiting state, and Retry shows it again |
| US-020 | US-001 | A document search is one of the five operations |
| US-020 | US-004 | An availability check is one of the five operations |
| US-020 | US-005 | A booking list is one of the five operations |
| US-020 | US-006 | A lookup by ID is a booking list with an ID |
| US-020 | US-007 | A proposed reservation can open a review only |
| US-020 | US-012 | A proposed cancellation can open a review only |
| US-021 | US-007 | A switch can close an open reservation review |
| US-021 | US-012 | A switch can close an open cancellation review |
| US-022 | US-009 | A Reset removes the bookings that members confirmed |
| US-022 | US-013 | A Reset restores a starting booking that a member cancelled |
| US-024 | US-009 | Confirm of a reservation is a turn, and it supplies the ID of the new booking |
| US-024 | US-011 | Back on a reservation review is a turn |
| US-024 | US-012 | Back on a cancellation review is a turn |
| US-024 | US-013 | Confirm of a cancellation is a turn, and it supplies the ID of the cancelled booking |
| US-024 | US-020 | A member message is a turn. The check of its operation supplies the proposed operation and the decision |
| US-025 | US-024 | The export contains the entries that the application records for each turn |

Stories without a dependency: US-001, US-004, US-005, US-006, US-007, US-012, US-018, US-023.

The dependencies of the stories contain no cycle.

## Dependencies of single criteria

A criterion in this table needs the behavior of one more story for its check. The main outcome of its own story does not need it. The table omits stories that are already a direct or an indirect dependency of the story. The selected member at the start of a check is test data. A criterion does not need US-021 for it.

Two stories can need each other here, for example US-007 and US-009. This is not a cycle of the stories.

| Criterion | Needs |
|---|---|
| AC-004-07 | US-009 |
| AC-004-10 | US-016 |
| AC-005-04, AC-005-06 | US-013 |
| AC-005-05, AC-005-08, AC-005-11 | US-009 |
| AC-006-06 | US-009 |
| AC-006-08 | US-013 |
| AC-007-08 | US-004 |
| AC-007-09 | US-009 |
| AC-008-09 | US-004, US-009 |
| AC-009-08 | US-013 |
| AC-012-05, AC-012-12 | US-013 |
| AC-012-18 | US-009 |
| AC-013-04 | US-004 |
| AC-013-05 | US-005 |
| AC-013-10 | US-009 |
| AC-014-03 | US-009 |
| AC-015-04 | US-013 |
| AC-015-01, AC-015-05, AC-015-11 | US-001 |
| AC-015-08 | US-012 |
| AC-015-09 | US-009, US-011, US-017 |
| AC-015-13, AC-015-15 | US-008 |
| AC-015-14 | US-005, US-006 |
| AC-017-01 | US-001 |
| AC-017-02 | US-005 |
| AC-017-07 | US-008 |
| AC-018-04 | US-001 |
| AC-018-06 | US-019 |
| AC-019-04, AC-019-11, AC-019-15, AC-019-16 | US-001 |
| AC-019-17 | US-003 |
| AC-019-07 | US-017 |
| AC-019-08 | US-009 |
| AC-019-09 | US-013 |
| AC-019-10 | US-011, US-012 |
| AC-021-04, AC-021-09, AC-021-10 | US-005 |
| AC-021-08 | US-009 |
| AC-023-05 | US-021, US-022 |
| AC-023-07 | US-007 |
| AC-023-08 | US-006 |
| AC-024-01 | US-008, US-016 |
| AC-024-04, AC-024-12, AC-024-19 | US-019 |
| AC-024-06 | US-021, US-022 |
| AC-024-09 | US-008 |
| AC-024-11 | US-010 |
| AC-024-14, AC-024-15, AC-024-17 | US-022 |

## Dependencies on content, configuration and external services

| Item | Necessary for | State | Reference |
|---|---|---|---|
| Hosted API with an open-source LLM | Each story that handles a member message | OpenRouter is the provider. The model is a black box for this backlog. The evaluation runs and the release record need the model ID | ARC-01, NFR-08, Q-64 |
| Time before an LLM timeout | US-019 | 30 seconds for each call | BR-32 |
| Passage text of P1 and M1 | US-001, US-002 | Approved | SRC-03 §6 |
| Passage text of P2 and P3 | US-001, US-002 | Approved | `business-rules.md` |
| Text of member note N1 | US-003 | Written. The document is not approved for answers | `business-rules.md` |
| Date of the demo clock | US-007, US-023 | January 14, 2027 | BR-03 |
| Starting schedule | US-022 and the criteria that use B101, B102 and B201 | Approved | `business-rules.md` |
| Method to export the log | US-025 | Local command and JSON file in the project folder | BR-33 |
| Pass threshold and number of runs | Each PROBABILISTIC criterion | Five runs, and all five must pass | Q-26 |
| Approved revision of SRC-01 and SRC-02 | The full backlog | Recorded | `source-register.md` |

## Implementation sequence

This backlog gives no implementation sequence. SRC-03 §8 gives the approved order of the components.
