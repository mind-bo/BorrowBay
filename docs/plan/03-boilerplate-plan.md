# 03. Boilerplate and build plan

This plan gives the project base, the interfaces, the configuration, the task list and the milestones. `contract.md` is binding; "C-nn" is one of its entries. "R-nn" is an issue in `02-review.md`. Tests, pass rules and gates are in `05-test-strategy.md`; branches and folders are in `06-verification-loop.md`, section 2. `../roadmap/` has one file for each milestone, with all its criteria.

Labels: **FACT** is cited or was run. **DOC** comes from OpenRouter documentation or pages read through a web tool (stored copies from 2026-11-05 to 2026-12-27). **TRIAL** must be checked with the real key. Everything else is a proposal.

## 0. Summary

1. The base is one Python process: FastAPI, `sqlite3`, one static page without a build step.
2. The write functions are in one module, `schedule/writer.py`. An import contract stops every LLM-facing module from reaching it. Those modules also get a read-only database connection, so a hidden call fails too.
3. Test doubles are in `tests/`. No setting, flag or route of the application switches them on. Section 5 fixes the seams that builder tests and the external evaluator use.
4. M0, M1a, M2 and M3 need no key and no model. M1b, the model trial, needs the key. M4 needs M1b and M3.

## 1. Stack

This stack was recommended in the plan of 2026-12-27; the user approved the fixes and told us to go on plan by plan (decision 1 in `README.md`). Versions were read from PyPI, npm and GitHub on 2026-12-27.

### 1.1 Runtime

| Package | Version | Reason |
|---|---|---|
| Python | 3.13 (`.python-version`), `requires-python = ">=3.12"` | Tested here on 3.12 and 3.13. `sqlite3` autocommit mode needs 3.12. Later versions were not tested |
| fastapi | 0.168.5 | Typed HTTP input and output, decision 1 of the review |
| uvicorn | 0.58.0 | Runs the application, through a `borrowbay` script entry. One worker only, because sessions are in memory |
| pydantic | 2.14.4 | Parses the HTTP bodies and the LLM replies |
| pydantic-settings | 2.16.4 | Reads settings from the environment and `.env`, with `SecretStr` |
| httpx2 | 2.18.2 | The one HTTP client, for the LLM and for API tests. Starlette 1.11 says that `httpx` is deprecated for its test client and asks for `httpx2` (seen here as a warning) |
| numpy | from A3, version chosen then (2.5.5 was installed here) | Exact comparison of the stored vectors (C-13) |

### 1.2 Development

| Package | Version | Reason |
|---|---|---|
| uv | 0.11.32 or later (0.14.0 is current) | Lock file and one install command. Only 0.11.32 was run here |
| ruff | 0.17.8 | Formatter and linter in one tool |
| mypy | 2.5.0 | Strict type checks |
| import-linter | 2.18 | Import rules between layers |
| pytest | 9.2.0 | Test runner |
| pytest-cov | 7.1.0 | Coverage |
| playwright, pytest-playwright | 1.66.1, 0.10.0 | Browser tests in Python |
| axe-playwright-python | 0.1.10 | Accessibility checks. It contains axe-core 4.14.1 |

All direct versions are exact in `pyproject.toml`. `uv.lock` fixes the indirect ones.

### 1.3 Left out on purpose

| Left out | Reason |
|---|---|
| OpenAI or OpenRouter SDK | The application needs one POST. An SDK adds automatic retries that BR-32 excludes (R-12) |
| ORM, migrations | Three tables and one release. The DDL of DEC §2 is the schema |
| React, TypeScript, bundler | One page with approved CSS |
| Agent framework, vector database, queue, Docker, login | Not in the sources, or not needed at this size (`07`, section 2) |
| Property-test library, mutation tool, task runner, pre-commit | `scripts/check.py`, the named tests and the reviewer are enough |

An addition to this stack needs a requirement ID.

## 2. Repository

### 2.1 Tree

```
<branch>/                   baseline, or one milestone; each folder has the same tree
  pyproject.toml            dependencies and the settings of all tools
  uv.lock  .python-version
  README.md                 install, run, check, export, key setup
  CLAUDE.md                 rules for an agent session (06, section 8)
  .env.example              every setting, no secret value
  .gitignore                .env, data/, request-log.json, .venv, test output
  scripts/
    check.py                the one-command check
    release_manifest.py     writes release-manifest.json (M10)
  data/                     created at run time: borrowbay.db, request-log.jsonl
  docs/
    contract.md             the binding contract
    plan/                   these plans, briefs/
    roadmap/                ROADMAP.md and one file for each milestone
    prd/ arch/ requirements/ ui-ux/     the approved sources with the approved fixes
  verify/                   STATE.md, one report and one review note for each milestone
  src/borrowbay/
    __main__.py             commands: serve (default), export-log (M9), build-vectors (A3)
    app.py                  builds all objects from Settings; the only place that does so
    settings.py             settings, defaults, validation
    http.py                 seven routes, static files, security headers; no rules
    domain.py               IDs, instruments, slots, bookings, passages
    slot_rules.py           slot rules as pure functions
    clock.py                the fixed demo clock
    ids.py                  random UUIDs
    session.py              session state, session store, the one lock
    texts.py                all texts of C-12 and the sample texts of the screens
    replies.py              typed replies that the page receives
    request_log.py          append one line; read all for the export
    llm/
      port.py               LanguageModel, its requests and results, LlmFailure
      schema.py             JSON schemas for both calls; strict parsing (C-01 step 1, C-02)
      openrouter.py         HostedLlmClient: one POST, deadline, error mapping
      prompts/propose.md    written at M1b, frozen for the release
      prompts/compose.md    written at M1b, frozen for the release
      prompts/plan.md  prompts/verify.md     written at A4, frozen for the release
    documents/
      store.py              loads documents; gives out approved ones only
      search.py             C-08
      library.py            A2: manifest, splitting, passages (C-13)
      index.py              A2: full-text index; A3: vectors
      retrieval.py          A2: modes; A3: combine, rerank, fallbacks (C-14)
      hosted.py             A3: embedding and reranking calls
    schedule/
      schema.sql            DDL of DEC §2 with NOT NULL keys (R-15)
      reader.py             all reads, on a read-only connection
      writer.py             create, load starting data, commit, reset: every write
    turns/
      messages.py           send and retry
      proposal_check.py     C-01 steps 2 to 5 as pure functions
      decisions.py          confirm, back, member switch, reset
    content/                documents.json, starting_schedule.json, library/ (A1; vectors.npz at A3)
    web/
      index.html  app.js  borrowbay.css  fonts/
  tests/                    the builder's own tests
    data/                   fixtures that the builder invents
    support/                scripted LLM, fake provider, clock, IDs, fault factories, two-session client, server
    unit/  integration/  api/  browser/  meta/
    test_architecture.py    imports, secrets, unsafe HTML
  results/                  STATUS.md, TEMPLATE.md; <milestone>/summary.md, criteria.csv, builder-check.txt: proof without case content
  release-manifest.json     written at the freeze
```

Test and evaluation data, the evaluation runner and the independent acceptance suite are not in this tree. They are in a separate repository that only the external evaluator opens (`05`, section 1).

The `Orchestrator` of diagram D07 as received becomes two classes, `MessageTurns` and `DecisionTurns`. The first needs the LLM and must not write. The second writes and must not use the LLM. DEC §9 leaves the method names open. For the same reason the reads `find_owned` and `match_active` (R-15) are in `ScheduleReader`.

### 2.2 Import rules

Imports point down: `__main__`, `app`, `http`, `turns`, then `llm`, `documents`, `schedule` and `request_log`, then `session`, `replies`, `texts`, `clock`, `ids` and `settings`, then `slot_rules` and `lab` (reads `starting_schedule.json`), then `domain`. The reviewer checks this order. Two contracts are automatic, because ARC-03 and NFR-04 depend on them:

```toml
[tool.importlinter]
root_package = "borrowbay"
include_external_packages = true

[[tool.importlinter.contracts]]
id = "llm-no-writes"
name = "No LLM-facing module reaches a write function"
type = "forbidden"
source_modules = [
  "borrowbay.llm",
  "borrowbay.documents",
  "borrowbay.turns.messages",
  "borrowbay.turns.proposal_check",
]
forbidden_modules = ["borrowbay.schedule.writer", "borrowbay.turns.decisions"]

[[tool.importlinter.contracts]]
id = "confirm-without-llm"
name = "Confirm, Back, switch and Reset never import the LLM package"
type = "forbidden"
source_modules = ["borrowbay.turns.decisions"]
forbidden_modules = ["borrowbay.llm"]
```

This is the final form. import-linter refuses a module that does not exist (run here). So M0 lists only the modules that M0 creates, and the milestone that adds a listed module also adds its line.

| Defence of the write rule | Stops |
|---|---|
| import-linter, `llm-no-writes` | Direct and indirect imports, also inside a function or under `TYPE_CHECKING` (run here) |
| ruff `TID251` ban on `importlib.import_module` | Dynamic import, which import-linter does not see (run here) |
| `test_architecture.py` finds `__import__(` in `src/` | The form that ruff does not report |
| mypy: `MessageTurns` gets a `ScheduleReader` | A call to `commit` on a reader (run here) |
| Connection with `mode=ro` and `PRAGMA query_only = ON` | Any write that still gets through: `SQLITE_READONLY` (run here) |

## 3. Types and interfaces

The block was checked with `mypy --strict` on Python 3.12 and 3.13. It is an interface, not an implementation. The interfaces are fixed from M0 on, and the code grows behind them: a module that no milestone has reached does not exist yet. If a module exists, its types and signatures are complete. A method that a later milestone builds raises `NotImplementedError` until then, and nothing calls it. Use `import datetime as dt`: a field with the name `date` hides the type `date` inside its class.

```python
# ---- domain.py: values, no input or output
MemberId = NewType("MemberId", str)            # "maya", "leo"
EquipmentId = NewType("EquipmentId", str)      # "OSC-01", ..., "ENV-01": the 12 IDs of the data
BookingId = NewType("BookingId", str)
SessionId = NewType("SessionId", str)
TurnId = NewType("TurnId", str)
PendingActionId = NewType("PendingActionId", str)

class OperationType(StrEnum):
    SEARCH_DOCUMENTS = "SEARCH_DOCUMENTS"
    CHECK_AVAILABILITY = "CHECK_AVAILABILITY"
    LIST_BOOKINGS = "LIST_BOOKINGS"
    RESERVE = "RESERVE"
    CANCEL = "CANCEL"

class BookingStatus(StrEnum):
    ACTIVE = "Active"
    CANCELLED = "Cancelled"

class Field(StrEnum):
    EQUIPMENT = "equipment"
    START_TIME = "start_time"

@dataclass(frozen=True, slots=True)
class Instrument:
    equipment_id: EquipmentId
    name: str

@dataclass(frozen=True, slots=True)
class Slot:                                    # valid by construction, see slot_rules.py
    equipment_id: EquipmentId
    start_at: dt.datetime                         # naive lab time
    @property
    def end_at(self) -> dt.datetime: ...

@dataclass(frozen=True, slots=True)
class Booking:
    booking_id: BookingId
    member_id: MemberId
    slot: Slot
    status: BookingStatus

@dataclass(frozen=True, slots=True)
class Passage:
    passage_id: str                            # the document ID for a short document (C-13)
    document_id: str
    source_type: str
    title: str
    section: str                               # empty for a short document
    version: str
    scope: tuple[str, ...]                     # ("lab",) or instrument IDs
    effective_date: dt.date
    text: str

# ---- slot_rules.py: pure functions (DEC 1, BR-37)
class SlotRule(StrEnum):
    NOT_ON_HOUR = "not_on_hour"
    TOO_EARLY = "too_early"
    TOO_LATE = "too_late"
    OTHER_DAY = "other_day"
    OTHER_DURATION = "other_duration"

def broken_rules(day: dt.date, start: dt.time | None, minutes: int,
                 booking_day: dt.date) -> tuple[SlotRule, ...]: ...

# ---- clock.py, ids.py
class Clock(Protocol):
    def today(self) -> dt.date: ...
    def booking_day(self) -> dt.date: ...

class IdSource(Protocol):
    def new(self) -> str: ...                  # random UUID in the application

# ---- session.py (C-03, C-04)
@dataclass(frozen=True, slots=True)
class Context:
    equipment_id: EquipmentId | None = None
    date: dt.date | None = None
    start_time: dt.time | None = None

@dataclass(frozen=True, slots=True)
class PendingReserve:
    pending_action_id: PendingActionId
    member_id: MemberId
    slot: Slot

@dataclass(frozen=True, slots=True)
class PendingCancel:
    pending_action_id: PendingActionId
    member_id: MemberId
    booking_id: BookingId

PendingAction = PendingReserve | PendingCancel   # action_type "Reserve" or "Cancel"

@dataclass(frozen=True, slots=True)
class LastConfirmed:
    pending_action_id: PendingActionId
    action_type: Literal["Reserve", "Cancel"]
    booking_id: BookingId

@dataclass(frozen=True, slots=True)
class Candidate:
    equipment_id: EquipmentId
    start_time: dt.time

@dataclass(frozen=True, slots=True)
class Continuation:
    type: OperationType
    equipment_id: EquipmentId | None = None
    start_time: dt.time | None = None
    missing: tuple[Field, ...] = ()
    candidates: tuple[Candidate, ...] = ()

@dataclass(frozen=True, slots=True)
class RetrySnapshot:
    message: str
    context: Context
    continuation: Continuation | None

@dataclass(slots=True)
class Session:
    session_id: SessionId
    epoch: int
    member_id: MemberId
    active_turn_id: TurnId | None = None
    context: Context = Context()
    pending_action: PendingAction | None = None
    last_confirmed: LastConfirmed | None = None
    continuation: Continuation | None = None
    retry: RetrySnapshot | None = None

class SessionStore:
    def start(self) -> Session: ...
    def find(self, session_id: SessionId) -> Session | None: ...
    def clear_all(self) -> None: ...           # new epoch and Maya in every session
    async def critical[T](self, step: Callable[[], T]) -> T: ...

# ---- llm/port.py: the only types that go to or come from a model (C-01, C-02)
@dataclass(frozen=True, slots=True)
class ProposeRequest:
    message: str
    today: dt.date
    booking_day: dt.date
    instruments: tuple[Instrument, ...]
    context: Context
    continuation: Continuation | None

@dataclass(frozen=True, slots=True)
class ProposedOperation:                       # raw and unchecked, only parsed
    type: OperationType
    question: str | None
    equipment: str | None
    date: dt.date | None
    start_time: dt.time | None
    duration_minutes: int | None
    booking_id: str | None
    missing: frozenset[Field]

@dataclass(frozen=True, slots=True)
class NoOperation: ...
@dataclass(frozen=True, slots=True)
class SeveralOperations: ...
Proposal = ProposedOperation | NoOperation | SeveralOperations

@dataclass(frozen=True, slots=True)
class ComposeRequest:
    message: str
    question: str
    passages: tuple[Passage, ...]

@dataclass(frozen=True, slots=True)
class Statement:
    text: str
    source_ids: tuple[str, ...]                # passage IDs

@dataclass(frozen=True, slots=True)
class ComposedAnswer:
    status: Literal["answered", "partial", "not_found"]
    statements: tuple[Statement, ...]

class LlmFailureKind(StrEnum):
    NOT_CONFIGURED = "not_configured"
    TIMEOUT = "timeout"
    UNAVAILABLE = "unavailable"                # network, 4xx, 5xx, error inside a 200
    INVALID_REPLY = "invalid_reply"

class LlmFailure(Exception):
    kind: LlmFailureKind

class LanguageModel(Protocol):                 # raises LlmFailure and nothing else
    async def propose(self, request: ProposeRequest) -> Proposal: ...
    async def compose(self, request: ComposeRequest) -> ComposedAnswer: ...

# ---- documents/search.py (C-08)
@dataclass(frozen=True, slots=True)
class SearchResult:
    passages: tuple[Passage, ...]              # 0 to 4, best first

class DocumentSearch:
    def __init__(self, documents: Sequence[Passage]) -> None: ...   # approved only
    def search(self, message: str, equipment: Instrument | None) -> SearchResult: ...

# ---- schedule/reader.py: read-only connection
class ScheduleUnavailable(Exception): ...      # each sqlite3.Error of a read (BR-34)

class ScheduleReader:
    def __init__(self, connect: Callable[[], sqlite3.Connection]) -> None: ...
    def instruments(self) -> tuple[Instrument, ...]: ...
    def active_at(self, slot: Slot) -> Booking | None: ...          # None = free
    def list_active(self, member_id: MemberId) -> tuple[Booking, ...]: ...   # BR-35 order
    def find_owned(self, member_id: MemberId, booking_id: BookingId) -> Booking | None: ...
    def match_active(self, member_id: MemberId, equipment_id: EquipmentId | None = None,
                     start: dt.datetime | None = None) -> tuple[Booking, ...]: ...

# ---- schedule/writer.py: the only write functions
@dataclass(frozen=True, slots=True)
class Saved:
    booking: Booking
@dataclass(frozen=True, slots=True)
class SlotTaken: ...
@dataclass(frozen=True, slots=True)
class NoLongerActive: ...
Outcome = Saved | SlotTaken | NoLongerActive

class NotSaved(Exception): ...                 # rolled back (BR-34)

class BookingService:
    def __init__(self, connect: Callable[[], sqlite3.Connection], clock: Clock) -> None: ...
    def commit(self, action: PendingAction) -> Outcome: ...   # BEGIN IMMEDIATE, check, write
    def reset(self) -> None: ...                              # delete and restore, one transaction

# ---- request_log.py (C-07)
@dataclass(frozen=True, slots=True)
class LogEntry:
    request_id: str
    source_ids: tuple[str, ...]
    proposed_operation: Mapping[str, str | int] | None
    decision: str                              # "code: detail"
    affected_record_ids: tuple[BookingId, ...]

class RequestLog(Protocol):                    # never raises
    def record(self, entry: LogEntry) -> None: ...

# ---- turns/messages.py and turns/decisions.py
class MessageTurns:                            # LLM-facing: holds a reader, never a writer
    def __init__(self, sessions: SessionStore, llm: LanguageModel, reader: ScheduleReader,
                 search: DocumentSearch, log: RequestLog, clock: Clock, ids: IdSource) -> None: ...
    async def send(self, session_id: SessionId, epoch: int, text: str) -> TurnResult: ...
    async def retry(self, session_id: SessionId, epoch: int) -> TurnResult: ...

class DecisionTurns:                           # writes: has no LanguageModel
    def __init__(self, sessions: SessionStore, bookings: BookingService, reader: ScheduleReader,
                 log: RequestLog, ids: IdSource) -> None: ...
    async def confirm(self, session_id: SessionId, epoch: int, action: PendingActionId) -> TurnResult: ...
    async def back(self, session_id: SessionId, epoch: int, action: PendingActionId) -> TurnResult: ...
    async def switch_member(self, session_id: SessionId, epoch: int, member: MemberId) -> TurnResult: ...
    async def reset(self, session_id: SessionId, epoch: int) -> TurnResult: ...
```

### 3.1 Rules that the signatures do not show

| Topic | Rule |
|---|---|
| Lock | `SessionStore.critical(step)` runs a plain function in a worker thread, inside one `threading.Lock`. The lock is taken **in the worker**, so a cancelled request cannot release it while a write still runs. `step` cannot await, so the lock is never held during an LLM call (C-04) |
| Message turn | (1) critical: check the epoch, refuse if a turn is active, close the review, save the Retry snapshot, set `active_turn_id`. (2) `propose`. (3) critical: compare epoch and turn ID; check; change the context; read; set the result. For a search: critical, search, `compose`, critical. A `finally` step clears `active_turn_id` if it still belongs to this turn, also if the request is cancelled during step (1) |
| Instruments | The instruments for `propose`, the replies and the search come from `starting_schedule.json`, not from the database. So a rule question still gets its answer if the schedule cannot be read |
| Unexpected error | The turn ends with `failed_internal`, the error text for an invalid reply with Retry, and a traceback on the console. A message turn never writes, so "Your bookings did not change" is true |
| Late reply | Checked in each critical step. The turn writes its one `discarded` entry when the late reply arrives, or at the deadline |
| Reads | One new connection for each call, `busy_timeout` 5000. Each `sqlite3.Error` becomes `ScheduleUnavailable` |
| Writes | `autocommit=True` and an explicit `BEGIN IMMEDIATE`, `foreign_keys = ON`, `busy_timeout` 5000 |
| Failed insert | Only `SQLITE_CONSTRAINT_UNIQUE` **and** a slot that is occupied inside the transaction means `SlotTaken`. All else is `NotSaved`. A repeated ID gives `SQLITE_CONSTRAINT_PRIMARYKEY`, although its message also says "UNIQUE constraint failed" (run here). Use the error name, not the message |
| Log | Written by `turns/` only, after the schedule transaction and before the reply. `record` catches `OSError`, prints it, and returns |
| Startup | Create tables and starting schedule only if the database has no tables (C-10). If the database cannot be opened, the server starts, and each read gives the read-failure text |

### 3.2 HTTP

All routes are under `/api`, take and return JSON, and are `POST`. `GET /` and `GET /static/...` serve the page.

| Route | Body after `epoch` | Entry point |
|---|---|---|
| `/api/sessions` | none, also no `epoch` | `start_session` |
| `/api/sessions/{id}/messages` | `text` (1 to 2,000 characters, not blank) | `send_message` |
| `/api/sessions/{id}/retry` | - | `retry` |
| `/api/sessions/{id}/confirm` | `pending_action_id` | `confirm` |
| `/api/sessions/{id}/back` | `pending_action_id` | `back` |
| `/api/sessions/{id}/member` | `member_id` | `switch_member` |
| `/api/sessions/{id}/reset` | - | `reset` |

`TurnResult` is `{session: {session_id, epoch, member_id}, turn_id, reply}`. `/api/sessions` returns `{session, start}`. `start` is `{today, booking_day, slot_rule, instruments: [{equipment_id, name}], members: [{member_id, display_name}], examples: [text]}`. The dates are such as `2027-01-15`; `slot_rule` is the sentence below the instruments on screen 02. Its instruments, members and dates come from `starting_schedule.json` and `Clock`, not from the database. Before M4, `start` is `null`.

`reply` is one object with a `kind`. The page draws each kind with one function. **The field names are fixed**, because builder tests, the page and the external evaluator all use them. A field that does not apply is `null`.

- `slot` is `{equipment_id, name, start_at, end_at}`, with times such as `2027-01-15T10:00`.
- `booking` is `{booking_id, member_id, slot, status}`.

| `kind` | Fields |
|---|---|
| `answer` | `text`; `citations`: list of `{source_type, id, title, section, version, passage}`, where `id` is the passage ID; `evidence` (C-16), `null` before A5. Also used for "not found", with an empty list |
| `availability` | `text`; `state`: `free`, `occupied`, `own`; `slot`; `booking_id`, only for `own` |
| `bookings` | `title`: the caption of the table, `Your active bookings, Eastern time` for a list and `Booking B101, Eastern time` for a lookup, because a list can also have one row; `bookings`: list of own active `booking` |
| `text` | `purpose`: `question`, `refusal`, `slot_rule`, `capabilities`, `instruments`, `one_request`, `no_match`; `text`; `instruments`: the list `[{equipment_id, name}]` where C-12 asks for it, otherwise `null` |
| `review` | `pending_action_id`; `action_type`: `Reserve`, `Cancel`; `member_name`; `slot`; `booking_id` for a cancellation; `closed_by_message_text`, which the page shows if the member sends a message |
| `saved`, `cancelled` | `text`; `booking`; `repeated`: true or false; `slot_free_again` for `cancelled` |
| `conflict` | `reason`: `slot_taken` or `no_longer_active`; `text`; `slot`; `booking_id` for `no_longer_active` |
| `review_closed` | `text`; `reason`: `back` or `not_open` |
| `error` | `title`; `text`; `retry`: `message`, `confirm` or `reset`; `review_open`: true or false |
| `member_switched`, `demo_reset`, `session_ended`, `turn_active`, `discarded` | `text`, if the page shows one |

**Purpose of a `text` reply:**

| `purpose` | Cases of C-12 |
|---|---|
| `question` | Missing time, missing instrument, missing both, "Which one" |
| `refusal` | RESERVE that breaks a slot rule or names an occupied slot; CANCEL of an own cancelled booking |
| `slot_rule` | CHECK_AVAILABILITY outside the rules |
| `capabilities`, `instruments`, `one_request` | No matching operation, unknown instrument, several operations |
| `no_match` | Lookup or CANCEL with an ID that is unknown, of another member, or (lookup only) cancelled; CANCEL without a match; the empty list |

**Late replies and results without a turn:** a message or Retry whose session was switched or reset meanwhile gets `discarded` with its own `turn_id`; `session` repeats the ID and the epoch of the request, and `member_id` is `null`. `member_switched`, `demo_reset` and the error of a Reset have `turn_id` `null`. Selecting the current member gives `discarded` with `turn_id` `null` and changes nothing. An unknown member ID is a 422.

All text of the application comes from `texts.py`. The page owns only the waiting lines, the text for `No answer` and, from M3 to M6, the line of section 8.1. Fixed labels of the page shell (masthead, headings of the start content, dialog, composer, button names) are markup in `index.html`, not replies.

- Every handled result has status 200, also a refusal or an error. Status 422 is only for a body that the page never sends. "No answer" (C-06) means a network error, a 5xx, or 100 seconds without a reply.
- An unknown session or old epoch gives `review_closed` for Confirm and Back, and `session_ended` for all others (C-04). In both cases `session` repeats the `session_id` and `epoch` of the request with `member_id` `null`, and `turn_id` is `null`. The page can therefore still compare them with its own.
- A message or a Retry during an active turn gives `turn_active`, without an LLM call and without a change of the session. A Retry without a stored failure gives `discarded` (C-11). Both have `turn_id` and `text` `null`. The page draws nothing for `discarded`. For `turn_active` it shows the alert "No answer" of C-12 with Retry, which sends the same text as a new message (F-M0-06).
- The server listens on 127.0.0.1 and accepts only the host names `127.0.0.1` and `localhost`. It sets `Content-Security-Policy: default-src 'self'`. The page writes text with `textContent` only.

### 3.3 Corrections of the approved page

The table lists the corrections of the page as it was received (tag `docs-original`), approved on 2026-12-27. `docs/ui-ux/` is the base; the table is the check list for the build, also where a mockup cannot show the behaviour.

`borrowbay.css`, both fonts and the markup of the screens are the base. Copy the hour range, booking table and citation markup exactly, because they carry the accessible names. These corrections must hold in the application:

| Point | Change |
|---|---|
| Hidden focus (R-21) | Set `scroll-padding-block-end` from the measured composer height plus 1rem, with a `ResizeObserver` |
| Reset dialog (R-22) | Move the `.scrim` colour to `.dialog::backdrop`, delete `.scrim`, use `showModal()`. Focus starts on Keep bookings; Escape equals Keep bookings; focus returns to Reset |
| Repeated IDs (R-23) | Build element IDs from the turn ID or review ID |
| Input (R-30) | Enter sends, Shift+Enter adds a line, no send during IME composition. `type="submit"` on Send. Script fallback where `field-sizing` is absent. `max-height: calc(8lh + 1.6rem)`, because 8 lines are cut today |
| Buttons (R-31) | Wrap Back and Confirm in one flex group. Give `.reset` an auto start margin. Use Tint for the hover of the secondary button inside `.dialog` |
| Text (R-31) | `white-space: pre-wrap` on the member message. Hidden prefix "BorrowBay: " in every block heading. The explanation of an alert gets an ID, and the focused heading refers to it with `aria-describedby` |
| Focus | After Send: stay in the input. After Confirm or Back: the heading of the new block. After Retry and a confirmed Reset: the input. After a member switch: stay on the selector |
| Announcements | One persistent `role="log"`; add whole turns. One empty `role="status"` element for the notices |

## 4. Configuration and secrets

### 4.1 Settings

Prefix `BORROWBAY_`. Order: environment, then `.env`, then default. An empty value counts as absent. A wrong value stops the start with the name of the setting.

| Setting | Default | Validation |
|---|---|---|
| `LLM_API_KEY` | none | Secret. Absent is permitted: each message then gets the AC-019-01 error |
| `LLM_BASE_URL` | `https://openrouter.ai/api/v1` | `https`, or `http` for a loopback address |
| `LLM_MODEL` | `deepseek/deepseek-v4.1-flash-1214`, approved 2026-12-28; only as a pair, see below | Not empty if a key is set. Names that end in `:free`, `:nitro`, `:floor`, `:exacto` or `:batch` are refused, because they change routing or limits |
| `LLM_PROVIDER` | `primeintellect`, approved 2026-12-28; only as a pair, see below | Required if the base URL is OpenRouter and a key is set |
| `LLM_REASONING` | `none` | `none`, `low`, `omit`. `omit` sends no such field |
| `LLM_MAX_TOKENS` | 1024 | 256 to 8192 |
| `LLM_TIMEOUT_SECONDS` | 30 | Above 0, at most 30 (BR-32). Tests use less |
| `TURN_LIMIT_SECONDS` | 90, from M3 | Above 0, at most 90 (C-09) |
| `RETRIEVAL_MODE` | See C-14; from A2 | One of the five modes |
| `LIBRARY_PATH`, `INDEX_PATH` | the package folder `content/library`; `data/library-index.db`; from A2 | A suite can use an own library and index. The approved short documents of `documents.json` are always loaded beside it |
| `EMBEDDING_MODEL`, `EMBEDDING_PROVIDER`, `RERANK_MODEL`, `RERANK_PROVIDER` | `qwen/qwen3-embedding-8b` at `primeintellect/bf16`, `nvidia/nemotron-3.5-rerank-8b` at `deepinfra/fp16`; approved 2026-12-29; each only as a pair | As for `LLM_MODEL`. Same base URL and key as the LLM |
| `RETRIEVAL_TIMEOUT_SECONDS` | 10, from A3 | Above 0, at most 10; for each of the two calls |
| `ANSWER_STEPS` | `full`, from A4 | `compose` or `full` (C-15) |
| `ANSWER_REASONING`, `ANSWER_MAX_TOKENS` | `none`; 4096; approved 2026-12-29 | Levels as `LLM_REASONING`, plus `medium` and `high`; 256 to 16384 |
| `CLOCK` | `2027-01-14T09:00` | Date and time without zone |
| `DATABASE_PATH` | `data/borrowbay.db` | Folder can be created |
| `LOG_PATH` | `data/request-log.jsonl` | Not the same file as the database |
| `EXPORT_PATH` | `request-log.json` | - |
| `PORT` | 8000 | 1024 to 65535 |

The host 127.0.0.1, temperature 0 and zero retries are constants. After M1b the approved model and provider become the defaults in `settings.py`, so the tag freezes them (NFR-08). They are defaults **as a pair, and only for the host `openrouter.ai`**. If one of the two is set, the other gets no default, so that a model never runs at a provider that was not chosen for it. Another host gets no default for either.

### 4.2 `.env.example`

```
# Copy to .env. Never commit .env.
# Temporary OpenRouter key, for tests only. Create it with a credit limit and an end date.
BORROWBAY_LLM_API_KEY=
BORROWBAY_LLM_BASE_URL=https://openrouter.ai/api/v1
# These two belong together: change or remove both, here in .env. An empty value in the
# environment does not remove a value of this file. They are also the defaults for
# openrouter.ai. For another host, set its model and leave the provider empty.
BORROWBAY_LLM_MODEL=deepseek/deepseek-v4.1-flash-1214
BORROWBAY_LLM_PROVIDER=primeintellect
# Optional. The defaults are in src/borrowbay/settings.py.
# BORROWBAY_LLM_REASONING=none
# BORROWBAY_LLM_MAX_TOKENS=1024
# BORROWBAY_LLM_TIMEOUT_SECONDS=30
# BORROWBAY_CLOCK=2027-01-14T09:00
# BORROWBAY_DATABASE_PATH=data/borrowbay.db
# BORROWBAY_LOG_PATH=data/request-log.jsonl
# BORROWBAY_EXPORT_PATH=request-log.json
# BORROWBAY_PORT=8000
```

### 4.3 The temporary key

The user holds a temporary OpenRouter sandbox key and gives it when M1b needs it (decision 3 in `README.md`). No task before M1b depends on it.

| Step | Rule |
|---|---|
| Supply | The key has a credit limit, $10 proposed. It goes into the secrets of the cloud environment, or into `.env` on the user's computer. Never into a chat, an issue, a commit, a zip or a bundle. The evaluator uses the same key for the live runs |
| Cloud environment | Works since 2026-12-28: the host `openrouter.ai` is allowed, and the key is a network secret. The proxy adds it, so the program sees only a placeholder |
| In the application | Read one time into `SecretStr`. Only `HostedLlmClient`, and from A3 the client in `documents/hosted.py`, take it out, to set the `Authorization` header |
| Console | The client prints the failure kind, HTTP status, response ID, model and time. It never prints headers, bodies or message text |
| Settings errors | A pydantic settings error **contained the key** when a rule across several fields failed (run here). `hide_input_in_errors=True` removes it from the text, but `errors()` still has it. So `__main__` prints only field names and messages, never the exception object |
| Git and CI | `.env` is ignored. A test searches the tracked files for `sk-or-` followed by at least ten key characters. The check command needs no key and makes no live call. A fixture removes `BORROWBAY_*` from the environment of the tests and blocks connections that are not loopback |
| Swap | Change key, base URL and model in the environment. The client sends the two fields that only OpenRouter knows, `provider` and `reasoning`, if the host is `openrouter.ai` or `LLM_PROVIDER` is set. For another host, leave `LLM_PROVIDER` empty, and both are omitted. A new model needs the full evaluation again |

### 4.4 OpenRouter: documentation and trial points

`openrouter.ai` was not reachable from the shell. No live call was made.

| Topic | DOC | TRIAL |
|---|---|---|
| Call | `POST /chat/completions` | - |
| Structured output | `response_format: {type: "json_schema", json_schema: {name, strict: true, schema}}`. Support is **per endpoint, not per model**, and can change. Enforcement differs: some providers guarantee the schema, others treat it as a hint | Send the C-01 schema 20 times and count invalid replies. Test `null` unions, enums and `$defs`; put the definitions inline if `$defs` fails |
| Local check | The page does not promise exact compliance | The application always parses strictly itself, whatever the provider promises |
| Pinning | `provider: {order: ["<slug>"], allow_fallbacks: false}`. A base slug matches all endpoints of that provider; a full slug such as `deepinfra/turbo` matches one | Copy the full slug from the model page. Confirm that a wrong slug fails and does not go elsewhere |
| Parameters | An endpoint **ignores** a parameter that it does not support, unless `require_parameters: true` | Confirm that the pinned endpoint accepts temperature, `response_format`, reasoning and the token limit together |
| Data policy | `data_collection: "deny"` avoids providers that may store data; default is `allow`. `zdr: true` limits to zero-retention endpoints. Account settings can block providers that train on prompts | Set `deny`. Confirm that the chosen endpoint still answers. I found no clear statement about what OpenRouter itself stores by default: read the privacy page and the account settings |
| Served model | The reply has `model`. The reference does **not** list a `provider` field. `GET /api/v1/generation?id=` returns `provider_name` | Record both in evaluation runs. Two pages name different headers for routing metadata (`X-OpenRouter-Metadata`, `X-OpenRouter-Experimental-Metadata`), so do not depend on it |
| Usage | Always present without streaming: token counts and `cost` | Record per evaluation run |
| Errors | `{error: {code, message, metadata?}}`. 400, 401, 402 (credits), 403, 408, 429, 502, 503 (no provider meets the routing rules). **A 200 can also contain an error**, at the top or in `choices[0]`, with `finish_reason: "error"` | Seen at M1b (2026-12-28): an unknown model gives 400, and a wrong provider slug gives **404**, not 503. The bodies, without key and user ID, are in `tests/data/provider_errors/`. They are provider facts, not evaluation data. The 401 body was not saved, because the proxy of the environment replaces a bad key |
| Reasoning | `reasoning: {effort: "none"}` turns it off. Models marked `mandatory` reject this. Reasoning uses the same token limit, so a reply can be empty with `finish_reason: "length"` | Find the lowest accepted value for each candidate |
| Token limit | `max_tokens` is called deprecated; use `max_completion_tokens` | Seen at M1b: both candidate endpoints accept `max_completion_tokens`, and the limit works |
| Rate limits | `:free` models: 20 requests a minute, and 50 or 1,000 a day. Paid models: no platform limit | Use the paid ID. The full gate would pass 50 requests in one run |

Request body, before the trial:

```json
{"model": "...", "messages": [{"role": "system"}, {"role": "user"}], "temperature": 0,
 "max_completion_tokens": 1024, "reasoning": {"effort": "none"},
 "response_format": {"type": "json_schema", "json_schema": {"name": "propose", "strict": true, "schema": {}}},
 "provider": {"order": ["<slug>"], "allow_fallbacks": false, "require_parameters": true, "data_collection": "deny"}}
```

**Mapping.** A deadline gives `TIMEOUT`. A transport error or a status other than 200 gives `UNAVAILABLE`. For a 200, read an `error` object first, at the top or in `choices[0]`: it gives `UNAVAILABLE`. Then read `finish_reason`: a value other than `stop`, empty content, bad JSON or a failed check gives `INVALID_REPLY`. All show the approved error with Retry. The deadline is `asyncio.timeout` around the whole call: against a server that sends one byte every 0.1 s, the read timeout of the client never fired, and the deadline ended the call (run here).

### 4.5 Candidate models

Accept only a model with published weights and a checked licence. The user approves one after the trial.

| Model ID | Weights and licence | Evidence of structured output | Price for 1M tokens, in / out | Point to check |
|---|---|---|---|---|
| `qwen/qwen4-35b-a3b` | `Qwen/Qwen4-35B-A3B`. A news article says Apache-2.0 | The OpenRouter model list (2026-12-26) shows `structured_outputs`, `response_format`, `seed` and `temperature` | About $0.06 / $0.36 at most providers | Smallest and fast (P50 to first token 0.2 to 0.6 s at many providers). Reasoning is on by default and can be turned off. Only weeks old |
| `deepseek/deepseek-v4.1-flash-1214` | `deepseek-ai/DeepSeek-V4.1-Flash-1214`. A news article says MIT | Same list, same four parameters; also stated on its page | $0.05 to $0.50 / $0.20 to $2.00 | Is reasoning optional? The article names US federal limits on DeepSeek models |
| `openai/gpt-oss-120b` | Its page says open-weight. Licence not confirmed here | Its page says that it supports a JSON schema in `response_format`. It was not in the part of the list that I could read | $0.03 to $0.35 / $0.15 to $0.95 | Temperature support, and if reasoning can go below `low`. Released in 2025, so it is the most settled of the three |

The external evaluator runs the trial with its own cases on the first two. Confirmed by the user on 2026-12-28: the third runs only if both fail. The licences come from articles or were not found, so read the licence on each Hugging Face page before approval. Record the dated model name if OpenRouter gives one.

## 5. Test seams

Builder tests use these seams, and so does the external evaluator, who drives a built copy with an own suite. **The names in 5.1 to 5.3 and in sections 3 and 3.2 are therefore fixed.** A change follows `06`, section 7, and the evaluator is told. There is no "test mode" setting and no route for tests.

### 5.1 Composition

`create_app(settings, parts)` in `app.py` builds everything. `__main__` always calls it with `real_parts(settings)`. A test replaces single parts, for example `dataclasses.replace(real_parts(settings), llm=my_double)`.

```python
@dataclass(frozen=True, slots=True)
class Parts:
    llm: LanguageModel
    clock: Clock
    ids: IdSource
    connect_read: Callable[[], sqlite3.Connection]    # read-only connection
    connect_write: Callable[[], sqlite3.Connection]   # used by schedule/writer.py only
    sessions: SessionStore                            # SessionStore(ids)
    log: RequestLog                                   # record() raises NotImplementedError until M3

def real_parts(settings: Settings) -> Parts: ...
def create_app(settings: Settings, parts: Parts) -> FastAPI: ...
```

- `Settings(...)` accepts each setting as a keyword in lower case (`database_path=...`), so that a test needs no environment.
- `create_app` creates the tables and the starting schedule only if the database has no tables. A test can therefore prepare a database file before the call.
- `parts.sessions.find(session_id)` gives the session state of C-03. Reading it is permitted in tests only.
- From A3, `Parts` also has `embedder: Embedder` and `reranker: Reranker`. The library search is not in `Parts`: `create_app` builds it from the settings and these two, so a replaced double is always the one that is used (section 5.5).
- `llm/schema.py` offers `parse_propose(raw: str) -> Proposal` and `parse_compose(raw: str, sent: Sequence[str]) -> ComposedAnswer`. Both raise `LlmFailure(INVALID_REPLY)`. A double that holds raw text uses them, so the real parser runs.

### 5.2 From outside

| Seam | What a suite can do |
|---|---|
| HTTP API of section 3.2 | Each entry point of C-11, on 127.0.0.1 and the port of `BORROWBAY_PORT` |
| `BORROWBAY_LLM_BASE_URL` with a loopback address | Put a fake provider in the place of OpenRouter, without any change of the application (from M1a) |
| `BORROWBAY_DATABASE_PATH`, `BORROWBAY_LOG_PATH` | Own database and log file for each test. The table and column names are those of `schema.sql`; the log fields are those of C-07 |
| `BORROWBAY_LLM_TIMEOUT_SECONDS`, `BORROWBAY_TURN_LIMIT_SECONDS`, `BORROWBAY_RETRIEVAL_TIMEOUT_SECONDS` | Short deadlines |
| `BORROWBAY_LIBRARY_PATH`, `BORROWBAY_INDEX_PATH`, `BORROWBAY_RETRIEVAL_MODE`, `BORROWBAY_ANSWER_STEPS` | Own library, own index file, and each step of the comparison (from A2, A4) |
| `uv run borrowbay`, `uv run borrowbay export-log` | Start and export, exit code 0 on success (`export-log` from M9) |
| `uv run borrowbay build-vectors` | From A3: writes `vectors.npz` in the folder of `BORROWBAY_LIBRARY_PATH`, with the service at `BORROWBAY_LLM_BASE_URL` |

### 5.3 The page

The accessible names of the approved screens are fixed: the log "Conversation", the text box "Message", the selector "Demo member", and the buttons "Send", "Back", "Confirm", "Retry", "Reset" and "Keep bookings". A test finds controls by role and name. These attributes name the rest; they carry no rule and no style:

| Attribute | On | Value |
|---|---|---|
| `data-turn-id` | Each turn of the application | `turn_id` |
| `data-kind` | The same element | `kind` of the reply; `waiting` while a reply is pending |
| `data-state` | An availability answer | `free`, `occupied`, `own` |
| `data-review-id`, `data-open` | A review block | `pending_action_id`; `true` or `false` |
| `data-booking-id` | A row of the booking table; a booked or cancelled block | Booking ID |
| `data-source-id` | A citation | Passage ID; for a short document this is the document ID |
| `data-evidence` | The evidence part of an answer (A5) | `closed`, `open` |

### 5.4 Doubles of the builder

The evaluator writes own doubles and does not use these.

| Seam | Location | Behaviour |
|---|---|---|
| `ScriptedLlm` | `tests/support/llm.py` | A list of results for `propose` and `compose`: a proposal, a raw JSON text (it goes through the real `schema.py`), a failure kind, or "wait until released". Records each request. An unexpected call and an unused result fail the test |
| Fake provider | `tests/support/provider.py` | A loopback server for `HostedLlmClient`: good reply, error inside a 200, 401, 402, 429, 502, 503, empty content, slow bytes |
| `SettableClock` | `tests/support/clock.py` | Any demo date |
| `SequentialIds` | `tests/support/ids.py` | `id-1`, `id-2`, ... |
| Schedule faults | `tests/support/faults.py` | Connection factories. `read_fails` raises `OperationalError` on open. `write_fails_at("INSERT" / "UPDATE" / "COMMIT")` uses a `sqlite3.Connection` subclass, so the real rollback runs. A second real connection with `BEGIN IMMEDIATE` tests "database is locked" |
| Log fault | same file | The log path is a folder, so a real `OSError` occurs |
| `TwoSessions` | `tests/support/client.py` | Two API sessions, Maya and Leo, on one application (U9). A barrier starts both Confirms together |
| Inspection | `tests/support/app.py` | The test holds the `SessionStore` and the scripted LLM as objects. No route is needed |
| Browser server | `tests/support/server.py` | uvicorn in a thread, port 0. The test releases a waiting reply from its own thread |

### 5.5 Search and the later LLM calls

Fixed names for A2 to A4. They do not exist before.

```python
# ---- documents/retrieval.py
RetrievalMode = Literal["keyword", "fulltext", "vector", "hybrid", "hybrid_rerank"]

@dataclass(frozen=True, slots=True)
class PassageCandidate:
    passage: Passage
    fulltext_rank: int | None
    vector_rank: int | None
    rerank_score: float | None
    sent: bool

@dataclass(frozen=True, slots=True)
class Retrieval:
    candidates: tuple[PassageCandidate, ...]   # at most 30, final order; the first eight are sent
    fallbacks: tuple[str, ...]                 # "no_vectors", "no_reranking"

class RetrievalServiceFailure(Exception): ...  # each failure or timeout of a hosted search call

class Embedder(Protocol):
    async def embed(self, texts: Sequence[str]) -> tuple[tuple[float, ...], ...]: ...

class Reranker(Protocol):
    async def rerank(self, question: str, texts: Sequence[str]) -> tuple[float, ...]: ...

class LibrarySearch:                           # usable without a turn
    # A2: without embedder and reranker. target_words is for the experiment on passage size
    # library holds manifest.json; the short documents come from documents, always
    # embedding_model is the configured one: vectors of another model are not used
    def __init__(self, documents: Sequence[Passage], library: Path, index: Path,
                 mode: RetrievalMode, embedder: Embedder | None = None,
                 reranker: Reranker | None = None, embedding_model: str | None = None,
                 target_words: int = 220) -> None: ...
    def passages(self) -> tuple[Passage, ...]: ...
    async def search(self, searches: Sequence[str], question: str) -> Retrieval: ...

# ---- llm/port.py, more methods of LanguageModel from A4
    async def plan(self, question: str, instruments: Sequence[Instrument]) -> tuple[str, ...]: ...
    async def verify(self, statements: Sequence[Statement],
                     passages: Sequence[Passage]) -> tuple[bool, ...]: ...
```

`DocumentSearch` of C-08 stays inside `LibrarySearch` as the mode `keyword`. From A2, `MessageTurns` takes `search: LibrarySearch` in place of `DocumentSearch`, and its other parameters stay. Before A4, `searches` has one text. `MessageTurns` therefore puts the search behind one method from M3 on, so that A2 changes one place.

`llm/schema.py` then also has `parse_plan(raw)` and `parse_verify(raw, count)`.

## 6. Tooling

One command: `uv run python scripts/check.py`. It runs seven steps, stops at the first failure and names it. It has one option, `--browser-channel chrome`, which it passes to step 7.

| # | Step | Command |
|---|---|---|
| 1 | Format | `ruff format --check .` |
| 2 | Lint | `ruff check .` with the rules below; `S101` off in `tests/` |
| 3 | Banned calls | `TID251` for `importlib.import_module`, `datetime.now`, `date.today`, `time.time` |
| 4 | Types | `mypy`, strict, plus `warn_unreachable`, `exhaustive-match`, `ignore-without-code` |
| 5 | Imports | `lint-imports` |
| 6 | Tests without a browser | `pytest tests --ignore=tests/browser --ignore=tests/meta --cov --cov-branch`, then the coverage rule |
| 7 | Browser tests | `pytest tests/browser`, with `--browser-channel <name>` if the option is given |

- **Lint rules:** `E F I B UP ASYNC S SIM RUF T20 TID251 C901 PLR0912 PLR0913 PLR0915 ERA001 FIX TD ARG BLE`. Limits: complexity 10, 12 branches, 30 statements, 7 arguments without `self`. One recorded exception: the constructor of `LibrarySearch` has 8 (`# noqa: PLR0913`). One broad `except` is allowed, in the outer handler of a turn. `T20` is off in `scripts/` and `__main__.py`. ruff and mypy skip `docs/`.
- **Coverage rule:** 100% of branches in `slot_rules`, `turns/proposal_check`, `schedule/writer` and `turns/decisions`, from the milestone that creates the module. There is no total limit.
- **Two pytest runs are necessary.** In one process, the sync Playwright plugin leaves an event loop running, and every later async test fails (run here).
- **Warnings are errors, with one exception:** pytest 9.2 reports `PytestRemovedIn10Warning` for the `base_url` fixture of pytest-playwright 0.10.0.
- **Names:** a test is named by its behaviour, with its criteria in a marker, for example `@pytest.mark.ac("AC-004-03")`.
- **Browser:** on a normal computer and in CI, run `uv run playwright install chromium` one time; the check then needs no option. The cloud environment refuses the download (`cdn.playwright.dev`, HTTP 403) but has Google Chrome. There, do not run the install; use `uv run python scripts/check.py --browser-channel chrome`. The acceptance run uses the same option (R-30).
- **Clean clone:** without GitHub, the reviewer runs the same command on a clean clone of the branch, and the output goes to `results/<milestone>/builder-check.txt`.
- **CI, when the repository moves to GitHub:** `.github/workflows/check.yml` with one job on `ubuntu-latest` for each push and pull request: checkout, setup-uv, `uv sync --locked`, `playwright install --with-deps chromium`, `scripts/check.py`, and upload of traces after a failure. Permissions are `contents: read`. Pin actions by commit: `actions/checkout` v7.0.1 `3d3c42e5aac5ba805825da76410c181273ba90b1`, `astral-sh/setup-uv` v10.4.2 `36300bab3f61b84e19f32b6bd26b7897f3c7e951`, `actions/upload-artifact` v7.0.2 `cf430e030ddbb5b0abf93d22962f4752f3646cd9`.

## 7. Task list for the base

These tasks are work items, not product behaviour. They have no story and need no approval. The external evaluator has evidence for each task, as for a criterion.

| Task | Content | Done when | Builder tests | Milestone |
|---|---|---|---|---|
| ENB-01 Base | Tree, lock file, start command, `check.py`, README | A clean checkout starts and passes the check; an LLM-facing import of the writer fails the check | Clean checkout; planted imports are reported | M0 |
| ENB-02 Settings | Settings, `.env.example`, protected key | Without a key the application starts and each message gets the LLM error; a wrong value is named; the key appears nowhere | Wrong values; no key in files or output; `.env.example` equals `Settings` | M0; key in console and error output at M1a, in the request log at M3, in the export at M9 |
| ENB-03 Database | Schema, starting data, read-only reader | The first start loads the schedule, a later start changes nothing, the database refuses each kind of row that the schema forbids, a reader cannot write | As "Done when" | M0 |
| ENB-05 LLM client | One POST, deadline, error mapping, strict parsing | Each good, bad, slow and failed reply gives the exact result of C-01 and C-02 after one request | Contract tests with the fake provider | M1a |
| ENB-06 Test doubles | Scripted LLM, clock, IDs, access to session and proposal, block on outside connections; the seams of section 5 | The builder tests run without a network, and an outside suite can use the seams | One browser test with a held reply | M0, grows to M3 |
| ENB-07 Storage faults | Separate faults for read, write and log | Each fault works alone, and a write fault leaves every row unchanged | Fault at each write step | M2: read and write; M3: log |
| ENB-10 Evaluation runner | **External evaluator**, in the evaluation repository. Runner, scorer, result lines | One result line for each run, also for a failure. It has model, provider, prompt hashes, time, tokens and cost, and never the key. The scorer finds planted errors | None | M1a, M3 |
| ENB-12 Model trial | The prompt author drafts both prompts. The **external evaluator** runs the trial and reports by criterion and category | The trial points of 4.4 are answered; the chosen model passed every trial case five times and gave no invalid reply; the user approved model, provider and licence | Own examples of the prompt author | M1b |
| ENB-14 Library | The data author writes the 31 current and 4 old long documents, the two new notes and the manifest from a list of facts (`04`, sections 6 and 7) | The script and the second reader find no fact that is missing, changed or added | None; no code | A1 |
| ENB-15 Search models | The **external evaluator** compares two embedding and two reranking models; the builder writes `build-vectors` | The user approved both models, their providers and licences | Client tests with the fake provider | A3 |
| ENB-13 Release | `scripts/release_manifest.py` writes `release-manifest.json`: commit, release hash, settings without the key, all models (LLM, embedding, reranking) with their providers, hashes of prompts, documents, library, stored vectors and starting data. The evaluator's summary adds the version and hashes of the evaluation data | The file holds all items; the list of SR-069 is complete, with diagrams that follow the contract (R-36) | Manifest has all items and no key | M10 |

**One batch belongs to one release hash.** The hash covers `src/`, `pyproject.toml`, `uv.lock` and the settings without the key. The commit, and the version of the evaluation data, are recorded beside it.

Other base work belongs to a story and is built earlier: the document store to US-001 (M3), sessions with an epoch to US-021 (M3), and the browser tests to US-018 (from M0 on).

## 8. Milestones

Every milestone also needs the gate of `05`, section 6: the check on a clean clone, the review and the external evaluation. "The criteria" means the criteria of the stories of the milestone, with the exceptions listed below. Branch names, the start of each branch and the rule for a waiting milestone are in `06`, section 2.

| Milestone | Content | Entry | Exit |
|---|---|---|---|
| **M0** Walking skeleton | ENB-01, -02, -03 and the first part of ENB-06. One path: a question about a free slot goes from the page to the API, the scripted LLM, SQLite and back | The tag `baseline-v2` | The behaviours of `briefs/M0.md`, section 4, with a test at each level: unit (settings), integration (SQLite), API, browser. Without a key, the normal application shows the error with Retry. The user has started it |
| **M1a** LLM client | ENB-05. ENB-02: key in console and error output. The evaluator builds ENB-10 at the same time | M0 | The contract tests; the key appears in no console or error output. No key needed |
| **M1b** Model trial | ENB-12 | M1a. **The user supplies the key.** Until then the branch waits, and M2 and M3 go on | Trial points of section 4.4 answered; the user approves a model |
| **M2** Schedule | DEC §8 steps 1 to 3: slot rules, reads, `commit`, `reset`; ENB-07 for read and write | M0 | Schedule tests; NFR-01 below the turns |
| **M3** Turns and search | DEC §8 steps 4 and 5: sessions, `continuation`, Retry snapshot, `proposal_check`, `MessageTurns`, `DecisionTurns`, log writes, documents, search; the rest of ENB-06 and ENB-07; ENB-02: key in the log | M1a, M2 | Tests of documents, search, check order and session state; NFR-02. No new page work except the line of section 8.1 |
| **M4** Schedule answers | US-023, -004, -005, -006 | M1b, M3 | The criteria; deterministic parts of U2 and U6 |
| **M5** Reservations | US-007, -008, -009, -010, -011 | M4 | The criteria; deterministic parts of U5, U7, U8, U9, U12 |
| **M6** Cancellations | US-012, -013, -014 | M5 | The criteria; deterministic parts of U3, U10, U15. The user books and cancels |
| **M7** Rule answers | US-001, -002, -003; LLM text is shown as text. The line of section 8.1 goes away | M6 | The criteria; single live runs of U1, U4, U13 |
| **A1** Document library | ENB-14. No code; can run beside M0 to M7 | `baseline-v2` | The checks of `04`, section 7 |
| **A2** Passages and index | US-026, first part; C-13; mode `fulltext` | A1, M7 | The criteria; comparison of steps 1 and 2; passage size |
| **A3** Hybrid retrieval | US-026, second part; C-14; ENB-15 | A2, M1b (key) | The criteria; steps 3 to 5. **The user approves both models** |
| **A4** Reasoned answers | US-027; C-15 | A3 | The criteria; step 6; reasoning effort. **The user freezes the targets** |
| **A5** Answer evidence | US-028; C-16 | A4 | The criteria; accessibility of the new states |
| **M8** Conversation | US-018, -019, -020, -015, -016, -017 | A5 | The criteria; deterministic part of U14; every live case of the evaluator has a result |
| **M9** Demo control and log | US-021, -022, -024, -025; accessibility; the rest of ENB-02: key in the export | M8 | All 263 deterministic criteria pass; deterministic part of U11; journey rehearsal |
| **M10** Release | ENB-13; freeze; live batches; release session | M9, no open blocker or major finding | U1 to U15 (U14 once), the journey and every case of the 38 five-run criteria pass 5 of 5 (Q-26); the question set meets its targets (Q-100); tag `v1.0-baseline` |

Stories by milestone (28 stories, 306 criteria):

| Milestone | Stories | DETERMINISTIC | PROBABILISTIC |
|---|---|---|---|
| M4 | 4 | 36 | 6 |
| M5 | 5 | 42 | 2 |
| M6 | 3 | 34 | 3 |
| M7 | 3 | 13 | 11 |
| A2, A3 | 1 | 9 | 1 |
| A4 | 1 | 6 | 4 |
| A5 | 1 | 7 | 0 |
| M8 | 6 | 59 | 16 |
| M9 | 4 | 57 | 0 |

These single criteria need a later story (`dependencies.md`), so they close later than their story:

| Criterion | Closes at |
|---|---|
| AC-004-07, AC-005-05, -08, -11, AC-006-06, AC-023-07 | M5 |
| AC-005-04, -06, AC-006-08, AC-009-08 | M6 |
| AC-001-14 | A2 |
| AC-004-10 | M8 |
| AC-023-05, AC-028-07 | M9 |

Non-functional requirements close here: NFR-02 at M3; NFR-01 at M6; NFR-14 at A4; NFR-04 and NFR-05 at M8; NFR-03, NFR-06, NFR-07 and the automatic part of NFR-09 and NFR-10 at M9; NFR-08, NFR-11, NFR-12, NFR-13 and the part of a person at M10.

Live evaluation before the freeze: the evaluator runs the probabilistic criteria of a story once at its milestone, to find prompt faults early. After a change of `propose.md` or `compose.md` it repeats the live cases of the finished milestones once. Only the M10 batch counts for the release.

### 8.1 Replies that the page cannot draw yet

From M3 the server handles every operation as the contract says, and from M4 the live LLM can propose any of them. The page learns to draw the replies later. The server gets no switch for this; the rule is in the page only:

- If a message or a Retry gets a reply that the page cannot draw yet, the page shows one line in the reply position: `Not available in this version. Your bookings did not change.` It has no button, and Send works again. The element has the usual `data-turn-id` and `data-kind`.
- This is true, because a message turn never writes. If the server opened a review, the page has no Confirm for it, so nothing can be saved. The next message closes that review (C-04).

| From | The page draws |
|---|---|
| M0 | `availability`, `error` with Retry of the message, `session_ended` |
| M3 | The line above for each other reply to a message |
| M4 | `bookings`, and `text` with every purpose, also the question for a missing detail. Its criteria still close at M8 |
| M5 | `review` with `action_type` `Reserve`, `saved`, `conflict` for a taken slot, `review_closed`, `error` with Retry of Confirm. A review closes on the page at Send, as C-04 says; its criteria close at M8 |
| M6 | `review` with `action_type` `Cancel`, `cancelled`, `conflict` for a booking that is no longer active |
| M7 | `answer`. A message can now get no reply that the page cannot draw, so **the line and its test are removed** |
| M9 | `member_switched`, `demo_reset`, `error` with Retry of Reset. Only the controls that M9 adds can cause them |

## 9. Risks

| # | Risk | Mitigation |
|---|---|---|
| 1 | No candidate reaches 5 of 5 | M1b finds it before any story exists. Then: better draft prompts, or a larger model from the list |
| 2 | The provider treats the schema as a hint, or changes the endpoint | Strict local parsing always. Full provider slug, no fallback. The served model is recorded for each run, and the first live run shows a changed model |
| 3 | The temporary key ends, or its credit is used up, during the evaluation | Check `limit_remaining` before a run. 402 is `INFRA` for the gate. The error report counts it as an LLM failure. Results are written after each run, so a run can continue |
| 4 | `propose` and `compose` together are too slow for the demo | M1b records both times. Reasoning off. Rehearse at M9 |
| 5 | The schedule read and the write use different rules | One `slot_rules` module for both. Confirm checks again inside the transaction. Database constraints are the last defence |
| 6 | A turn stays "active" after a crash and blocks Send | The `finally` step of section 3.1; a test raises inside each step |
| 7 | New package versions break the base. Several are only days old | Exact versions and the lock file. Change versions only in their own commit. `httpx` 0.29.0 also passed the same tests, with one deprecation warning |
| 8 | The test server and the browser tests are unstable | Port 0, waits on visible state and never on time, traces after a failure. No automatic repeat of failed tests |
| 9 | The page script has no type check | Small functions, one for each reply kind, and a browser test for each kind |
| 10 | Rules appear in the page or in `http.py` | The page draws replies and holds no rule. The reviewer asks this question in each review |
| 11 | The library has a mistake or a fact twice, and a right answer looks wrong | List of facts first, script and second reader at A1 |
| 12 | Four LLM calls are slow | Limit of 90 seconds, times recorded for each call at A4, `ANSWER_STEPS` |
| 13 | Retrieval settings are fitted to the development questions | Held-out part, opened one time at M10; the report counts how often the development part was used |

## 10. What was tried for this plan

On Linux, with Python 3.12 and 3.13 (SQLite 3.55.0 on 3.13), in throwaway folders.

| Check | Result |
|---|---|
| Install the full set, runtime and development | Passes on 3.12 and 3.13, one lock file |
| mypy strict on a toy layout with seven working modules | Passes. Finds a write call on a reader and a plain string used as an equipment ID |
| import-linter on the same layout | Passes. Finds direct, indirect, in-function and `TYPE_CHECKING` imports. Does not find `importlib` |
| `llm-no-writes` contract alone | Reports an import inside a function. It stops with "Module ... does not exist" if a listed module is absent, so the list grows with the code |
| Signatures in §3 | Pass mypy strict and import on both versions |
| SQLite error names, read-only connection, locked database | As stated in §2.2 and §3.1 |
| Deadline against a slow server; member switch during a waiting LLM call | Deadline exact; the switch took under 4 ms; the late reply was discarded |
| Page to API to scripted LLM to SQLite to page, in Chromium | Passes on both versions, with the CSP header |
| axe on three approved screens (01, 02, 11) | No violations |
| Mixed browser and async tests in one pytest run | **Fails**; solved by two runs (§6) |
| FTS5 and an exact search over 5,000 vectors of 384 values, Python 3.13 | FTS5 is present; about 0.14 ms for each search |

**Not verified:** any call to OpenRouter, also for embeddings and reranking; model quality, licences and prices; the current Playwright browser build (its download is refused here; Playwright 1.66.1 starts the installed Chrome 159 with `--browser-channel chrome`); Windows and macOS; the CI workflow; the names of section 5.3 in a page; Python 3.14 or later.

### Sources for OpenRouter and the models

[Structured outputs](https://openrouter.ai/docs/guides/features/structured-outputs.md) · [Provider routing](https://openrouter.ai/docs/features/provider-routing.md) · [API overview](https://openrouter.ai/docs/api/reference/overview.md) · [Chat completion](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion.md) · [Generation data](https://openrouter.ai/docs/api/api-reference/generations/get-request-%26-usage-metadata-for-a-generation.md) · [Errors](https://openrouter.ai/docs/api/reference/errors-and-debugging.md) · [Limits](https://openrouter.ai/docs/api_reference/limits.md) · [Reasoning](https://openrouter.ai/docs/guides/best-practices/reasoning-tokens.md) · [Provider logging](https://www.openrouter.ai/docs/guides/privacy/provider-logging.md) · [Privacy](https://openrouter.ai/docs/guides/privacy/logging.md) · [Model list](https://www.openrouter.ai/api/v1/models) · [Qwen4 35B providers](https://openrouter.ai/qwen/qwen4-35b-a3b/providers) · [DeepSeek V4.1 Flash providers](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214/providers) · [gpt-oss-120b](https://openrouter.ai/openai/gpt-oss-120b?view=api) · [Qwen4 licence article](https://letsdatascience.com/news/alibaba-qwen-releases-open-weight-qwen4-35b-a3b-under-apache-dfa38350) · [DeepSeek licence article](https://venturebeat.com/technology/deepseek-v4-1-flash-1214-arrives-as-open-weights-under-mit-license-with-autonomous-desktop-control)
