# EPIC-01 Equipment rules

Structure approved by the user on 2026-12-24.

## Outcome

A member gets a rule answer with its approved source, or learns that no approved source answers.

## In scope

Rule questions, for example on cancellation, booking length, camera collection and camera accessories. Citations. The fixed not-found answer.

## Out of scope

Document upload and changes to documents. Answers from member note N1. EPIC-08 has the search in the full library, the check of each statement and the view of how an answer was found.

The product exclusions in `source-analysis.md` section 8 also apply.

## Stories

The files are in `../user-stories/`. "Open questions" lists the open questions that can affect the story.

| ID | Title | Source requirements | Business rules | Open questions |
|---|---|---|---|---|
| US-001 | Get a cited answer to a rule question | SR-011, SR-012, SR-013, SR-014, SR-016, SR-017, SR-018, SR-019, SR-020, SR-074 | BR-16, BR-17, BR-18, BR-21, BR-24, BR-45, BR-47 | - |
| US-002 | Open the source passage of an answer | SR-012, SR-013 | BR-17 | - |
| US-003 | Learn that no approved document answers | SR-014, SR-015 | BR-16, BR-24 | - |

## Source points replaced or extended

The PRD and the domain model do not change. For these points, the rule in this backlog applies.

| Source | The source says | This backlog says | Rule | Stories |
|---|---|---|---|---|
| SRC-03 §4, SRC-04 D04 | The citations are the ranked passages | An answer cites only the passages that support it | BR-17 | US-001 |
| SRC-03 §4 | Only a full answer or the fixed sentence | An answer can cover a part of the question. For the rest, it says that the rest is not in the lab documents (Q-98) | BR-24, BR-45 | US-001 |
| SRC-03 §5 | A response that is not valid has no definition for the answer text | An answer is not valid if it is empty, or if a statement names no passage or a passage that the LLM did not receive. More than eight statements or four sources are also not valid (Q-98) | BR-41 | US-019 in EPIC-05 |
| SRC-03 §6, SRC-06 | No approved text of P2, P3 and N1 | `business-rules.md` has the text | BR-16 | US-001, US-002, US-003 |
| SRC-03 §7, U13 | A straight apostrophe in the fixed sentence | The curved character in SRC-01 | SR-014 | US-003 |
| SRC-04 D01 and D07, SRC-03 §4 | The search returns up to two passages. `compose` returns text only | The search gives up to eight passages. The LLM returns statements, and each names its supporting passages. An answer has up to four citations (Q-95, Q-98) | BR-17, BR-45 | US-001 |
| SRC-03 §4, SRC-04 D07 | The LLM writes the answer text only | The LLM returns a status and statements with their source IDs. The application prints the fixed sentence and the sentence for the rest (Q-67, Q-98) | BR-24, BR-45 | US-001 |
| SRC-03 §5 | Keyword search without a rule for words and rank | The search in C-14 of the contract. The rule in C-08 is the first step of the build (Q-76, Q-95) | BR-45 | US-001 |
| SRC-01 "Lab documents" | A search in four approved sources, by keyword, with a maximum of two citations | A search in all approved and current documents, with a maximum of four citations. EPIC-08 gives the details (Q-92, Q-98) | BR-16, BR-17, BR-47 | US-001, US-003 |
