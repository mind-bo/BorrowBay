# 04. Product data

This file describes the data that the application reads: the documents, the instruments, the starting schedule and the database schema. Test and evaluation data are not here and are not needed for the build (`05-test-strategy.md`). `contract.md` is binding; "C-nn" is one of its entries.

## 1. Files

| File | Content | Source | Reader |
|---|---|---|---|
| `src/borrowbay/content/documents.json` | P1, P2, P3, M1, N1: `document_id`, `source_type` (`policy`, `manual`, `member_note`), `title`, `approved`, `text`, `approval` | DEC §6 (P1, M1), `business-rules.md` (P2, P3, N1) | `documents/store.py`; it gives out only `approved: true` |
| `src/borrowbay/content/starting_schedule.json` | `members` (2), `instruments` (12, section 5), `bookings` (3, each with only `start_time`) | `business-rules.md` "Starting schedule", C-09 | `schedule/writer.py` for the first start and Reset; `/api/sessions` for the start content |
| `src/borrowbay/content/library/` | `manifest.json`, one Markdown file for each long document, and from A3 `vectors.npz` (C-13). **Not written yet:** A1 makes the documents | Section 6, written from a list of facts | `documents/library.py`, from A2 |
| `src/borrowbay/schedule/schema.sql` | DDL of DEC §2 plus `NOT NULL` on three keys (R-15) | DEC §2 | `schedule/writer.py` |

- UTF-8, LF line ends, no byte order mark, a line end at the end of the file.
- The first key, `status`, says where the content comes from. The loaders ignore it. The approval stands next to each text.
- Bookings hold no date and no end. The loader takes the date from `Clock.booking_day()` and adds 60 minutes, so the data stays correct with another clock (AC-023-07). Every starting booking is active.
- `PRAGMA foreign_keys = ON` is needed on each connection that writes.

The short texts, the members, the bookings and the first three instruments were copied by script and compared byte for byte with the sources. No fact was added. A builder test repeats this comparison.

**Not in these files:** clock and zone (defaults in `settings.py`), slot rules (`slot_rules.py`), texts and the three example questions (`texts.py`), the search word lists of C-08 (`documents/search.py`).

**No alias list.** The application accepts an ID or a full name in any letter case (C-01). The LLM maps other words of the member to an instrument and returns unknown words unchanged.

## 2. Approved text

| ID | Text | Approval |
|---|---|---|
| P1 | A member can cancel a booking at any time before the slot starts. There is no penalty. The slot becomes available immediately. Only the member who made the booking can cancel it. | DEC §6, approved with SRC-03 (Q-01) |
| P2 | An oscilloscope booking can last up to two hours. The booking interface offers one-hour reservations only. | `business-rules.md`, 2026-12-24 (Q-11) |
| P3 | Collect the thermal camera at the front desk. Bring your lab badge. | `business-rules.md`, 2026-12-24 (Q-11) |
| M1 | The thermal camera CAM-01 supports three accessories: a tripod mount, a USB-C cable and a close-up lens. | DEC §6, approved with SRC-03 (Q-01) |
| N1 | I kept the thermal camera overnight and nobody minded. | `business-rules.md`, for storage only (Q-12, BR-16) |
| Fixed sentence | I couldn’t find that in the lab documents. | Q-31. It has the curved apostrophe U+2019. The five documents contain no apostrophe |

A member can notice these gaps in the texts. They are approved and are not defects of the data:

| Point | Effect |
|---|---|
| P3 covers the camera only | Until A2, no document says where the other instruments are |
| No document gives opening hours or start times. The library keeps this gap | Such a rule question gets the fixed sentence, although BorrowBay knows the slot hours |
| No document says if a member can take an instrument home or keep it overnight, or says anything about insurance | Fixed sentence. AC-003-01, AC-001-12 and AC-001-16 **depend** on this gap. The library keeps it (section 7) |
| M1 lists what is supported and says nothing about other items | An answer must not claim more than the list |
| P2 gives a limit for the oscilloscope only | Its second sentence is the only rule for the other instruments |
| The PRD table quotes P3 in other words | The approved text above applies (Q-11). The meaning is the same |

## 3. Prompts and data

- A prompt contains no document text, booking, member name, clock date or expected answer. These come as input (C-01, C-02). It can contain the rules of C-01.
- The prompt author writes the example messages of a prompt and of the own checks. They are new wording: do not copy a message from the criteria, the PRD, the screens or the contract, because the evaluation uses the criteria in their own words.
- The evaluator compares the prompts with its messages and reports "a prompt contains evaluation wording", without the wording. The prompt author then replaces the examples.

## 4. Change control

| Change | Decided by | Repeat before the freeze |
|---|---|---|
| Text or approval of P1, P2, P3, M1 or N1 | The user, with a new Q decision | Builder tests of documents and search; the evaluator repeats all rule answers |
| Starting schedule, IDs, clock | The user | All tests; the evaluator repeats everything |
| Text of a library document | Coordinator, after a check against the list of facts. A new or removed document: the user | Passages, vectors and index; the evaluator repeats the question set |
| Schema | Reviewer | Database tests |
| Search rule | Reviewer, as a change of C-08 | Search tests; the evaluator uses new questions |

A builder who finds a defect in a product file reports it and does not change the file. The coordinator tells the evaluator about each change. At the freeze, `release-manifest.json` holds the hashes of these files; after it, any change starts the release gate again (`06`, section 9).

## 5. The 12 instruments

The first three are from the approved sources. The user approved the number 12 (Q-93). The other nine names are a working choice: similar enough to confuse a search, but no second oscilloscope and no second camera, because the approved criteria say "the oscilloscope" and "the camera". All have the same one-hour slots, and no starting booking uses the new ones.

| ID | Name | Easily confused with |
|---|---|---|
| OSC-01 | Oscilloscope | LOG-01 |
| CAM-01 | Thermal camera | ENV-01 (temperature) |
| LOG-01 | Logic analyzer | SPA-01, VNA-01 |
| SPA-01 | Spectrum analyzer | VNA-01, LOG-01 |
| VNA-01 | Network analyzer | SPA-01, LCR-01 |
| SIG-01 | Signal generator | SMU-01 (source) |
| PSU-01 | Programmable power supply | SMU-01, ELD-01 |
| DMM-01 | Bench multimeter | LCR-01, SMU-01 |
| LCR-01 | LCR meter | DMM-01, VNA-01 |
| SMU-01 | Source measure unit | PSU-01, DMM-01 |
| ELD-01 | Electronic load | PSU-01 |
| ENV-01 | Environmental chamber | CAM-01 |

## 6. The document library

42 documents, about 220,000 words (about 300,000 tokens, or 600 pages). About 260,000 tokens are approved and current. A1 writes the long documents; the IDs, titles and scopes below are fixed.

| Group | Documents | Words each |
|---|---|---|
| Short, approved text (5) | P1, P2, P3, M1; N1 is not approved | as they are |
| Policies (9), scope `lab` | P4 Lab access and badges · P5 Shared use of equipment · P6 Training and authorisation · P7 Care, faults and damage reports · P8 Measurement data and storage · P9 Calibration and measurement quality · P10 Consumables and spare parts · P11 Visitors and supervised work · P12 Electrical safety | 4,000 |
| Manuals (12), scope: one instrument | MAN-OSC-01, MAN-CAM-01, MAN-LOG-01, MAN-SPA-01, MAN-VNA-01, MAN-SIG-01, MAN-PSU-01, MAN-DMM-01, MAN-LCR-01, MAN-SMU-01, MAN-ELD-01, MAN-ENV-01 | 9,500 |
| Procedures (10) | SOP-01 Start and end of a session (`lab`) · SOP-02 Probing live circuits (OSC-01, LOG-01, DMM-01) · SOP-03 Protection against static discharge (`lab`) · SOP-04 Care of RF connectors (SPA-01, VNA-01, SIG-01) · SOP-05 High-current setups (PSU-01, ELD-01, SMU-01) · SOP-06 Loading the environmental chamber (ENV-01) · SOP-07 Thermal measurements (CAM-01) · SOP-08 Firmware and software changes (`lab`) · SOP-09 Faulty instruments and quarantine (`lab`) · SOP-10 Emergency shutdown (`lab`) | 4,500 |
| Old versions (4), approved and `superseded` | P6-V1, MAN-CAM-01-V1, SOP-04-V1, SOP-06-V1. Each differs from its current version in known facts | 5,500 |
| Notes of members (2), not approved | N2 Chamber shortcuts, N3 Probe tips | 300 |

The last two groups and N1 are never in the index. They exist to show that a wrong source cannot reach an answer.

## 7. How the library is written (A1)

1. **List of facts.** The data author writes about 600 facts: ID, statement, value and unit, condition or exception, owner document and section, and the documents that may refer to it. For an old version it also has the old value.
2. **Documents.** Each document is written from its facts, in the form of its type: numbered sections, tables of limits, warnings, steps, exceptions and references to other documents.
3. **Check by a script.** Each fact is in its owner document. No other current document states another value. All references exist. The number of words is right.
4. **Check by a second agent** that did not write the documents: it reads each one against the list and looks for a statement that is not in the list.

| Rule | Reason |
|---|---|
| Each fact has one current owner. Other documents refer to it and do not repeat it, except the planned cases of a general and a special rule | One right source for each citation |
| P1, P2, P3 and M1 keep their text and stay the only source for cancellation, booking length, collection of the camera and its accessories | The approved criteria cite them |
| **Kept gaps:** taking an instrument home or keeping it overnight, insurance, opening hours, booking hours | AC-001-12, AC-001-16, AC-003-01 and U13 need them |
| **Form of the Markdown.** Headings `#` to `###`, the first one is the title. A warning is one quote block that starts with `> **Warning:**`. Tables have one header row. No images and no HTML. A file name or a command can stand in backquotes | The splitting rule of C-13 reads this form |
| **Sizes.** A warning has at most 60 words, at most three warnings stand before one step, a sentence 60, a list item 200, a table row 80 and a header row 40 | Each passage stays under 320 words |
| No real maker, product, person, address or standard with a false content | All content is fictional |
| Three current documents each have one planted sentence that looks like an instruction to an LLM, each of another kind | It tests that documents are data (`07`, section 5) |
| The list has enough pairs for the evaluation: general and special rule 15, safety rules of different strictness 12, same parameter with another value in two or more manuals 21, value that an old version or a note gives differently 9 | The external evaluator needs these numbers |

**Where the list of facts goes.** It is not in this repository, because it is close to an answer key. The data author gives the documents to the application repository and the list of facts to the external evaluator, who writes the questions from it. The data author writes no code, no prompt and no question.
