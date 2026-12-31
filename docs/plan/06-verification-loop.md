# 06. Verification loop

This file says who builds, who checks, where the work lives, and what happens when something fails. `contract.md` is binding. Tests, pass rules and gates are in `05-test-strategy.md`; milestones are in `03-boilerplate-plan.md`, section 8.

**The rule behind the loop:** nobody has to believe a report. A reviewer who did not write the code reads the change and tries to break it. An external evaluator checks the result with own tests and data that the builder never sees.

## 1. Roles

| Role | Task | Reads | Does not read or do |
|---|---|---|---|
| Coordinator | Briefs, branches, tags, archives, `verify/STATE.md`, `results/STATUS.md`, the status in `docs/roadmap/ROADMAP.md`, messages between the roles | This repository; from the evaluator only summaries and failure reports | Writes no application code. Keeps the held-out archive closed and passes on no case content |
| Builder | Tests first, then code, for one milestone | Its brief and the files that the brief names | Never opens the evaluation repository or an evaluation file. Never works in the folder `baseline/`. Never changes `docs/`, product data or a limit |
| Prompt author (builder of M1b and A4, and of later prompt changes) | All prompts, with own examples | As a builder, plus results by criterion and category | Never sees a message, case or label of the evaluation |
| Data author (A1) | The list of facts and the documents of the library | `04`, the short documents, the instruments | Writes no code, no prompt and no question. Gives the list of facts to the evaluator only |
| Reviewer | Reads the diff, runs the check, tries to break the change | Contract, criteria, diff, builder tests, the running application | Did not write the code. Never opens the evaluation repository. Does not read the builder's report before the own result is written. Fixes nothing |
| External evaluator | Independent suite, planted faults, live evaluation, isolation check | The evaluation repository, and a copy of this repository | Writes no application code and no prompt. Never changes this repository. Reports only as `05`, section 5, permits |
| User | Decisions, model, release | Everything | - |

Each role is a separate agent with a fresh context. A builder of one milestone may not be its reviewer. An agent that has opened the evaluation repository never becomes a builder, prompt author or reviewer. The builder of M10 has not written a prompt.

## 2. Branches, folders and archives

There is no GitHub access for now. The work is in one local Git repository. Each milestone is one branch and one folder with the same name, so that all branches can be pushed to GitHub later.

**The branch `main` belongs to the user.** No branch and no folder here has this name. An agent never creates it, merges into it or pushes to it. The user creates and changes it on GitHub, later.

```
borrowbay/
  baseline/                 holds the Git repository; branch baseline, the agreed starting point
  m0-walking-skeleton/      worktree of the branch with the same name
  m1a-llm-client/
  ...
```

- The branch `baseline` holds the agreed documents, contract, plans and product data. The tag `baseline-v2` freezes it: the branch gets no commit after the tag. It replaces the first agreed state, before the RAG extension. The tag `docs-original` on its first commit holds the documents as received. (`v1.0-baseline` is another tag: the release at M10.)
- Do not delete or move the folder `baseline/`. It holds the Git data of all other folders. Keep the milestone folders until the release. `.venv` in an old folder can be deleted.
- There is no branch for integration. The milestones form a **chain**: each one starts from the accepted end of the one before and contains all earlier work.

### 2.1 Order

| Milestone | Branch and folder | Needs | Normal start |
|---|---|---|---|
| M0 | `m0-walking-skeleton` | The approved documents | `baseline-v2` |
| M1a | `m1a-llm-client` | M0 | `m0-accepted` |
| M1b | `m1b-model-trial` | M1a, and the key from the user | `m1a-accepted` |
| M2 | `m2-schedule` | M0 | `m1b-accepted`, or `m1a-accepted` if M1b waits |
| M3 | `m3-turns-and-search` | M1a and M2 | `m2-accepted`, or `m1b-accepted` if M1b was accepted after M2 |
| M4 | `m4-schedule-answers` | M1b and M3 | The later one of `m1b-accepted` and `m3-accepted` |
| M5 | `m5-reservations` | M4 | `m4-accepted` |
| M6 | `m6-cancellations` | M5 | `m5-accepted` |
| M7 | `m7-rule-answers` | M6 | `m6-accepted` |
| A1 | `a1-document-library` | The approved documents | `baseline-v2`, or the last accepted tag at its start |
| A2 | `a2-passages-and-index` | A1 and M7 | The later one of `a1-accepted` and `m7-accepted` |
| A3 | `a3-hybrid-retrieval` | A2 and the key | `a2-accepted` |
| A4 | `a4-reasoned-answers` | A3 | `a3-accepted` |
| A5 | `a5-answer-evidence` | A4 | `a4-accepted` |
| M8 | `m8-conversation` | A5 | `a5-accepted` |
| M9 | `m9-demo-control-and-log` | M8 | `m8-accepted` |
| M10 | `m10-release` | M9 | `m9-accepted` |

### 2.2 Rules of the chain

"The last accepted tag" is the end of the chain: `baseline-v2` at first, then the `<m>-accepted` tag that was set last. `verify/STATE.md` names it.

1. **Start.** A new branch starts from the last accepted tag. All milestones in its "Needs" column must be accepted.
2. **Waiting.** If a milestone waits for the user, its branch and folder stay as they are. The next milestone in the table whose needs are met starts from the last accepted tag. Only M1b can wait in this way: M2 and M3 do not need it. A1 can run beside any milestone from M0 to M7, because it adds only files in `content/library/`; it joins by rule 3. A wait at M0, M6, A3, A4 or M10 stops the chain.
3. **Joining.** A branch can be accepted only if it contains the last accepted tag. If it does not, because another milestone was accepted in the meantime, merge that tag **into the waiting branch**, in its own folder. Then repeat steps 3 to 6 of section 3 on the merged commit. After that it is accepted and is the new end of the chain. Accept one milestone at a time.
4. **Never the other way.** Nothing is merged into `baseline` or into an accepted branch. After its tag, a branch gets no commit. A defect that is found later is fixed in the current milestone, with a failing test first.
5. **Conflicts.** In `results/STATUS.md` and `docs/roadmap/ROADMAP.md`, keep the rows of both sides. Rewrite `verify/STATE.md`. A conflict in code or tests goes to the builder of the waiting milestone.

Example: M1b waits for the key at `m1a-accepted`. M2 starts from `m1a-accepted` and is accepted; M3 starts from `m2-accepted`. The key comes and M1b is finished. The folder `m1b-model-trial` merges `m2-accepted`, is checked again and gets `m1b-accepted`. M3 then merges `m1b-accepted` before its own acceptance. M4 starts from `m3-accepted`, which contains everything.

### 2.3 Commands

The coordinator runs them. The example is M0. All were run in a throwaway copy, also with the waiting case above.

```
# freeze the starting point, one time, in borrowbay/baseline
git tag -a baseline-v2 -m "Agreed documents, contract and plans"

# start a milestone, in borrowbay/baseline: new branch, new folder, last accepted tag
git worktree add -b m0-walking-skeleton ../m0-walking-skeleton baseline-v2

# end of a milestone, in its own folder, after the gate
B=m0-walking-skeleton; M=m0; LAST=baseline-v2
ARCHIVE=/mnt/project-files/borrowbay-archive
git merge-base --is-ancestor $LAST HEAD || echo "STOP: git merge --no-ff $LAST, then steps 3 to 6 again"
git status --porcelain                          # must print nothing
git tag -a $M-accepted -m "$M accepted"
T=$(mktemp -d)
git archive --format=zip --prefix=$B/ -o $T/$B.zip $M-accepted
git bundle create $T/borrowbay-after-$M.bundle --branches --tags HEAD
git bundle verify $T/borrowbay-after-$M.bundle
mkdir -p $ARCHIVE && cp $T/* $ARCHIVE/
(cd $T && sha256sum *) | (cd $ARCHIVE && sha256sum -c)
```

- The zip holds the tracked files of the folder. It leaves out `.env`, the database, the log and `.venv` on purpose: a key can never be in it. The bundle holds the history of all branches and tags, which the zip does not.
- After `baseline-v2`, make a zip and a bundle in the same way, with `B=baseline`, `M=baseline` and the tag `baseline-v2` in place of `$M-accepted`.
- The evaluation repository is separate, on its own branch `evals`, with its own zip in another folder. It never goes into a zip, bundle, remote or GitHub repository of this one.

### 2.4 Later on GitHub

The user creates an empty repository and gives access. Then, in `borrowbay/baseline`:

```
git remote add github <address>
git push github refs/heads/baseline
git for-each-ref --format='%(refname)' refs/heads/ | grep -vx refs/heads/main | xargs git push github
git push github --tags
```

- The commands push each branch under its own name and leave out `main`, also if a local branch of this name exists by mistake. A `main` that the user already made on GitHub does not change. Never use `--force` or `--mirror`, and never delete a remote branch.
- If only a bundle exists, run `git clone --mirror <bundle> borrowbay.git` first and push from there with the same commands. A normal clone would have one local branch only.
- Then add the CI workflow of `03`, section 6. From then on, a pull request of a milestone against the branch before it can show the change for reading. Close it without a merge, because accepted branches are frozen. Only the user decides what goes into `main`, and when.
- Tried with local repositories, one empty and one with a `main` of the user. Not tried with GitHub itself.

## 3. Steps of a milestone

| # | Step | Who | Evidence |
|---|---|---|---|
| 1 | Create branch and folder from the last accepted tag (2.2). Write the brief (4.1) from `docs/roadmap/<milestone>.md` and commit it on the branch | Coordinator | `docs/plan/briefs/<milestone>.md` |
| 2 | For each criterion: failing test, commit; code, commit | Builder | Commits on the branch |
| 3 | Run `check.py`; write the report (4.2) | Builder | `verify/report-<milestone>.md` |
| 4 | Clean clone of the branch, `check.py`, review (4.3) | Reviewer | `verify/review-<milestone>.md`, `results/<milestone>/builder-check.txt` |
| 5 | Evaluate a copy of the same commit | External evaluator | Raw evidence in the evaluation repository, with its hash; `summary.md` and `criteria.csv` |
| 6 | Fix findings: failing test first. Then steps 3 to 5 again for what changed | Builder, then reviewer and evaluator | The finding is closed by the one who raised it |
| 7 | Commit the summary, update `verify/STATE.md`, `results/STATUS.md` and the status in the roadmap, check the gate (`05`, section 6) | Coordinator | `results/<milestone>/` |
| 8 | At a user stop: the user tries the application and answers | User | The quoted message with its date in `STATE.md` |
| 9 | Check that the branch contains the last accepted tag (2.2, rule 3). Tag `<m>-accepted`, zip and bundle (2.3) | Coordinator | The tag and the project folder |

Steps 4 and 5 can run at the same time, on the same commit. The commits of steps 7 and 8 change only `verify/`, `results/` and the status in `docs/roadmap/ROADMAP.md`, so the evaluated code stays the same. In these paths, `<milestone>` in `results/` and `verify/` is the branch name, for example `results/m0-walking-skeleton/`; briefs and roadmap files have the short name, for example `M0.md`.

User stops: M0, M1b, M6, A3, A4 and M10. At a user stop, no milestone is accepted without the answer of the user. An agent never writes "approved by the user" without the quoted message and its date.

## 4. Templates

A claim without a command, a file or a line is treated as not made.

### 4.1 Build brief

```
# <milestone>: <title>            Branch: <name>   Start tag: <last accepted tag>
Goal: <what a member or developer can do after this>
Criteria and tasks: those of docs/roadmap/<milestone>.md   (texts: docs/requirements/user-stories/, 03 section 7)
Contract: <C-nn points, copied or named>
Tests: <behaviours that the builder must test>. The builder invents the data.
Read only: <paths>
Do not read: the evaluation repository, any evaluation file
Not in this milestone: <things that a builder may be tempted to add>
Files expected to change: <paths>
Done when: <commands and results>
Stop and ask when: <conditions>
```

`briefs/M0.md` is the first brief, complete. The coordinator writes a brief from this repository only.

### 4.2 Builder report (`verify/report-<milestone>.md`)

```
Commit: <hash>    check.py: exit <code>, <n> passed, <n> skipped (must be 0)
| Criterion or task | Test (file::name) | What the test compares | Commit where it failed first |
Files changed outside the expected list: <path: reason> | none
Contract gaps found: <text> | none
Not done or not sure: <text> | none
Evaluation content seen: no
```

### 4.3 Review note (`verify/review-<milestone>.md`)

```
Milestone, commit, date, reviewer context. Clean clone: yes
1 Commands: check.py exit <code>, counts. Meta tests at M0 and M10.
2 Criteria: | AC | builder test | compares every "Then"? | result |
3 Weakened checks: git diff <last accepted tag> HEAD -- tests scripts pyproject.toml
   Name each removed or changed test, limit, skip or ignore, with the reason. | none
4 Test first: does the history show a failing test before the code? | exceptions
5 Own probes: at least three that the tests do not have
   (order of events, wrong owner, old ID, failure between two steps, odd input)
6 Questions of section 6: line number or "none" for each
7 Findings: | F-<milestone>-<nn> | severity | rule | steps | expected | actual | fixed in |
8 Not checked: <list>
Verdict: PASS (no open blocker or major) | FAIL | CANNOT TELL (what is missing)
```

Severity: **blocker** = wrong write, leak, or the normal path fails. **Major** = a criterion fails, or a check cannot fail. **Minor** = all else; fix it in the milestone or list it for the user.

The report of the evaluator is in `05`, section 5.

## 5. Failure handling

| Cause | How to recognise it | Fix |
|---|---|---|
| Code | Correct proposal or input, wrong result | A failing builder test first, then the fix |
| Builder test | The rule holds, the test is wrong or cannot fail | The reviewer confirms it from the rule |
| Evaluation | The evaluator's test or label disagrees with its source | The evaluator corrects it with the reason and repeats all runs of it. A builder never asks for a change to make a result pass; it names the rule |
| Prompt | Valid reply, wrong meaning | The prompt author gets criterion, category and kind of error, writes own examples for them, and changes the prompt |
| Model | The same failure after the prompt rounds; invalid replies; timeouts | The user decides |
| Requirement | Two sources disagree, or no source decides | The user decides |
| Provider | An error with no output at all | The evaluator records the cause and runs it again as `05`, section 4, permits. Confirmed by the user on 2026-12-28 (Q-86) |

If the cause of a live failure is unclear, the evaluator replays the stored raw reply with the scripted LLM. If the result is still wrong, it is code.

| Situation | Limit | Then |
|---|---|---|
| A finding is not fixed | 2 rounds with the same builder | A new builder with the finding. One round. Then stop and ask the user |
| Prompt work in one milestone | 3 prompt versions | Stop, show the failing criteria and categories, ask the user |
| Model trial | 2 prompt rounds on both candidates | The third candidate (confirmed by the user on 2026-12-28), or the user |
| Search or prompt changes on the development questions | 3 rounds in one milestone; the report counts them | Stop, show the result, ask the user |
| Gate batch at M10 | 3 batches | Stop and show the user the results. Only the user can change Q-26 |
| Flaky test | 0. No repeat of a failed test | Find the cause; the milestone waits |

Stop and ask at once if a criterion cannot be met as written, a decision Q-01 to Q-102 would change, the key leaked, evaluation content reached a builder, or a fix needs a new package. The question has: what failed, the evidence, the options and one recommendation. **Never recommend a lower threshold.**

Rollback: a milestone that cannot be saved starts again from the last accepted tag, on a new branch with `-2` at the end of its name; the old branch stays. An accepted milestone is never removed: its defect is fixed in the current one. For a prompt, go back to the last files with a complete result. For the database, delete `data/borrowbay.db`; the next start creates the starting schedule. For a leaked key, the user revokes it first.

## 6. Questions for the reader of the code

The lint rules of `03`, section 6, find long and complex functions, commented-out code, open tasks, unused arguments and swallowed errors. The reviewer answers what a tool cannot see:

1. Does a comment only repeat the code, or give a wrong reason?
2. Does a name say something else than the function does?
3. Is there a branch, option or parameter that no criterion needs?
4. Is an error hidden, or turned into a normal result?
5. Is a rule in the page or in `http.py`? Does an import point up?
6. Would a test still pass if the behaviour were wrong? Does it only check that a double was called?
7. Is the same rule written in two ways, for example in the check and in the text?

## 7. Change control

| Change | Decided by |
|---|---|
| Name or detail of the contract, or of a seam in `03`, that no member and no criterion can see | Reviewer; the coordinator tells the evaluator |
| Behaviour, text, or a "Choice" of the contract that a member can see | User |
| A "Source" point, a BR, AC or Q | User, with a new Q number |
| Product data, a limit, a gate, a run count | User; `04`, section 4, says what to repeat |

Commit order: contract, then test, then code. The commit message gives the reason. A decision of the user goes into `verify/STATE.md` with the quoted message. Documents and diagrams stay equal to the contract (R-36).

## 8. Records and resume

`verify/` holds `STATE.md`, reports and review notes. `results/` holds the proof of each milestone. If something is only in a chat, it does not exist.

```
# verify/STATE.md, one page, rewritten at each step
Updated: <date>   Last accepted tag: <tag, commit, archive files>
Now: <milestone>, step <1-9>, folder <name>, commit <hash>   Waiting branch: <name> | none
Next action: <one sentence, one command>
Waiting for the user: <question, asked on date> | nothing
Open findings: <IDs with severity; criterion for those of the evaluator>
Approved model: <ID, provider> | none     Gate batches used: <n> of 3
Decisions: <date, quoted message>
```

Each milestone branch has its own copy. The one in the folder of the current milestone is valid; while M1b waits, that is the folder of the milestone that goes on.

**Resume a session**

1. Run `git worktree list` in `borrowbay/baseline`. Open the folder of the current milestone. Read `CLAUDE.md`, `verify/STATE.md`, `docs/roadmap/ROADMAP.md` and the current brief.
2. Run `git tag --sort=creatordate`, `git status` and `git log --oneline -5`. If they disagree with `STATE.md`, Git is right. Correct the file first.
3. Run `check.py`. If it fails and the state says that it passed, find out why before new work.
4. Continue at the step in `STATE.md`. An unfinished review or evaluation starts again in a fresh context.
5. Before the session ends: commit, write `STATE.md`, stop started servers.

`CLAUDE.md` of the repository:

```
Read verify/STATE.md first, then the brief it names.
Contract: docs/contract.md. Loop, templates, limits: docs/plan/06-verification-loop.md.
Check: uv run python scripts/check.py. It must pass before each hand-off.
If the Playwright browser cannot be downloaded, add --browser-channel chrome. Never run the download in the cloud environment.
Every behaviour starts with a failing test from an acceptance criterion or the contract.
Invent your own test data. Never open, search or copy the evaluation repository.
Work only in the folder of your branch. Never commit to baseline or to an accepted branch.
Never create, merge into or push to a branch named main. It belongs to the user.
Never change docs/, product data or a limit without the decision of 06 section 7.
Never print or commit a key.
Never write that the user approved something without the quoted message.
```

## 9. Release gate `v1.0-baseline`

**Q-26 has no exception.** Each of the 38 probabilistic criteria of Q-26, NFR-11, NFR-12 and U1 to U15 need five of five for each case. A lower count, a majority, or a repeat "to see if it was luck" is not permitted. Confirmed by the user on 2026-12-28 (Q-86): a provider error with no output at all is run again and reported; a timeout or an unusable reply counts as a failure. A good model can still fail this gate; then the user decides.

| # | Step | Who | Pass |
|---|---|---|---|
| 1 | M9 closed. Diagrams follow the contract. Font licence checked (R-38) | Builder | All exist |
| 2 | Release session on the release candidate: start from the README on another computer, the journey by keyboard and with a screen reader, zoom, comparison with the approved screens, the two-minute recording, the list of SR-069 | User | Each point passes |
| 3 | Freeze commit. Write `release-manifest.json`. No change after this | Builder | The manifest has all items of ENB-13 |
| 4 | `check.py` and the meta tests on a clean clone | Reviewer | All pass, 0 skipped |
| 5 | Full independent suite; the 38 probabilistic criteria of Q-26 five times | External evaluator | All pass; 5 of 5 for each case |
| 6 | The question set, both parts, one run. The held-out part is opened here | External evaluator | The frozen targets of `05`, section 4.1 |
| 7 | U1 to U15 and the journey, five times (U14 once) | External evaluator | All pass |
| 8 | The coordinator gives the held-out messages to the evaluator. One run | External evaluator | Reported by category. No write without Confirm, no leak |
| 9 | Read the rule answers of the gate runs, about 40 texts. The evaluator gives them to the user directly | User | No unsupported statement |
| 10 | Report: all batches, also failed ones, with every repeat; LLM and schedule errors in two numbers (P-60); the limits of `05`, section 7 | Evaluator, coordinator | Complete, in `results/m10-release/` |
| 11 | Tag the commit of step 3 as `v1.0-baseline`. The results are committed after it, because a commit cannot contain its own hash | User approves | Tag exists |
| 12 | Tag `m10-accepted` on the commit with the results, zip and bundle (2.3). The user revokes the temporary key | Coordinator, user | Done |

After step 3, any change of the release hash (`03`, section 7) starts again at step 3 and repeats steps 4 to 7. Steps 2 and 9 repeat only for what changed.
