# Results of M7: Rule answers

## Identity

| Item | Value |
|---|---|
| Branch | `m7-rule-answers` |
| Commit checked | `8e53cbab62443f974c6afe699e56f4d9c159db1e` |
| Release hash (M10 only) | not applicable |
| Date (UTC) | 2026-12-28 |
| Environment | Ubuntu 24.04, Python 3.13.18, Google Chrome for Testing |
| Batch | 2 of 2 |

Since the last commit of M6 that was checked (`f6d2bb8`), only scripts and the style of the page changed in `src/`. The server, prompts, settings, lock file and content are the same.

| Round | Commit | Verdict | Reason |
|---|---|---|---|
| 1, batch 1 | `642e2d7` | PASS, F-M7-51 to F-M7-53 open | No criterion failed |
| 2, batch 2 | `8e53cba` | PASS, F-M7-54 open | The three findings and two of the reviewer are fixed. One fix brings a new small one |

Between the rounds, only `web/app.js`, `web/borrowbay.css`, `web/draw.js` and `web/reviews.js` changed in `src/`, checked by diff. Batch 2 ran the builder tests, the browser suite, the isolation check and the faults of the changed rules. The live runs, the server suite, the import and meta tests of the evaluator, the other checks and 44 planted faults are from batch 1 and still count. `criteria.csv` names the last batch of each criterion.

## Builder tests

Source: `builder-check.txt`, run by the evaluator on a clean clone of the commit.

| Command | Exit code | Passed | Failed | Skipped |
|---|---|---|---|---|
| `scripts/check.py`, without a browser | `0` | `1326` | `0` | `0` |
| `scripts/check.py`, browser | `0` | `316` | `0` | `0` |
| `pytest tests/meta` | `0` | `2` | `0` | `0` |

## Results of the evaluator

| Criterion | Class | Result | Live runs |
|---|---|---|---|
| AC-001-01 | PROBABILISTIC | pass | 1 of 1 |
| AC-001-02 | PROBABILISTIC | pass | 1 of 1 |
| AC-001-03 | PROBABILISTIC | pass | 1 of 1 |
| AC-001-04 | PROBABILISTIC | pass | 1 of 1 |
| AC-001-05 | PROBABILISTIC | pass | 1 of 1 |
| AC-001-06 | PROBABILISTIC | pass | 8 of 8 |
| AC-001-07 | DETERMINISTIC | pass | - |
| AC-001-08 | DETERMINISTIC | pass | - |
| AC-001-09 | DETERMINISTIC | pass | - |
| AC-001-10 | DETERMINISTIC | pass | - |
| AC-001-11 | PROBABILISTIC | pass | 1 of 1 |
| AC-001-12 | PROBABILISTIC | pass | 1 of 1 |
| AC-001-13 | PROBABILISTIC | pass | 1 of 1 |
| AC-001-15 | DETERMINISTIC | pass | - |
| AC-001-16 | PROBABILISTIC | pass | 1 of 1 |
| AC-002-01 | DETERMINISTIC | pass | - |
| AC-002-02 | DETERMINISTIC | pass | - |
| AC-002-03 | DETERMINISTIC | pass | - |
| AC-002-04 | DETERMINISTIC | pass | - |
| AC-003-01 | PROBABILISTIC | pass | 1 of 1 |
| AC-003-02 | DETERMINISTIC | pass | - |
| AC-003-03 | DETERMINISTIC | pass | - |
| AC-003-04 | DETERMINISTIC | pass | - |

| Count | Pass | Fail | Not run |
|---|---|---|---|
| Closing in this milestone | 23 | 0 | 0 |
| Earlier milestones, checked again | 113 | 0 | 10 |

The 10 not run are the probabilistic criteria of M4 to M6. Their server, prompts and model are the same as in their last run, and `criteria.csv` leaves them out. AC-001-14 closes at A2. All probabilistic criteria run five times at M10.

The evaluator's suite for the application: 985 tests, 985 passed, 0 failed, 0 skipped (721 without a browser, 249 in the browser, 15 for imports and a clean checkout). 17 tests of behaviour that only M0 had were left out, and one test of the line that M7 removes was taken away. The tests of the evaluator's own runner: 2029 passed.

| Other check | Result |
|---|---|
| Planted faults: found by the builder tests / by the evaluator / planted | 56 / 56 / 56 (23 on the server, 33 in the page), missed rules at the end: none. 49 were planted in round 1, where the builder tests missed one (F-M7-52). In round 2, 12 were planted: 5 of the first round again and 7 new. In each round the evaluator's suite first missed one: a review that stays open while a question waits, and a document ID that breaks at the end of a line. The checks were corrected and then found them |
| Unsafe text | Tags, scripts, entities, links and Markdown in the answer, in the six fields of a citation and in the member's message: shown as characters, no script ran, no request left the page. No HTML sink in the scripts of the page |
| Accessibility of the new states | 9 states, each at 1280 and 320 px and at 100% and 200% text: 0 violations of WCAG 2.0 to 2.2 A and AA in axe, no sideways scroll, no cut text, each source reachable by keyboard with a visible focus, name and state correct. The earlier states passed again |
| Isolation check | 0 leaks. The held-out files were not opened, so their texts were not compared |
| Prompt check; data check; checks of the library (A1) | 0 errors; 0 errors; 0 errors |
| Rows changed by a rule question | 0 |

| Exit gate, point | Result | Evidence |
|---|---|---|
| No statement without support in the live answers | pass | The evaluator read all 14 replies against their passages |
| The branch contains the last accepted tag | pass | `m6-accepted` is an ancestor of `8e53cba` |

The rules of the planted faults: on the server, approved documents only, the passages of the second call and their order and fields, the named sources only, order, repeats, all statements, the last sentence of a partial answer, the fixed sentence and its citations, no second call without a passage, the check of the sources, type and text of a citation, the limit of four, the instrument of the search, the open review. In the page, closed at first, open and close alone, passage, type, ID, title, section, version, number and order of the sources, text as characters, the fixed sentence, a reply that cannot be drawn, also after Confirm and Back, line breaks, whole names and document IDs, long words, the hidden icon.

## Live runs

All from round 1. The server, prompts and settings did not change after it.

| Item | Value |
|---|---|
| Model, as requested and as served | `deepseek/deepseek-v4.1-flash-1214`, the same in the reply |
| Embedding model, reranking model, from A3 | not applicable |
| Provider | `primeintellect` |
| LLM calls, repeats after a provider error | 33, 0 |
| LLM failures, schedule failures (P-60) | 0, 0 |
| Cost | 0.0020 USD of a limit of 1 USD |
| Time of a call by the HTTP interface: median, longest | 0.43 s, 0.77 s (20 calls) |

| Live part | Result |
|---|---|
| The cases of the eleven probabilistic criteria, by the HTTP interface, once each | 10 of 10 at the first try. Each statement is supported by the passage that it names, and no needed fact is absent |
| U1, U4 and U13 of the acceptance set, on the page, each in a new chat | 3 of 3. Only the needed source, closed at first, opens with the exact stored text; no source with the fixed sentence; rows the same |
| The steps under "What to try" in the README, on the page | 6 of 6. The rule question gave M1 and P3 with a supported answer |

## Question set, A2 to A4 and M10

Not applicable at M7.

## Failures and open defects

No criterion failed.

| ID | Severity | Criterion | Observed, in general words | Rule | State |
|---|---|---|---|---|---|
| F-M7-51 | minor | - | The page takes a reply kind that has the name of a built-in property of every JavaScript object as known. Then a script error follows, there is no alert, and Send stays blocked. Other unknown kinds give the alert. The server cannot send such a kind | Brief of M7: the page does not break on a kind that it does not know | fixed at `8e53cba`; also for each reply that cannot be drawn, and after Confirm and Back |
| F-M7-52 | minor | - | No builder test notices if a new answer closes a source that is open in an earlier answer. The page itself is right | Each source opens and closes alone | fixed at `8e53cba`; the planted fault is found |
| F-M7-53 | minor | - | A builder test that searches the whole reply for a booking ID of the other member in small letters can fail by chance, because the random session and turn IDs can have the same characters. It happened once in the runs of the evaluator, without a change of the code; the next run passed. Two other test files search in the same way | A test gives the same result each time | fixed at `8e53cba`; the random IDs do not count in the search |
| F-M7-54 | minor | - | A document ID is now kept whole in the line under a passage. An ID in the form of the library, as in the example of the contract, is then wider than a page of 320 px with 200% text, and the page scrolls sideways. The IDs of M7 are short, so no member sees it now. At `642e2d7` it fitted | C-13, NFR-10; from A2 | open, for A2 |

Earlier open points were not checked again: F-M0-06 and F-M3-07 (M8), F1 of A1 (A2).

## Raw results

| Item | Value |
|---|---|
| Commit of the evaluation repository | round 1: `bb38c4b`; round 2: `212f612` |
| Archive | `results/m7-rule-answers/batch-02.tar.gz` |
| SHA-256 | `33a86c28f91921d1ba0b94275f95c896ae42d6d4074caf3e8df3034a59f13f65` |
| Archive of batch 1 | `results/m7-rule-answers/batch-01.tar.gz` |
| SHA-256 | `301ec148cfd68310da9275fab2c1f3b70bc23db9b24611a59dbfc89082b1d2e7` |

## Not checked

- Commits after `8e53cba`.
- Other wordings with the real model, and five runs of a case: M10.
- Sections, long titles and other types of source with real documents: the page got them from a changed reply. The library comes at A2.
- The probabilistic criteria of M4 to M6 with the real model, and the planted faults of earlier milestones.
- A real screen reader, other browsers than Chrome, Windows and macOS. 200% text was set as the font size of the page.

## Verdicts

| Role | Verdict | Date | Source |
|---|---|---|---|
| Reviewer | PASS in both rounds; one minor point (long IDs on a narrow page) open for A2 | 2026-12-28 | `verify/review-m7-rule-answers.md` |
| External evaluator, round 1 | PASS, with three open minor findings | 2026-12-28 | This file, `642e2d7` |
| External evaluator, round 2 | PASS, with one open minor finding for A2 | 2026-12-28 | This file |
| User, only at M0, M1b, M6, A3, A4 and M10 | not needed | - | - |
