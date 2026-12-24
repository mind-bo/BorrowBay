# Business rules

Status: approved by the user on 2026-12-24 (Q-53). The rules contain the decisions Q-01 to Q-64. This file is the only place that states a rule in full. Other files cite the rule ID.

"Gate" names the question that must have an answer before the rule is final. The dash means no gate.

| ID | Rule | Sources | Gate |
|---|---|---|---|
| BR-01 | An instrument has a maximum of one active booking for each start time. | SRC-01 "Checks before review and at confirmation", SRC-02 "How availability works", SRC-03 §2 | - |
| BR-02 | A booking connects exactly one member and exactly one instrument for one hour. | SRC-02 "Core entities and relationships" | - |
| BR-03 | The booking day is tomorrow. The fixed demo clock and the lab time zone set the date. The demo clock date is January 14, 2027. The booking day is Friday, January 15, 2027. The pane shows the date. It does not have to show the weekday. | SRC-01 "Release scope and acceptance", SRC-02 "How availability works", Q-09, Q-52 | - |
| BR-04 | A slot starts on the hour. The first start is 08:00 and the last start is 17:00, lab time. | SRC-03 §1, D02, D06 | - |
| BR-05 | A slot is free when no active booking has that instrument and start time. The schedule gives the state at the time of each request. | SRC-02 "How availability works", SRC-01 "Schedule answers" | - |
| BR-06 | A member can view and cancel only the bookings of that member. The rule also applies to a lookup by ID. | SRC-01 "Schedule answers", SRC-02 "Member view" and "What changes the schedule" | - |
| BR-07 | An answer about a slot that another member booked shows only that the slot is occupied. It shows no name and no booking ID of the other member. | SRC-01 U6, SRC-02 "Member view" | - |
| BR-08 | The schedule changes only when the member selects Confirm and the application verifies the change again. Reset is the one exception. | SRC-01 "Reserving and cancelling a slot", SRC-03 §4 and §5 | - |
| BR-09 | An open review does not hold the slot. | SRC-01 "Reserving and cancelling a slot", SRC-02 "Booking lifecycle and supporting records" | - |
| BR-10 | A session holds a maximum of one pending action. | SRC-02 "Supporting information", SRC-03 §3 | - |
| BR-11 | A pending action ends after a confirmed change, a conflict at Confirm, Back, a member switch, a new message or a Reset. It does not expire. A message cannot change or confirm it. | SRC-03 §3, D04, D05 | - |
| BR-12 | A repeated Confirm of one review changes the schedule a maximum of one time. A repeated Confirm of the last confirmed action shows the same result, also for a cancellation. If another booking has the released slot at that time, the repeated result says only that the booking is cancelled. A saved block has no buttons. | SRC-01 "Checks before review and at confirmation", SRC-02 "What changes the schedule", SRC-03 §3, Q-19, Q-07, Q-49 | - |
| BR-13 | A saved booking is Active or Cancelled. A cancelled booking keeps its ID and history, and it does not become active again. A later booking of the slot gets a new ID. An ID is unique in the current schedule. After a Reset, a new booking can use the ID of a removed booking. | SRC-02 "How availability works" and "Booking lifecycle and supporting records", D05, Q-10 | - |
| BR-14 | A confirmed cancellation changes only the booking on the review card. All other bookings stay the same. The slot becomes free immediately. | SRC-01 "Checks before review and at confirmation" | - |
| BR-15 | If two or more active bookings match a cancel request, the application asks which one. It does not open a review before the answer. | SRC-01 "Interaction requirements", SRC-03 §5 | - |
| BR-16 | Only P1, P2, P3 and M1 are approved documents. The application stores member note N1 as not approved, and no answer uses it. | SRC-01 "Lab documents", SRC-02 "Supporting information", Q-12 | - |
| BR-17 | A rule answer cites a maximum of two passages, and only passages that support the answer. Each citation has the source type, the source ID and the passage. The LLM names the passages that support its answer. The application adds the citations of these passages. | SRC-01 "Lab documents", SRC-02 "Supporting information", Q-29, Q-44 | - |
| BR-18 | Policy P2 permits two hours for an oscilloscope. BorrowBay still offers one-hour bookings only. | SRC-01 "Lab documents", SRC-02 "How availability works", SRC-03 §1 | - |
| BR-19 | The member selector sets the member. The application ignores a member ID from the LLM. | SRC-03 §4, D03, D07 | - |
| BR-20 | Reset makes B101, B102 and B201 active, removes all other bookings and clears the session. Maya is then the selected member. The request log keeps its entries. | SRC-01 "Release scope and acceptance", SRC-02 "Starting schedule", SRC-03 §5, Q-20 | - |
| BR-21 | A member can cancel at any time before the slot starts, with no penalty. This release needs no time check, because every booking is for tomorrow. | SRC-03 §6 | - |
| BR-22 | A back action, a conflict, an invalid time, an API timeout or an unavailable API leaves the bookings unchanged. | SRC-01 "Interaction requirements", SRC-02 "What changes the schedule" | - |
| BR-23 | Without a date or a duration, an availability or reserve request uses tomorrow and one hour. For a missing instrument or time, the application uses the context only if the reference is clear. If the reference is not clear, the application asks for that detail, also when the context has a value for it. | SRC-03 §5, SRC-05 defaults | - |
| BR-24 | The LLM composes a rule answer only from the retrieved approved passages. If they do not answer the question, the answer is the fixed sentence in SR-014, also if more approved documents match. If they answer only a part, the answer gives that part, and BR-45 sets the text for the rest. | SRC-03 §4, SRC-01 "Lab documents", Q-30, Q-43, Q-56 | - |
| BR-25 | Each member message, each Confirm and each Back creates one request log entry. A turn that ends in an LLM failure also gets an entry. Each Retry creates its own entry. An item without a value is empty. The entry contains only cited sources and changed bookings. A Retry of a Reset creates no entry. After an LLM failure, the decision says that the turn failed and that the bookings did not change. The proposed operation is the document search if the second LLM call failed, and it is empty if the first call failed. If a Confirm cannot save its change, the decision says that the change was not saved. The proposed operation of a Confirm or a Back is empty. | SRC-03 §5, SRC-01 "Records", Q-22, Q-40, Q-48, Q-50, Q-58, Q-61 | - |
| BR-26 | An availability question for a slot outside BR-03 or BR-04, or for two hours, gets the slot rule as its answer. The answer never says that the slot is free. | Q-13 | - |
| BR-27 | One availability question covers one slot. If a member asks for all free hours, the time is a missing detail. | Q-14 | - |
| BR-28 | If one message requests two or more operations, the application runs none of them. It asks the member to send one request at a time. | Q-15 | - |
| BR-29 | If a message fits no operation, the reply says what BorrowBay can do. If a request names an unknown instrument, the reply names the three instruments. | Q-16 | - |
| BR-30 | A lookup by ID finds active bookings only. For an own cancelled booking, the answer says that no active booking has this ID. A cancel request that matches no booking, or that names the booking of another member, gets the same answer as an unknown ID. | Q-17, Q-18 | - |
| BR-31 | The application discards a reply that arrives after a member switch, a Reset or a timeout error. Send is available immediately after a member switch or a Reset. | Q-21 | - |
| BR-32 | The application waits 30 seconds for each LLM call. Then the call times out. Retry has no limit. | Q-22 | - |
| BR-33 | The demo operator exports the request log with a local command. The command writes a JSON file to the project folder. An empty log gives an empty JSON list. | Q-23 | - |
| BR-34 | If the application cannot read the schedule, it says so. If it cannot save a change, it says that nothing changed. It offers Retry in the two cases. Retry does the same message, Confirm or Reset again. After a failed Confirm, the review stays open. | Q-25, Q-48 | - |
| BR-35 | The booking list shows the bookings in the order of their start times. Bookings with the same start time are in the order of their instrument IDs. It is always the full list of the active bookings of the member. | Q-32, Q-60 | - |
| BR-36 | A Confirm or a Back of a review that is not open changes nothing. The application says that the review is closed, and another open review stays open. BR-12 is the exception for a Confirm of the last confirmed action. | Q-33, Q-45 | - |
| BR-37 | If a reservation request breaks two or more slot rules, the answer gives each reason that applies. | Q-34 | - |
| BR-38 | A request that names an instrument or a valid slot sets that value in the context. A cancellation review sets the instrument, date and slot of its booking when it opens. A request that a slot rule refuses clears the last date and slot. An availability question that gets the slot rule as its answer (BR-26) also clears them. Each other value stays until a new value replaces it. | Q-35, Q-47, Q-54, Q-59 | - |
| BR-39 | If the instrument and the time are both missing, the application asks one question for the two details. | Q-36 | - |
| BR-40 | When the member sends a new message after an error, the earlier error no longer offers Retry. | Q-37 | - |
| BR-41 | An answer from the second LLM call is not valid if it is empty, if it names no passage, or if it names a passage that the search did not return. The fixed sentence in SR-014 does not need a named passage. | Q-38, Q-57 | - |
| BR-42 | Send with an empty input sends no message. An open review stays open. | Q-39 | - |
| BR-43 | If the application cannot write the log entry, a turn still has its usual result. A Confirm saves its change, a message gets its answer and a Back closes its review. | Q-41, Q-61 | - |
| BR-44 | A member switch and a Reset clear the text in the message input. | Q-42 | - |
| BR-45 | A document search gives the LLM a maximum of two passages. If more approved documents match, the application tells the LLM. An answer to only a part of the question then asks the member to send the rest as a new question. If no more documents match, it says that the rest is not in the lab documents. | Q-30, Q-43, Q-44, Q-56, D01 | - |
| BR-46 | If an availability or reserve request breaks a slot rule and also has no instrument or no time, the application gives the reason for the slot rule. It does not ask for the missing detail. | Q-46, `11-refusals` | - |

## Points about these rules

- BR-13 and BR-20 differ for a starting booking that a member cancelled. After a Reset, B101 is active again with the same ID. This backlog treats Reset as the exception to BR-13.
- The log keeps its entries after a Reset, and a booking ID can occur again. Thus one booking ID in the log can name two different bookings, one before and one after the Reset.
- A source "Q-nn" is a decision of the user. `open-questions.md` gives its date.
- No source limits how many bookings one member can have. No source forbids two instruments at the same hour for one member. The backlog adds no such rule.

## Starting schedule

| Booking | Member | Instrument | Lab time |
|---|---|---|---|
| B101 | Maya | OSC-01, oscilloscope | 14:00 to 15:00 |
| B102 | Maya | CAM-01, thermal camera | 15:00 to 16:00 |
| B201 | Leo | LOG-01, logic analyzer | 16:00 to 17:00 |

Sources: SRC-01 "Release scope and acceptance", SRC-02 "Starting schedule".

## Document text from the sources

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
