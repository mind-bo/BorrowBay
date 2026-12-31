# EPIC-08 Document library, retrieval and evidence

The user approved the scope on 2026-12-27 (Q-91). The structure of the stories and the text of the criteria are working choices under that approval.

## Outcome

A member gets a checked answer from a large document library, also when it needs several documents, and can see how the application found it.

## In scope

The library of 42 documents, passages, the search index, the full-text and the vector search, reranking, the plan of the searches, the check of each statement, up to four citations, the fallbacks, the limits of a turn and the evidence of an answer.

## Out of scope

Upload of documents, a vector database, an agent framework, an agent that searches in a loop, fine-tuning, a knowledge graph and search in images.

The product exclusions in `source-analysis.md` section 8 also apply.

## Stories

The files are in `../user-stories/`. "Open questions" lists the open questions that can affect the story. The epic has no source requirement of its own. Its source is the decision Q-91, and the stories extend the requirements of EPIC-01 and EPIC-05 that the table names.

| ID | Title | Source requirements | Business rules | Open questions |
|---|---|---|---|---|
| US-026 | Find the right passage in the document library | SR-011, SR-015, SR-074 | BR-16, BR-45, BR-47, BR-51 | - |
| US-027 | Get a checked answer from several sources | SR-012, SR-013, SR-014, SR-074 | BR-17, BR-22, BR-24, BR-32, BR-41, BR-45, BR-47, BR-48, BR-49, BR-51 | - |
| US-028 | See how an answer was found | SR-001, SR-013, SR-015 | BR-20, BR-47, BR-49, BR-50, BR-51 | - |

## Source points replaced or extended

The PRD and the domain model do not change. For these points, the rule in this backlog applies.

| Source | The source says | This backlog says | Rule | Stories |
|---|---|---|---|---|
| SRC-01 "Lab documents" | Four approved sources | A library of 42 documents. Only the approved and current ones are searched (Q-92, Q-94) | BR-16, BR-47 | US-026 |
| SRC-01 "Lab documents", SRC-03 §5 | A search by keyword, without embeddings | A full-text search and a vector search, a combined order and a reranking (Q-95) | BR-45, ARC-05 | US-026 |
| SRC-01 "Lab documents" | A maximum of two citations | A maximum of four citations (Q-98) | BR-17 | US-027 |
| SRC-01 "Simplified product architecture" | The local application searches the documents | The index and the vectors are local. The embedding of a search text and the reranking are hosted (Q-96) | ARC-02 | US-026 |
| SRC-03 §4 | One LLM call composes the answer from the retrieved passages | An LLM call plans the searches before it, and an LLM call checks the statements after it (Q-97) | BR-49, BR-51 | US-027 |
| SRC-01 "Lab documents" | No rule for two documents that differ | A stricter safety rule, then the rule for the instrument, then the later date (Q-97) | BR-48 | US-027 |
| SRC-01 "Lab documents" | The member can open the passage of a source | The member can also see the searches, the candidates and the result of the check (Q-99) | BR-50 | US-028 |
| SRC-03 §5 | A time limit for each LLM call only | Also a limit for the full turn (Q-102) | BR-51, NFR-14 | US-027 |
