# Source register

Status: supporting record of the backlog. Other files cite sources by the IDs in this file.

## Sources

| ID | Path | Purpose | Version | Relevant sections | Approval evidence |
|---|---|---|---|---|---|
| SRC-01 | `docs/prd/BorrowBay-Functional-Baseline-PRD.docx` | Product scope, behavior and acceptance | Footer: "BorrowBay 1.0". File revision 1 | All sections, 5 images | Approved by the user on 2026-12-24 (Q-28). SHA-256 starts with `85bd98d5a9a09e70` |
| SRC-02 | `docs/prd/BorrowBay-Domain-Model.docx` | Entities, invariants, lifecycle | Footer: "Functional baseline 1". File revision 1 | All sections, 2 images | Approved by the user on 2026-12-24 (Q-28). SHA-256 starts with `cbd4843502d67d75` |
| SRC-03 | `docs/arch/00-implementation-decisions.md` | Closes points that SRC-01 and SRC-02 leave open | Title: "v1.0" | Sections 1 to 9 | Approved on 2026-12-24, with precedence over SRC-01 (Q-01) |
| SRC-04 | `docs/arch/00-all-diagrams.html` | Ten architecture and behavior diagrams, D01 to D10 | None | D01 to D10 | The task brief names it as an input. Updated on 2026-12-24 for Q-03, Q-05 and Q-06 |
| SRC-05 | `docs/ui-ux/catalog.html` | 25 screens in 13 groups, design defaults, build notes | None | All groups and "Decisions and open points" | The task brief names it as an input. Behavior approved on 2026-12-24. Wording is sample text (Q-02) |
| SRC-06 | `docs/ui-ux/SCREENS.md` | Screen checklist. Source text for SRC-05 | None | All | Same as SRC-05 |
| SRC-07 | `docs/ui-ux/DESIGN.md` | Visual system and component behavior | None | Components, Layout, Do's and Don'ts | Approved by the user on 2026-12-24 (Q-53) |
| SRC-08 | `docs/ui-ux/PRODUCT.md` | Product context for the design work | Schema 1 | Constraints, Principles, Accessibility | None |

## Diagram and screen keys

- D01 architecture, D02 workflow, D03 sequence, D04 data flow, D05 lifecycle.
- D06 entity-relationship, D07 class, D08 tree, D09 timeline, D10 waterfall.
- SRC-03 section 9 lists D08, D09 and D10 as supporting only. D09 and D10 contain illustrative times.
- A screen key is the file name in `docs/ui-ux/screens/` without the extension, for example `07b-confirm-again`.

## Supporting files

| Path | Relation | Check |
|---|---|---|
| `docs/arch/source/01` to `10` (`.json`) | Data for the diagrams in SRC-04 | Every label, detail and card text in these files is in SRC-04 |
| `docs/arch/01` to `10` (`.html`) | Single-diagram copies of SRC-04 | Every label, detail and title in the data files is in these copies |
| `docs/ui-ux/screens/*.html` | Source of the frames in SRC-05 | All 25 screen bodies are identical in SRC-05 |
| `docs/ui-ux/borrowbay.css`, `.impeccable/design.json`, `fonts/` | Presentation data | Read in part. These files hold visual values. SRC-07 describes the same system |
| `docs/ui-ux/.impeccable/surfaces/01-reservation-review-html.md` | Design brief for the screens | Read in full. It adds no product behavior |

## How each source was read

- SRC-01 and SRC-02: full text, tables, alternative text and all seven images. The files contain no comments and no tracked changes.
- SRC-04: the data of all ten diagrams. D02 and D05 were also rendered and viewed.
- SRC-05: the text and controls of all 25 screens. The first three groups were also rendered and viewed.
- SRC-03, SRC-06, SRC-07 and SRC-08: full text.

## Changes to the sources on 2026-12-24

The user asked for these changes so that the sources agree with the decisions Q-01 to Q-08.

| File | Change |
|---|---|
| SRC-03 | Approval status, review rules, composed answers, default date and duration, log turns |
| D01, D02, D03, D04, D07 | Composed rule answers (Q-03). D02 and D07 also show the default date and duration (Q-06) |
| D05 | No timeout from a review (Q-05) |
| SRC-05, SRC-06, SRC-07, SRC-08 | Approval note, default date and duration, second Confirm, no review expiry, role of the LLM |

SRC-01, SRC-02, D06, D08, D09, D10 and the 25 screen files did not change.

## Missing or incomplete content

| ID | Item | Effect | Question |
|---|---|---|---|
| GAP-01 | SRC-01 names `01-Functional-Baseline.md` as its source. The repository does not contain that file | A comparison with the original is not possible | Q-28 |
| GAP-02 | SRC-01 to SRC-08 give no approved passage text of P2 and P3 | Closed. `business-rules.md` has the approved text | Q-11 |
| GAP-03 | SRC-01 to SRC-08 give no text of member note N1 | Closed. `business-rules.md` has the text | Q-12 |
| GAP-04 | The date metadata of both Word files is a template default (2013) | The real revision date is unknown. The hash in the "Sources" table identifies the approved revision | Q-28 |

## Out-of-scope folders

`docs/governance/`, `docs/implementation/`, `docs/specifications/`, `docs/tracerability/` and `docs/verification/` are empty. The task brief puts traceability in `docs/requirements/traceability/`. This backlog follows the brief.
