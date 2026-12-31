# Dependencies

Status: corrected after the independent verification and the re-verification. The enabling work and EPIC-08 were added on 2026-12-27.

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
| US-026 | US-001 | The search finds the passages for a cited rule answer |
| US-027 | US-001 | A checked answer is a cited rule answer with one more step |
| US-027 | US-002 | A citation of the library opens in the same way as each other citation |
| US-027 | US-026 | The answer uses the passages that the library search finds |
| US-028 | US-026 | The evidence shows the searches and the candidate passages of the library search |
| US-028 | US-027 | The evidence shows the checked statements and the number of removed statements |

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
| AC-026-06, AC-026-07 | US-028 |
| AC-027-06 | US-003 |
| AC-027-07, AC-027-09 | US-019 |
| AC-028-06 | US-003, US-004, US-005, US-007, US-008, US-019 |
| AC-028-07 | US-021, US-022, US-023, US-024 |

AC-028-07 closes at M9, when the member selector and Reset exist on the page.

AC-026-06 and AC-026-07 need US-028 only for the line about the evidence. The other lines of the two criteria do not need it.

## Dependencies on content, configuration and external services

| Item | Necessary for | State | Reference |
|---|---|---|---|
| Hosted API with an open-source LLM | Each story that handles a member message | OpenRouter is the provider. The model is a black box for this backlog. The evaluation runs and the release record need the model ID. The user approves the model after a trial and supplies a temporary sandbox key for it | ARC-01, NFR-08, Q-64, Q-85 |
| Time before an LLM timeout | US-019 | 30 seconds of clock time for each call, no automatic retry | BR-32 |
| Limit of a message turn, and limit for embedding and reranking | US-026, US-027 | 90 seconds, and 10 seconds each. Working choices | BR-51, NFR-14 |
| Passage text of P1 and M1 | US-001, US-002 | Approved | SRC-03 §6 |
| Passage text of P2 and P3 | US-001, US-002 | Approved | `business-rules.md` |
| Text of the 37 long documents of the library | US-026, US-027, US-028 | Not written. The list of the documents is fixed. The milestone A1 writes the text from a list of facts | Q-92, `docs/plan/04-product-data.md` |
| Embedding model and reranking model | US-026 | Not selected. OpenRouter is the host. The user approves the models after a comparison at A3 | ARC-02, Q-96 |
| Stored vectors of the library | US-026 | Not made. They need the text and the embedding model | Q-94 |
| Large question set and list of facts | AC-026-09, AC-027-02, AC-027-03, AC-027-04, AC-027-08 | With the external evaluator only | Q-101 |
| Targets for the pass rates | The same five criteria | Working default. The user freezes them at A4 | Q-100, NFR-13 |
| Data of the 12 instruments | US-007, US-016, US-020, US-023 | Written. The names of the nine new instruments are a working choice | Q-93 |
| Text of member note N1 | US-003 | Written. The document is not approved for answers | `business-rules.md` |
| Date of the demo clock | US-007, US-023 | January 14, 2027, 09:00, America/New_York | BR-03 |
| Starting schedule | US-022 and the criteria that use B101, B102 and B201 | Approved | `business-rules.md` |
| Method to export the log | US-025 | Local command and the file `request-log.json` in the project folder | BR-33 |
| Pass threshold and number of runs | Each PROBABILISTIC criterion | Five runs, and all five must pass. The five criteria of NFR-13 have pass rates instead (Q-100). Q-86 gives the rules for new batches, and the rule for errors, which the user confirmed on 2026-12-28 | Q-26, Q-86 |
| Approved revision of SRC-01 and SRC-02 | The full backlog | Recorded | `source-register.md` |

## Enabling work

The stories need work that is not product behavior: the project base, the settings, the database, the LLM client, the test doubles, the fault switches, the evaluation runner, the model trial and the release record. These items are tasks and not user stories. They change no story and no criterion.

`docs/plan/03-boilerplate-plan.md` section 7 has the list (tasks "ENB"), with the check and the milestone of each task (Q-65).

- The base comes before the first story, because the DETERMINISTIC criteria need a scripted LLM and fault switches.
- The extension also needs work that is not product behavior: the text of the library, the choice of the two search models and the comparison of the search steps. `docs/plan/03-boilerplate-plan.md` and `docs/plan/07-rag-design.md` describe it.
- The test and evaluation data is in an isolated repository. It includes the large question set and the list of facts of the library (Q-101). The development does not read it or refer to it. An external agent runs it (Q-89).
- The work is in local branch directories until the user moves it to GitHub. The branch name `main` is reserved for the user, and agents never use it (Q-90).

## Implementation sequence

This backlog gives no implementation sequence. SRC-03 §8 gives the approved order of the components. `docs/plan/03-boilerplate-plan.md` section 8 gives the milestones.
