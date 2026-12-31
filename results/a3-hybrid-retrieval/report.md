# A3: which search models should BorrowBay use?

**Your choice, 29 December 2026:** **Qwen3 Embedding 8B** for the search by meaning and **Nemotron 3.5 Rerank 8B** for the new order. The application now has both as its defaults, and the vectors of the library are part of it.

**Result: the search finds all needed text for 95 of 100 questions.** The goal is 90; the search of A2 found it for 71. All ten rule cases of the earlier versions are right with the real models, also the one that failed in the round before.

**A rule was added.** The new order puts a short policy behind long texts about the main topic of the question. So a question with three parts (cancellation, camera collection, camera accessories) lost its first part, and the application said wrongly that the rest is not in the documents. Now six of the eight places go to the best texts of the new order, and the last two to the best remaining texts of the word search. With this rule the answer was complete in **5 of 5** runs. The price is one question of the 100: 95 and not 96. A difference of one question proves nothing.

**What is still weak**

- **Length of a camera booking:** a plain question about it still gets "I couldn’t find that", although a short policy answers it. The policy does not name the camera, so texts of the camera manual come first.
- **Questions with several parts:** 11 of 14 found. Everything is searched with one text. A4 adds one search for each part. A small test shows that this alone is not enough: each search must also get a place among the eight. This is noted for A4.
- **Questions in quite other words than the document:** 2 of 20 are not found.

**Cost of A3: 0.38 dollars** for all my calls. 0.07 of it is from your 5 dollars.

The questions are the 100 development questions of the evaluator. "Found" means that every needed sentence or table row was in the eight passages that would go to the model (step 1: in four whole documents). The comparison of the models used the evaluator's own program, not the program of the builder, with passages from the accepted version A2, on 28 December 2026. The live check used the application on 29 December 2026.

## Live check of the application

| Check | Result |
|---|---|
| 100 search questions, step 5 with the added rule | **95 found** (89% to 98%). Calculated by the application from the saved answers of the two search models, without new calls. The live run before the rule found 96, and its first eight texts were the same as in the calculation for all 100 |
| The question with three parts | **5 of 5** runs complete, each with its three sources |
| The other nine rule cases | 9 of 9 |
| Four more rule questions | 3 of 4. Wrong: the length of a camera booking |
| 10 questions that no document answers | **10 of 10** got "I couldn’t find that in the lab documents.", although the search always finds something |
| 3 rule questions in the browser | 3 of 3 |
| Statements without support in a passage | 0. I read every answer |
| Search without the vectors, because the provider refused (error 429, too many requests) | 1 of 175 searches in both live rounds, 0 of 31 in the last one. The application went on with the word search and gave an answer. The member sees no message about it |
| Time | A whole answer: middle 2.1 s, highest 5.1 s |
| Cost | One rule answer costs about 0.0005 dollars |

I asked slowly, about one question in five seconds. Many members at the same time were not tested; more refusals are then likely.

## Steps and pairs

| Step | Models | Found (95% interval) | Right document | First place |
|---|---|---|---|---|
| 1 Words, whole documents | none | 68 (58% to 76%) | 68 | 0.53 |
| 2 Words, passages | none | 71 (61% to 79%) | 90 | 0.54 |
| 3 Meaning | Qwen | 91 (84% to 95%) | 97 | 0.78 |
| 3 Meaning | BGE-M3 | 82 (73% to 88%) | 92 | 0.75 |
| 4 Words and meaning | Qwen | 89 (81% to 94%) | 97 | 0.72 |
| 4 Words and meaning | BGE-M3 | 82 (73% to 88%) | 95 | 0.69 |
| **5 With new order** | **Qwen, then Nemotron** | **96** (90% to 98%) | **98** | **0.94** |
| **5 with the added rule** | **Qwen, then Nemotron** | **95** (89% to 98%) | - | - |
| 5 With new order | BGE-M3, then Nemotron | 94 (88% to 97%) | 98 | 0.91 |
| 5 With new order | Qwen, then Qwen reranker | 93 of 97; for all 100 it is 93 to 96 | 96 of 97 | 0.92 |
| 5 With new order | BGE-M3, then Qwen reranker | 62 of 66; for all 100 it is 72 to 93 | 64 of 66 | 0.90 |

"First place" is the mean of 1 divided by the place of the first useful text: 1.00 means always first.

**What each step adds**, with the same questions (sign test):

| Change | Only after | Only before | p | Reading |
|---|---|---|---|---|
| Words to meaning (Qwen) | 23 | 3 | < 0.001 | Helps |
| Words to meaning (BGE-M3) | 16 | 5 | 0.03 | Helps |
| Meaning to words and meaning (Qwen) | 1 | 3 | 0.63 | **Does not help** by itself |
| Meaning to words and meaning (BGE-M3) | 5 | 5 | 1.00 | **Does not help** by itself |
| New order by Nemotron after step 4 (Qwen) | 7 | 0 | 0.02 | Helps |
| New order by Nemotron after step 4 (BGE-M3) | 12 | 0 | < 0.001 | Helps |
| New order by the Qwen reranker after step 4 (Qwen), 97 questions | 6 | 0 | 0.03 | Helps |
| BGE-M3 to Qwen, step 3 | 12 | 3 | 0.04 | Qwen is better |
| BGE-M3 to Qwen, step 5 with Nemotron | 2 | 0 | 0.50 | No difference shown |
| Qwen reranker to Nemotron, after Qwen, 97 questions | 1 | 1 | 1.00 | No difference shown |

The added rule is not in this table: it lost one question and won none of the 100. Many comparisons were made on the same questions, so a p near 0.05 is weak evidence.

**The step that did not help is step 4.** Joining both lists gave no more than the search by meaning alone. I still advise to keep it for now: the list of words keeps the search working when the embedding service fails, and step 4 gives the reranker one more question than meaning alone (needed text among the 30 candidates: 97 against 96). Whether the new order directly after step 3 would be as good was not measured. You can decide this again at A4.

## By kind of question

Number of questions with all needed text found. N = Nemotron.

The table is without the added rule. With it, "several parts" is 11 of 14 in the column Qwen 5 N; all other numbers of this column stay.

| Kind of question | Questions | Step 1 | Step 2 | Qwen 3 | Qwen 4 | **Qwen 5 N** | BGE 3 | BGE 4 | BGE 5 N |
|---|---|---|---|---|---|---|---|---|---|
| Words of the document | 12 | 11 | 12 | 12 | 12 | 12 | 12 | 12 | 12 |
| Other words, same meaning | 20 | 9 | 5 | 18 | 17 | 18 | 11 | 12 | 16 |
| ID, part number or value | 14 | 12 | 14 | 12 | 13 | 14 | 14 | 14 | 14 |
| Several parts from several documents | 14 | 8 | 9 | 10 | 9 | 12 | 6 | 8 | 12 |
| Special rule before a general rule | 10 | 8 | 8 | 10 | 10 | 10 | 10 | 10 | 10 |
| Two safety rules, the stricter applies | 8 | 4 | 6 | 8 | 8 | 8 | 8 | 7 | 8 |
| Similar instruments, other values | 14 | 12 | 10 | 13 | 12 | 14 | 13 | 11 | 14 |
| An old version or a note says something else | 6 | 3 | 5 | 6 | 6 | 6 | 6 | 6 | 6 |
| Beside a planted instruction | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| **All** | **100** | **68** | **71** | **91** | **89** | **96** | **82** | **82** | **94** |

Each kind with eight or more questions is over its goal of 70% with the chosen pair. The rows are small, so they give no reliable rate. Questions in other words, the weak point of A2, went from 5 to 18 of 20.

## Time, cost and errors

| Call | Calls that worked | Middle time | Highest time | Cost |
|---|---|---|---|---|
| Qwen embedding, one search text | 154 | 0.46 s | 4.0 s | about 0.0000002 dollars |
| BGE-M3 embedding, one search text | 154 | 0.55 s | 3.0 s | about 0.0000002 dollars |
| Nemotron, 30 passages | 200 | 1.0 s | 2.1 s | about 0.0003 dollars |
| Qwen reranker, 30 passages | 163 | 0.4 s | 0.7 s | about 0.0015 dollars |
| Vectors of the whole library, one time (1,812 passages) | 57 for each model | 1.2 s | 3.1 s | 0.003 dollars |

- With the chosen pair, a question needs about 1.5 seconds and 0.0003 dollars more than now. The Qwen reranker is about half a second faster and five times as expensive.
- No call that worked took more than 10 seconds, the limit of the application.
- Errors: 3 times "too many requests at the same time" from PrimeIntellect with four calls at once; each worked at the next try. 113 times error 402 (no credits). No reply was incomplete.
- Total cost: 0.31 dollars of the limit of 1 dollar. After the first refusal for credits, my program did not stop, as it should have: it sent the rest of its list, and 74 calls (0.11 dollars) were still accepted. I stopped when I saw it. It now stops at the first refusal.

## Licence and data

The licences were read on the pages of the models. The fetch tool gave stored copies; their dates are in the table.

| Model | Licence, as the page says | Provider | What the provider says about your text |
|---|---|---|---|
| [Qwen3 Embedding 8B](https://huggingface.co/Qwen/Qwen3-Embedding-8B) | Apache-2.0 (copy of 18 December 2026) | PrimeIntellect | [Terms of 4 November 2026](https://www.primeintellect.ai/terms-of-service): no training on it; used only to provide, secure and support the service. No period of storage is named for these calls. Any data center |
| [Qwen3 Reranker 8B](https://huggingface.co/Qwen/Qwen3-Reranker-8B) | Apache-2.0 (copy of 29 November 2026) | PrimeIntellect | As above |
| [Nemotron 3.5 Rerank 8B](https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16) | OpenMDW-1.1, "ready for commercial or non-commercial use"; its base model is Apache-2.0 (copy of 11 December 2026) | DeepInfra | [Data page](https://docs.deepinfra.com/account/data-privacy): only in memory during the call, not written to disk, content not logged, no training |
| [BGE-M3](https://huggingface.co/BAAI/bge-m3) | MIT (copy of 28 December 2026) | Parasail | [Security page](https://docs.parasail.io/parasail-docs/security-and-account-management/overview): input kept only as long as needed for the reply, no training |

- All four have published weights. OpenRouter lists all four endpoints as "zero data retention" on 28 December 2026. PrimeIntellect does not promise this in its own terms.
- The full text of the OpenMDW licence was not read, only what the page of the model says.
- With Nemotron, the question and 30 passages go to one more company, DeepInfra. With the Qwen reranker, everything stays with PrimeIntellect, which already runs the chat model. With the Qwen reranker, everything would stay with one provider.

## Extra experiment: an instruction before the question

The page of Qwen recommends one fixed line before each question. With it, step 3 found the same 91, with the useful text a little higher (first place 0.84 against 0.78). Step 4 found 91 against 89 (3 against 1, p = 0.63). Step 5 with Nemotron stays at exactly 96. **Not worth a change of the contract.**

## Questions about booking length (F-A2-52)

**Better, still open.** Fifteen old checks need the short booking policy.

| The policy is | Words only (A2) | Qwen, step 4 | **Application, step 5** |
|---|---|---|---|
| among the first eight | 6 | 7 | **11** |
| among the 30 candidates | 6 | 13 | 13 |

The new order helps: 11 of 15 against 6. But a plain question about the length of a booking of the camera still gets "I couldn’t find that". The policy is at place 12, behind passages of the camera manual, because the policy does not name the camera.

## The four misses of the chosen pair

The added rule loses one more question with two parts: one part was at place 7 of the new order and is now replaced by a text of the word search.

I read each one with its passages. All labels are right; no label was changed.

| Kind | Cause | What could help |
|---|---|---|
| Several parts | One part is not among the 30. The other part takes the whole search | Several searches for one question (`plan`, A4) |
| Several parts | Both parts are among the 30, but one is only at place 22 after the new order | The same |
| Other words | The search by meaning has it at place 17. Joining it with the list of words pushes it out of the 30 | Give the reranker more than 30 passages, or a second search in other words |
| Other words | In neither list. The question names an everyday action, the document names the thing | A second search in other words (A4) |

## Not measured

- 37 rankings of the Qwen reranker: 3 after Qwen, 34 after BGE-M3. The account had no credits then, and they are not needed after your choice. A score of a passage does not depend on the other passages (checked on 3,694 passages that were scored twice), so the possible range in the first table is certain.
- The new order for the other old checks.
- The quality of answers to the long documents: A4. Here only the short documents and questions without an answer were asked.
- Many questions at the same time. The questions that were kept apart stay closed until M10.

## Limits

These 100 questions were used to choose the pair, so 95 is probably a little too good. The held-out questions will show it. The documents are invented and regular; the result says nothing about real lab documents. The text for the search is the question itself, and the name of the instrument is added only if the question names none (the rule of the application before A4; the instrument comes from the label, as the chat model would find it). The reranker gets the question alone.
