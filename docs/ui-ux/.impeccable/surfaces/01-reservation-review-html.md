---
version: 1
slug: "01-reservation-review-html"
primary_target: "screens/01-reservation-review.html"
related_targets: ["screens/02-start.html","screens/03-waiting.html","screens/04-citations.html","screens/05-rule-answers.html","screens/06-availability.html","screens/07-saved.html","screens/07b-confirm-again.html","screens/07c-back.html","screens/08-my-bookings.html","screens/09-cancel-review.html","screens/09b-cancelled.html","screens/09c-cancel-back.html","screens/10-occupied.html","screens/10b-taken-at-confirm.html","screens/10c-no-longer-active.html","screens/10d-rebooked.html","screens/11-refusals.html","screens/12-replaced-review.html","screens/12b-member-switch.html","screens/12c-reset-confirm.html","screens/12d-after-reset.html","screens/13-model-unavailable.html","screens/13b-invalid-reply.html","screens/13c-retrying.html"]
---

# Surface brief: BorrowBay chat pane

Scope: the chat pane states in docs/ui-ux/ (screens 1 to 13 of SCREENS.md) and borrowbay.css. Static mockups, sample data.
Mode: operate.
Audience: lab members and a demo operator, at a lab computer in a lit room.
Job: check a rule, check a free hour, review and confirm one change.
Proof: the cited source, the live-schedule answer, the exact slot on the review.
Constraints: WCAG 2.2 AA. One chat pane. Confirm and Back only. No calendar or slot picker. PRODUCT.md holds product facts.
Open: these are sample values. P2 and P3 passage text, demo clock date, welcome copy, waiting copy, own-booking wording and the missing-time question.

## Direction contract

THESIS: The slot a member is about to take is one flat poster block with the hour very large. It refuses the white assistant card with a blue button.

OWN-WORLD: 1970s research institute poster program. Ultramarine #1d2fb8 header, cool white #f5f6f8 ground, yellow #ffd21f review block, vermilion #e0401c for conflict only, ink #101014. Hanken Grotesk. Square corners, flat color areas, no shadows, few borders.

STORY: The member reads the answer and its source, sees the slot is free, reads exactly what will be booked and that it is not booked yet, then selects Confirm or Back.

FIRST VIEWPORT: Blue header with BorrowBay, member selector and Reset. One 920px conversation column. Member messages right, answers left. The review block closes the conversation with a 6rem time, Back then Confirm at the lower right. Input below.

Rules from the roll: IDs and times align. Three text sizes below the wordmark. The review head names the member and the day. Flat areas separate content. The open review is the only strong block.

FORM: assigned grounded candidate 6 (research institute poster program), re-roll 1. seed:e33cffc0d5fef1e7

FINISH: "unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance"
