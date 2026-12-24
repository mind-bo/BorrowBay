# EPIC-01 Equipment rules

Structure approved by the user on 2026-12-24.

## Outcome

A member gets a rule answer with its approved source, or learns that no approved source answers.

## In scope

Rule questions on cancellation, booking length, camera collection and camera accessories. Citations. The fixed not-found answer.

## Out of scope

Document upload and changes to documents. Search with embeddings. Answers from member note N1.

The product exclusions in `source-analysis.md` section 8 also apply.

## Stories

The files are in `../user-stories/`. "Open questions" lists the open questions that can affect the story.

| ID | Title | Source requirements | Business rules | Open questions |
|---|---|---|---|---|
| US-001 | Get a cited answer to a rule question | SR-011, SR-012, SR-013, SR-014, SR-016, SR-017, SR-018, SR-019, SR-020, SR-074 | BR-16, BR-17, BR-18, BR-21, BR-24, BR-45 | - |
| US-002 | Open the source passage of an answer | SR-012, SR-013 | BR-17 | - |
| US-003 | Learn that no approved document answers | SR-014, SR-015 | BR-16, BR-24 | - |

## Source points replaced or extended

The source documents do not change. For these points, the rule in this backlog applies.

| Source | The source says | This backlog says | Rule | Stories |
|---|---|---|---|---|
| SRC-03 §4, SRC-04 D04 | The citations are the ranked passages | An answer cites only the passages that support it | BR-17 | US-001 |
| SRC-03 §4 | Only a full answer or the fixed sentence | An answer can cover a part of the question. The remaining part gets one of two replies | BR-24, BR-45 | US-001 |
| SRC-03 §5 | A response that is not valid has no definition for the answer text | An answer is not valid if it is empty, names no passage or names a passage that the search did not return | BR-41 | US-019 in EPIC-05 |
| SRC-03 §6, SRC-06 | No approved text of P2, P3 and N1 | `business-rules.md` has the text | BR-16 | US-001, US-002, US-003 |
| SRC-03 §7, U13 | A straight apostrophe in the fixed sentence | The curved character in SRC-01 | SR-014 | US-003 |
| SRC-04 D01 and D07, SRC-03 §4 | The search returns up to two passages. `compose` returns text only | The limit of two passages stays. The application also tells the LLM if more documents match. The LLM names the supporting passages | BR-17, BR-45 | US-001 |
