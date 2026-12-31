# How BorrowBay finds an answer

BorrowBay is a chat for an electronics lab. Members ask it about the rules and the instruments. It answers only from the lab's own documents: 35 invented documents in force, about 212,000 words. It names its sources, and says "I couldn't find that in the lab documents" if they have no answer.

The difficult part is to find the right few lines. This was built in six steps, each measured with the same questions.

## The six steps

| Step | What it does | Needed text found, of 100 questions | Correct and complete answers, of 40 |
|---|---|---|---|
| 1. Words | Looks for the words of the question in whole documents | 68 | - |
| 2. Passages | Cuts the documents into about 1,800 short passages and looks for the words there | 71 | - |
| 3. Meaning | Compares the meaning, so "wait until it is warm" also finds "warm-up time" | 91 | - |
| 4. Both | Joins the lists of steps 2 and 3 | **89** | - |
| 5. New order | A second model reads the best 30 passages and puts them in a better order. The best eight go to the language model | 95 | 35 |
| 6. Plan and check | Splits a question into up to three searches. After the answer, checks each sentence against its source and removes what the source does not say | 97 | 37 |

"Found" means that the needed text is among the eight passages that the language model gets. Steps 1 to 4 were measured only as a search.

## What helped, and what did not

- **Meaning helped most:** 20 more questions than words alone.
- **Joining both lists (step 4) did not help.** It found two fewer than meaning alone. We keep it because step 5 can then choose from both lists, and because the search by words still works when the search by meaning is not available.
- **Short passages found little more by themselves** (68 to 71), but steps 3 to 6 need them.
- **The gain of step 6 is small and can be chance:** two more texts, two more answers. It helped most with questions that have several parts: 12 of 14 found instead of 11.
- **The check is a safety net with holes.** It removed nothing in 120 real answers. In a separate test it found 19 of 20 false sentences that we had made. It cannot see that a sentence is *missing*.
- **More thinking time for the model did not help:** 36 and 37 of 40, and slower.

For two of the 100 questions, the search by meaning was refused, and the words alone found the text. Without these two, step 6 has 95.

## How good are the answers now?

| Measured on 40 questions, 10 of them without an answer in the documents | Result |
|---|---|
| Correct and complete | 37 of 40 |
| The same, if each exception in the document must also be named | 33 of 40 |
| Sentences that no document supports | 1 of 55 |
| "I couldn't find that" where the documents have no answer | 10 of 10 |
| "I couldn't find that" although they have one | 0 of 30 |
| Time of an answer | usually 2.9 seconds, at most 7.1 |
| Cost of an answer | 0.0008 dollars; without step 6 0.0006 |

One of the three wrong answers matters most: a true answer left out a safety step that the document names. **Before you do something dangerous, open the source and read it.**

## One real example

Asked on 2026-12-29, in the finished page:

> **How accurate are the levels on the spectrum analyzer when its preamplifier is on, and what colour is the handle of the torque wrench for SMA nuts?**
>
> With the preamplifier on, the spectrum analyzer's level accuracy is ±2 dB; below 100 kHz it is ±2.5 dB. The torque wrench for SMA nuts has a blue handle.

Both parts are right. Below each answer there is now a closed line, **How this answer was found**. Opened, it shows this:

| Part | What the page says | What it means |
|---|---|---|
| Searches | "Spectrum analyzer level accuracy with preamplifier on"; "torque wrench for SMA nuts handle colour" | The plan made two searches of one question |
| Passages, 1 | MAN-SPA-01#043, Spectrum analyzer manual, 7.1 Conditions. Sent. By words: 1. By meaning: 2. Score: 0.16 | First by words, second by meaning; the new order put it first. "Sent" means that the language model got it |
| Passages, 2 | SOP-04#005, Care of RF connectors, 1.4 What you need. Sent. By words: 2. By meaning: 4. Score: 0.10 | The best one of the second search |
| Passages, 9 | MAN-SPA-01#050, Spectrum analyzer manual, 7.8 Which error is the largest? Not sent. By words: 13. By meaning: 6. Score: 0.08 | Found, but not among the best eight |
| Statements | The first sentence: MAN-SPA-01#043. The second: SOP-04#005, SOP-04#026 | Which passage supports which sentence |
| Check | BorrowBay checked each statement against its sources. No statement was removed. | Step 6 found nothing false |
| Time | Plan 0.4 s, search 1.3 s, answer 0.5 s, check 0.4 s | How long each part took |

The page lists 12 passages; three are shown here. With two searches, the list takes one passage of each search in turn. So a passage can stand above another one that has a higher score.

If a service does not answer, the page says it in plain words, for example "Search by meaning was not available. BorrowBay searched by words only."

**Can you trust this part?** For nine real questions I compared the page with the real requests to the models: searches, passages sent, scores, sentences, the check and the times. All nine agree.

## Limits

- The documents are invented, and these questions were also used to choose the settings. A set of questions that nobody has used is kept for the end of the project.
- One or two questions of difference mean nothing. Details are in the reports of A2, A3 and A4.
