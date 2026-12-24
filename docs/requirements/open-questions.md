# Open questions

Status: Q-01 to Q-64 are closed. No question is open. An "F" number refers to a finding in `reviews/backlog-verification.md`. An "R" number refers to a finding in `reviews/backlog-re-verification.md`.

## Closed questions

The user approved these decisions on 2026-12-24. The text of each decision is in the document in the last column.

| ID | Question | Decision | Recorded in |
|---|---|---|---|
| Q-01 | Is the implementation decisions file (SRC-03) an approved source? | Yes. It has precedence over SRC-01 on the points that it closes. | SRC-03 introduction |
| Q-02 | Are the design defaults and the screen wording requirements? | The behavior is approved. The wording is sample text, except the sentences that SRC-01 quotes. | SRC-06 "Design defaults", SRC-05 |
| Q-03 | Who writes the answer to a rule question? | The LLM composes the answer from the retrieved passages only. This is a second LLM call in the same turn. | SRC-03 §4, SRC-08, D01, D02, D03, D04, D07 |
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
| Q-16 | What is the reply to a message that fits no operation, or that names an unknown instrument? | No operation: the reply says what BorrowBay can do. Unknown instrument: the reply names the three instruments. | BR-29 |
| Q-17 | What is the reply if a cancel request matches no booking, or names the ID of another member? | The same answer as for an unknown ID. It reveals nothing about the other booking. | BR-30 |
| Q-18 | What does an ID lookup show for the member's own cancelled booking? | The answer says that no active booking has this ID. | BR-30 |
| Q-19 | What does a second Confirm on a cancellation show? | The same cancellation result. | BR-12 |
| Q-20 | Does the request log keep its entries after a Reset? | Yes. The log is release evidence. | BR-20 |
| Q-21 | What happens to a late reply? It can arrive after a member switch, after a Reset or after a timeout error. Is Send available for the new session before the late reply arrives? | The application discards the late reply. Send is available after the switch or the Reset. | BR-31 |
| Q-22 | How long does the application wait for the LLM? Does Retry have a limit, and does each Retry create a log entry? | 30 seconds for each LLM call, as a start value. Retry has no limit. Each Retry creates one log entry. | BR-32, BR-25 |
| Q-23 | How does the demo operator export the request log? Where does the export go, and what does an export of an empty log contain? | A local command writes a JSON file to the project folder. The screens get no control. An empty log gives an empty JSON list. | BR-33 |
| Q-24 | Where must "model and schedule errors" be reported separately? | In the release results. The log gets no error type. | SR-069 |
| Q-25 | What does the member see if the schedule cannot be read or saved? | Read failure: the application says so. Save failure: it says that nothing changed. It offers Retry in the two cases. | BR-34 |
| Q-26 | How many runs must pass for a check that depends on the LLM? Do U7 to U15 gate the release? | Each check runs five times, and all five runs must pass. U7 to U15 gate the release. | NFR-11, NFR-12, SR-068, `README.md` |
| Q-27 | Must the application support two sessions at the same time? | No. The booking rule applies, but the interface does not have to support two sessions. | NFR-02 |
| Q-28 | Which revision of SRC-01 and SRC-02 is approved, and who approved it? | The user approved the current revisions on 2026-12-24. | `source-register.md` |
| Q-29 | Does a citation show each retrieved passage or only the passages that support the answer? | Only the passages that support the answer. | BR-17 |
| Q-30 | What is the answer if the passages answer only a part of the question, or if a question needs three sources? | The answer gives the supported part. It says that the rest is not in the lab documents. Q-43 covers a question that needs three sources. | BR-24 |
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
| Q-43 | What does the answer say if one question needs three sources? | The answer gives the parts that the two cited passages support. It asks the member to send the rest as a new question. | BR-24 |
| Q-44 | How does the LLM know that a third document has an answer, and who selects the citations? (F-02) | The search gives a maximum of two passages. The application tells the LLM if more documents match. The LLM names the passages that support its answer, and the application adds their citations. | BR-17, BR-45 |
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
| Q-56 | Which answer applies if the two passages do not answer and more documents match? (R-01) | The fixed not-found sentence. For an answer to a part of the question, the text "not in the lab documents" applies only if no more documents match. | BR-24, BR-45 |
| Q-57 | What occurs if the LLM names no passage, or a passage that the search did not return? (R-02) | The answer is not valid. The application shows the error with Retry. The fixed sentence needs no named passage. This decision changes Q-38. | BR-41 |
| Q-58 | Which log values apply if the second LLM call fails? (R-03) | The turn failed and the bookings did not change. The proposed operation is the document search. It is empty if the first call failed. This decision changes Q-50. | BR-25 |
| Q-59 | Does an availability question that breaks a slot rule clear the last date and slot? (R-04) | Yes. | BR-38 |
| Q-60 | Which order applies to bookings with the same start time? (R-06) | The order of the instrument IDs. | BR-35 |
| Q-61 | Which log decision applies after a storage failure at Confirm? What occurs if the log entry of a message or a Back cannot be written? (R-07) | The change was not saved. The message or the Back still has its usual result. | BR-25, BR-43 |
| Q-62 | Do US-003, US-014 and US-020 stay approved after the changes to their rules and dependencies? (R-09) | Yes. US-019 goes back to READY_FOR_REVIEW, because Q-57 adds criteria. | Front matter of the stories |
| Q-63 | Are all stories approved after the corrections? (S-03) | Yes. The user approved the 19 changed stories and confirmed the approval of US-002 and US-025. All 25 stories have the status APPROVED. | Front matter of the stories |
| Q-64 | Which provider runs the LLM? | OpenRouter. The backlog treats the model as a black box. The user has not selected a model. | ARC-01 |

### Notes on the closed questions

- SRC-01 and SRC-02 are not changed. SRC-01 still says that the conversation reuses the pending action. SRC-03 §3 replaces that point (Q-01, Q-04).
- D10 needs no correction for Q-03. It shows a reserve request, which has one LLM call. Its separate log entry after Confirm agrees with Q-08.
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
| D01, SRC-03 §4, D07 | The search returns up to two passages, and `compose` returns text only. The search result now also tells if more documents match, and the LLM names the supporting passages | Q-44 |
| SRC-03 §4 and §5 | No result for an answer that names no passage or an incorrect passage | Q-57 |
| D04, D05, SRC-06, SRC-07, `12-replaced-review` | "A new request" closes the review. Each new message closes it | Q-04, Q-55 |
| D04 | The list of events that clear the pending action has no conflict. SRC-03 §3 has it, and BR-11 applies | Q-01, Q-55 |
| D07 | `list` has no booking ID. SRC-03 §4 has an optional booking ID, and it applies | Q-01 |
| Design brief for the screens | A different vermilion value. SRC-07 applies | Q-53 |
| SRC-06 | The lists of open wording and open content name the P2 and P3 text and the clock date | Q-09, Q-11 |
| `11-refusals` | The answers for another day and for two hours give only a part of the reason in SR-030 | Q-02 |

## Open questions

No question is open.
