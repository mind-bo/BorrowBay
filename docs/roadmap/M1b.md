# M1b. Model trial

Branch and folder: `m1b-model-trial`. Start: tag `m3-accepted`, because M2 and M3 were finished before the key was needed. Overview: [ROADMAP.md](ROADMAP.md).

## Goal

One model and one provider are chosen on evidence, before any story depends on them. Both prompts exist as drafts.

## What will be done

- **Task:** ENB-12. The prompt author writes `propose.md` and `compose.md` with own examples. The external evaluator runs the trial on two candidates.
- **Open points of OpenRouter:** [`03`, section 4.4](../plan/03-boilerplate-plan.md#44-openrouter-documentation-and-trial-points).
- **While this milestone waits,** M2 and M3 go on. The joining rule is in [`06`, section 2.2](../plan/06-verification-loop.md#22-rules-of-the-chain).
- **Look ahead:** the report also says which candidates offer levels of reasoning effort, because A4 needs them. It is not a pass condition.
- **Contract:** C-01 and C-02 (input and output of both calls).

## What must be achieved

No story criterion closes here.

| Also closes here | Class | What it checks |
|---|---|---|
| ENB-12 | TASK | Two prompts and the model trial |

The result of the trial is one approved model. If no candidate passes, the user decides before M4 starts.

## Builder tests to write first

Each test is written, seen failing and committed before its code ([`05`, section 2.2](../plan/05-test-strategy.md#22-test-driven-rules)). The builder invents the data.

- Provider replies and errors that the real calls showed are handled as the contract says. The stored copies hold no key.
- The input of each prompt has only the permitted fields: no member name or ID, no booking list, no earlier message.
- A prompt contains no document text, booking, member name or date.
- The approved model and provider are the defaults of the settings.

## Evaluation data used

For the external evaluator only. A builder, prompt author or reviewer does not open these sets.

| Isolated set | Covers |
|---|---|
| Model trial set | Both calls, on both candidates, five runs for each trial case |
| Prompt check | The prompts contain no evaluation wording |
| Isolation check | As in each milestone |

## Exit gate

The common gate of [`05`, section 6](../plan/05-test-strategy.md#6-gates), for the same commit: `check.py` passes on a clean clone with 0 skipped tests, reviewer PASS, evaluator PASS for this and all earlier milestones, isolation check without a finding, summary in `results/`, and the branch contains the last accepted tag.

In addition:

- The chosen model passed every trial case five of five and gave no invalid reply.
- Each trial point of OpenRouter has an answer.
- The licence and the published weights were read at the source.
- The user approved model, provider, licence and data policy.

## Proof

`results/m1b-model-trial/summary.md`, with `criteria.csv` and `builder-check.txt`. Form: [TEMPLATE.md](../../results/TEMPLATE.md). Index: [STATUS.md](../../results/STATUS.md). The folder does not exist before the first evaluation.

## Not in this milestone

- A rule or a text of the application.
- A result for the release: all live criteria run again at M10.

## User action

**Stop.** (1) Give the temporary key as a secret of the environment, with a credit limit, never in a chat. (2) Allow the host `openrouter.ai` there. (3) Read the trial report and approve one model and provider, or say no.
