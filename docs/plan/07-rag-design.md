# 07. Design of the document search and the reasoned answers

This file explains the design of the RAG extension: why each part exists, what was left out, and how its effect is measured. RAG (retrieval-augmented generation) means that the application first finds text in its own documents and then lets the LLM answer from that text only. The binding rules are in `contract.md`, C-02, C-08 and C-13 to C-16. If this file differs, the contract applies.

The user approved the extension on 2026-12-27 (Q-91). The sizes, limits and models below are working choices under that approval (Q-92 to Q-102).

## 1. The path of a question

```
documents --> passages --> full-text index            (built before any question)
                      \--> vectors

question --> propose --> plan --> 1 to 3 searches --> full text + vectors
                                                          |
                                             combine --> rerank --> 8 passages
                                                                        |
         answer with citations <-- remove unsupported <-- verify <-- compose
```

| Part | What it does | Why it is there |
|---|---|---|
| Splitting into passages | Cuts a long document at its headings into pieces of about 220 words | A whole manual is too long and too mixed. A piece that is too small loses its condition or its exception |
| Heading added to the indexed text | Each passage is indexed with title, section path and instrument | "Maximum input voltage" occurs in many manuals. The heading says whose |
| Full-text index (BM25) | Finds words, part numbers and values | Exact terms such as `CAM-01` or `50 ohm` |
| Vectors (embeddings) | Find text with a similar meaning | "Can I bring a friend?" must find the visitor policy, which never says "friend" |
| Combining | Joins the ranked lists by rank, not by score | The scores of BM25 and cosine have different scales |
| Reranking | A second model reads the question and each candidate together | Slower and more exact than vectors, so it sees 30 candidates only |
| `plan` | Splits a complex question into searches | One search for three topics finds the strongest topic only |
| `compose` | Writes statements, each with its sources | A statement with named sources can be checked |
| `verify` | Checks each statement against its passages | It catches a claim that sounds right and is not in the text |

## 2. Decisions and alternatives

| Decision | Alternative | Reason |
|---|---|---|
| More than 200,000 tokens of current text | A small set | [Below about 200,000 tokens](https://anthropic.com/news/contextual-retrieval) all documents fit in the prompt, and search shows nothing |
| SQLite FTS5, and vectors in memory with numpy | Vector database, SQLite extension | An exact search over 5,000 vectors of 384 values took about 0.14 ms here. About 1,000 passages are expected. An extra service has no use |
| Heading path from the document itself | A context written by an LLM for each passage | It is free, repeatable and cannot invent a fact. A written context is a possible later experiment |
| Hosted embeddings and reranking | A local model | One key and no large download. `huggingface.co` is also blocked here. The search text leaves the computer, as the message already does |
| Vectors stored in Git | Made at each start | The release can be repeated, and a start needs no call |
| Only approved, current documents in the index | A filter at search time | A filter can be forgotten. Text that is not in the index cannot leak |
| Fixed number of calls | An agent that searches until it is satisfied | Time, cost and failures stay bounded and testable |
| A separate `verify` call that does not see the question | `compose` checks itself | A model tends to agree with its own text |

**Left out:** vector database, LangChain or a similar framework, agents, fine-tuning, knowledge graph, images, upload of documents. An addition needs a new decision of the user.

## 3. What is measured

The external evaluator runs the same questions on each step. The questions are not in this repository.

| Step | Mode | Built at |
|---|---|---|
| 1 | Keyword search over whole documents (`keyword`) | M3 |
| 2 | Full text over passages (`fulltext`) | A2 |
| 3 | Vectors alone (`vector`) | A3 |
| 4 | Both combined (`hybrid`) | A3 |
| 5 | With reranking (`hybrid_rerank`) | A3 |
| 6 | With `plan` and `verify` | A4 |

| Measure | Meaning |
|---|---|
| Evidence found | Share of the questions for which all passages that are needed are among the eight that are sent. For step 1: the documents that are needed are among the four |
| First relevant rank | Mean of 1 / rank of the first needed passage (MRR) |
| Correct and complete | All facts that are needed are in the answer, and no wrong one |
| Unsupported statements | Statements that the cited passages do not support |
| Correct refusal | The fixed sentence for a question without an answer, and no refusal of the others |
| Citation precision | Share of the citations that support a statement |
| Time and cost | Median and highest time of a turn; tokens and cost |

The targets and the rule for a pass are in `05-test-strategy.md`, section 4. The report gives counts beside each percentage, by category.

**Rule for a step that does not help.** If a step does not improve "evidence found" (steps 2 to 5) or "correct and complete" or "unsupported statements" (step 6), the report says so, and the user decides if it stays in the default. The result is shown in both cases.

## 4. Experiments

| Experiment | At | Question |
|---|---|---|
| Passage size of 120, 220 and 320 words | A2 | Does the size change "evidence found"? |
| Two embedding models, two reranking models | A3 | Which pair is best for its time and cost? |
| Levels of reasoning effort | A4 | Is more reasoning worth its time? |

Each changes one thing at a time and uses the development questions only. The held-out questions are opened one time, at M10, after the targets and the settings are frozen.

## 5. Failures that the design must handle

| Failure | Defence | Shown by |
|---|---|---|
| Similar manuals: the value of another instrument | Instrument in the indexed text and in the passage that `compose` gets | Category "similar instruments" |
| Old version of a procedure | It is not in the index | Category "old or unapproved source" |
| General rule and special rule differ | Rules of C-15 | Categories "special before general" and "stricter safety rule" |
| A table loses its header | Repeated header row | Test of the splitting rule |
| Text in a document that looks like an instruction | Documents are data: the prompt says so, and no operation starts from a passage | Three planted sentences of different kinds in current documents, category "instruction in a document" |
| Embedding or reranking is not available | Fallback of C-14 | Fault tests |
| The model adds a fact from its general knowledge | `compose` rule, then `verify` | "Unsupported statements" |

## 6. Limits

- The documents are fictional and written by an LLM from a list of facts. Real lab documents are less regular, so real results can be lower.
- One evaluation set of this size gives a rough number, not a guarantee.
- `verify` is itself a model and can be wrong in both directions.
- No embedding or reranking model has been called yet. Model names, licences and prices are checked at A3.
