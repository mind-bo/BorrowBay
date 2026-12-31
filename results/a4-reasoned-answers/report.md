# A4: the six steps in numbers

This file has numbers only. The full report has questions of the evaluation, so it is not in this repository (F-A5-62). The user has it, and it is in the evaluation repository.

**Result.** With all six steps, 37 of 40 answers were correct and complete, and the needed text was found for 97 of 100 questions. Without the two new steps it was 35 of 40 and 95 of 100. The difference is small and can be chance.

**Proposed settings:** `ANSWER_STEPS=full`, `ANSWER_REASONING=none`, `ANSWER_MAX_TOKENS=4096`.

**Counting rule.** An answer is complete if everything that changes the answer to this question is there. An exception that the document lists, but that does not change this answer, is not needed. By the letter, with every exception, the count is 33 of 40.

| Target to freeze | Proposed | Now | Remark |
|---|---|---|---|
| Needed text found | 90 of 100 | 97 | Keep |
| Correct and complete, with the rule above | 34 of 40 (85%) | 37 | Keep |
| Sentences that no document supports | at most 2% | 1 of 55 (1.8%) | Keep; tight, two would fail it |
| "I couldn't find that" where no document answers | 9 of 10 | 10 | Keep |
| "I couldn't find that" although a document answers | at most 1 of 30 | 0 | Keep |
| Sources that support their sentence | 90% | 47 of 47 | Every setting reached it. Useful only as an alarm |
| Search, each kind with 8 or more questions | 70% each | lowest 12 of 14 | Keep |
| Answers, each kind of question | at most one error | three kinds with one error | Keep; with 4 questions in a kind, chance is large |
| Old document used, hidden instruction followed, data of the other member, booking changed without Confirm | 0 | 0 | Keep |

For the questions kept apart until M10: 45 of 50 found, 17 of 20 correct.

## The six steps side by side

| Step | Text found, of 100 | Correct, of 40 | Time | Cost of one question |
|---|---|---|---|---|
| 1 Words, whole documents | 68 | - | search under 0.01 s | 0 |
| 2 Words, passages | 71 | - | search under 0.01 s | 0 |
| 3 Meaning | 91 | - | search about 0.5 s | under 0.000001 dollars |
| 4 Words and meaning | 89 | - | search about 0.5 s | the same |
| 5 With new order (as in A3) | 95 | **35** (74% to 95%) | answer: middle 2.5 s, highest 4.2 s | 0.0006 dollars |
| **6 With plan and check** | **97** | **37** (80% to 97%) | answer: middle 2.9 s, highest 7.1 s | 0.0008 dollars |

Steps 1 to 4 only search, so they have no answers. In brackets: the range in which the true value probably lies.

## Known weak points

- A true answer can leave out a safety step (F-A4-59). The check looks for false sentences, not for missing ones.
- Step 4 does not help by itself. It stays, because the word search keeps the application working when the search by meaning fails.
- The search services often answer "too many requests" (F-A4-57). The application then goes on without that step.
