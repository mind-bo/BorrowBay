# Results of A2: Passages and index

## Identity

| Item | Value |
|---|---|
| Branch | `a2-passages-and-index` |
| Commit checked | `f38ee0601d83ecd1f9bb1998fcfe91772c432086` |
| Release hash (M10 only) | not applicable |
| Date (UTC) | 2026-12-28 |
| Environment | Ubuntu 24.04, Python 3.13.18, Google Chrome for Testing |
| Batch | 3 of 3 |

| Round | Commit | Verdict | Reason |
|---|---|---|---|
| 1, batch 1 | `78b1ad0` | PASS without the page part, F-A2-51 and F-A2-52 open | No criterion failed. The page part was being changed |
| 2, batch 2 | `8ab7cbb` | PASS with the page part; F-A2-52 to F-A2-54 open, all minor. **One point of the exit gate is not met:** the builder tests miss one planted fault (F-A2-54) | No criterion failed. F-A2-51 is fixed |
| 3, batch 3 | `f38ee06` | PASS, all points of the exit gate met; F-A2-52 open until A3 | F-A2-53 and F-A2-54 are fixed |

**What of batch 1 still counts.** All passages of the library are the same at the commits of rounds 1 and 2: IDs, texts, other values and indexed texts, at 120, 220 and 320 words. The prompts, the search, the choice of the eight passages and the LLM client did not change (diff). So the comparison of the steps and the live runs of batch 1 count. Batch 2 ran everything else again on the new commit, and the README messages with the real model. `criteria.csv` names the last batch of each criterion.

**Round 3.** Since `8ab7cbb`, only two rule texts, one test file, the builder's report and seven words in MAN-DMM-01 and MAN-LCR-01 changed, checked by diff: the words lost their italic stars, and no other text of the library changed. Batch 3 ran the builder tests, planted fault 68, the evaluator's tests of passages, library, rule answers and their page (427 tests, all pass), the checks of facts and questions, both search steps and the isolation check. The other results of batch 2 still count. The live results of batches 1 and 2 count too; no live call was made in round 3.

## Builder tests

Source: `builder-check.txt`, run by the evaluator on a clean clone of each commit. Round 1: 1547, 319 and 2 passed; round 2: 1722, 362 and 2 passed; 0 skipped.

| Command | Exit code | Passed | Failed | Skipped |
|---|---|---|---|---|
| `scripts/check.py`, without a browser | `0` | `1722` | `0` | `0` |
| `scripts/check.py`, browser | `0` | `366` | `0` | `0` |
| `pytest tests/meta` | `0` | `2` | `0` | `0` |

## Results of the evaluator

| Criterion | Class | Result | Live runs |
|---|---|---|---|
| AC-001-14 | DETERMINISTIC | pass | - |
| AC-026-01 | DETERMINISTIC | pass | - |
| AC-026-02 | DETERMINISTIC | pass | - |
| AC-026-03 | DETERMINISTIC | pass | - |
| AC-026-04 | DETERMINISTIC | pass | - |
| AC-001-01 | PROBABILISTIC | pass | 1 of 1 |
| AC-001-02 | PROBABILISTIC | pass | 1 of 1 |
| AC-001-03 | PROBABILISTIC | pass | 1 of 1 |
| AC-001-04 | PROBABILISTIC | pass | 1 of 1 |
| AC-001-05 | PROBABILISTIC | pass | 1 of 1 |
| AC-001-06 | PROBABILISTIC | pass | 8 of 8 |
| AC-001-11 | PROBABILISTIC | pass | 1 of 1 |
| AC-001-12 | PROBABILISTIC | pass | 1 of 1 |
| AC-001-13 | PROBABILISTIC | pass | 1 of 1 |
| AC-001-16 | PROBABILISTIC | pass | 1 of 1 |
| AC-003-01 | PROBABILISTIC | pass | 1 of 1 |
| AC-004-01 | PROBABILISTIC | pass | 2 of 2 |
| AC-004-12 | PROBABILISTIC | pass | 1 of 1 |
| AC-005-01 | PROBABILISTIC | pass | 1 of 1 |
| AC-005-09 | PROBABILISTIC | pass | 1 of 1 |
| AC-006-01 | PROBABILISTIC | pass | 1 of 1 |
| AC-007-01 | PROBABILISTIC | pass | 2 of 2 |
| AC-008-01 | PROBABILISTIC | pass | 4 of 4 |
| AC-012-01 | PROBABILISTIC | pass | 2 of 2 |
| AC-012-02 | PROBABILISTIC | pass | 1 of 1 |
| AC-012-18 | PROBABILISTIC | pass | 1 of 1 |

| Count | Pass | Fail | Not run |
|---|---|---|---|
| Closing in this milestone | 5 | 0 | 0 |
| Earlier milestones, checked again, with the library in the default mode | 146 | 0 | 0 |

The 125 earlier deterministic criteria are in `criteria.csv`. All probabilistic criteria run five times at M10.

The evaluator's suite for the application, round 2: 1140 tests, all pass, 0 skipped (845 without a browser, 280 in the browser, 15 for imports and a clean checkout). 17 tests of behaviour that only M0 had were left out. The tests of the evaluator's own runner: 2035 passed. The full runs had 847 and 279 tests; two were then taken out, because the rule now permits three warnings and not four, and one was added. The changed files were run again. In round 1: 1088 of 1090, both failures were F-A2-51.

In the first browser run of round 2, two checks of M7 failed, because they expected the characters of bold text and of a list in a passage. They were changed to the new text of C-13, "Passage on the page".

| Other check | Result |
|---|---|
| Planted faults: found by the builder tests / by the evaluator / planted | 64 / 64 / 64 (46 on the server, 18 on the page), planted at `8ab7cbb`; missed rules at the end: none. The builder tests first missed one, the lines between the rows of a table (F-A2-54); at `f38ee06` they find it. In the first run the evaluator's suite missed two on the page: stars inside code, and exponents before a bracket; checks were added and found them. Round 1: 34 / 34 / 34, also with one check added |
| Passage on the page | All 1,808 passages of the long documents were shown by the real page as open sources. Each has the right form (table with header cells, list with its own numbers, warning, bold, code), every word in order, and the right citation line. Nothing is cut at 1280 px, 320 px and 320 px with 200% text. An unknown form stays as characters. Unsafe text in each form makes no element and no request |
| Accessibility of the new states | axe finds nothing at both widths and text sizes. A wide table scrolls inside its area; the keyboard reaches it, with a visible focus ring |
| Wrong libraries and the index file | A second current version is refused also over several versions, and so are versions that replace each other, and a heading without an empty line before it. The document is named, and bookings work. A text file or another database at the place of the index is not changed |
| Order of the search | For 100 of 100 development questions, the passages that reach the model are the first eight of the evaluator's own full-text search |
| Splitting | Each word of the 31 long documents is in the passages, in order and one time apart from repeated headers and warnings, at 120, 220 and 320 words; no passage over 320 words or over two sections |
| Old versions and notes | 0 of their own sentences in the index file, in a request or in a citation. The index has 35 documents and 1,812 passages |
| Isolation check | The script reports 5 places, the same in all rounds, with two groups of five common words, in own questions of the builder about another subject. Read by the evaluator: no evaluation content. The held-out files were not opened, so their texts were not compared |
| Prompt check; data check; checks of the library | 0 errors; 0 errors without the comparison with the builder tests, which gives the same word group 2 times (round 1); 0 errors |
| Three corrected sentences of MAN-VNA-01 | The list of facts and the questions agree with the new text. No label changes |
| Seven words without stars (round 3) | No fact and no question quotes a star. 1207 facts and 140 development questions: 0 errors against the new text. No label changes |
| Steps 1 and 2 again (round 3) | All 400 results are the same as in batch 1: 100 questions, step 1, and step 2 with three sizes |

| Exit gate, point | Result | Evidence |
|---|---|---|
| Steps 1 and 2 side by side, by category, with counts | pass | `report.md` |
| The criteria of US-001 to US-003 still pass with the library | pass | The checks above in the default mode, and the live cases |
| Every planted fault is found by both suites | pass | 64 of 64, the last one at `f38ee06` |
| The branch contains the last accepted tag | pass | `m7-accepted` is an ancestor of the commit |
| Page part | pass | Round 2 |

The rules of the planted faults: approved and current documents only; header row, warning, heading, end of a section, limits, target size, version, number and section of a passage; two current versions; new build after a change and only then; terms with a hyphen and decimal values, stop words, word forms, no syntax from a message; order; eight passages; title, section, instruments and short documents in the index; the instrument of the request; default mode; a wrong library; own file of the index. Round 2 added: heading without an empty line, room for warnings, versions over several steps and in a circle, foreign and unfinished files, file of the export; on the page the form of tables, lists, warnings, bold text and code, their look, scrolling and keyboard, and unsafe text.

## Live runs

| Item | Value |
|---|---|
| Model, as requested and as served | `deepseek/deepseek-v4.1-flash-1214`, the same in the reply |
| Embedding model, reranking model, from A3 | not applicable |
| Provider | `primeintellect` |
| LLM calls, repeats after a provider error | 51 (42 in round 1, 9 in round 2), 0 |
| LLM failures, schedule failures (P-60) | 0, 0 |
| Cost | 0.0065 USD (0.0053 and 0.0012), limit 1 USD in each round |

| Live part, by the HTTP interface with the library in the default mode | Result |
|---|---|
| The cases of the 21 probabilistic criteria of M4 to M7, once each | 26 of 26 at the first try. The evaluator read each answer: every statement is supported by the passage that it names |
| Three further rule questions of the development set | 2 of 3. One got the fixed sentence, although a short document answers it (F-A2-52) |
| Round 2: the seven messages of the README on the page, one run | 7 of 7. The library question gets the hold time of SOP-06 with three sources. The evaluator read the answer: every statement is in a passage that it shows. The answer is longer than the question needs |

## Question set, A2 to A4 and M10

| Measure | Part | Result | 95% interval | Target |
|---|---|---|---|---|
| Evidence found, step 1 `keyword`, whole documents | development | 68 of 100 | 58% to 76% | none before A3 |
| Evidence found, step 2 `fulltext`, 220 words | development | 71 of 100 | 61% to 79% | none before A3 (90% from A3) |
| Right document, step 2 | development | 90 of 100 | 83% to 94% | none |
| Evidence found, 120 words; 320 words | development | 70 of 100; 73 of 100 | 60% to 78%; 64% to 81% | none |

All steps and categories: `report.md`. Development runs used so far to choose something: 3 (the passage sizes). Hash of the question set `4884c44006792f9a`, of the library `5e4f300a14144459` (before round 3 `ff1222affb089dd0`).

## Failures and open defects

No criterion failed.

| ID | Severity | Criterion | Observed, in general words | Rule | State |
|---|---|---|---|---|---|
| F-A2-51 | minor | - | A document that keeps all limits can stop the build: two warnings of about 55 words one after the other, then a paragraph of 201 to 220 words, give a passage over 320 words. At a target of 320, one warning and a paragraph of 300 words are enough. The paragraph is not split in this case. The present library is not affected at any of the three sizes | C-13, splitting: the limit comes first, and the warning is repeated before each part | fixed at `8ab7cbb` |
| F-A2-52 | minor for this gate; decide at A3 | - | In the default mode, some usual questions about a short document do not find it. In 14 of 46 search checks of M3, a needed short document is no longer among the eight passages; a live question about the length of a booking got the fixed sentence although a policy answers it. The approved questions still pass. The cause is general: the list of words with the same meaning belongs to the keyword search (C-08) and not to the full-text search (C-14), and the short documents compete with 1,808 passages. The code follows the contract | C-08, C-14; wrong refusal | open: by decision not tuned now, measured again at A3 |
| F-A2-53 | minor | - | Seven words in two manuals (MAN-DMM-01 and MAN-LCR-01) stand between single stars for italic text. The page shows the stars, as C-13 says for an unknown form. `plan/04`, section 7 does not name this form | `plan/04`, section 7; C-13 | fixed at `f38ee06`: the stars are gone |
| F-A2-54 | minor: the look only, the page is right | - | If the lines between the rows of a table are taken out of the style, all builder tests still pass | DESIGN.md, Citation; exit gate, planted faults | fixed at `f38ee06`: a builder test finds it |

F-M7-54 (long document ID on a narrow page) is fixed: the page shows the ID of the document without the number of the passage, and it fits at 320 px and 200% text.

Earlier open points were not checked again: F-M0-06 and F-M3-07 (M8), F1 of A1.

## Raw results

| Item | Value |
|---|---|
| Commit of the evaluation repository | `de4de5f` |
| Archive, round 1 | `results/a2-passages-and-index/batch-01.tar.gz`, SHA-256 `384998da38529419e4bea7ae85a06441f6ca9d714cf7affae42eee2f8693fdd5` |
| Archive, round 3 | `results/a2-passages-and-index/batch-03.tar.gz`, SHA-256 `b2b15c3a4de72031d5466309ecf0d56e6ce969fa449a2be93e54f1877c30b697` |
| Archive, round 2 | `results/a2-passages-and-index/batch-02.tar.gz`, SHA-256 `bd231a9fc027868447fede16f123303f0e43736be6a6c6ea04ce599834cca0b8` |

## Not checked

- Commits after `f38ee06`.
- Not repeated in round 3: the server tests about bookings, the other page tests, and the other 63 planted faults (batch 2).
- Answers to the 40 answer questions of the development part: A4. The held-out questions: M10.
- An index on Windows that is open during the replacement; two starts at the same time (builder tests only).
- The planted faults of earlier milestones.
- A real screen reader, other browsers than Chrome, Windows and macOS.

## Verdicts

| Role | Verdict | Date | Source |
|---|---|---|---|
| Reviewer | FAIL in the first round, PASS in the second | 2026-12-28 | `verify/review-a2-passages-and-index.md` |
| External evaluator, round 1 | PASS without the page part, two open minor findings | 2026-12-28 | This file |
| External evaluator, round 2 | PASS, three open minor findings; the milestone can close when F-A2-54 is fixed | 2026-12-28 | This file |
| External evaluator, round 3 | PASS, one open minor finding (F-A2-52, for A3) | 2026-12-28 | This file |
| User, only at M0, M1b, M6, A3, A4 and M10 | not needed | - | - |
