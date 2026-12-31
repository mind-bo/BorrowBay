# Results: the proof

This folder shows what was achieved, with evidence. A milestone counts as done only if its results are here. `STATUS.md` is the index.

## Files

One folder for each milestone, with the name of its branch, for example `m0-walking-skeleton/`:

| File | Content | Written by |
|---|---|---|
| `summary.md` | The proof on one or two pages, in the form of `TEMPLATE.md` | The external evaluator. The coordinator adds the two parts named below |
| `comparison.md`, A2 to A4 and M10 | The six steps side by side: each measure by category, time and cost, and which step did not help | The external evaluator |
| `criteria.csv` | One line for each criterion checked, also of earlier milestones: `criterion,class,result,runs,passed,batch` | The external evaluator |
| `builder-check.txt` | Output of `scripts/check.py` on a clean clone of the same commit | The reviewer |

The coordinator adds only "Builder tests", copied from `builder-check.txt`, and "Reviewer verdict", copied from `verify/review-<milestone>.md`.

## Rules

1. **Only results of a real run.** No planned, expected or estimated number. If something was not run, write "not run" and the reason. Before a run, the folder does not exist.
2. All results of one summary belong to **one commit**. If the code changes after it, the affected checks run again and the summary gets a new batch.
3. Each criterion has one result: `pass`, `fail` or `not run`. A criterion passes only with evidence of the external evaluator; a passing builder test is not enough.
4. A live result is a count: "n of 5" at the release, "n of 1" for the single early run of a milestone. If a criterion has several cases, write the lowest count. The rule for the release is five of five for each case (Q-26). A result on the question set is a count with its total and target, by category, for example "92 of 100, target 90" (Q-100). It names no question.
5. No failed run and no failed batch is deleted. A repeat after a provider error is listed.
6. **No evaluation content.** No case number, message, label, scenario, scripted reply or expected answer. A failure is described by criterion, observed behaviour in general words, and rule. The evaluator runs the isolation check on these files before the hand-over.
7. The raw results stay in the evaluation repository as one archive for each batch. The summary has the commit of that repository, the file name and the SHA-256 of the archive. So anyone with access can check that the raw results are the ones that the summary describes.
8. The key is never in a result.

To check a hash, the evaluator or the user runs `sha256sum <archive>` in the evaluation repository and compares it with the summary.
