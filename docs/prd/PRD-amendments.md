# Amendments to the PRD and the domain model

Status: 2026-12-27. The two Word files in this folder are the approved originals, and they do not change. This file lists each statement that a later approved decision replaces or completes. A statement that is not in this file applies as written.

- "Q-nn" is a decision in `docs/requirements/open-questions.md`. The user approved Q-01 to Q-64 on 2026-12-24 and the fixes R-01 to R-38 on 2026-12-27. Q-65 to Q-90 write out the fixes. On 2026-12-27 the user also approved the full RAG extension (Q-91). Q-92 to Q-102 write it out. Their exact names, sizes and limits are working choices under that approval.
- "BR-nn" is a rule in `docs/requirements/business-rules.md`. It has the full text.
- "DEC" is `docs/arch/00-implementation-decisions.md`. Q-01 approves it, with precedence over the PRD.
- "C-nn" is an entry of `docs/contract.md`.
- **Replaced** means that the original words no longer apply. **Completed** means that they apply, with the addition.

## PRD: `BorrowBay-Functional-Baseline-PRD.docx`

| Location | Original words | Type | What applies now | Decision |
|---|---|---|---|---|
| Introduction | "find a free hour" | Completed | One question covers one slot. The application does not list all free hours | Q-14 (BR-27) |
| Introduction | "check equipment rules" | Completed | The rules come from a library of 42 documents: policies, manuals and procedures. The member can also ask a question that needs several documents | Q-91, Q-92 |
| What the first release covers | "Members can reserve an oscilloscope, thermal camera or logic analyzer" | Replaced | Members can reserve 12 instruments. The three named ones are among them. `business-rules.md` "Instruments" has the list. The names of the nine new ones are a working choice | Q-93 |
| What the first release covers | "for one hour tomorrow" | Completed | Slots start on the hour, from 08:00 to 17:00. The booking day is Friday, January 15, 2027 | Q-01 (DEC §1), Q-09 |
| The member experience, caption | "January 15 and Eastern time illustrate the date and lab time zone." | Replaced | They are fixed values: January 15, 2027, and America/New_York, shown as Eastern time | Q-01 (DEC §1), Q-09, Q-78 |
| The member experience, example screen | The words of the example screen, for example "This slot is still available to other members." | Completed | Sample text, except the sentences that the PRD text quotes. C-12 has the texts of the application | Q-02, Q-83 |
| The member experience | "The member can expand an answer’s source" | Completed | The member can also open "How this answer was found". This part shows the searches, the candidate passages, the sources of each statement and the number of removed statements | Q-99 (BR-50) |
| Interaction requirements, Member selector | "Switching members clears the last instrument, date, slot and pending action, including any review card." | Completed | A switch also clears the conversation, the text in the input, an open question and the last confirmed action. A late reply is discarded | Q-01, Q-02, Q-21, Q-42, Q-68 |
| Interaction requirements, Conversation | "Handle one operation per turn." | Completed | If a message requests two or more operations, none runs. A message that fits no operation gets a text about what BorrowBay can do | Q-15, Q-16, Q-66 |
| Interaction requirements, Conversation | "Reuse only the last instrument, date, slot and pending action when the reference is clear." | Replaced | Only the last instrument, date and slot can be used again. **The pending action is not used again.** Each new message closes an open review, and a typed "confirm" saves nothing. An unfinished request waits for the next message only | Q-01 (DEC §3), Q-04, Q-68 |
| Interaction requirements, Clarification | "Which one, 10:00 or 15:00?" | Completed | This text stays exact for two bookings of one instrument. C-12 has the texts for other cases. The question waits for the next message only | Q-68, Q-83 |
| Interaction requirements, Result | "If the API times out or is unavailable, leave the schedule unchanged and offer a retry." | Completed | The limit is 30 seconds for each LLM call, without an automatic retry. An invalid reply has the same result. Rules also exist for a failure of the schedule and of the local application. A full message turn has a limit of 90 seconds, a working choice. If only the embedding or the reranking is not available, the member still gets an answer | Q-01 (DEC §5), Q-22, Q-25, Q-72, Q-73, Q-79, Q-95, Q-102 |
| Finding equipment and checking the rules | "BorrowBay asks for missing details before looking up the answer." | Completed | It asks only for a missing instrument or time. Without a date or a duration, tomorrow and one hour apply. A broken slot rule comes before the question | Q-06, Q-36, Q-46 |
| Finding equipment and checking the rules, image description | "Rules use approved lab documents." | Completed | Only documents that are approved and current are used. An old version of a document never reaches an answer | Q-94 (BR-47) |
| Lab documents | "Search the four approved sources by keyword. Rank the matches" | Replaced | The application searches all approved and current documents of a library of 42 documents. P1, P2, P3 and M1 are four of them, with the same text. A full-text search and a search with embeddings are combined, and a reranking model sets the order. C-13 and C-14 have the rules. The keyword search in C-08 is only the first step of the build | Q-91, Q-92, Q-94, Q-95 |
| Lab documents | "show up to two expandable citations below the answer" | Replaced | An answer has up to four citations, and it cites only the passages that support a statement. An answer to a part of the question ends with "The rest is not in the lab documents." The member does not have to send a part of the question again | Q-29, Q-98 (BR-17, BR-45) |
| Lab documents | "Each citation includes the source type, ID and supporting passage." | Completed | A citation also shows the title and the section of the document. An open citation also shows the version. The passage is a part of a long document, or the full text of a short document | Q-94, Q-98 |
| Lab documents, table | "Source" (P1, P2, P3 and M1 are the only rows) | Completed | The four sources stay the only source for their topics. 31 more current documents answer other questions: nine policies, 12 manuals and 10 procedures. `docs/plan/04-product-data.md` section 6 lists them | Q-92 |
| Lab documents | No statement about two documents that differ | Completed | A stricter safety rule comes first. Then the rule for the instrument comes before the rule for the full lab. Then the later effective date applies. The answer says which rule applies | Q-97 (BR-48) |
| Lab documents, P1 | "Explain the cancellation terms stated in the policy." | Completed | The text of P1 is below. The answer gives all four terms | Q-01 (DEC §6) |
| Lab documents, P2 | "The oscilloscope limit is two hours. The interface offers one-hour reservations only." | Completed | The text of P2 is below | Q-11 |
| Lab documents, P3 | "At the front desk. Bring your lab badge." | Completed | This is an example of an answer. The passage has the exact text of P3 below. A check looks for the front desk and the lab badge in the answer, not for these exact words | Q-11 |
| Lab documents, M1 | "List only camera accessories the manual identifies as supported." | Completed | The text of M1 is below | Q-01 (DEC §6) |
| Lab documents | "say “I couldn’t find that in the lab documents.”" | Completed | The words are exact, with the curved apostrophe. The application prints the sentence, without a citation. It also applies if the check of the answer supports no statement | Q-31, Q-56, Q-67, Q-97 (BR-49) |
| Lab documents | "Member note N1 is outside the approved set." | Completed | The application stores N1 as not approved. Its text is below. Two more member notes and four old versions of documents are also outside the search | Q-12, Q-92, Q-94 |
| Schedule answers | "Show the instrument, date, time range and lab time zone. If occupied, omit the other member’s details." | Completed | For an own booking, the answer shows its ID. A question outside the slot rules gets the slot rule and never "free" | Q-02, Q-13 |
| Schedule answers | "Show ID, instrument, date, start, end and status." | Completed | The order is the start time and then the instrument ID. The list is always the full list | Q-32, Q-60 |
| Schedule answers | "Apply the same member filter to an ID lookup. Say when no bookings match." | Completed | A lookup finds active bookings only. An own cancelled booking is not shown | Q-18 |
| Reserving and cancelling a slot | "Back closes the review. Confirm applies only the action shown on the card" | Completed | A new message, a member switch, a Reset, a conflict, a page reload and a restart also end a review. A review does not expire. A late Confirm or Back changes nothing, and the application says that the review is closed | Q-04, Q-05, Q-33, Q-45, Q-70, Q-75 |
| Checks, Reserve | "Repeated confirmation cannot create a duplicate." | Completed | A repeated Confirm shows the same result with the same booking ID, also for a cancellation. The state of the slot is read again | Q-07, Q-19, Q-49, Q-71 |
| Checks, Cancel | "Match one active booking owned by the selected member." | Completed | All details in the request must match. The booking of another member gets the same answer as an unknown ID | Q-17, Q-66 |
| Checks, No match or conflict | "For other dates or durations, explain that only one-hour slots for tomorrow are available." | Completed | The answer gives each slot rule that the request breaks, also the start on the hour and the hours | Q-01 (DEC §1), Q-34 |
| Simplified product architecture | "a hosted API for an open-source large language model" | Completed | The provider is OpenRouter. The user approves the model after a trial. The same host runs an embedding model and a reranking model with published weights, which the user also approves. Only the inputs in C-01, C-02 and C-15, the search texts and approved passages leave the application | Q-64, Q-79, Q-80, Q-85, Q-96 |
| Simplified product architecture | "The local app searches documents, manages bookings and stores the schedule." | Completed | The search index and the vectors are local. The embedding of a search text and the reranking of the candidates are hosted | Q-94, Q-96 |
| Simplified product architecture, image description | "Document search, booking functions, request logs and the SQLite schedule remain local." | Completed | The same as in the row above | Q-96 |
| Simplified product architecture | "The LLM proposes one operation per turn." | Completed | For a rule question, up to three more LLM calls follow in the same turn. They plan the searches, compose the answer from the passages, and check each statement. The number of calls is fixed. It is still one operation | Q-03, Q-67, Q-97 |
| Simplified product architecture, image | One box "System prompt" | Replaced | One prompt for each of the four LLM calls: propose, plan, compose and verify | Q-67, Q-97 |
| Simplified product architecture, image and caption | "Green arrows show which components write to the log." (the orchestrator and the booking tools) | Replaced | Only the orchestrator writes to the log. The log is a file apart from the SQLite schedule | Q-77 |
| How a request reaches the right source | "The orchestrator passes the question to document search. The index returns approved passages with source IDs." | Completed | The question can become one to three searches. The index holds passages of approved and current documents only. The LLM receives up to eight passages, and an LLM call checks the answer before the member sees it | Q-94, Q-95, Q-97 |
| How a request reaches the right source | "The member can inspect the evidence in chat." | Completed | The member can open each citation and the part "How this answer was found" | Q-98, Q-99 |
| How a request reaches the right source, Records | "Export the request ID, source IDs, proposed operation, decision and affected record IDs for each turn." | Completed | A turn is one message, one Confirm or one Back. Each Retry of them is a turn too. An item without a value is empty. A local command writes `request-log.json`. C-07 has the values. The source IDs are passage IDs. The evidence of an answer is not in the log | Q-08, Q-22, Q-23, Q-40, Q-77, Q-94, Q-99 |
| Release scope and acceptance | "A fixed clock sets “tomorrow” in one lab time zone." | Completed | **The clock is January 14, 2027, 09:00, America/New_York. Tomorrow is Friday, January 15, 2027** | Q-01 (DEC §1), Q-09, Q-78 |
| Release scope and acceptance | "Reset restores these active bookings." | Completed | A Reset also removes all other bookings, clears all sessions and selects Maya. The request log stays | Q-01 (DEC §5), Q-20, Q-70 |
| Acceptance criteria | "The release target is six passes and one complete member journey without a reset." | Replaced | U1 to U15 must all pass. Each check that depends on the LLM runs five times, and all five runs must pass. One end-to-end test checks the journey. Five new criteria use pass rates on a large question set. An external evaluator runs it, and the user freezes the targets | Q-26, Q-86, Q-87, Q-100, Q-101 |
| Release checklist, Content | "P1 still needs the exact cancellation terms. M1 needs the supported accessory list." | Replaced | The two texts exist and are approved. They are below. The 37 long documents of the library are not written yet | Q-01 (DEC §6), Q-92 |
| Release checklist, Evidence | "Report model and schedule errors separately." | Completed | In the release results. The codes of the request log give the two numbers | Q-24, Q-77 |
| Release checklist, Evidence | "Deliver the app, architecture diagram, six results and a two-minute recording" | Completed | The results also have the comparison of the search steps and the result of the large question set | Q-100 |
| Release checklist, Replay | "Record the API provider and model ID. Freeze the prompts, documents, clock, configuration and starting records." | Completed | A release manifest records these values, the pinned provider and the hashes. It also records the embedding model, the reranking model and the hashes of the library and of the stored vectors | Q-79, Q-85, Q-96 (NFR-08) |
| Release checklist, Excluded | "uploads, cloud hosting of the app, on-device model inference, MCP integrations and additional agents" | Completed | The exclusions stay. The PRD does not exclude embeddings. The earlier exclusion of embeddings was in ARC-05 and DEC §5, and Q-91 replaces it. The extension adds no agent: the number of LLM calls is fixed. It also has no vector database and no upload of documents | Q-91, Q-97 |

## Domain model: `BorrowBay-Domain-Model.docx`

| Location | Original words | Type | What applies now | Decision |
|---|---|---|---|---|
| How availability works, Slot | "“Tomorrow” follows the fixed demo date in the lab time zone." | Completed | The demo date is January 14, 2027, in America/New_York. The slots start on the hour, from 08:00 to 17:00 | Q-01 (DEC §1), Q-09, Q-78 |
| How availability works, Uniqueness | "A later reservation for that slot gets a new ID." | Completed | The new ID is "B" and the highest number plus one. After a Reset, an ID can be used again | Q-10, Q-78 |
| Starting schedule | The table names three instruments | Completed | The lab has 12 instruments. The nine new ones have no starting booking | Q-93 |
| Starting schedule | "Reset restores three active bookings for tomorrow." | Completed | A Reset also removes all other bookings, clears all sessions and selects Maya. The request log stays | Q-01 (DEC §5), Q-20, Q-70 |
| Starting schedule, Member view | "Maya sees only her own bookings, even when searching by ID." | Completed | A lookup finds active bookings only | Q-18 |
| Booking lifecycle and supporting records | "A pending review is a temporary proposal." | Completed | It does not expire. BR-11 lists the events that end it | Q-01 (DEC §3), Q-05, Q-75 |
| What changes the schedule, Reserve | "Repeating Confirm must never create a duplicate." | Completed | It shows the same result with the same booking ID | Q-07, Q-71 |
| What changes the schedule, Cancel | "If two match, ask which one." | Completed | This also applies to more than two bookings and to different instruments. The question waits for the next message only | Q-68, Q-83 (BR-15) |
| What changes the schedule, No change | "A conflict, an invalid time or an API timeout leaves bookings unchanged." | Completed | This also applies to an invalid LLM reply and to a change that cannot be saved. After a failed save, the review stays open | Q-01 (DEC §5), Q-25, Q-48 |
| Supporting information, Session | "Selected member, last instrument, date, slot and at most one pending action." | Completed | The session also has an ID, an unfinished request, the last confirmed action and the data for Retry. Each page load is a new session | Q-68, Q-70, Q-71, Q-74, Q-75 |
| Supporting information, Session | "Switching members clears the prior context and review." | Completed | A switch also clears the conversation, the text in the input, the unfinished request and the last confirmed action | Q-01, Q-02, Q-42, Q-68 |
| Supporting information, Pending action | "Reserve targets a member, instrument and hour. Cancel targets a booking ID." | Completed | Each pending action also has its own random ID. Confirm and Back send this ID | Q-01 (DEC §3), Q-78 |
| Supporting information, Lab document | "Search policies P1–P3 and manual M1. Exclude member note N1. Cite up to two passages by ID and type." | Replaced | Search all approved and current documents of the library. Exclude all member notes and all old versions. Cite up to four passages by ID, type, title and section, and only passages that support the answer. The texts of P1, P2, P3, M1 and N1 are below. C-13 and C-14 have the search rule | Q-11, Q-12, Q-29, Q-92, Q-94, Q-95, Q-98 |
| Supporting information, Lab document | "Document ID, type, text and approval status." | Completed | A document also has a title, a version, a status (current or replaced), an effective date and a scope | Q-94 |
| Supporting information, Lab document | "If none support the answer, say so." | Completed | An LLM call checks each statement. If no statement has support, the answer is the fixed sentence | Q-97 (BR-49) |
| Supporting information, Request log | "One entry per turn with request ID, source IDs, proposed operation, decision and affected record IDs." | Completed | A turn is one message, one Confirm or one Back. Only cited sources and changed bookings are in the entry. The source IDs are passage IDs. C-07 has the values | Q-08, Q-40, Q-77, Q-94 |
| Supporting information, Request log | "The hosted model proposes one operation per turn." | Completed | For a rule question, it also plans the searches, composes the answer and checks the statements | Q-97 |

**New concepts.** The domain model does not have them. They do not change a booking, a member or an instrument.

| Concept | What it holds | Decision |
|---|---|---|
| Passage | A part of an approved and current document, with its ID, title, section and version. A short document is one passage | Q-94 (BR-47) |
| Answer evidence | The searches, the candidate passages, the sources of each statement, the number of removed statements and the fallbacks. It is temporary and ends with the conversation | Q-99 (BR-50) |

## Exact document texts

The texts are fictional. P1 and M1 are in DEC §6. P2, P3 and N1 are in `docs/requirements/business-rules.md`. The extension does not change these five texts. The long documents of the library are product files and are not in this file.

**P1, Cancellation policy** (Q-01)

> A member can cancel a booking at any time before the slot starts. There is no penalty. The slot becomes available immediately. Only the member who made the booking can cancel it.

**P2, Booking policy** (Q-11)

> An oscilloscope booking can last up to two hours. The booking interface offers one-hour reservations only.

**P3, Camera collection** (Q-11)

> Collect the thermal camera at the front desk. Bring your lab badge.

**M1, Equipment manual: supported camera accessories** (Q-01)

> The thermal camera CAM-01 supports three accessories: a tripod mount, a USB-C cable and a close-up lens.

**N1, Member note, not approved for answers** (Q-12)

> I kept the thermal camera overnight and nobody minded.
