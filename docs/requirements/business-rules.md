# Business rules

Status: approved by the user on 2026-12-24 (Q-53). The user approved the fixes R-01 to R-38 on 2026-12-27, and the additions of Q-65 to Q-90 write them out. On the same day the user approved the full RAG extension (Q-91). BR-47 to BR-51 and the changes of Q-92 to Q-102 write it out. Their details are working choices under that approval. This file states each rule. Other files cite the rule ID. `docs/contract.md` gives the names, values, order and texts for the build. "C-nn" is one of its entries.

"Gate" names the question that must have an answer before the rule is final. The dash means no gate.

| ID | Rule | Sources | Gate |
|---|---|---|---|
| BR-01 | An instrument has a maximum of one active booking for each start time. | SRC-01 "Checks before review and at confirmation", SRC-02 "How availability works", SRC-03 §2 | - |
| BR-02 | A booking connects exactly one member and exactly one instrument for one hour. | SRC-02 "Core entities and relationships" | - |
| BR-03 | The booking day is tomorrow. The fixed demo clock and the lab time zone set the date. The demo clock date is January 14, 2027. The booking day is Friday, January 15, 2027. The pane shows the date. It does not have to show the weekday. The lab time zone is America/New_York. The clock time is 09:00, and no behavior depends on it. | SRC-01 "Release scope and acceptance", SRC-02 "How availability works", Q-09, Q-52, Q-78 | - |
| BR-04 | A slot starts on the hour. The first start is 08:00 and the last start is 17:00, lab time. | SRC-03 §1, D02, D06 | - |
| BR-05 | A slot is free when no active booking has that instrument and start time. The schedule gives the state at the time of each request. | SRC-02 "How availability works", SRC-01 "Schedule answers" | - |
| BR-06 | A member can view and cancel only the bookings of that member. The rule also applies to a lookup by ID. | SRC-01 "Schedule answers", SRC-02 "Member view" and "What changes the schedule" | - |
| BR-07 | An answer about a slot that another member booked shows only that the slot is occupied. It shows no name and no booking ID of the other member. | SRC-01 U6, SRC-02 "Member view" | - |
| BR-08 | The schedule changes only when the member selects Confirm and the application verifies the change again. Reset is the one exception. | SRC-01 "Reserving and cancelling a slot", SRC-03 §4 and §5 | - |
| BR-09 | An open review does not hold the slot. | SRC-01 "Reserving and cancelling a slot", SRC-02 "Booking lifecycle and supporting records" | - |
| BR-10 | A session holds a maximum of one pending action. | SRC-02 "Supporting information", SRC-03 §3 | - |
| BR-11 | A pending action ends after a confirmed change, a conflict at Confirm, Back, a member switch, a new message or a Reset. It does not expire. A message cannot change or confirm it. A page reload or a restart of the application also ends it, because the session ends. A Reset ends the pending actions of all sessions. | SRC-03 §3, D04, D05, Q-70, Q-75 | - |
| BR-12 | A repeated Confirm of one review changes the schedule a maximum of one time. A repeated Confirm of the last confirmed action shows the same result, also for a cancellation. If another booking has the released slot at that time, the repeated result says only that the booking is cancelled. A saved block has no buttons. The application builds the repeated result again from the schedule. For a reservation, it adds that the slot is already booked. If it cannot read the schedule, a repeated reservation result shows the read failure with Retry, and a repeated cancellation result does not give the state of the slot. Confirm and Back stay enabled after the first press, until the block changes. | SRC-01 "Checks before review and at confirmation", SRC-02 "What changes the schedule", SRC-03 §3, Q-19, Q-07, Q-49, Q-71 | - |
| BR-13 | A saved booking is Active or Cancelled. A cancelled booking keeps its ID and history, and it does not become active again. A later booking of the slot gets a new ID. An ID is unique in the current schedule. After a Reset, a new booking can use the ID of a removed booking. The ID of a new booking is the letter B and the highest booking number in the schedule plus one. Thus the first new booking after a Reset is B202. The IDs of reviews, sessions, turns and log entries are random and are never used again. | SRC-02 "How availability works" and "Booking lifecycle and supporting records", D05, Q-10, Q-78 | - |
| BR-14 | A confirmed cancellation changes only the booking on the review card. All other bookings stay the same. The slot becomes free immediately. | SRC-01 "Checks before review and at confirmation" | - |
| BR-15 | If two or more active bookings match a cancel request, the application asks which one. It does not open a review before the answer. | SRC-01 "Interaction requirements", SRC-03 §5 | - |
| BR-16 | The application answers rule questions only from documents that are approved and current (BR-47). P1, P2, P3 and M1 are approved and keep their text. They stay the only source for cancellation, booking length, the collection of the camera and its accessories. The notes of members are not approved. The application stores member note N1 as not approved, and no answer uses it. | SRC-01 "Lab documents", SRC-02 "Supporting information", Q-12, Q-91, Q-92 | - |
| BR-17 | A rule answer cites a maximum of four passages, and only passages that support a statement of the answer. Each citation has the source type, the source ID, the title, the section and the passage. The citations are in the order of the search. The LLM names the passages that support each statement. The application adds the citations of these passages. | SRC-01 "Lab documents", SRC-02 "Supporting information", Q-29, Q-44, Q-98 | - |
| BR-18 | Policy P2 permits two hours for an oscilloscope. BorrowBay still offers one-hour bookings only. | SRC-01 "Lab documents", SRC-02 "How availability works", SRC-03 §1 | - |
| BR-19 | The member selector sets the member. The application ignores a member ID from the LLM. | SRC-03 §4, D03, D07 | - |
| BR-20 | Reset makes B101, B102 and B201 active, removes all other bookings and clears the session. Maya is then the selected member. The request log keeps its entries. A Reset clears all sessions. A page reload starts a new session with Maya and the start screen. A restart of the application ends all sessions. A reload and a restart keep the bookings and the request log. The application loads the starting schedule only into a database without tables. | SRC-01 "Release scope and acceptance", SRC-02 "Starting schedule", SRC-03 §5, Q-20, Q-70, Q-75 | - |
| BR-21 | A member can cancel at any time before the slot starts, with no penalty. This release needs no time check, because every booking is for tomorrow. | SRC-03 §6 | - |
| BR-22 | A back action, a conflict, an invalid time, an API timeout or an unavailable API leaves the bookings unchanged. | SRC-01 "Interaction requirements", SRC-02 "What changes the schedule" | - |
| BR-23 | Without a date or a duration, an availability or reserve request uses tomorrow and one hour. For a missing instrument or time, the application uses the context only if the reference is clear. If the reference is not clear, the application asks for that detail, also when the context has a value for it. A time without am or pm has the meaning that is inside 08:00 to 17:00. A question of the application keeps the unfinished request for the next message only. The same applies after an occupied slot, a conflict, a refusal, a cancel request without a review, and a reservation review that a new message closed. The unfinished request never restores a review. It stays after an LLM failure or a read failure. A member switch and a Reset clear it. C-03 of the contract gives each case. | SRC-03 §5, SRC-05 defaults, Q-66, Q-68 | - |
| BR-24 | The LLM composes a rule answer only from the retrieved approved passages. If they do not answer the question, the answer is the fixed sentence in SR-014. If they answer only a part, the answer gives that part, and BR-45 sets the text for the rest. An answer consists of statements, and each statement names its passages. BR-48 says which rule applies if two documents differ. BR-49 sets the check before the answer is shown. The application prints the fixed sentence itself, without a citation, if the LLM reports that the passages do not answer. | SRC-03 §4, SRC-01 "Lab documents", Q-30, Q-43, Q-56, Q-67, Q-97, Q-98 | - |
| BR-25 | Each member message, each Confirm and each Back creates one request log entry. A turn that ends in an LLM failure also gets an entry. Each Retry creates its own entry. An item without a value is empty. The entry contains only cited sources and changed bookings. A Retry of a Reset creates no entry. After an LLM failure, the decision says that the turn failed and that the bookings did not change. The proposed operation is the document search if a later LLM call failed, and it is empty if the first call failed. The source IDs are passage IDs. If a Confirm cannot save its change, the decision says that the change was not saved. The proposed operation of a Confirm or a Back is empty. The decision has the form "code: detail", with the codes in C-07 of the contract. The detail never names another member or a booking ID of that member. If a member switch or a Reset ends a pending message, the turn has one entry with the code `discarded`. If the schedule cannot be read, the code is `failed_read`. Only the orchestrator writes entries. It writes the entry after the schedule transaction and before the reply. | SRC-03 §5, SRC-01 "Records", Q-22, Q-40, Q-48, Q-50, Q-58, Q-61, Q-77, Q-94, Q-97 | - |
| BR-26 | An availability question for a slot outside BR-03 or BR-04, or for two hours, gets the slot rule as its answer. The answer never says that the slot is free. C-12 of the contract gives the text. | Q-13, Q-83 | - |
| BR-27 | One availability question covers one slot. If a member asks for all free hours, the time is a missing detail. | Q-14 | - |
| BR-28 | If one message requests two or more operations, the application runs none of them. It asks the member to send one request at a time. Questions about two slots, a request to cancel two bookings, and a rule question with a schedule question are two or more operations. Two rule topics are one document search. "Reserve it if it is free" is one reservation request. The application writes the reply. | Q-15, Q-66, Q-83 | - |
| BR-29 | If a message fits no operation, the reply says what BorrowBay can do. If a request names an unknown instrument, the reply shows all 12 instruments, each with its name and its ID, in the order of the data. The reply for an unknown instrument comes before a slot rule and before a missing detail. A document search and a booking list ignore an unknown instrument. The application writes the two replies. | Q-16, Q-66, Q-83, Q-93 | - |
| BR-30 | A lookup by ID finds active bookings only. For an own cancelled booking, the answer says that no active booking has this ID. A cancel request with an ID that does not exist, or with the ID of a booking of another member, gets the same answer as an unknown ID. For the ID of an own cancelled booking, the answer says that the booking is already cancelled. If a cancel request gives an ID and other details, all must match. A cancel request that matches no active booking by its details gets the answer that no active booking matches. No slot rule applies to a cancel request. | Q-17, Q-18, Q-66 | - |
| BR-31 | The application discards a reply that arrives after a member switch, a Reset or a timeout error. Send is available immediately after a member switch or a Reset. It also discards a reply to an earlier attempt of the same message. A session ID, a counter that rises at each member switch and Reset, and an ID for each turn identify a late reply. A Confirm or a Back with old values gets the answer that the review is closed. A message with old values is not handled, and the page starts a new session with a notice. | Q-21, Q-70 | - |
| BR-32 | The application waits 30 seconds for each LLM call. Then the call times out. Retry has no limit. The 30 seconds are clock time for the full call, also if the reply arrives slowly. The application never repeats a call automatically. A bad key, a rate limit and each other provider error have the same result for the member as an LLM that is not available. The cause goes to the server console only. BR-51 gives the limits for the embedding, the reranking and the full turn. | Q-22, Q-79, Q-81, Q-102 | - |
| BR-33 | The demo operator exports the request log with a local command. The command writes a JSON file to the project folder. An empty log gives an empty JSON list. The file is `request-log.json`. A new export overwrites it. | Q-23, Q-77 | - |
| BR-34 | If the application cannot read the schedule, it says so. If it cannot save a change, it says that nothing changed. It offers Retry in the two cases. Retry does the same message, Confirm or Reset again. After a failed Confirm, the review stays open. A read failure shows an alert in the position of the reply. A failed Confirm shows an alert after the open review. A failed Reset keeps its dialog open, with Keep bookings and Retry. At Confirm, only a failed availability check or a rejection by the unique index for active slots means that the slot is taken. Each other database error is a storage failure. Before Retry handles a message again, it restores the context and the unfinished request from before the failed attempt. If the local application does not answer, the page shows an alert. It offers Retry for a Confirm or a Reset. For a message it offers no Retry and tells the member to check the bookings and to send the message again. | Q-25, Q-48, Q-72, Q-73, Q-74 | - |
| BR-35 | The booking list shows the bookings in the order of their start times. Bookings with the same start time are in the order of their instrument IDs. It is always the full list of the active bookings of the member. | Q-32, Q-60 | - |
| BR-36 | A Confirm or a Back of a review that is not open changes nothing. The application says that the review is closed, and another open review stays open. BR-12 is the exception for a Confirm of the last confirmed action. | Q-33, Q-45 | - |
| BR-37 | If a reservation request breaks two or more slot rules, the answer gives each reason that applies. The answer says one time that nothing is booked. C-12 of the contract gives the texts and says which slot rule applies. | Q-34, Q-83 | - |
| BR-38 | A document search, an availability check, a reservation request or a cancel request that names an instrument or a valid slot sets that value in the context. A document search sets only the instrument. A booking list and a lookup by ID change nothing, also if they name an instrument. An unknown instrument changes nothing. A cancellation review sets the instrument, date and slot of its booking when it opens. A request that a slot rule refuses clears the last date and slot. An availability question that gets the slot rule as its answer (BR-26) also clears them. Each other value stays until a new value replaces it. | Q-35, Q-47, Q-54, Q-59, Q-69 | - |
| BR-39 | If the instrument and the time are both missing, the application asks one question for the two details. A question for the instrument, alone or with the time, gives the list of all 12 instruments. | Q-36, Q-93 | - |
| BR-40 | When the member sends a new message after an error, the earlier error no longer offers Retry. Retry of a Confirm also disappears when its review ends in another way, for example by Back. | Q-37, Q-72 | - |
| BR-41 | An answer from the compose call is not valid in these cases: it has no statement or more than eight statements, a statement has no text, a statement names no passage, a statement names a passage that the LLM did not receive, or the statements name more than four different passages. The fixed sentence in SR-014 does not need a named passage. The compose call returns the status answered, partial or not found, and the statements with their source IDs. The status not found, or a text that differs from the fixed sentence only in the apostrophe, letter case, spaces or final stop, gives the fixed sentence. The proposal of the first LLM call is not valid if step 1 of the check order in C-01 of the contract applies, for example with the time 25:00. BR-49 and BR-51 say what a failure of the other calls does. | Q-38, Q-57, Q-66, Q-67, Q-97, Q-98 | - |
| BR-42 | Send with an empty input sends no message. An open review stays open. Text with only spaces counts as empty. A message has a maximum of 2,000 characters. Enter sends the message, and Shift+Enter adds a line. | Q-39, Q-81, Q-82 | - |
| BR-43 | If the application cannot write the log entry, a turn still has its usual result. A Confirm saves its change, a message gets its answer and a Back closes its review. The log is a separate file, so that a failure of the log and a failure of the schedule are independent. | Q-41, Q-61, Q-77 | - |
| BR-44 | A member switch and a Reset clear the text in the message input. | Q-42 | - |
| BR-45 | A document search gives the LLM a maximum of eight passages, the ones with the highest rank. Each has its ID, source type, title, section, scope and effective date. If the passages answer only a part of the question, the answer ends with the sentence "The rest is not in the lab documents." The application adds this sentence. C-14 of the contract gives the search: full text and vectors, a combined order and a reranking. The search in C-08 of the contract is the first step of the build only. The search text comes from the message of the member, and from the instrument name if the message names no instrument. In the final release, the plan in BR-51 splits a question into searches. | Q-30, Q-43, Q-44, Q-56, D01, Q-67, Q-76, Q-95, Q-97, Q-98 | - |
| BR-46 | If an availability or reserve request breaks a slot rule and also has no instrument or no time, the application gives the reason for the slot rule. It does not ask for the missing detail. The reply for an unknown instrument (BR-29) comes before the two. | Q-46, `11-refusals`, Q-66 | - |
| BR-47 | Only a document that is approved and current is in the search index. The library has 42 documents. Every other document, that is, an old version or a note of a member, never reaches the index, a request to a hosted service, a citation or the evidence of an answer. The application splits a long document into passages that keep the document, the title, the section and the version. A short document is one passage. The same library always gives the same passages. C-13 of the contract gives the details. | Q-91, Q-92, Q-94 | - |
| BR-48 | If two current documents give different rules, the answer applies them in this order. A stricter safety rule comes before a less strict rule. Otherwise, a rule for the named instrument comes before a rule for the full lab. Otherwise, the rule with the later effective date applies. The answer says which rule applies and to which instrument. | Q-97 | - |
| BR-49 | Before the application shows a rule answer, an LLM call checks each statement against the passages that the statement names. The application removes each statement that the check does not support. It also removes each citation that no other statement names. If it removed a statement and others stay, the answer ends with "I couldn’t confirm the rest in the lab documents." This sentence replaces the sentence for the rest in BR-45. If no statement stays, the answer is the fixed sentence in SR-014. If the check fails, the member sees the error with Retry, and the application never shows the unchecked answer. | Q-97 | - |
| BR-50 | Each rule answer, also the fixed sentence, has a closed part that shows how the answer was found. It has the searches, the candidate passages in their order, the passages that the LLM received, the shown statements with their sources, the number of removed statements and each fallback. It never shows a document that is not approved or not current, data of a member, a prompt, the reasoning text of the LLM, the text of a removed statement or the key. No other reply has this part. It ends with the conversation, and the request log does not change. C-16 of the contract gives the fields. | Q-99 | - |
| BR-51 | A rule question makes a maximum of four LLM calls: propose, plan, compose and verify. The plan splits the question into one to three searches. If the plan fails, the application makes one search with the question. The embedding and the reranking have a limit of 10 seconds each. If the embedding is not available, the search uses the full text only. If the reranking is not available, the combined order stays. These fallbacks are not LLM failures, and the member still gets an answer. If the search index cannot be read, the turn ends with an error and Retry. A full message turn has a limit of 90 seconds. Then it ends like an LLM timeout, with the error and Retry. | Q-95, Q-97, Q-102 | - |

## Points about these rules

- BR-13 and BR-20 differ for a starting booking that a member cancelled. After a Reset, B101 is active again with the same ID. This backlog treats Reset as the exception to BR-13.
- The log keeps its entries after a Reset, and a booking ID can occur again. Thus one booking ID in the log can name two different bookings, one before and one after the Reset.
- Because a booking ID can occur again after a Reset, the log is exported after each acceptance case (C-09).
- In the code, `start_time` is the hour and a `Slot` is an instrument, a start and an end (Q-78). In BR-38, "slot" means the start and the end.
- BR-45, BR-47 to BR-51 state the final release. The build reaches it in the steps A1 to A5 of `docs/plan/03-boilerplate-plan.md`.
- The table "Starting schedule" has three bookings. The number of instruments (Q-93) does not change them.
- A source "Q-nn" is a decision of the user. `open-questions.md` gives its date.
- No source limits how many bookings one member can have. No source forbids two instruments at the same hour for one member. The backlog adds no such rule.

## Starting schedule

| Booking | Member | Instrument | Lab time |
|---|---|---|---|
| B101 | Maya | OSC-01, oscilloscope | 14:00 to 15:00 |
| B102 | Maya | CAM-01, thermal camera | 15:00 to 16:00 |
| B201 | Leo | LOG-01, logic analyzer | 16:00 to 17:00 |

Sources: SRC-01 "Release scope and acceptance", SRC-02 "Starting schedule".

## Instruments

The lab has 12 instruments (Q-93). All have the same one-hour slots, and no starting booking uses the nine new ones. The names of the nine new ones are a working choice.

| ID | Name |
|---|---|
| OSC-01 | Oscilloscope |
| CAM-01 | Thermal camera |
| LOG-01 | Logic analyzer |
| SPA-01 | Spectrum analyzer |
| VNA-01 | Network analyzer |
| SIG-01 | Signal generator |
| PSU-01 | Programmable power supply |
| DMM-01 | Bench multimeter |
| LCR-01 | LCR meter |
| SMU-01 | Source measure unit |
| ELD-01 | Electronic load |
| ENV-01 | Environmental chamber |

## Document text from the sources

The library has 42 documents: these five short ones and 37 long ones. `docs/plan/04-product-data.md` section 6 lists all of them. No current document says if a member can take an instrument home or keep it overnight, and none gives the opening hours, the booking hours or a rule for insurance. These gaps are deliberate (Q-92).

| ID | Document | Text status |
|---|---|---|
| P1 | Cancellation policy | Fictional text in SRC-03 §6. Approved with SRC-03 |
| P2 | Booking policy | Text below. Approved on 2026-12-24 (Q-11) |
| P3 | Camera collection | Text below. Approved on 2026-12-24 (Q-11) |
| M1 | Equipment manual | Fictional text in SRC-03 §6. Approved with SRC-03 |
| N1 | Member note | Text below. The document is not approved for answers (Q-12) |

### Text of P2, P3 and N1

**P2, Booking policy**

> An oscilloscope booking can last up to two hours. The booking interface offers one-hour reservations only.

**P3, Camera collection**

> Collect the thermal camera at the front desk. Bring your lab badge.

**N1, Member note (not approved)**

> I kept the thermal camera overnight and nobody minded.
