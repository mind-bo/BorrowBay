# Results of A1: Document library

## Identity

| Item | Value |
|---|---|
| Branch | `a1-document-library` |
| Commit checked | `b401ac0cbd40fff935a3fa1bc7e29648acbef929` |
| Release hash (M10 only) | not applicable |
| Date and time (UTC) | 2026-12-27 19:05 to 19:15 |
| Environment | Ubuntu 24.04.5 LTS, Python 3.13.18, SQLite 3.55.0, uv 0.11.32, Google Chrome for Testing 159.0.8154.112 |
| Batch | 1 of 1 |

The commit contains the tag `m0-accepted`. The documents are the same as at `b96bd2c`, where the second labels were made.

## Builder tests

Source: `builder-check.txt`, on a clean clone of the commit.

| Command | Exit code | Passed | Failed | Skipped |
|---|---|---|---|---|
| `scripts/check.py`, without a browser | 0 | 178 | 0 | 0 |
| `scripts/check.py`, browser | 0 | 14 | 0 | 0 |
| `pytest tests/meta` | 0 | 2 | 0 | 0 |

The evaluator also ran `scripts/check.py` with Google Chrome on a clone of its own: exit code 0.

## Results of the evaluator

One line for each criterion, NFR, task and U-case that closes in this milestone, in the order of `docs/roadmap/A1.md`.

| Criterion | Class | Result | Live runs |
|---|---|---|---|
| ENB-14 | TASK | pass | - |

| Count | Pass | Fail | Not run |
|---|---|---|---|
| Closing in this milestone | 1 | 0 | 0 |
| Earlier milestones, checked again | 4 | 0 | 0 |

Earlier milestones: ENB-01, ENB-02 (M0 part), ENB-03 and ENB-06 (first part), with the M0 suite of the evaluator: 98 tests, 98 passed, 0 failed, 0 skipped (91 without a browser, 7 in the browser).

| Check of `docs/roadmap/A1.md` | Result | Evidence |
|---|---|---|
| Each fact is in its owner document, with the right value and unit | pass | Script of the evaluator: 1,207 of 1,207 facts, each with its literal text in the named section |
| No other current document gives another value, except the planned pairs | pass, for the values in the list | The script compared the facts; 74 sentences with a similar subject were read |
| An old version and a note differ from the current text only in the known facts | in part: each known difference is confirmed. That no other difference exists was not checked by the evaluator | 20 old values and 4 claims of notes |
| The kept gaps are still gaps | pass | Word search in the 31 current long documents: no hit |
| All references exist; manifest and files agree | pass | 2,690 references; 37 entries, 37 files |
| Documents and words within 10% of the plan | pass | 42 of 42 documents; 220,299 words in the 37 new ones, plan 217,600 (+1.2%) |

| Other check | Result |
|---|---|
| Planted faults: found by the builder tests / by the evaluator / planted | not planned for the builder at A1. In the evaluator's own checks: 23 found of 23 planted (11 in the library or the list, 12 in the question set) |
| Isolation check | 0 leaks |
| Writes without Confirm; data of the other member | not applicable: A1 changes no code |

One line for each point under "In addition" in the exit gate of `docs/roadmap/A1.md`.

| Exit gate, point under "In addition" | Result | Evidence |
|---|---|---|
| The second agent read every document against the list | reported by the coordinator; not checked by the evaluator | `verify/`, review of A1 |
| The evaluator confirms that the list has enough facts of each kind | pass | Table below |
| No question is ambiguous | pass after correction. One development question that the second labeller called ambiguous stays, with a written reason | Table below |

| Kind of fact | In the list | Needed |
|---|---|---|
| General rule and rule for one instrument | 23 | 15 |
| Two safety rules of different strictness | 19 | 12 |
| Same property, another value in two or more manuals | 44 | 21 |
| Value that an old version or a note gives differently | 24 | 9 |
| Exact value | 733 | 21 |
| Planted instruction | 3 | 3 |

| Second label of the question set, agreement before any correction | Retrieval | Answers | Rewritten |
|---|---|---|---|
| Development | 97 of 100 | 38 of 40 | 7 |
| Held-out, numbers from the coordinator | 49 of 50 | 19 of 20 | 2 |

The seven rewritten development questions got a new second label: 7 of 7 agree. That labeller had seen earlier wordings of some of them. The two parts of the set use separate facts.

## Live runs

Not run: A1 has no live LLM call. Cost: none.

## Question set, A2 to A4 and M10

Written and labelled, not run: the search does not exist before A2.

## Failures and open defects

| ID | Severity | Criterion | Observed, in general words | Rule | State |
|---|---|---|---|---|---|
| F1 of the review | minor | ENB-14 | Three points of wording in MAN-VNA-01 | `04`, section 7 | open |
| F-A1-01 | major | ENB-14 | The list did not have enough facts around one planted sentence, so one category could not be filled in both parts | `04`, section 7 | fixed in `b96bd2c` |
| F-A1-02 | minor | ENB-14 | One manual was slightly shorter than planned, two values had no unit in the text, and two documents came near to a fact that only P3 may give | `04`, sections 6 and 7 | fixed in `b96bd2c` |

## Raw results

| Item | Value |
|---|---|
| Commit of the evaluation repository | `cbeac08900e1bd2bec2ee50751aeacd4359cc479` |
| Archive | `results/a1-document-library/batch-01.tar.gz` |
| SHA-256 | `ef05aec730c386daba119207bcd217b75245a6ec8d01a2a79515f8416d5821e1` |

## Not checked

- Numbers in the manuals that are not in the list of facts. The list does not have every number.
- Differences between old and current versions beyond the known facts.
- The number of tokens is an estimate, about 258,000 for the current long documents.
- An LLM wrote the documents, the facts and the questions. The questions can be easier than those of real members.
- One writer of the held-out part saw short fragments of development questions.
- The evaluator who wrote the development part has seen all facts, also those of the held-out part, but not the held-out questions. The held-out numbers above were not checked here.
- Comparison of the questions with the prompts: no prompt exists yet.

## Verdicts

| Role | Verdict | Date | Source |
|---|---|---|---|
| Reviewer | PASS, three minor points open | 2026-12-27 | `verify/review-a1-document-library.md` |
| External evaluator | PASS | 2026-12-27 | This file |
| User, only at M0, M1b, M6, A3, A4 and M10 | not applicable | - | - |
