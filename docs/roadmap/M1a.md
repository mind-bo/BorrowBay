# M1a. LLM client

Branch and folder: `m1a-llm-client`. Start: tag `m0-accepted`. Overview: [ROADMAP.md](ROADMAP.md).

## Goal

The application can make its first two LLM calls, `propose` and `compose`, safely: one request, a hard limit of 30 seconds, strict checks of the reply, and one clear result for each kind of failure. No key is needed.

## What will be done

- **Tasks:** ENB-05 and the next part of ENB-02. At the same time the external evaluator builds the live runner (ENB-10).
- **Code:** `llm/openrouter.py` and the complete `llm/schema.py`; a fake provider on the own computer for the tests.
- **Contract:** C-01 (output, check step 1), C-02 (valid and invalid replies), C-06 (kinds of failure), C-09 (LLM timeout).

## What must be achieved

No story criterion closes here.

| Also closes here | Class | What it checks |
|---|---|---|
| ENB-05 | TASK | LLM client: one POST, deadline, error mapping, strict parsing |
| ENB-02, next part | TASK | The key appears in no console output and no error output. The request log follows at M3, the export at M9 |
| ENB-10, first part | TASK | Live runner and scorer. Work of the external evaluator, in the evaluation repository |

## Builder tests to write first

Each test is written, seen failing and committed before its code ([`05`, section 2.2](../plan/05-test-strategy.md#22-test-driven-rules)). The builder invents the data.

- The request has exactly the agreed fields: model, pinned provider without fallback, temperature 0, schema, token limit, data policy.
- Each good reply of both calls becomes the right typed value; unknown keys are ignored.
- Each kind of invalid reply gives the invalid result: no JSON, a missing key, an operation that is not in the list, impossible values, an empty or cut text, a source that was not sent.
- Each status of a failed call, and an error inside a normal reply, gives "unavailable".
- A reply that comes slowly ends at the deadline, also if bytes still arrive.
- One message makes exactly one request: no automatic retry.
- The key is in no output, no error text and no exception.

## Evaluation data used

For the external evaluator only. A builder, prompt author or reviewer does not open these sets.

| Isolated set | Covers |
|---|---|
| Independent acceptance suite, M1a part | The same client behaviour, with own replies and an own fake provider |
| Runner checks | The live runner and its scorer find planted errors |

## Exit gate

The common gate of [`05`, section 6](../plan/05-test-strategy.md#6-gates), for the same commit: `check.py` passes on a clean clone with 0 skipped tests, reviewer PASS, evaluator PASS for this and all earlier milestones, isolation check without a finding, summary in `results/`, and the branch contains the last accepted tag.

In addition:

- The key appears in no console output, error text or exception, also after a failure.
- The evaluator has shown that its runner and scorer report planted errors.

## Proof

`results/m1a-llm-client/summary.md`, with `criteria.csv` and `builder-check.txt`. Form: [TEMPLATE.md](../../results/TEMPLATE.md). Index: [STATUS.md](../../results/STATUS.md). The folder does not exist before the first evaluation.

## Not in this milestone

- A live call.
- Prompts.
- Any new behaviour of the page.

## User action

None. Please prepare the temporary OpenRouter key with a credit limit for M1b.
