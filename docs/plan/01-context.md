# 01. Context

A short digest of the sources. `contract.md` binds the build; `requirements/` has the full text of each rule.

## 1. What the application does

BorrowBay is a chat application for one lab. A member asks a question or makes a request in one chat pane. The application can do five things:

| Operation | Result |
|---|---|
| Answer a rule question | An answer from the approved lab documents, with up to four citations that open |
| Check one slot | Free, occupied, or occupied by the member's own booking |
| List the member's bookings, or look up one ID | A table of the member's own active bookings |
| Reserve a slot | A yellow review. Nothing is saved until the member selects Confirm |
| Cancel a booking | The same: first a review, then Confirm |

An open-source LLM, reached through OpenRouter, reads each message and proposes one operation. It also writes the rule answers. **The application checks every value and decides. The LLM never changes the schedule.**

It is a demo with fictional data. Two members exist, Maya and Leo, without a sign-in. A selector changes the member, and Reset restores the starting data. An acceptance journey goes through all functions: ask where to collect the camera, check a slot, reserve it, list the bookings, cancel only that booking, check the slot again.

**Not in the release:** staff approval, real calendars, payments, maintenance, uploads, hosting of the application, a local model, agents, a vector database, fine-tuning.

## 2. Fixed data

| Item | Value |
|---|---|
| Today, booking day | Thursday, January 14, 2027; Friday, January 15, 2027, on a fixed demo clock |
| Lab time zone | America/New_York, shown as "Eastern time" |
| Slots | One hour, starts on the hour from 08:00 to 17:00, for tomorrow only |
| Instruments | 12, from OSC-01 Oscilloscope to ENV-01 Environmental chamber (`04`, section 5) |
| Starting bookings | B101 Maya OSC-01 14:00; B102 Maya CAM-01 15:00; B201 Leo LOG-01 16:00 |
| Documents | 42, about 300,000 tokens (`04`, section 6): P1, P2, P3 and M1 with approved text, 31 long policies, manuals and procedures, 4 old versions and 3 notes that are never used. The long ones are written at A1 |

## 3. Binding rules

If sources disagree, the requirements with the decisions Q-01 to Q-102 apply first, then the architecture decisions, then the PRD.

**Changes to the schedule**

- Only the Confirm button saves a reservation or a cancellation. A typed "yes" or "confirm" does not. Reset is the only other change.
- Confirm checks again and writes in one transaction. One slot has at most one active booking. If two members confirm the same slot, exactly one succeeds.
- A second Confirm of the same review never makes a second booking. It shows the same booking ID.
- An open review does not hold the slot. It has no time limit. Any new message, Back, a member switch or a Reset closes it. A late Confirm of a closed review changes nothing.
- A cancelled booking keeps its record, and its slot is free at once. A new booking of that slot gets a new ID.

**Messages**

- One message is one operation. With two or more, none runs, and the application asks for one request at a time.
- Without a date or a duration, the request means tomorrow and one hour. If the instrument or the time is missing and no clear reference exists, the application asks.
- The context holds only the last instrument, date and time. A question about the same instrument at a later hour uses it.
- A slot rule comes before a question for a missing detail. The LLM reports 10:30 or two hours as the member said it, and the application refuses it with the reason.
- An unknown instrument gets the list of all 12 instruments. A message that fits no operation gets a short text about what BorrowBay can do.

**Privacy**

- A member sees only own bookings. The slot of another member is "occupied", without a name or an ID. Another member's booking ID gets the same answer as an unknown ID.
- The LLM receives no member name, no member ID, no booking list and no earlier messages.

**Rule answers**

- Only approved and current documents are searched. The first version (M3 to M7) uses keywords over the four short documents. A2 and A3 replace it with full text and vectors over passages of the whole library, with reranking.
- At most eight passages go to the LLM. The answer states only what they support, in statements that name their sources. From A4, a separate call checks each statement, and the application removes what is not supported.
- If two documents differ, the stricter safety rule applies first, then the rule for the named instrument, then the later effective date.
- The application shows only the sources that the shown statements name. If the passages do not answer, the reply is exactly "I couldn’t find that in the lab documents." without a citation.

**Failures**

- Each LLM call has 30 seconds and no automatic retry. A whole message turn has 90 seconds. If embedding or reranking fails, the search goes on without it. A failure changes nothing and offers Retry. Confirm and Back work without the LLM.
- If the schedule cannot be read, the application says so. If a change cannot be saved, nothing changed, and the review stays open.
- A reply that arrives after a timeout, a member switch or a Reset is discarded.
- Each message, Confirm and Back writes one log entry with five fields. A failed log write changes no result. A local command exports the log as JSON.

**Quality gate**

- 263 of the 306 criteria are deterministic and run with a scripted LLM. 43 depend on the LLM. For 38 of them, each case must pass five of five live runs, and U1 to U15 too, without an exception (Q-26). The other five belong to the large question set and have pass rates (Q-100).
- Builders test their own work from the criteria and the contract. An external evaluator then checks a built copy with its own suite and data, which builders never see.

## 4. Architecture

One Python process on one computer serves one static page and a small JSON API. Only the LLM, the embedding model and the reranking model are outside, all through OpenRouter.

| Part | Task |
|---|---|
| Page | Draws replies. It holds no rule |
| Message turns | Close the open review, call the LLM, check the proposal, read the schedule, build the reply. They have a read-only connection |
| Decision turns | Confirm, Back, member switch, Reset. They never call the LLM |
| Booking service | The only code that writes to the schedule |
| Schedule | One SQLite file with members, instruments and bookings. A partial unique index protects each active slot |
| Document search | Passages of the library in a full-text index (SQLite FTS5) and as vectors, in files apart from the schedule. Keyword search in memory until A2 |
| Request log | A separate append-only file, so that a log fault cannot stop a booking |

A rule question makes two LLM calls, `propose` and `compose`, and from A4 up to four: `propose`, `plan`, `compose`, `verify`. Every other message makes one. Each page load is one session in memory. A session has a counter, the epoch, which rises at a switch or a Reset; an old reply or an old Confirm does not match it. One lock protects each state change and is never held during an LLM call.

A page reload starts a new chat, and a restart ends all chats. Bookings and the log stay.

If a diagram and `contract.md` differ, `contract.md` applies.

## 5. Interface

`DESIGN.md`, `borrowbay.css` and the screens in `docs/ui-ux/screens/` fix the look and the behaviour. Their wording is a sample, except for sentences that the PRD quotes.

- One pane with a masthead (member selector with the note that a switch clears the chat, Reset), the conversation and the message input.
- The colour of a block names its state: yellow = review, not saved; blue = booked; white = closed or cancelled; red = conflict or error. The text says the same.
- A closed review stays in the conversation, with the reason and without buttons.
- While a reply is pending, the page shows a waiting line. Send is disabled, but typing works. After a switch or a Reset, Send works at once.
- Reset asks first in a dialog, with Keep bookings and Reset.
- WCAG 2.2 AA applies, with 200% text, 320 px width and full keyboard use.

Eight points of the page as received needed a correction, for example a keyboard focus that the message input can hide. `03-boilerplate-plan.md`, section 3.3, lists them.

## 6. Requirements

8 epics and 28 stories, all approved:

| Epic | Stories |
|---|---|
| Rule answers | US-001 to US-003 |
| Schedule answers | US-004 to US-006 |
| Reservations | US-007 to US-011 |
| Cancellations | US-012 to US-014 |
| Conversation: context, missing details, waiting, failure | US-015 to US-020 |
| Demo state: member switch, Reset, start screen | US-021 to US-023 |
| Evidence: log and export | US-024, US-025 |
| Document library, retrieval and evidence of an answer | US-026 to US-028 |

14 non-functional requirements cover integrity, concurrency, privacy, resilience, input safety, audit, repeatability, accessibility, visual consistency, LLM quality, search quality and the time of a turn. The release also needs current diagrams, a two-minute recording, the results of all cases, separate counts of LLM and schedule errors, and the tag `v1.0-baseline`.

The sources had no project base, no test data, no selected model and no contract between the LLM and the application. The contract and these plans fill the gaps; the model is chosen at M1b.
