# Roadmap

What will be done, in which order, and how each step is proven. The rules for the branches are in [`06`, section 2](../plan/06-verification-loop.md#2-branches-folders-and-archives); the state and the results are in [STATUS.md](../../results/STATUS.md).

## How the work goes

| # | Step | What it means here |
|---|---|---|
| 1 | Spec | The [contract](../contract.md) and the acceptance criteria say what is correct. They exist before any code |
| 2 | Failing test | The builder writes a test from one criterion, with own data, and sees it fail |
| 3 | Code | The least code that passes the test |
| 4 | Green | The one check command passes on a clean copy, and a reviewer who did not write the code tries to break it |
| 5 | External evaluation | A separate agent checks the same version with data that no builder, prompt author or reviewer opens. The builder learns only criterion, behaviour and rule |
| 6 | Proof | The results, also the failed ones, go to `results/<milestone>/`. No result is written without a run |
| 7 | Next | Tag, zip and bundle; then the next milestone starts from this tag |

The start is the branch `baseline` with the tag `baseline-v2`: the agreed PRD, architecture, UI, requirements, contract and plans, with the RAG extension of 2026-12-27 (Q-91). Each milestone is one branch in its own folder. No agent uses the branch `main`; it belongs to the user.

## Milestones

"Criteria" is the number of the 306 acceptance criteria that close there. The coordinator updates "Status" together with `STATUS.md`; if they differ, `STATUS.md` is right.

| # | Milestone | What you can do afterwards | Needs | Criteria | Status |
|---|---|---|---|---|---|
| 1 | [M0](M0.md) Walking skeleton | Start the application with one command and send a message. The assistant is not connected yet, so you see the error with Retry. Tests show the whole path to the database | The agreed documents | - | Accepted |
| 2 | [M1a](M1a.md) LLM client | Nothing new on the page. The connection to the hosted LLM is ready and tested without a key | M0 | - | Accepted |
| 3 | [M1b](M1b.md) Model trial | Decide which model BorrowBay uses, on the basis of a trial report | M1a and the key | - | Accepted |
| 4 | [M2](M2.md) Schedule | Nothing new on the page. The booking data are safe against double bookings and partial writes | M0 | - | Accepted |
| 5 | [M3](M3.md) Turns and search | Nothing new on the page. The rules of a conversation, the document search and the log work behind it | M1a and M2 | - | Accepted |
| 6 | [M4](M4.md) Schedule answers | Ask if an instrument is free at an hour, list your bookings and look up one booking ID, with the real assistant | M1b and M3 | 31 | Accepted |
| 7 | [M5](M5.md) Reservations | Reserve a slot: see the yellow review, then Confirm or go Back | M4 | 49 | Accepted |
| 8 | [M6](M6.md) Cancellations | Cancel your own booking, and book the released slot again | M5 | 41 | Accepted |
| 9 | [M7](M7.md) Rule answers | Ask about the lab rules and open the source of the answer | M6 | 23 | Accepted |
| 10 | [A1](A1.md) Document library | Read 37 new lab documents: long policies, manuals and procedures for 12 instruments. The assistant does not use them yet | The agreed documents; runs beside M0 to M7 | - | Accepted |
| 11 | [A2](A2.md) Passages and index | Ask about the whole library, in the words of the documents | A1 and M7 | 5 | Accepted |
| 12 | [A3](A3.md) Hybrid retrieval | Ask in your own words: embeddings and reranking find the right passage | A2 and the key | 6 | Accepted |
| 13 | [A4](A4.md) Reasoned answers | Ask a hard question over several documents. Each statement is checked against its source | A3 | 10 | Accepted |
| 14 | [A5](A5.md) Answer evidence | Open an answer and see how it was found. Read the comparison of the six steps | A4 | 6 | Accepted |
| 15 | [M8](M8.md) Conversation | Talk naturally: refer to the last instrument or slot, answer a question, send a new message during a review, and retry after a failure | A5 | 76 | Accepted |
| 16 | [M9](M9.md) Demo control and log | Change the member, reset the demo and export the request log. The application is complete | M8 | 59 | Accepted |
| 17 | [M10](M10.md) Release | Use and show the released version `v1.0-baseline`, with the proof that it does what the PRD says | M9 | - | In progress |

M1b is done: you gave the key and approved DeepSeek V4.1 Flash on 2026-12-28. A1 has no code and can run at any time before A2.

The AI part is A1 to A5. It comes after M7, so that the simple keyword version exists and each step can be compared with it. The design is in [`07`](../plan/07-rag-design.md).

From M4 to M6 you can send any message, but a part that is not built yet gets `Not available in this version. Your bookings did not change.` Nothing is saved then. This ends at M7.

## What we need from you

| When | Action |
|---|---|
| Before M1b | Done on 2026-12-28: you confirmed two rules. In the live runs, a provider error with no output at all is run again and reported; a timeout or an unusable reply counts as a failure (Q-86). In the model trial, a third candidate runs only if both fail (Q-85) |
| M0 | Start the application and say if it is the base you want |
| M1b | Done on 2026-12-28: you gave the key as a network secret and approved the model and the provider |
| M6 | Done on 2026-12-28: you accepted reserving and cancelling |
| A3 | Approve one embedding model and one reranking model on the comparison |
| A4 | Read the report of the six steps and freeze the targets of the question set |
| M10 | Do the release session, read about 40 short rule answers, approve the release, revoke the key |
| Later, at any time | Access to an empty GitHub repository. The branches are pushed there; `main` stays yours |

## Where to read more

[Plan set](../plan/README.md) · [Milestones and tasks](../plan/03-boilerplate-plan.md#8-milestones) · [Test strategy](../plan/05-test-strategy.md) · [RAG design](../plan/07-rag-design.md) · [Verification loop](../plan/06-verification-loop.md) · [Brief for M0](../plan/briefs/M0.md) · [Form of the proof](../../results/README.md)
