# BorrowBay plan set

Status of 2026-12-27: the user approved the fixes R-01 to R-38 of `02-review.md`; the contract writes them out. The user also told us to go on plan by plan, and approved the full RAG extension on the same day (Q-91). The model is still open. No application code exists, and no live LLM call was made. The sources are in `docs/prd/`, `docs/arch/`, `docs/requirements/` and `docs/ui-ux/`. The Git tag `docs-original` holds them as they were received. The tag `baseline-v2` holds the agreed state: the starting point of the build.

The work is spec driven and test driven: the acceptance criteria and `docs/contract.md` say what is correct, the builder writes a failing test from them, and then the code. An external evaluator checks the result with its own tests and data. `../roadmap/ROADMAP.md` is the one-page overview: what is done in each milestone, what must be achieved, and the status.

## Reading order

| # | File | What it is |
|---|---|---|
| 0 | `../roadmap/ROADMAP.md`, `M0.md` to `M10.md` and `A1.md` to `A5.md` | The order of work, and for each milestone its criteria, tests, gate and proof |
| 1 | `01-context.md` | What BorrowBay does and the binding rules, in short |
| 2 | `../contract.md` | The one binding contract for the build |
| 3 | `02-review.md` | Verdict on the sources, 38 issues with their approved resolution, coverage of the PRD |
| 4 | `03-boilerplate-plan.md` | Stack, repository, interfaces, test seams, settings, base tasks, milestones |
| 5 | `04-product-data.md` | The product data: documents, starting schedule, schema, approvals, changes |
| 6 | `05-test-strategy.md` | What the builder tests, what the external evaluator covers, pass rules, gates |
| 7 | `06-verification-loop.md` | Roles, steps, branches and folders, templates, failures, release gate, resume |
| 8 | `07-rag-design.md` | The document search and the reasoned answers: design, reasons, measures, experiments |
| 9 | `briefs/M0.md` | Build brief for the first milestone |
| 10 | `../../results/STATUS.md` | The proof: state and result of each milestone |

A builder needs files 2 and 9 first, and the parts of 3 to 7 that the brief names.

## Test and evaluation data are not here

The user decided on 2026-12-27: test and evaluation data are kept in isolation, are not referred to during development, and are used by an external agent. They are in a separate repository that only the external evaluator opens. A builder, a prompt author and a reviewer never open it, search for it or ask for its content. Builders invent their own test data. `05-test-strategy.md` says what comes back from an evaluation.

## Decisions

| # | Decision | State |
|---|---|---|
| 1 | Language and framework: Python 3.13, FastAPI, SQLite, one static page without a build step | Recommended in the plan of 2026-12-27; the user approved the fixes and told us to go on plan by plan |
| 2 | Where the code lives | Decided: a local Git repository, one branch with an own folder for each milestone, a zip at each end. No agent uses the name `main`: that branch belongs to the user. GitHub follows later, when the user gives access (`06`, section 2) |
| 3 | The key for live LLM calls | The user holds a temporary OpenRouter sandbox key and gave it on 2026-12-28 as a network secret of the environment. The host `openrouter.ai` is reachable |
| 4 | The model | **Approved by the user on 2026-12-28:** `deepseek/deepseek-v4.1-flash-1214` at the provider `primeintellect` (MIT licence). Fallback: `qwen/qwen4-35b-a3b` at `primeintellect/fp8`; it needs the full evaluation before use. Known limits: the quantization is unknown, and the provider names no retention period |
| 5 | How provider errors and timeouts count in the live runs (Q-86) | **Confirmed by the user on 2026-12-28:** a provider error with no output at all is run again and reported; a timeout or an unusable reply counts as a failure (`05`, section 4) |
| 6 | A third candidate in the model trial (Q-85) | **Confirmed by the user on 2026-12-28:** it runs only if both candidates fail |
| 7 | Embedding model and reranking model | **Open.** The user decides at A3 |
| 8 | Targets of the question set (Q-100) | **Working default.** The user freezes them at A4 (`05`, section 4.1) |

M0, M1a, M2, M3 and A1 need no key and no model.

## Good to know

- Every check that depends on the LLM must pass five of five runs (Q-26), without an exception. Only the new question set has pass rates (Q-100). A good model can still fail this gate, and then the user decides.
- Confirmed by the user on 2026-12-28: a provider error with no output at all is run again and reported; a timeout or an unusable reply counts as a failure.
- A page reload starts a new chat. Bookings stay.
- An open question waits for the next message only.
- The five short document texts stay as approved. 37 new documents are written at A1.
- The work stops for the user at six points: M0 (it runs), M1b (model), M6 (reserve and cancel), A3 (search models), A4 (targets), M10 (release). At M10 the user also reads about 40 short rule answers and does one release session.
