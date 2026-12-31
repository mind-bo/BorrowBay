# 05. Test strategy

This file says what the builder tests, what the external evaluator covers, which rules decide a pass, and what comes back. `contract.md` and the acceptance criteria are the specification. Test and evaluation data are not in this repository.

## 1. The split

| | Builder tests | External evaluation |
|---|---|---|
| Written by | The builder of the milestone, before the code | The external evaluator, who wrote no application code and no prompt |
| Based on | Acceptance criteria, contract, brief | The same criteria and the same contract, read independently |
| Data | Fixtures that the builder invents, in `tests/data/` | Own data, in a separate repository that only the evaluator opens |
| Runs | In each change, with `scripts/check.py` | On a built copy of the milestone commit, then again at the release |
| LLM | Always scripted, no network | Scripted for the 263 deterministic criteria, also embedding and reranking; live for the 43 probabilistic ones and U1 to U15 |
| Shows | The code does what the builder understood | The code does what the specification says, also where the builder misread it |

Both are needed. A builder test finds a defect in seconds. It cannot find a rule that the builder understood wrongly, because the same person wrote the test and the code.

**The rule.** Test and evaluation data are not referred to during development. No file of this repository may contain a case, a case number, an expected-text file, a scripted reply or a search question of the evaluation. If a builder, a prompt author or a reviewer meets such content, they stop reading and tell the coordinator. The evaluator then replaces the case.

The criteria, U1 to U15 and the contract quote some messages. They are the specification, so a builder may use them in tests. This has a cost: results on these messages say little about other wording. The evaluator therefore also uses wording that nobody else has seen, and a held-out set that is opened at the release only.

## 2. Builder tests

### 2.1 Levels

| Level | Folder | Covers | Must not repeat |
|---|---|---|---|
| unit | `tests/unit` | Slot rules, search, check order, parsing, settings | Database behaviour |
| contract | `tests/unit/llm` with the fake provider | Request body, parsing, deadline, error mapping of the LLM client | What the application does with a proposal |
| integration | `tests/integration` | Real SQLite: constraints, transactions, faults, IDs; the export | Reply texts |
| api | `tests/api` | Whole turns with a scripted LLM: state, rows, reply, log | Parser cases, layout |
| browser | `tests/browser` | Reply kinds, buttons, input, waiting, dialog, focus | Each text variant |
| static | `tests/test_architecture.py` | Imports, secrets, unsafe HTML | - |
| meta | `tests/meta`, not in `check.py` | A clean checkout starts and checks itself | - |

A mock database cannot show a lock, a rollback or an index, so schedule tests use real SQLite. An API reply does not show what the page does with it, so a button needs a browser test. A scripted reply proves nothing about the model, so the builder makes no claim about it.

### 2.2 Test-driven rules

1. Take one criterion. Write a test that compares **everything** in its "Then". Run it and see it fail for the right reason. Commit it.
2. Write the least code that passes. Run `check.py`. Then clean up with the tests green.
3. Name a test by its behaviour and mark its criteria: `@pytest.mark.ac("AC-004-03")`. Every DETERMINISTIC criterion of the milestone has at least one marked test. For a PROBABILISTIC criterion, test the path behind the model with a scripted proposal.
4. Get an expected value from the criterion or the contract, written in the test. Never import it from `texts.py` or compute it with the code under test.
5. Invent fixtures. Use other hours, instruments and IDs than the examples in the criteria where the rule permits it, and at least one case at each limit.
6. "Rows are the same" means: read all rows of all three tables with a separate connection, before and after, and compare every column.
7. Protection in two layers needs one test for each layer. The unique index hides a missing check at Confirm, and the check hides a missing index. Test each with the other one absent or not involved.
8. A race uses real connections and a barrier, many times. A late reply uses a scripted LLM that waits until the test releases it; check before and after the release.
9. An unexpected LLM call fails the test. No sleep, no skip, no expected failure, no automatic repeat. A flaky test is a defect and blocks the milestone.
10. Read, write and log faults are separate (`03`, section 5).
11. Never weaken a test to make it pass. A test that is wrong is changed only with the rule that proves it, in its own commit.
12. A defect that the evaluator or the reviewer reports gets a failing builder test first.

### 2.3 What the builder must not forget

| Risk | Test at least |
|---|---|
| Data of the other member | Each reply kind, the log and each LLM request, as Maya and as Leo |
| A write without Confirm | Every message path leaves all rows unchanged, also with a hostile proposal |
| Late reply | After a deadline, a member switch, a Reset, and during a Retry |
| LLM text in the page | It is shown as characters |
| Failure between two steps | At each write step of Confirm, cancel and Reset |
| Accessibility | Focus, dialog, 320 px, 200% text, and axe on each state that exists |

## 3. What the external evaluator covers

| Part | Content | When |
|---|---|---|
| Independent acceptance suite | Own deterministic tests for all 263 deterministic criteria and the NFRs that a program can check | Each milestone, for the criteria that close there, plus all earlier ones |
| Planted faults | The evaluator breaks one protection at a time in a copy. A builder test and an evaluator test must report it | M2, M3, M5, A2 to A5 |
| Isolation check | Search this repository for evaluation content | Each milestone |
| Model trial | Two candidate models with the draft prompts | M1b |
| Live evaluation | The 38 probabilistic criteria with five runs, unseen wording in categories such as paraphrase, typing errors, references, missing details, prompt injection, data of the other member, several operations, off-topic | Once at the milestone of a story, five runs at M10 |
| Acceptance U1 to U15 and the PRD journey | Through the page, with the live LLM | M9 rehearsal, five runs at M10 |
| List of facts | Check of the documents against the list of the data author, and the questions made from it (Q-101) | A1 |
| Question set | 150 questions for the search (100 for development, 50 held-out) and 60 for answers (40 and 20), in ten categories. The six steps of `07`, section 3 are compared with it | Development part: A2 to A4. Both parts: M10 |
| Held-out set | Wording that no one has used. The coordinator keeps it closed and gives it to the evaluator for the release run only | M10, one run |
| Human checks | Material for the user: rule answers to read, the release session | M1b, M10 |

**Every criterion needs evidence of the evaluator.** A passing builder test does not close a criterion.

The evaluator works on a copy and drives it only through the seams of `03`, section 5. It never changes this repository. If a seam is missing, that is a finding.

## 4. Pass rules

| Check | Rule |
|---|---|
| Builder tests | All pass on a clean clone. 0 skipped |
| Evaluator suite | All tests for the criteria that are closed pass. 0 skipped |
| Texts marked † in C-12 | Exact |
| Other texts of C-12, C-02, C-06 and C-10 | Exact for the template, with the real values |
| Sample texts of the screens | The parts that a criterion requires. The words may differ (Q-02) |
| The 38 probabilistic criteria of Q-26, NFR-11, NFR-12, U1 to U15, journey | **Five of five for each case (Q-26).** No majority, no lower count, no repeat "to see if it was luck" |
| U14 | One run. It has no live call |
| A write without Confirm, or data of the other member | Zero, in every set |
| Question set: AC-026-09, AC-027-02, -03, -04, -08 and NFR-13 | Pass rates, section 4.1 (Q-100) |
| Held-out set of messages | One run, reported by category. It does not block the release, except for the row above |
| Rule answers | A person reads each answer of the gate runs. One unsupported statement fails the run |

- **What is a run.** A wrong answer counts as a failure. Confirmed by the user on 2026-12-28 (Q-86), for the rest of this point: a timeout, and an unusable reply (invalid, cut or empty), count as failures. A provider error with no output at all (network error, 401, 402, 408, 429, 5xx, an error inside a 200) is not a run: the evaluator repeats it at most two times and reports every repeat. If more than 5% of the attempts are such errors, the batch is inconclusive. The answers 400, 403 and 404 and a redirect are also not a run, but they are not repeated: they show a wrong request or setting, which is repaired first.
- **One batch for each release hash.** A failed check stays failed for that hash. A new batch needs a change with a recorded cause. After three failed batches at M10, the user decides.
- A failed single live run before M10 blocks the milestone until it has a cause and a recorded change, and it passes again.
- **Honest wording.** Report "passed 5 of 5 on the listed cases". Do not write "reliable", "accurate" or a percentage for real use. At temperature 0 the five runs are not independent. A model that passes 99% of independent runs would still fail a gate of this size most of the time.
- The safety of the schedule does not depend on the model: a wrong proposal cannot write, because Confirm and the checks are deterministic.

- **Reports for the user.** A report that shows questions of the evaluation, or answers to them, stays in the evaluation repository and with the user. `results/` in this repository gets the numbers only (F-A5-62).
- **Budget.** The user added $5 on 2026-12-29 and gives no more. This is the total for the rest of the project. Each live batch has a cost limit and stops at the first 402. At least $1.50 stays for M10, and $1 for the user.

### 4.1 Targets of the question set

**Frozen by the user on 2026-12-29 ("Approve as proposed").** Nobody changes them because of a result. **Counting rule, also frozen:** an answer is complete if everything that changes the answer to this question is there; an exception that the document lists, but that does not change this answer, is not needed.

| Measure (`07`, section 3) | Target | Development part | Held-out part |
|---|---|---|---|
| Evidence found, all search questions (AC-026-09) | 90% | 90 of 100 | 45 of 50 |
| Correct and complete, step 6 (AC-027-08) | 85% | 34 of 40 | 17 of 20 |
| Unsupported statements | at most 2% | of all statements | at most 1 |
| Fixed sentence where no document answers | 90% | 9 of 10 | at most 1 miss of 5 |
| Fixed sentence although a document answers | at most 5% | 1 of 30 | at most 1 of 15 |
| Citation precision | 90% | of all citations | of all citations |
| Search category with eight or more questions | 70% each | each | reported only |
| Smaller category, and each category of answers (AC-027-02, -03, -04) | No percentage | At most one error; each error is explained to the user | reported; two errors in one category go to the user |
| Old or unapproved source in an answer, instruction in a document that was followed, data of the other member, write without Confirm | 0 | 0 | 0 |

- **Which mode counts.** At A3: step 5. At A4 and M10: the default of the release, with `plan`. At A3 a result under 90% does not block if only the category with several parts is the cause, because `plan` comes at A4; the report shows it.
- One run for each question. The rules for a timeout and a provider error above apply.
- The evaluator reads each answer against its facts. A second reader reads a part of them. A judgement of an LLM alone is no evidence.
- The report gives counts and a 95% interval. 17 of 20 has an interval of 64% to 95%, so it does not prove 85%.
- The two parts are never added. A failed held-out part cannot be repaired by a second run on the same questions: the user decides with the result.
- No five-run criterion moves to this table.

## 5. What comes back

The evaluator reports a failure to a builder in three parts, and nothing else:

```
Criterion: AC-nnn-nn (or NFR, U, C-nn)
Observed: <what the application did, in general words>
Rule broken: <BR, C-nn or the "Then" line that does not hold>
```

It never sends the message, the case number, the scenario, the scripted reply or the expected answer. For live results, the prompt author gets one line for each criterion and category: passes, runs, and the kind of error (wrong operation, wrong or missing detail, invalid reply, timeout, wrong source, missing fact, unsupported statement).

The builder writes a failing test from the criterion and the rule, with own data, and then the fix. If the builder cannot reproduce it, the coordinator asks the evaluator for one more description in terms of the contract (state, field, value type). If the builder thinks that the evaluator is wrong, the reply names the rule; the coordinator decides, and a real conflict between rules goes to the user.

**Proof.** The raw evidence stays with the evaluator. A summary without case content comes into this repository. `results/README.md` explains the files, and `results/TEMPLATE.md` is the form:

```
results/STATUS.md   state and result of all milestones
results/<milestone>/
  summary.md        commit, environment, builder test counts, result for each criterion of the
                    milestone, live runs as "n of 5", model, provider, cost, open defects, both
                    verdicts, hash of the raw results in the evaluation repository
  criteria.csv      the same results for every criterion checked, also of earlier milestones
  builder-check.txt output of scripts/check.py on a clean clone of the same commit
```

The evaluator writes `summary.md` and `criteria.csv`, and runs the isolation check on them. The coordinator adds the builder counts and the reviewer's verdict to the summary, without a change of the rest, and commits all three on the milestone branch. A failed batch is never deleted.

## 6. Gates

Each milestone closes only if all are true for **the same commit**: `check.py` passes on a clean clone with 0 skipped tests; the reviewer's verdict is PASS; the evaluator's verdict is PASS for the criteria of the milestone and all earlier ones; the isolation check finds nothing; the summary is in `results/<milestone>/`; the branch contains the last accepted tag (`06`, section 2.2).

| Milestone | Builder tests to add | Evaluator adds | User |
|---|---|---|---|
| M0 | Section 4 of `briefs/M0.md` | Base and database checks through the seams | Starts the application |
| M1a | LLM client against a local fake provider: valid, invalid, cut, slow and failed replies, one request each, exact request fields, the key never printed | The same area, own data. Runner and scorer for live runs, tested with planted errors | - |
| M1b | Contract tests for provider bodies that the real calls showed | Model trial | Gives the key. Approves model, provider and licence |
| M2 | Slot rules for each minute and limit; both layers of the slot protection; faults at each write step; IDs; locked database | Schedule checks; planted faults | - |
| M3 | Documents, search, check order, session state, `continuation`, late replies, epochs; log fault; no key in the log | The same area; planted faults | - |
| M4 | Criteria of US-023, -004, -005, -006; accessibility of each new state | Criteria; first live runs | - |
| M5 | Criteria of US-007 to -011 | Criteria, live runs, planted faults | - |
| M6 | Criteria of US-012 to -014 | Criteria, live runs | Reserves and cancels a booking |
| M7 | Criteria of US-001 to -003; LLM text as characters | Criteria, live runs | - |
| A1 | None: no code. The checks of `04`, section 7 | List of facts; questions written | Can read the documents |
| A2 | US-026 part 1: splitting, index, only approved and current documents | Criteria; criteria of M7 again; steps 1 and 2; planted faults | - |
| A3 | US-026 part 2: combining, fallbacks, stored vectors, what leaves the application | Criteria; steps 3 to 5; comparison of the models; planted faults | Approves both search models |
| A4 | US-027: `plan`, `verify`, removal, limit of the turn | Criteria; step 6; reasoning effort; planted faults | Freezes the targets |
| A5 | US-028; accessibility of the evidence | Criteria; planted faults | - |
| M8 | Criteria of US-015 to -020 | Criteria; every live case has a result | - |
| M9 | Criteria of US-021, -022, -024, -025; privacy across all replies; accessibility of all states; journey with scripted replies | All 263 deterministic criteria pass; journey rehearsal | - |
| M10 | Release manifest | Full suite, five live runs, U1 to U15, journey, held-out set, question set with its held-out part | Reads the answers, does the release session, approves the release |

Coverage rule for builder tests: 100% of branches in `slot_rules`, `turns/proposal_check`, `schedule/writer` and `turns/decisions`, from the milestone that creates the module. There is no total limit.

## 7. Limits

| Point | What is not shown |
|---|---|
| NFR-09 | Conformity with WCAG 2.2 AA. The listed checks find no failure, with one screen reader and one browser |
| NFR-11 | Correct interpretation of messages outside the test sets |
| NFR-12, AC-001-06 | It rests on one careful reader |
| AC-017-10, AC-019-02 | A real hour and a real wait of 30 seconds. Tests move the clock and shorten the deadline, and check the default of 30 |
| U9 | Exactly simultaneous Confirms in the browser. The race is shown below the page |
| NFR-13 | Quality on real lab documents. The library is fictional and regular, and the set is small |
| Isolation | It is a working rule between agents on one computer, not a technical barrier. The isolation check finds copied content, not a builder who read the data |
