# M10: question set by category, three batches

Development part, default settings of the release, one run for each batch. The part that is kept apart was not opened. The counts of a category are too small for a rate.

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

The differences between the batches can be chance. The prompts were changed two times after a look at the results of this part, so its numbers are probably too good. Only the part that is kept apart can show that.

| Measure | Batch 1 | Batch 2 | Batch 3 |
|---|---|---|---|
| Statements removed by `verify` | 2, both true | 0 | 0 |
| Time of a turn: median, highest | 3.6 s, 10.7 s | 3.2 s, 5.6 s | 3.0 s, 5.0 s |

The six steps were compared at A4 and not again here.
