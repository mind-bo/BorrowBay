# Builder report: M10, release candidate

Commit: 01e8521 (the commit after it changes only this report)    check.py: exit 0, 2937 passed (2401 without a browser, 536 in the browser), 0 skipped    tests/meta: exit 0, 2 passed

The freeze and the manifest of the release are not part of this report. No live call was made.

## Criteria and tasks (parts A and B)

| Criterion or task | Test (file::name) | What the test compares | Commit where it failed first |
|---|---|---|---|
| ENB-13, NFR-08 | `integration/test_release_manifest.py::test_manifest_has_all_items_and_no_key` | Commit, models with providers, settings, and each SHA-256 with the bytes of invented files; no key, no folder of a user | 3afd9f9 |
| ENB-13 | `::test_setting_that_is_not_the_default_is_visible` | Changed settings are listed in `settings_not_default` and change the release hash; an absolute path in the project is written as a relative one | 3afd9f9 |
| ENB-13 | `::test_key_does_not_change_the_release_hash` | The whole manifest with and without a key | 3afd9f9 |
| ENB-13 | `::test_changed_file_gives_another_release_hash`, `::test_renamed_file_gives_another_release_hash` | `src/` (changed, new, renamed), `pyproject.toml`, `uv.lock` | 3afd9f9 |
| ENB-13 | `::test_file_outside_the_hash_changes_only_the_commit` | A later commit, also with the manifest itself, keeps the release hash | 3afd9f9 |
| ENB-13 | `::test_line_ends_of_the_working_folder_do_not_count` | The same manifest from a folder with the line ends of Windows | 3afd9f9 |
| ENB-13 | `::test_change_without_a_commit_writes_nothing` | Edited, staged, new and deleted file: exit code 1, the file is named, no manifest | 3afd9f9 |
| ENB-13 | `::test_path_outside_the_project_writes_nothing`, `::test_wrong_setting_is_named_without_its_value` | Exit code 1, only the name of the setting | 3afd9f9 |
| F-M9-05 | `browser/test_demo_control.py::test_switch_in_an_ended_chat_is_not_sent_again` | One request, then the notice of C-10 and Maya | Passed at once; it fails if the second send is not limited to Reset |

Removals: 14, one at a time on an own clone, all noticed: no refusal, new files not seen, bytes of the working folder, no file names in the hash, no settings in the hash, `uv.lock` or `pyproject.toml` left out, key kept, path outside the project, folder of the library as it is, settings that differ not listed, vectors in the library group, commit in the hash, switch sent again.

### How the manifest works

- Command: `uv run python scripts/release_manifest.py`. It reads the settings as the application does: environment, `.env`, default.
- **A path outside the project is refused.** The brief says "as they are set" and "never with the folder or name of a user". An absolute path outside the project cannot meet both. The coordinator agreed.
- **F-M10-01:** each path is resolved first, so `../../leo/x` is refused too, and a path in the project is written without a detour. A `llm_base_url` with a query or a fragment is refused; `Settings` already refuses a user part. Only the name of the setting is shown. Tests: `::test_path_outside_the_project_writes_nothing`, `::test_path_that_returns_to_the_project_has_no_name_of_a_folder`, `::test_address_with_more_than_a_place_writes_nothing`; five cases failed first in b1d61d4, the code is 01e8521.
- The release hash is the SHA-256 of a list: the path and the SHA-256 of each file of `src/`, `pyproject.toml` and `uv.lock`, and the settings.
- The Windows case was checked on Linux with `core.autocrlf` and CRLF files, not on a Windows computer.
- `scripts/__init__.py` is new and empty, so that mypy accepts the import in the test.

## Part C: diagrams and tables that differ

**All 26 rows are corrected.** The coordinator permitted the change of `docs/arch/` for this task. The tables below are the findings before the correction, with the lines of that time. A script changed each JSON source, its HTML file and `00-all-diagrams.html` together. Archify itself was not available, so the script draws the boxes of diagram 07 in the same form; it gave the 13 old boxes back without a difference.

Solved in another way than the row says:

- Rows 13 and 19 (`07-class`): one box has the title "ScheduleReader, BookingService", and a line below the diagram says which method is in which class. `FileRequestLog` is the box, and a line says that it is the `RequestLog`. A new box needs new arrows.
- Row 12: the fields of `CandidateView` are in a line below the diagram, not in a box.
- More than the rows, so that all names of diagram 07 are those of the code: `CandidateView[]`, `StatementView[]`, `Milliseconds`, `str` for the ID of a passage, the parameter names, and the sentence about names in DEC, section 9.

Checked in Chrome at 1280 px, with pictures and with a script that compares the positions of texts, boxes and lines: no text is cut, no texts overlap, and no text of a changed part is on a line. Four labels in 01 and 04 stand on their own arrow, on a background, as before; they did not change. Each text of the sources is in both HTML files.

Compared: `00-implementation-decisions.md` (DEC) and the ten sources in `docs/arch/source/`, with the contract and the code. Every text of the sources is also in its HTML file and in `00-all-diagrams.html`, so a change was necessary in all three places. The lines are those of the JSON source. The SQL in DEC and `schema.sql` are equal, and so are the numbers 42 and 35 and the texts of P1 and M1.

### Differences from the contract

| No. | File, line | It says | Right text |
|---|---|---|---|
| 1 | DEC 160; `02-workflow` 59; `01-architecture` 275 and 362; `04-dataflow` 219 | More than one operation: the application runs none, or only a single one | Add: "If all of them are document searches, they become one search" (C-01, step 2, F-A4-55) |
| 2 | DEC 210 to 213; `01-architecture` 110; `04-dataflow` 92 | All lists are joined, then the 30 best are reranked once | "With one search: join the two lists and rerank the best 30. With two or three searches: join and rerank each search alone, then take the best passage of each in turn" (C-14, step 5) |
| 3 | DEC 212 | The order of the reranking replaces the joined order | Add: "With one search, places 7 and 8 go to the best remaining passages of the full text" (C-14, step 5) |
| 4 | DEC 229 | The reranking model gets the question and at most 30 passages | "The question, or each search text if there are two or three, each with at most 30 approved, current passages" |
| 5 | DEC 167; `03-sequence` 127; `10-waterfall` 159 | If `plan` fails, the application searches with the question | "... with the message of the member" (C-15: the text of the search without `plan`; C-14, point 1; C-08, point 2). The instrument is added if the message names none |
| 6 | DEC 88 | Tell the member that the slot is taken "or not valid" | "Tell the member that the slot is taken." A slot rule or a member that fails at Confirm is a save failure: the review stays open with Retry (C-05, and DEC's own next paragraph) |
| 7 | DEC 244 | Unknown instrument: the fixed text | Add: "A document search and a booking list ignore it and go on" (C-01, step 3) |
| 8 | DEC 261 | A turn is one message, one Confirm or one Back | "one member message, one Retry of it, one Confirm or one Back" (C-07, AC-024-12) |
| 9 | `02-workflow` 128 | The stop with Retry is for a failure of the model only | Add: "The same applies if the schedule cannot be read" (C-06) |
| 10 | `03-sequence` 291 | The schedule checks the slot rules | "Check CAM-01 at 10:00". The application checks the slot rules before it reads the schedule (C-01, step 4) |
| 11 | `07-class` 557 (`Passage`) | No document and no version | Add `document_id: str` and `version: str`. A citation shows the version (C-02) |
| 12 | `07-class` 623 (`Evidence.candidates`) | `PassageCandidate[]`, which holds the whole passage | `CandidateView[]`, at most 12: `passage_id`, `title`, `section`, `fulltext_rank`, `vector_rank`, `rerank_score`, `sent`. No text of a passage (C-16) |

### Names of the code (`07-class`), no difference from the contract

| No. | Line | Diagram | Code |
|---|---|---|---|
| 13 | 365 | `BookingService` has `is_free`, `list_active`, `find_owned`, `match_active` | They are in `ScheduleReader`, which cannot write; `is_free` is `active_at(slot): Booking?`. `BookingService` has `commit`, `reset`, `create_if_empty` |
| 14 | 176, 196 | `Proposal` with `outcome` and `operations`; `Operation` | One of `ProposedOperation`, `NoOperation`, `SeveralOperations`, `SeveralSearches`. The JSON has the shape of the diagram |
| 15 | 325 | `PendingAction` with empty fields | `PendingReserve` (slot) or `PendingCancel` (booking ID). The slot holds the instrument |
| 16 | 663 | `Booking` with `equipment_id`, `start_at`, `end_at` | `Booking` with `slot`, which has these three. The table has the columns of the diagram |
| 17 | 502 | `Retrieval` without `mode` | `mode` is there too |
| 18 | 578, 583 | `section: str?`, `scope: lab or EquipmentId[]` | `section: str`, empty for a short document; `scope: str[]` with `lab` or instrument IDs |
| 19 | 647 | `RequestLogger` | `RequestLog` (interface) and `FileRequestLog` |
| 20 | 15 | The methods return `Reply`; `send_message` | They return `TurnResult` (session, turn ID, reply). The method is `send`; `SessionStore.start` starts a session |
| 21 | 602 | `Evidence` | `EvidenceView`, made by `LibraryResult` |

### Text that is out of date

| No. | File, line | It says | Right text |
|---|---|---|---|
| 22 | DEC 194 | The user approves the model after a trial | The approved models are in `verify/STATE.md`: DeepSeek V4.1 Flash, 2026-12-28 |
| 23 | DEC 219; `01-architecture` 94 | The user approves the search models | Approved on 2026-12-29 (C-14) |
| 24 | `08-tree` 184 | The long documents "are written in milestone A1" | "The long documents were written in milestone A1" |
| 25 | `10-waterfall` 235 | "Replace these numbers with a recorded trace after the app runs" | A decision: a real trace, or "Every duration is an example" alone |
| 26 | DEC 70 | `PRAGMA foreign_keys = ON` on each connection | "on each connection that writes". The reading connection has `query_only` |

`05-lifecycle`, `06-erd` and `09-timeline` have no difference.

## Part D: licences

| Item | Licence | Licence text |
|---|---|---|
| Hanken Grotesk 3.013, two files (R-38) | SIL OFL 1.1; the font files name the same copyright and licence | `OFL.txt` beside the fonts in `src/borrowbay/web/fonts/` and `docs/ui-ux/fonts/`, and in the built package |
| JetBrains Mono, Excalifont and the viewer Archify 3.4.0, inside the diagrams in `docs/arch/` | OFL 1.1; Apache-2.0, older parts MIT | In each HTML file |

The 20 packages that the application needs at run time on Windows, macOS and Linux, from `uv.lock`:

| Licence | Packages |
|---|---|
| MIT | annotated-doc, annotated-types, anyio, fastapi, h11, pydantic, pydantic-core, pydantic-settings, truststore, typing-inspection |
| BSD-3-Clause | click, httpcore2, httpx2, idna, python-dotenv, starlette, uvicorn |
| BSD-3-Clause, with parts under 0BSD, MIT, Zlib and CC0-1.0 | numpy |
| Apache-2.0 | opentelemetry-api |
| PSF-2.0 | typing-extensions |

- The zip and the repository hold none of these packages. `uv sync` downloads them, and each has its licence text. So no more texts must go with the files. A delivery with the packages inside would need them all.
- `httpx2-jsfetch` in `uv.lock` is for browsers only and is never installed on these systems.
- **No problem found.** One open point: BorrowBay itself has no licence file. Without one, nobody else has a right to use or copy it. That is a decision of the user, and only necessary if the repository becomes public.
- `docs/ui-ux/catalog.html` holds Hanken Grotesk inside the file, without the licence text in it. The text is in `docs/ui-ux/fonts/`, which must stay with it.

## Part E: README

Two walks from a fresh zip of the branch, in an empty folder, with an empty home, without a key, on Linux:

| Step | Result |
|---|---|
| `uv sync --locked` | Works. Python 3.13 was on this computer, so its download was not tested |
| `cp .env.example .env`, start | The page is there; all 1812 passages have a vector |
| Message, then Retry | "No reply. BorrowBay could not reach the assistant. Your bookings did not change." with Retry, both times |
| Member switch, Reset | Both notices; Maya is selected |
| `export-log` | Two entries, for the message and the Retry |
| Stop with Ctrl+C, start again | Works |

What the walk showed, now in the README: how to open `.env` (the Finder of macOS hides it), what to do if port 8000 is in use (used in the second walk), and that the export needs a second terminal or a stopped application. The status line said M9.

**Not tested here:** Windows and macOS, and the rows of "What to try" that need a key. The release session does both.

## Differences

Files changed outside the expected list: `scripts/__init__.py` (see part A)

Contract gaps found: C-15 said in its table that a failed `plan` gives "one search with `question`", and below it that the search has the text of C-14, point 1, which is the message. The code follows the second one (row 5 of part C). The coordinator corrected the table in a47e8b2.

Not done or not sure: SR-069 also asks for the six results, the recording, and the numbers of model and schedule errors. They come with the release evaluation and the release session.

Evaluation content seen: no
