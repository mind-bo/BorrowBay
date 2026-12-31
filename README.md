# BorrowBay

BorrowBay is a chat page for a small lab. A member asks about equipment rules and gets an answer with its sources from a library of lab documents, checks a slot, and reserves or cancels a booking. An LLM only proposes; nothing is saved before the member selects Confirm.

**Status:** version 1.0, released on 2026-12-31 (tag `v1.0-baseline`). The server handles every message, Confirm, Back, member change and Reset, searches the lab documents and writes the request log. The page shows the booking day and the instruments, answers a rule question from several documents with up to four sources that you can open, after it checked each statement against its sources, shows how it found the answer, says if a slot is free, lists your bookings, and reserves or cancels one booking after you select Confirm. You can refer to what you said before, it asks for a missing detail, and after an error nothing has changed and you can select Retry. You can change the demo member and reset the demo, and one command exports the request log. A default model and its instructions are in place. State and proof of each milestone: [results/STATUS.md](results/STATUS.md).

## Start on your computer

The steps are the same on Windows, macOS and Linux. Only step 3 has two forms.

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/) 0.11.32 or later. You do not have to install Python. Then close the terminal and open a new one, so that it finds `uv`.
2. If you have a zip file, unzip it. Open a terminal (on Windows: PowerShell) in the folder that has the file `pyproject.toml`. Install Python 3.13 and all packages:

   ```
   uv sync --locked
   ```

3. Make your settings file.

   Windows:

   ```
   copy .env.example .env
   ```

   macOS and Linux:

   ```
   cp .env.example .env
   ```

   Make a key at <https://openrouter.ai/settings/keys>, and give it a credit limit. Open `.env` in a text editor: `notepad .env` on Windows, `open -e .env` on macOS (the Finder hides this file), `nano .env` on Linux. Write your OpenRouter key after `BORROWBAY_LLM_API_KEY=` and save the file. Git ignores `.env`; never put the key in another file.
4. Start the application, and leave the terminal open:

   ```
   uv run borrowbay
   ```

5. Open <http://127.0.0.1:8000>. Stop the application with Ctrl+C in the terminal.

The application starts without a key too, but then each message gets the error "No reply" with Retry. After a change in `.env`, stop the application and start it again. A wrong value stops the start and is named. If the start says that the address is already in use, another program has port 8000: add the line `BORROWBAY_PORT=8001` to `.env`, start again and open <http://127.0.0.1:8001>.

### What to try

You are Maya. The demo clock says January 14, and you can book slots for January 15. Maya has two bookings: B101, the oscilloscope at 14:00, and B102, the thermal camera at 15:00.

| Send | Then |
|---|---|
| `Which accessories work with the thermal camera, and where do I collect it?` | The answer has the sources M1 and P3. Select a source to read its text |
| `How long do I wait before I open the environmental chamber after a cold run?` | The answer comes from the library, for example from the procedure SOP-06. Each source shows its section, and its version when you open it |
| `How long must the network analyzer warm up from cold, and may I bring a visitor to the lab?` | The question has two parts, so the application searches for each. The answer names the sources of both parts |
| Select `How this answer was found` below an answer | You see the searches, the passages in their order and which of them the LLM received, each statement with its sources, and the number of statements that the check removed |
| `Reserve the thermal camera tomorrow at 10.` | Check the yellow review and select Confirm. The booking has the ID B202 |
| `What have I booked?` | The list has three bookings |
| `Cancel my camera booking.` | You have two, so the page asks which one |
| `10:00` | Check the review and select Confirm. The slot is free again |
| `Reserve the thermal camera tomorrow at 10.` | After Confirm, the new booking has a new ID, B203 |
| `Is the oscilloscope free at 11?`, then `Reserve it.` | "It" is the oscilloscope at 11:00. Do not select Confirm yet |
| `Is the thermal camera free at 12?` | The open review closes because you sent a new message. Nothing was booked |
| `Is an instrument free at 9?`, then `The logic analyzer` | The page asks which instrument, then answers the same question |
| Select Leo as the demo member, then `What have I booked?` | The chat is empty, and the list has only the booking of Leo, B201 |
| Select Reset, then Reset in the dialog | The three starting bookings are active again, all others are gone, and Maya is selected |

Select Back, or send a new message, to leave a review without a change.

To see an error, disconnect from the internet and send a message. The page says that your bookings did not change. Connect again and select Retry: the same message is handled. Confirm and Back work without the LLM.

Each message, Confirm and Back has one entry in the request log, `data/request-log.jsonl`. This command writes the log as one JSON list to `request-log.json` in the folder of the project, and replaces the file of an earlier export. Use a second terminal in the same folder, or stop the application first:

```
uv run borrowbay export-log
```

If a line of the log is not complete, the command names it, and the old file stays. To repair the log, delete the line that the command names, and run the command again.

The schedule is in `data/borrowbay.db`. Reset on the page restores the starting schedule. If the file is damaged, stop the application, delete the file and start again.

The search index of the documents is in `data/library-index.db`. The application makes it at the first start, and again if the documents change or the file is damaged. You can delete it at any time while the application is stopped. A file at this place that is not an index is never replaced. If the documents break a rule, the console names the document at the start; bookings still work, but each rule question gets an error.

### The search in the documents

The search uses the words of a question (full text), its meaning (vectors) and a second model that sets the order of the results (reranking). With one search, places 7 and 8 of the eight passages for the LLM go to the best remaining results of the full text. With two or three searches, each has its own order and its own reranking, and the application takes the best passage of each in turn. The vectors and the reranking are hosted services with the key and the host of the LLM. They get the search text, the question and passages of the documents only. If one of them has no model, fails or takes more than 10 seconds, the search goes on without it, and the console names the fallback: `no_vectors` or `no_reranking`. The part "How this answer was found" says it in plain words.

| Setting | Meaning |
|---|---|
| `BORROWBAY_EMBEDDING_MODEL`, `BORROWBAY_EMBEDDING_PROVIDER` | The model of the vectors and its provider. Default: `qwen/qwen3-embedding-8b` at `primeintellect/bf16` |
| `BORROWBAY_RERANK_MODEL`, `BORROWBAY_RERANK_PROVIDER` | The reranking model and its provider. Default: `nvidia/nemotron-3.5-rerank-8b` at `deepinfra/fp16` |

The defaults apply only as a pair and only for the host `openrouter.ai`.

The vectors of the documents are in `src/borrowbay/content/library/vectors.npz`. After a change of the documents or of the embedding model, write them again:

```
uv run borrowbay build-vectors
```

The command asks the service only for texts that have no usable vector. After the answer "too many requests" (429), it waits and sends the same request again, at most three times in all. If it fails, the old file stays. `check.py` fails if a passage has no vector or a stored vector is not used. At the start, the console says how many passages have a vector and how many stored vectors are not used. Without the file, the search uses the full text.

### The steps of an answer

A rule question makes at most four calls of the LLM: `propose` finds what you want, `plan` splits the question into one to three searches, `compose` writes statements from the passages, and `verify` checks each statement against the passages that it names. The application removes a statement that the check does not support, and the answer then ends with "I couldn’t confirm the rest in the lab documents." If `plan` fails, there is one search, and the console says `no_plan`. If `verify` fails, you get an error with Retry and never the unchecked answer. The whole turn has a limit of 90 seconds.

| Setting | Meaning |
|---|---|
| `BORROWBAY_ANSWER_STEPS` | `full` (default), or `compose` for an answer without `plan` and `verify`, for a comparison only |
| `BORROWBAY_ANSWER_REASONING` | The reasoning effort of `plan`, `compose` and `verify`: `none` (default), `low`, `medium`, `high`, or `omit` to send no such field |
| `BORROWBAY_ANSWER_MAX_TOKENS` | The longest reply of each of these three calls: 256 to 16384, default 4096 |

With `BORROWBAY_ANSWER_STEPS=compose`, the other two settings do nothing: `compose` then uses `BORROWBAY_LLM_REASONING` and `BORROWBAY_LLM_MAX_TOKENS`.

## Check

The browser tests need a browser. Use one of these ways:

- **Chromium of Playwright**, on a normal computer. Install it one time, then run the check:

  ```
  uv run playwright install chromium
  uv run python scripts/check.py
  ```

- **Installed Google Chrome**, also in the cloud environment, which refuses the download:

  ```
  uv run python scripts/check.py --browser-channel chrome
  ```

The check runs format, lint, banned calls, types, imports, tests and browser tests. It stops at the first failure and names the step. `uv run pytest tests/meta` checks that a clean checkout starts and passes; add `--browser-channel chrome` here too if you use Chrome.

For a release, this command writes `release-manifest.json`: the commit, the release hash, the settings without the key, the models with their providers, and the SHA-256 of the prompts, documents, vectors and starting data. It needs a Git clone, not a zip, and stops if a file that belongs to the hash has a change without a commit:

```
uv run python scripts/release_manifest.py
```

## Documents

| You want | Read |
|---|---|
| The order of work and what each step must achieve | [docs/roadmap/ROADMAP.md](docs/roadmap/ROADMAP.md) |
| The decisions, open points and all plans | [docs/plan/README.md](docs/plan/README.md) |
| How the document search and the reasoned answers work (RAG) | [docs/plan/07-rag-design.md](docs/plan/07-rag-design.md) |
| The binding rules of the build | [docs/contract.md](docs/contract.md) |
| To build a milestone | [verify/STATE.md](verify/STATE.md), then the brief that it names |
| The sources | `docs/prd/`, `docs/arch/`, `docs/requirements/`, `docs/ui-ux/` |

## Rules

- **`main` belongs to the user.** No agent creates it, merges into it or pushes to it. Each milestone has its own branch and folder and starts from the last accepted tag. The branch `baseline` gets no commit after the tag `baseline-v2` ([rules](docs/plan/06-verification-loop.md#2-branches-folders-and-archives)).
- **Test and evaluation data are isolated.** They are in a separate repository that only the external evaluator opens. A builder, prompt author or reviewer never opens, searches or copies them. Builders invent their own test data ([test strategy](docs/plan/05-test-strategy.md)).
- **Spec first, then a failing test, then code.** A milestone is done only when its proof is in `results/`.
- **No key in this repository**, in no file and no commit. A key goes only into `.env`, which Git ignores, or into the environment.
