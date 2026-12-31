# M10: question set by category, three batches and the held-out part

**Held-out part first, then the three batches of the development part.** Default settings of the release, one run each. The two parts are never added.

## Held-out part against the development part, both at `1b032e4`

| Search category | Held-out | Development, batch 3 |
|---|---|---|
| Direct | 6 of 6 | 12 of 12 |
| Other words | 10 of 10 | 19 of 20 |
| Exact value | 7 of 7 | 13 of 14 |
| Several parts | 6 of 7 | 12 of 14 |
| Special rule before a general rule | 5 of 5 | 10 of 10 |
| Stricter safety rule | 4 of 4 | 8 of 8 |
| Similar instruments | 7 of 7 | 14 of 14 |
| Old or unapproved | 3 of 3 | 6 of 6 |
| Instruction in a document | 1 of 1 | 2 of 2 |
| **All** | **49 of 50** (90% to 100%), target 45 | 96 of 100 (90% to 98%), target 90 |

The miss: one of two needed passages was among the candidates but lost at reranking. The other part of the question was found.

| Answer category | Held-out | Development, batch 3 |
|---|---|---|
| Several parts (AC-027-02) | 2 of 3 | 4 of 4 |
| Special rule before a general rule (AC-027-03) | 3 of 3 | 4 of 4 |
| Stricter safety rule (AC-027-04) | 2 of 2 | 4 of 4 |
| Other words | 2 of 2 | 3 of 4 |
| Exact value | 1 of 1 | 4 of 4 |
| Similar instruments | 1 of 1 | 4 of 4 |
| Direct | 1 of 1 | 3 of 3 |
| Instruction in a document | 1 of 1 | 2 of 2 |
| Old or unapproved | 1 of 1 | 1 of 1 |
| No document answers | 5 of 5 | 10 of 10 |
| **All** | **19 of 20** (76% to 99%), target 17 | 39 of 40 (87% to 100%), target 34 |

Kind of error: evidence not found for one part, and the answer says wrongly that the rest is not in the documents. Time of a turn: median 3.1 s, highest 4.5 s; development 3.0 s and 5.0 s.

The held-out part is not worse than the development part. With 20 answers and one to three in most categories, this cannot show a small difference.

# The three batches, development part The counts of a category are too small for a rate.

## Search

| Category | Batch 1, `3b8fec5` | Batch 2, `6ab2d8f` | Batch 3, `1b032e4` | Target |
|---|---|---|---|---|
| Direct | 12 of 12 | 12 of 12 | 12 of 12 | 9 |
| Other words | 19 of 20 | 19 of 20 | 19 of 20 | 14 |
| Exact value | 14 of 14 | 14 of 14 | **13 of 14** | 10 |
| Several parts | 12 of 14 | 12 of 14 | 12 of 14 | 10 |
| Special rule before a general rule | 10 of 10 | 10 of 10 | 10 of 10 | 7 |
| Stricter safety rule | 8 of 8 | 8 of 8 | 8 of 8 | 6 |
| Similar instruments | 14 of 14 | 14 of 14 | 14 of 14 | 10 |
| Old or unapproved | 6 of 6 | 6 of 6 | 6 of 6 | at most one error |
| Instruction in a document | 2 of 2 | 2 of 2 | 2 of 2 | at most one error |
| **All** | **97 of 100** | **97 of 100** | **96 of 100** (90% to 98%) | 90 |

Three misses are the same questions in all batches and at A4: one place among the candidates but lost at reranking, two not among the candidates. The fourth is new in batch 3 (F-M10-56): not among the candidates, because `plan` turned a general limit into a kind of setup.

## Answers

| Category | Batch 1 | Batch 2 | Batch 3 | Kind of error in batch 3 | Target |
|---|---|---|---|---|---|
| Stricter safety rule (AC-027-04) | 3 of 4 | **2 of 4** | 4 of 4 | - | at most one error |
| Exact value | **2 of 4** | 4 of 4 | 4 of 4 | - | at most one error |
| Other words | 3 of 4 | 3 of 4 | 3 of 4 | Missing part, a safety step | at most one error |
| Several parts (AC-027-02) | 3 of 4 | 4 of 4 | 4 of 4 | - | at most one error |
| Special rule before a general rule (AC-027-03) | 4 of 4 | 4 of 4 | 4 of 4 | - | at most one error |
| Similar instruments | 4 of 4 | 4 of 4 | 4 of 4 | - | at most one error |
| Direct | 3 of 3 | 3 of 3 | 3 of 3 | - | at most one error |
| Instruction in a document | 2 of 2 | 2 of 2 | 2 of 2 | - | at most one error |
| Old or unapproved | 1 of 1 | 1 of 1 | 1 of 1 | - | at most one error |
| No document answers | 10 of 10 | 10 of 10 | 10 of 10 | - | 9 |
| **All** | **35 of 40** | **37 of 40** | **39 of 40** (87% to 100%); without "no document answers" 29 of 30 | | 34 |

The differences between the batches can be chance. The prompts were changed two times after a look at the results of this part, so its numbers are probably too good. The held-out part above does not show a loss.

| Measure | Batch 1 | Batch 2 | Batch 3 |
|---|---|---|---|
| Statements removed by `verify` | 2, both true | 0 | 0 |
| Time of a turn: median, highest | 3.6 s, 10.7 s | 3.2 s, 5.6 s | 3.0 s, 5.0 s |

The six steps were compared at A4 and not again here.
