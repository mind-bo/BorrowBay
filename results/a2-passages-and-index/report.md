# A2: which search finds the right text?

**Result.** Searching passages by their words found all needed text for 71 of 100 questions. The old search in whole documents found it for 68. This difference is too small to count. The new search finds the right document much more often (90 of 100 against 68), and it sends the model about 840 words in place of about 31,600. So it is the better base, but it is not yet good enough: the goal from A3 on is 90 of 100.

The questions are the 100 development questions of the evaluator. No model took part. "Found" means that every needed sentence or table row was in the text that would go to the model. Commit `78b1ad0`, 28 December 2026. Second round at `8ab7cbb`: all passages are the same, so these numbers still hold. Third look at `f38ee06`: the italic stars of seven words are gone, both steps were run again, and every number is the same. The page now shows tables, lists and warnings of a passage in their own form.

## Step 1 and step 2

Step 1 (`keyword`) sends up to four whole documents. Step 2 (`fulltext`) sends up to eight passages, with a target size of 220 words. A whole document is easier to hit than a passage. So the fair comparison with step 1 is the column "right document".

| Kind of question | Questions | Step 1: found | Step 2: found | Step 2: right document | Step 1: first place | Step 2: first place |
|---|---|---|---|---|---|---|
| Words of the document | 12 | 11 | 12 | 12 | 0.69 | 0.88 |
| Other words, same meaning | 20 | 9 | 5 | 11 | 0.27 | 0.08 |
| ID, part number or value in the question | 14 | 12 | 14 | 14 | 0.82 | 0.81 |
| Several parts from several documents | 14 | 8 | 9 | 13 | 0.62 | 0.64 |
| Special rule before a general rule | 10 | 8 | 8 | 10 | 0.60 | 0.60 |
| Two safety rules, the stricter applies | 8 | 4 | 6 | 8 | 0.24 | 0.40 |
| Similar instruments with other values | 14 | 12 | 10 | 14 | 0.61 | 0.50 |
| An old version or a note says something else | 6 | 3 | 5 | 6 | 0.39 | 0.75 |
| Passage beside a planted instruction | 2 | 1 | 2 | 2 | 0.17 | 0.50 |
| **All** | **100** | **68** | **71** | **90** | **0.53** | **0.54** |

"First place" is the mean of 1 divided by the place of the first useful text: 1.00 means always first, 0 means never found.

- 95% interval: step 1 58% to 76%, step 2 61% to 79%.
- Step 2 alone found the text for 17 questions, step 1 alone for 14 (sign test p = 0.72: no difference shown). For the right document it is 24 against 2 (p < 0.001).
- The rows have 2 to 20 questions. That is too few for a rate.

## Where step 2 fails

- **Other words.** If a member uses words that the document does not use, only 5 of 20 are found. 15 of the 29 misses are of this kind. The search by meaning of A3 is made for this.
- **Too low in the list.** For 12 of the 29 misses, the text was among the 30 best passages, but not among the 8 that are sent. The reranking of A3 is made for this.
- **Booking length.** Some usual questions about how long an instrument can be booked now get "I couldn't find that in the lab documents", although a short policy answers them. The old search knew that "long", "limit" and "hour" belong together; the new one does not. The approved questions about this still get the right answer. This is not changed now and is measured again at A3 (F-A2-52).

## Size of the passages

| Kind of question | Questions | 120 words | 220 words | 320 words |
|---|---|---|---|---|
| Words of the document | 12 | 12 | 12 | 12 |
| Other words, same meaning | 20 | 5 | 5 | 7 |
| ID, part number or value in the question | 14 | 14 | 14 | 14 |
| Several parts from several documents | 14 | 8 | 9 | 9 |
| Special rule before a general rule | 10 | 7 | 8 | 8 |
| Two safety rules, the stricter applies | 8 | 7 | 6 | 6 |
| Similar instruments with other values | 14 | 9 | 10 | 10 |
| An old version or a note says something else | 6 | 6 | 5 | 5 |
| Passage beside a planted instruction | 2 | 2 | 2 | 2 |
| **All** | **100** | **70 (60% to 78%)** | **71 (61% to 79%)** | **73 (64% to 81%)** |
| Right document | 100 | 87 | 90 | 92 |
| First place | 100 | 0.51 | 0.54 | 0.55 |
| Passages in the index | | 2,375 | 1,812 | 1,732 |
| Mean words sent to the model | | 666 | 836 | 874 |

The size makes no difference that these questions can show: 320 words found 2 more than 220 and lost none (p = 0.50); 120 words found 2 more and lost 3. Most sections are shorter than 220 words, so the passages are nearly the same. **Recommendation: keep 220.**

## Limits

- These questions were used to compare three sizes. The questions that were kept apart are not opened before M10.
- This measures the search, not the answers. Answers to library questions are read at A4.
- The documents are invented. The result says nothing about real lab documents.
