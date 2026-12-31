# Open questions

Status: Q-01 to Q-102 are closed. No question is open. Three choices wait for the user at a milestone: the LLM at M1b (Q-85), the embedding model and the reranking model at A3 (Q-96), and the targets for the pass rates at A4 (Q-100). An "F" number refers to a finding in `reviews/backlog-verification.md`. An "R" number refers to a finding in `reviews/backlog-re-verification.md`.

## Closed questions

The user approved these decisions on 2026-12-24. The text of each decision is in the document in the last column.

| ID | Question | Decision | Recorded in |
|---|---|---|---|
| Q-01 | Is the implementation decisions file (SRC-03) an approved source? | Yes. It has precedence over SRC-01 on the points that it closes. | SRC-03 introduction |
| Q-02 | Are the design defaults and the screen wording requirements? | The behavior is approved. The wording is sample text, except the sentences that SRC-01 quotes. | SRC-06 "Design defaults", SRC-05 |
| Q-03 | Who writes the answer to a rule question? | The LLM composes the answer from the retrieved passages only. This is a second LLM call in the same turn. Q-97 changes the number of the LLM calls. | SRC-03 §4, SRC-08, D01, D02, D03, D04, D07 |
| Q-04 | Can a new message refer to the open review? | No. Each new message closes the review. A typed "confirm" saves nothing. The last instrument, date and slot stay available. | SRC-03 §3 and §5 |
| Q-05 | Does an open review expire? | No. | SRC-03 §3, SRC-07, D05 |
| Q-06 | Is the date a detail that the member must give? | No. Without a date or a duration, an availability or reserve request uses tomorrow and one hour. The application asks only for a missing instrument or time. | SRC-03 §5, SRC-06, D02, D07 |
| Q-07 | How does a member select Confirm a second time? | The saved block has no buttons. A second press before the block changes, or a repeated request for the same review, shows the same booking ID. | SRC-03 §3, SRC-06 |
| Q-08 | Which events create a request log entry? | Each member message, each Confirm and each Back creates one entry. A turn that ends in an LLM failure also gets an entry. A member switch and a Reset are not in the approved list, so they create no entry. | SRC-03 §5 |
| Q-09 | What is the date of the fixed demo clock, with the year? | January 14, 2027. The booking day is Friday, January 15, 2027. | BR-03 |
| Q-10 | What is the format of a new booking ID? Can an ID return after a Reset? | An ID is unique in the current schedule. The format is free. After a Reset, an ID can be used again. | BR-13 |
| Q-11 | What is the approved passage text of P2 and P3? | The sample text on `04-citations` is approved. | `business-rules.md` |
| Q-12 | What does N1 say, and does the document store hold it as not approved? | "I kept the thermal camera overnight and nobody minded." The application stores N1 as not approved. | BR-16, `business-rules.md` |
| Q-13 | What is the answer to an availability question outside the slot rules, for example 10:30 or Saturday? | The answer gives the slot rule. It never says "Free". | BR-26 |
| Q-14 | Can a member ask for all free hours of an instrument? | No. One question covers one slot. | BR-27 |
| Q-15 | What happens if one message requests two operations? | The application runs neither. It asks the member to send one request at a time. | BR-28 |
| Q-16 | What is the reply to a message that fits no operation, or that names an unknown instrument? | No operation: the reply says what BorrowBay can do. Unknown instrument: the reply names the three instruments. Q-93 changes the number of the instruments to 12. | BR-29 |
| Q-17 | What is the reply if a cancel request matches no booking, or names the ID of another member? | The same answer as for an unknown ID. It reveals nothing about the other booking. | BR-30 |
| Q-18 | What does an ID lookup show for the member's own cancelled booking? | The answer says that no active booking has this ID. | BR-30 |
| Q-19 | What does a second Confirm on a cancellation show? | The same cancellation result. | BR-12 |
| Q-20 | Does the request log keep its entries after a Reset? | Yes. The log is release evidence. | BR-20 |
| Q-21 | What happens to a late reply? It can arrive after a member switch, after a Reset or after a timeout error. Is Send available for the new session before the late reply arrives? | The application discards the late reply. Send is available after the switch or the Reset. | BR-31 |
| Q-22 | How long does the application wait for the LLM? Does Retry have a limit, and does each Retry create a log entry? | 30 seconds for each LLM call, as a start value. Retry has no limit. Each Retry creates one log entry. Q-102 adds a limit for the full turn. | BR-32, BR-25 |
| Q-23 | How does the demo operator export the request log? Where does the export go, and what does an export of an empty log contain? | A local command writes a JSON file to the project folder. The screens get no control. An empty log gives an empty JSON list. | BR-33 |
| Q-24 | Where must "model and schedule errors" be reported separately? | In the release results. The log gets no error type. | SR-069 |
| Q-25 | What does the member see if the schedule cannot be read or saved? | Read failure: the application says so. Save failure: it says that nothing changed. It offers Retry in the two cases. | BR-34 |
| Q-26 | How many runs must pass for a check that depends on the LLM? Do U7 to U15 gate the release? | Each check runs five times, and all five runs must pass. U7 to U15 gate the release. Q-100 gives pass rates to five new criteria. It changes no earlier criterion. | NFR-11, NFR-12, SR-068, `README.md` |
| Q-27 | Must the application support two sessions at the same time? | No. The booking rule applies, but the interface does not have to support two sessions. | NFR-02 |
| Q-28 | Which revision of SRC-01 and SRC-02 is approved, and who approved it? | The user approved the current revisions on 2026-12-24. | `source-register.md` |
| Q-29 | Does a citation show each retrieved passage or only the passages that support the answer? | Only the passages that support the answer. | BR-17 |
| Q-30 | What is the answer if the passages answer only a part of the question, or if a question needs three sources? | The answer gives the supported part. It says that the rest is not in the lab documents. Q-43 covers a question that needs three sources. Q-98 changes the answer for three sources. | BR-24 |
| Q-31 | Which apostrophe character does the fixed not-found sentence use? | The curved character in SRC-01. | SR-014 |
| Q-32 | In which order does the booking list show the bookings, and can a member request the bookings of one instrument? | The order of the start times. The list is always the full list. | BR-35 |
| Q-33 | What does the member see after a Confirm of a review that is not open? Examples are an older review, a review that ended with a conflict, and a review that Back, a new message or a member switch closed. | The application saves nothing and says that the review is closed. | BR-36 |
| Q-34 | Which reason does the answer give if a reservation request breaks two or more slot rules? | Each reason that applies. | BR-37 |
| Q-35 | Which requests change the context? Does a new instrument without a time remove the last date and slot? Does a refused request, a booking list or a lookup change the context? | A request that names an instrument or a valid slot sets that value. The other values stay until a new value replaces them. Q-54 changes this decision for a refused request. | BR-38 |
| Q-36 | If the instrument and the time are both missing, does the application ask one question or two? | One question for the two details. | BR-39 |
| Q-37 | After an error, the member can send a new message. Does the earlier error keep its Retry, and does Retry close an open review? | The earlier error loses its Retry when the member sends a new message. | BR-40 |
| Q-38 | When is the answer text of the second LLM call not valid? | An empty answer is not valid. No other condition is set. Q-57 changes this decision. | BR-41 |
| Q-39 | Does Send with an empty input send a message, and does it then close an open review? | Nothing is sent. The review stays open. | BR-42 |
| Q-40 | What does a log entry contain if a turn has no proposed operation, no source or no affected record? Do the affected records include bookings that the turn only shows? Do the sources include a passage that the answer does not cite? | An empty value. The entry contains only changed bookings and cited sources. | BR-25 |
| Q-41 | Does a Confirm save its change if the application cannot write the log entry? | Yes. The log is evidence and does not stop a booking. | BR-43 |
| Q-42 | Does text that the member typed but did not send stay in the input after a member switch or a Reset? | No. The application clears the input. | BR-44 |
| Q-43 | What does the answer say if one question needs three sources? | The answer gives the parts that the two cited passages support. It asks the member to send the rest as a new question. Changed by Q-98. | BR-24 |
| Q-44 | How does the LLM know that a third document has an answer, and who selects the citations? (F-02) | The search gives a maximum of two passages. The application tells the LLM if more documents match. The LLM names the passages that support its answer, and the application adds their citations. Changed by Q-98: the limits are higher, and the application no longer tells the LLM about more documents. | BR-17, BR-45 |
| Q-45 | What does a Back of a review that is not open do? (F-04) | It changes nothing. Another open review stays open. The application says that the earlier review is closed. | BR-36 |
| Q-46 | Which answer comes first if a request breaks a slot rule and has a missing detail? (F-05) | The reason for the slot rule. | BR-46 |
| Q-47 | When does a cancellation set the context? (F-06) | When the cancellation review opens. | BR-38 |
| Q-48 | What is the state after a storage failure? (F-07) | The review stays open. Retry does the same action again. A Retry of a Reset creates no log entry. | BR-34, BR-25 |
| Q-49 | What does a repeated Confirm of a cancellation show if another booking has the slot? (F-09) | It says that the booking is cancelled. It does not give the state of the slot. | BR-12 |
| Q-50 | Which log values apply to an LLM failure and to a Confirm? (F-13) | LLM failure: the turn failed and no operation ran. Confirm: the proposed operation is empty. Q-58 changes this decision for an LLM failure. | BR-25 |
| Q-51 | Which period shows that a review does not expire? (F-14) | One hour without activity. | AC-017-10 |
| Q-52 | Must the start screen show the weekday? (F-15) | No. It shows the date only. | BR-03 |
| Q-53 | Are the rules, the non-functional requirements and SRC-07 approved? (F-18) | Yes. The user approved them on 2026-12-24. | `business-rules.md`, `non-functional-requirements.md`, `source-register.md` |
| Q-54 | Which slot stays in the context after a refused request? (F-20) | None. The refused request clears the last date and slot. This decision changes Q-35. | BR-38 |
| Q-55 | Do the sources get a correction for the older words "new request"? (F-22) | No. The sources do not change. The table below lists the points. | This file |
| Q-56 | Which answer applies if the two passages do not answer and more documents match? (R-01) | The fixed not-found sentence. For an answer to a part of the question, the text "not in the lab documents" applies only if no more documents match. Changed by Q-98: the text "not in the lab documents" applies to each answer to a part of the question. | BR-24, BR-45 |
| Q-57 | What occurs if the LLM names no passage, or a passage that the search did not return? (R-02) | The answer is not valid. The application shows the error with Retry. The fixed sentence needs no named passage. This decision changes Q-38. Q-98 adds conditions. | BR-41 |
| Q-58 | Which log values apply if the second LLM call fails? (R-03) | The turn failed and the bookings did not change. The proposed operation is the document search. It is empty if the first call failed. This decision changes Q-50. After Q-97, this applies to each later LLM call that ends the turn. | BR-25 |
| Q-59 | Does an availability question that breaks a slot rule clear the last date and slot? (R-04) | Yes. | BR-38 |
| Q-60 | Which order applies to bookings with the same start time? (R-06) | The order of the instrument IDs. | BR-35 |
| Q-61 | Which log decision applies after a storage failure at Confirm? What occurs if the log entry of a message or a Back cannot be written? (R-07) | The change was not saved. The message or the Back still has its usual result. | BR-25, BR-43 |
| Q-62 | Do US-003, US-014 and US-020 stay approved after the changes to their rules and dependencies? (R-09) | Yes. US-019 goes back to READY_FOR_REVIEW, because Q-57 adds criteria. | Front matter of the stories |
| Q-63 | Are all stories approved after the corrections? (S-03) | Yes. The user approved the 19 changed stories and confirmed the approval of US-002 and US-025. All 25 stories have the status APPROVED. | Front matter of the stories |
| Q-64 | Which provider runs the LLM? | OpenRouter. The backlog treats the model as a black box. The user has not selected a model. | ARC-01 |

### Decisions of 2026-12-27

The user approved all fixes R-01 to R-38 of `docs/plan/02-review.md` on 2026-12-27. The contract `docs/contract.md` writes them out, and so does this table. A point with the label "working default" goes beyond the fixes, and the user has not confirmed it yet. In this table, "R-nn" is an issue in `docs/plan/02-review.md`, and not a finding of `reviews/`. "C-nn" is an entry of the contract. A row without a C number has no entry in the contract.

If a decision Q-01 to Q-64 and a decision of this table touch the same point, Q-01 to Q-64 stay, except where the row says so.

| ID | Question | Decision | Fixes | Recorded in |
|---|---|---|---|---|
| Q-65 | Which language, framework and storage does the build use, and what comes first? | Python 3.13, FastAPI, SQLite and one static page without a build step (recommended in the plan of 2026-12-27; the user approved the fixes and told us to go on plan by plan). The project base, the test doubles and the fault switches come before the first story. | R-03 | `dependencies.md` "Enabling work", `docs/plan/03-boilerplate-plan.md` |
| Q-66 | What does the first LLM call return, and in which order does the application check it? | A structured proposal with raw values, zero or more operations and the missing details. The application checks it in the order of C-01. An unknown instrument comes first, then a broken slot rule, then a missing detail. All details of a cancel request must match. | R-01, R-27, C-01 | BR-23, BR-28, BR-29, BR-30, BR-41, BR-46 |
| Q-67 | What does the second LLM call return, and who writes the fixed sentences? | A structured result: answered, partial or not found, with the source IDs. The application prints the fixed not-found sentence and the sentence about the rest. The two calls have separate prompts. Q-97 changes the number of the calls, and Q-98 changes the output to statements with their sources. | R-05, R-33, C-02 | BR-24, BR-41, BR-45 |
| Q-68 | How long does an open question or an unfinished request last? | For the next message only. After an LLM failure or a read failure it stays, so that Retry works. A member switch and a Reset clear it. It never restores a closed review. | R-02, C-03 | BR-23 |
| Q-69 | Which operations set the context? | A document search, an availability check, a reservation request and a cancel request. A document search can name one instrument and then sets it. A booking list and a lookup change nothing, as AC-015-14 says. | R-09, R-26, C-03 | BR-38 |
| Q-70 | What identifies a session, and what protects it from late replies and simultaneous actions? | Each page load is one session with a random ID. A counter (the epoch) rises at a member switch and a Reset, and each message turn has its own ID. A reply with an old value is discarded. No lock is held during an LLM call. A Reset ends the reviews of all sessions. The interface still promises nothing about two sessions (Q-27). | R-04, R-17, C-03, C-04, C-11 | BR-11, BR-20, BR-31, NFR-02 |
| Q-71 | How does the application answer a repeated Confirm? | It keeps the action and the booking ID, not the text, and builds the reply again from the schedule. Confirm and Back stay enabled after the first press. | R-06, C-05 | BR-12 |
| Q-72 | Where does a storage failure appear, and which errors mean that a slot is taken? | A read failure: an alert in the position of the reply. A failed Confirm: an alert after the open review. A failed Reset: in the open dialog. A slot is taken only if the availability check fails or the unique index for active slots refuses the booking. Each other database error is a storage failure. | R-08, R-16, C-05, C-06 | BR-34, BR-40 |
| Q-73 | What does the member see if the local application does not answer? | An alert from the page. Retry sends the same Confirm or Reset again. A message gets no Retry. The alert tells the member to check the bookings and to send the message again. | R-19, C-06 | BR-34 |
| Q-74 | With which context does Retry handle a message? | With the context and the unfinished request from before the failed attempt. The application restores both first. | R-11, C-03 | BR-34 |
| Q-75 | What happens after a page reload or a restart? | A reload starts a new session with Maya and the start screen. A restart ends all sessions. The schedule and the log stay. The starting schedule loads only into a database without tables. | R-18, C-10 | BR-11, BR-20 |
| Q-76 | How does the document search find and rank passages? | With the fixed rule in C-08. It searches the words of the member's message. It adds the instrument name only if the message names no instrument. Changed by Q-95: this keyword search is the first step of the build only. | R-10, C-08 | BR-45, ARC-05 |
| Q-77 | Where is the request log, who writes it, and which values does it have? | The log is an append-only JSON Lines file, separate from the schedule. Only the orchestrator writes it, after the schedule transaction. It keeps the five items. The decision has the form "code: detail" with the codes in C-07. The export is `request-log.json` in the project folder, and a new export overwrites it. | R-07, R-14, R-32, R-37, C-07 | BR-25, BR-33, BR-43 |
| Q-78 | Which values do the IDs, the clock and the members have? | A new booking ID is the letter B and the highest number in the schedule plus one. Review, session, turn and request IDs are random and are never used again. The clock is January 14, 2027, 09:00, America/New_York. The member IDs are `maya` and `leo`. | R-17, R-34, C-09 | BR-03, BR-13 |
| Q-79 | Which limits apply to an LLM call, and can OpenRouter change the provider? | 30 seconds of clock time for the full call, with no automatic retry. One provider is pinned without a fallback. Each evaluation run records the model that served it. Q-102 adds limits for the embedding, the reranking and the full turn. | R-12, C-09 | BR-32, ARC-01 |
| Q-80 | Which data goes to the hosted LLM? | Only the inputs in C-01 and C-02. Never a member ID or name from the application, a booking list, the booking IDs of candidates, N1 or an earlier message. Q-96 adds the search texts, the question and the approved passages for the embedding and the reranking. | R-24, C-01, C-02 | NFR-03 |
| Q-81 | Which limits apply to the message input, and what does a provider error show? | 1 to 2,000 characters. The page limits the input, and the application checks it. Text with only spaces counts as empty. Each provider error, also a bad key or a rate limit, gives the result in AC-019-01. The cause goes to the server console only. | R-29, C-09 | BR-32, BR-42 |
| Q-82 | Which keyboard, focus and layout rules apply, and in which browser is the acceptance run? | Enter sends, and Shift+Enter adds a line. Enter does not send during the composition of a character. The input does not hide the keyboard focus. The Reset dialog is modal, its first focus is on Keep bookings, and Escape does the same as Keep bookings. Each element ID is unique. The corrections in `docs/plan/03-boilerplate-plan.md` section 3.3 apply. The acceptance runs use the current Chrome. | R-21, R-22, R-23, R-30, R-31 | NFR-09, NFR-10, BR-42 |
| Q-83 | Which texts does the application use? | The texts in C-12. The approved screens are the reference for the layout. The application writes the replies for no operation, several operations and an unknown instrument. Q-93 changes the number of the instruments in the texts. | R-13, R-28, C-12 | BR-26, BR-28, BR-29, BR-37 |
| Q-84 | Which corrections does the design of the schedule need? | The booking service also finds an own booking in any status, and own active bookings by details. The three primary keys are `NOT NULL`. A connection waits up to 5 seconds for a locked database. | R-15, R-16, C-01, C-05 | ARC-04 |
| Q-85 | Who selects the model, and when? | The user approves the model after a trial with two candidates. The model needs published weights and a checked licence. The user supplies a temporary sandbox key when the trial needs it. This decision completes Q-64. Confirmed by the user on 2026-12-28: a third candidate runs only if both fail. | R-25 | ARC-01, NFR-08 |
| Q-86 | How are the live evaluation runs counted? | Q-26 stays: five of five, without an exception. The runs use temperature 0 and structured output. No run is deleted. After a failure, the cause is recorded and a change is made before a new batch. AC-001-06 is scored by a person with a checklist. Confirmed by the user on 2026-12-28: a provider error with no output at all is run again and reported; a timeout or an unusable reply counts as a failure. Q-100 has the rule for the large question set. | R-20 | NFR-11, NFR-12 |
| Q-87 | How is the full member journey checked? | With one end-to-end test of UJ-01 without a Reset. The evaluation runs record the time of each LLM call. No limit for the response time is set. Q-102 now sets a limit of 90 seconds for a full turn, and no target. | R-35 | `backlog.md` "Requirements without a story", `non-functional-requirements.md` |
| Q-88 | Which documents are corrected? | The story headers name each rule that the text uses. The architecture documents and the UI documents get the approved corrections, and D04, D05 and D07 agree with the contract before the release. The font folder gets a licence after a check of its origin. SRC-01 and SRC-02 stay unchanged, and `docs/prd/PRD-amendments.md` lists what applies instead. For the other sources, this decision replaces the point in Q-55 that the sources do not change. | R-36, R-38 | `source-register.md`, front matter of the stories |
| Q-89 | Can the developers use the test and evaluation data? | No. The data is in an isolated repository. The development does not read it or refer to it. An external agent runs it and reports the results. Q-101 adds the large question set and the list of facts. | R-20 | `dependencies.md` "Enabling work" |
| Q-90 | Where is the code until the user moves to GitHub? | In local branch directories, one for each plan, with the branch name as the directory name. The directory is archived as a zip file at the end of each phase or milestone. The initial state with the approved documents is kept. The user moves the work to GitHub later. The branch name `main` is reserved for the user, and agents never use it. | R-03 | `dependencies.md` "Enabling work" |

### Decisions of 2026-12-27: the RAG extension

On 2026-12-27 the user wrote: "Approve full RAG extension recommended- changes has to be made from prev context - prd, arch, references, test/evals, roadmap - everything."

The approval covers about 40 documents with 300,000 tokens, 12 instruments, embeddings through OpenRouter, reranking, reasoning, the evidence of an answer, and pass rates for the new question set only. The exact names, sizes, limits and texts in this table are working choices under this approval. The user did not approve them one by one. "C-nn" is an entry of the contract, which has the details.

If a decision Q-01 to Q-90 and a decision of this table differ, this table applies.

| ID | Question | Decision | Contract | Recorded in |
|---|---|---|---|---|
| Q-91 | What is the scope of the extension? | The full RAG extension that the user approved: a document library, a search with embeddings and reranking, checked answers from several documents, the evidence of an answer and a large question set. It replaces "no embeddings" in ARC-05. The rules for bookings and the cases U1 to U15 stay. | C-13, C-14, C-15, C-16 | EPIC-08, ARC-05 |
| Q-92 | Which documents does the library have? | 42 documents: five short ones and 37 long ones, as listed in `docs/plan/04-product-data.md` section 6. The texts of P1, P2, P3, M1 and N1 do not change. The gaps that the criteria need stay: taking an instrument home, insurance, opening hours and booking hours. | C-13 | BR-16, BR-47, `business-rules.md` |
| Q-93 | Which instruments does the lab have? | 12 instruments with the same one-hour slots. The names of the nine new ones are a working choice. A reply or a question that lists the instruments, and the start screen, show all 12. | C-12 | BR-29, BR-39, `business-rules.md` "Instruments" |
| Q-94 | What does the search index contain? | Passages with their document, title, section and version. Only documents that are approved and current are in the index. The index and the vectors are local. | C-13 | BR-25, BR-47, ARC-02 |
| Q-95 | How does the search find and rank passages? | It combines a full-text search and a vector search, and a reranking model sets the order. The LLM receives a maximum of eight passages. If the embedding or the reranking is not available, the search continues without it. This decision replaces the search rule in Q-76 for the final release. | C-08, C-14 | BR-45, BR-51, ARC-05 |
| Q-96 | Where do the embedding and the reranking run, and which data leaves the application? | OpenRouter hosts them. The search texts, the question and approved passages leave the application. The vectors are stored locally. The models have published weights and a checked licence, and the user approves them at A3. | C-14 | ARC-02, NFR-03, NFR-08 |
| Q-97 | How does the application reason about an answer? | With three LLM calls after the proposal: plan, compose and verify. A rule question has a maximum of four LLM calls, and the number is fixed. A stricter safety rule comes first, then the rule for the instrument, then the later effective date. This decision changes the number of the calls in Q-03 and Q-67. | C-15 | BR-48, BR-49, BR-51, ARC-03 |
| Q-98 | How many citations does an answer have, and what does a partial answer say? | A maximum of four citations. The LLM returns statements, and each names its sources. A partial answer always says "The rest is not in the lab documents." The application no longer tells the LLM that more documents match, and it no longer asks the member for the rest in a new message. This decision replaces these parts of Q-43, Q-44 and Q-56, and the output in Q-67. | C-02 | BR-17, BR-24, BR-41, BR-45 |
| Q-99 | Can the member see how an answer was found? | Yes. Each rule answer, also the fixed sentence, has a closed part with the searches, the candidate passages, the sources of each statement, the number of removed statements and each fallback. It ends with the conversation. | C-16 | BR-50 |
| Q-100 | Which pass rule applies to the new probabilistic criteria? | Q-26 stays for U1 to U15 and for all earlier PROBABILISTIC criteria: five of five. AC-026-09, AC-027-02, AC-027-03, AC-027-04 and AC-027-08 use pass rates on the large question set. The targets in `docs/plan/05-test-strategy.md` section 4 are a working default until the user freezes them at A4. | - | NFR-12, NFR-13, `README.md` |
| Q-101 | Who has the questions and the list of facts of the library? | The external evaluator only. The application repository contains neither. The development does not read them or refer to them. | - | NFR-13, `dependencies.md` "Enabling work" |
| Q-102 | Which time limits apply? | 30 seconds for each LLM call, as before. 10 seconds for the embedding and 10 seconds for the reranking. 90 seconds for a full message turn. The page waits 100 seconds for the local application. | C-09, C-14 | BR-32, BR-51, NFR-14 |

### Notes on the closed questions

- SRC-01 and SRC-02 are not changed. SRC-01 still says that the conversation reuses the pending action. SRC-03 §3 replaces that point (Q-01, Q-04).
- D10 needs no correction for Q-03. It shows a reserve request, which has one LLM call. Its separate log entry after Confirm agrees with Q-08.
- The rows of Q-01 to Q-90 say where a later decision changes them. The original words of each decision stay.
- SRC-01 to SRC-08 do not change for Q-09 to Q-64. The user decided on 2026-12-24 to keep these decisions in the epics and the stories only.

### Source points that this backlog replaces or extends

The decisions in this file apply if a source says something different. Each epic file lists the points for its stories.

| Source | Point | Decision |
|---|---|---|
| SRC-03 §4 | The LLM returns one operation or names the missing details. It has no result for a message that fits no operation or that requests two operations | Q-15, Q-16 |
| SRC-03 §5 | No storage failure, no timeout value, no export method and no log entry for a Retry | Q-22, Q-23, Q-25 |
| SRC-03 §6 | No text of P2, P3 and N1 | Q-11, Q-12 |
| SRC-03 §7, U13 | The straight apostrophe | Q-31 |
| SRC-03 §7 | U1 to U6 are the release target, and U7 to U15 run in addition. Now U1 to U15 must all pass | Q-26 |
| D04 | "The citations are the ranked passages" | Q-29 |
| D01, SRC-03 §4, D07 | The search returns up to two passages, and `compose` returns text only. The search result now also tells if more documents match, and the LLM names the supporting passages | Q-44, changed by Q-98 |
| SRC-03 §4 and §5 | No result for an answer that names no passage or an incorrect passage | Q-57 |
| D04, D05, SRC-06, SRC-07, `12-replaced-review` | "A new request" closes the review. Each new message closes it | Q-04, Q-55 |
| D04 | The list of events that clear the pending action has no conflict. SRC-03 §3 has it, and BR-11 applies | Q-01, Q-55 |
| D07 | `list` has no booking ID. SRC-03 §4 has an optional booking ID, and it applies | Q-01 |
| Design brief for the screens | A different vermilion value. SRC-07 applies | Q-53 |
| SRC-06 | The lists of open wording and open content name the P2 and P3 text and the clock date | Q-09, Q-11 |
| `11-refusals` | The answers for another day and for two hours give only a part of the reason in SR-030 | Q-02 |

The decisions Q-65 to Q-90 replace or extend these points:

| Source | Point | Decision |
|---|---|---|
| SRC-03 §2 | The primary keys accept an empty value. Each rejection by the index means that the slot is taken | Q-72, Q-84 |
| SRC-03 §3 | The application keeps the result of the last confirmed action. Now it keeps the action and the booking ID | Q-71 |
| SRC-03 §4 | `SEARCH_DOCUMENTS` has a question only. Now it can also name an instrument | Q-69 |
| SRC-03 §5 | The session context has no unfinished request | Q-68 |
| SRC-03 §5 | No location of the log and no search rule | Q-76, Q-77 |
| D01, D04, D07 | Two components write the log, and one prompt serves the two LLM calls | Q-67, Q-77 |
| D07 | One operation, `compose` returns text, and no method has a session | Q-66, Q-67, Q-70 |
| `04-citations`, `05-rule-answers`, `11-refusals`, `12-replaced-review` | Sample text that does not meet the criteria | Q-83 |

The decisions Q-91 to Q-102 replace or extend these points:

| Source | Point | Decision |
|---|---|---|
| SRC-01 "What the first release covers" | Three instruments | Q-93 |
| SRC-01 "Lab documents" | Four approved sources, a search by keyword and up to two citations | Q-92, Q-95, Q-98 |
| SRC-01 "Simplified product architecture" | The local application searches the documents, and only the LLM is hosted | Q-96 |
| SRC-02 "Supporting information", Lab document | Policies P1 to P3 and manual M1, and up to two passages | Q-92, Q-98 |
| SRC-03 §4 | One call proposes, and one call composes the answer. The answer is one text | Q-97, Q-98 |
| SRC-03 §5 | Keyword search without embeddings, and each document is one passage | Q-91, Q-94, Q-95 |
| SRC-03 §5 | A time limit for each LLM call only | Q-102 |
| D01, D03, D04, D07 | One search step between two LLM calls, and no search index | Q-94, Q-95, Q-97 |
| `02-start`, `06b-missing-details`, `12b-member-switch`, `12d-after-reset`, `12e-chat-ended` | Three instruments | Q-93 |
| SRC-08 | Keyword search over four documents, and a maximum of two citations | Q-95, Q-98 |

`docs/prd/PRD-amendments.md` lists the points of SRC-01 and SRC-02.

## Open questions

No question is open.
