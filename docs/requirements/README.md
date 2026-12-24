# BorrowBay product backlog

Status: complete. The user approved all 25 stories, the rules and the non-functional requirements on 2026-12-24. The last independent re-verification had the result PASS_WITH_MINOR_FINDINGS. The author corrected its findings, and no re-verification covers these last corrections. This backlog is not an implementation plan.

The backlog states the behavior of BorrowBay v1.0. It is the basis for test design, evaluation design and technical planning. It contains no implementation tasks, no estimates and no executable tests.

## Precedence

The source documents do not change for the decisions Q-09 to Q-64. If a source and this backlog differ on such a point, the backlog applies. The section "Source points replaced or extended" in each epic file lists these points.

## Files

| File | Content |
|---|---|
| `backlog.md` | Master index of all stories |
| `source-register.md` | The sources, their approval and their gaps |
| `source-analysis.md` | Source requirements (SR), actors, entities, lifecycle, journeys (UJ), AI capabilities (AI) |
| `business-rules.md` | Business rules (BR), starting schedule, document text status |
| `non-functional-requirements.md` | Cross-cutting requirements (NFR) and architectural constraints (ARC) |
| `open-questions.md` | Closed decisions and open questions (Q) |
| `dependencies.md` | Logical dependencies and external dependencies |
| `epics/` | One file for each epic |
| `user-stories/` | One file for each story |
| `traceability/requirements-traceability.yaml` | Links between all identifiers |
| `reviews/` | Independent verification report, its evidence, and the resolution log |

## Identifiers

An identifier never changes and is never used again for a different item.

| Pattern | Item |
|---|---|
| `EPIC-01` | Epic |
| `US-001` | User story |
| `AC-001-01` | Acceptance criterion 01 of story US-001 |
| `U1` to `U15` | Acceptance cases in SRC-01 and SRC-03 §7 |

## Story status

| Status | Meaning |
|---|---|
| DRAFT | The main outcome has complete criteria. An open question leaves at least one secondary scenario without a criterion |
| BLOCKED | An open question prevents a check of the main outcome |
| READY_FOR_REVIEW | No open question changes a criterion of the story |
| APPROVED | Only a human sets this status |

READY_FOR_REVIEW does not mean approved or verified.

## Verification classes

| Class | Meaning |
|---|---|
| DETERMINISTIC | An objective assertion can check the behavior |
| PROBABILISTIC | The behavior needs an evaluation across multiple outputs |
| HUMAN_REVIEW | A person must assess the behavior with a defined procedure |

In a story that depends on the LLM, one criterion checks the interpretation or the wording (PROBABILISTIC). Other criteria check what the application does with a given operation (DETERMINISTIC).

A check of a PROBABILISTIC criterion runs five times, and all five runs must pass. U1 to U15 must all pass before the release (Q-26). If a criterion has two or more cases, each case gets its own result.

## Story format

Each story file starts with YAML front matter. The index and the traceability file come from this front matter. The body has these sections, in this order:

1. User story
2. Value
3. Preconditions
4. Trigger
5. Expected behavior
6. Postconditions
7. Acceptance criteria
8. Failure and exception scenarios
9. Exclusions
10. Open questions

The front matter key `derivation` has one of these values:

- `explicit`: the approved sources state all content of the story.
- `mixed`: the sources state the main outcome. A decision of the user or a derived requirement adds other content.
- `derived`: the main outcome comes from a derived requirement.

Rules for the text:

- Cite rules, requirements and constraints by ID. Do not write the full text of a rule again.
- The wording on the screens is sample text. A criterion requires exact words only where SRC-01 quotes them.
- If no source gives the expected result, write no criterion. Name the scenario under "Open questions" with its Q identifier.
- Priority is UNASSIGNED, because no source sets a priority.
