# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Design phase: static HTML and CSS mockups in `docs/ui-ux/`, with sample data. The production stack is not decided.

## Users

Lab members who use shared lab equipment. A member asks about a rule, looks for a free hour, or manages a booking. The first release has two fictional members, Maya and Leo, and no real sign-in.

## Product Purpose

BorrowBay lets a lab member check equipment rules, find a free hour and manage reservations in one conversation. The lab handles physical pickup and return.

The release target is six passed acceptance tests (U1 to U6) and one complete member journey without a reset.

## Positioning

The language model only proposes an operation and composes rule answers from the approved documents. The schedule changes only after the member selects Confirm and the application checks the change again.

## Operating Context

The application runs locally. A demo operator or a member uses one chat pane. A member selector sets who asks. A fixed demo clock sets "tomorrow" in the America/New_York time zone.

## Capabilities and Constraints

- Three instruments: oscilloscope (OSC-01), thermal camera (CAM-01), logic analyzer (LOG-01).
- A booking is one hour, tomorrow, on the hour, with a start from 08:00 to 17:00.
- One operation for each turn.
- Keyword search over four approved documents (P1, P2, P3, M1). An answer shows a maximum of two citations. Member note N1 is not approved.
- A member sees only the member's own bookings. An occupied slot shows no data about the other member.
- Excluded: staff approvals, live calendars, payments, maintenance, uploads, cloud hosting of the application, on-device inference, MCP integrations, more agents.
- Not decided: programming language, UI framework, LLM provider, model ID.

## Brand Commitments

The name is BorrowBay. The mockups use a new visual direction. The example screen in the PRD is evidence for content and behavior, not for visual style.

## Evidence on Hand

- `docs/prd/BorrowBay-Functional-Baseline-PRD.docx`
- `docs/prd/BorrowBay-Domain-Model.docx`
- `docs/arch/00-implementation-decisions.md` (overrides the PRD where they differ)
- `docs/arch/source/*.json`

All members, bookings and document text are fictional. There are no photographs, logos, user research results or latency measurements. Do not invent them.

## Product Principles

- Show the evidence next to the answer.
- Show the exact change before the member commits to it.
- Do not change the schedule without Confirm.
- When a request fails, say what did not change and what the member can do.
- Never show data about another member.

## Accessibility & Inclusion

WCAG 2.2 level AA.
