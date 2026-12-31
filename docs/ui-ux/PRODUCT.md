# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Python 3.13, FastAPI, SQLite and one static page without a build step (recommended in the plan of 2026-12-27; the user approved the fixes and told us to go on plan by plan). `docs/plan/03-boilerplate-plan.md` has the details. The folder `docs/ui-ux/` has static mockups with sample data.

## Users

Lab members who use shared lab equipment. A member asks about a rule, looks for a free hour, or manages a booking. The first release has two fictional members, Maya and Leo, and no real sign-in.

## Product Purpose

BorrowBay lets a lab member check equipment rules, find a free hour and manage reservations in one conversation. The lab handles physical pickup and return.

The release target is six passed acceptance tests (U1 to U6) and one complete member journey without a reset. The document search also has a large question set with pass rates (`docs/plan/05-test-strategy.md`).

## Positioning

The language model only proposes an operation, plans the document searches, writes rule answers from the approved documents and checks them against their sources. The schedule changes only after the member selects Confirm and the application checks the change again.

## Operating Context

The application runs locally. A demo operator or a member uses one chat pane. A member selector sets who asks. A fixed demo clock sets "tomorrow" in the America/New_York time zone. A page reload starts a new chat with Maya and keeps the bookings. A restart ends each open chat and keeps the bookings.

## Capabilities and Constraints

- 12 instruments, from the oscilloscope (OSC-01) to the environmental chamber (ENV-01). `docs/plan/04-product-data.md`, section 5, has the list.
- A booking is one hour, tomorrow, on the hour, with a start from 08:00 to 17:00.
- One operation for each turn.
- Search by words and by meaning, then a final ranking, over a library of 42 fictional documents. Only the 35 approved and current ones are searched. Old versions and notes of members (N1 to N3) are not.
- A rule answer has a maximum of four citations. Each statement is checked against its sources, and an unsupported statement is removed.
- Each rule answer has a closed part that shows how it was found.
- A member sees only the member's own bookings. An occupied slot shows no data about the other member.
- Excluded: staff approvals, live calendars, payments, maintenance, uploads, cloud hosting of the application, on-device inference, MCP integrations, more agents.
- The hosted models never get a member name or member ID from the application, a booking list, the booking IDs of candidates, a document that is not approved and current, or an earlier message (`docs/contract.md`, C-01, C-02, C-14 and C-15).
- The LLM, the embedding model and the reranking model have published weights and run on OpenRouter. Their IDs are not decided. The user approves the LLM after the model trial, and the two search models after a comparison.

## Brand Commitments

The name is BorrowBay. The mockups use a new visual direction. The example screen in the PRD is evidence for content and behavior, not for visual style.

## Evidence on Hand

- `docs/prd/BorrowBay-Functional-Baseline-PRD.docx`
- `docs/prd/BorrowBay-Domain-Model.docx`
- `docs/arch/00-implementation-decisions.md` (overrides the PRD where they differ)
- `docs/arch/source/*.json`
- `docs/contract.md` (names, rules and texts for the build)

All members, bookings and document text are fictional. There are no photographs, logos, user research results or latency measurements. Do not invent them.

## Product Principles

- Show the sources next to the answer, and how it was found on request.
- Show the exact change before the member commits to it.
- Do not change the schedule without Confirm.
- When a request fails, say what did not change and what the member can do.
- Never show data about another member.

## Accessibility & Inclusion

WCAG 2.2 level AA. Acceptance runs in current Chrome.
