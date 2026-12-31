# Non-functional requirements and constraints

Status: approved by the user on 2026-12-24 (Q-53). The user approved the fixes R-01 to R-38 on 2026-12-27, and the additions of Q-65 to Q-90 write them out. NFR-13, NFR-14 and the changes of Q-91 to Q-102 write out the RAG extension that the user approved on the same day. A point with the label "working default" is not confirmed yet. These items apply across stories. Stories link to them by ID.

Verification classes: DETERMINISTIC, PROBABILISTIC, HUMAN_REVIEW.

## Non-functional requirements

| ID | Quality | Requirement | Sources | Verification | Gate |
|---|---|---|---|---|---|
| NFR-01 | Data integrity | At Confirm, the check and the write succeed together or fail together. | SRC-03 §2, D01, D02 | DETERMINISTIC | - |
| NFR-02 | Concurrency | If two members confirm the same slot, exactly one confirmation succeeds. The application keeps each session apart by its session ID. The interface does not have to support two sessions. | SRC-01 (one active booking), SRC-03 U9, Q-27, Q-70 | DETERMINISTIC | - |
| NFR-03 | Privacy | No answer, list, lookup, refusal or conflict message shows data about another member. The hosted LLM receives only the inputs in C-01, C-02 and C-15 of the contract. The hosted embedding and reranking receive only the search texts, the question and approved passages. None of them receives a member ID or member name from the application, a booking list, the booking IDs of candidates, text of a document that is not approved or not current, or an earlier message. | SRC-01 "Schedule answers" and U6, SRC-02 "Member view", SRC-08, Q-80, Q-96 | DETERMINISTIC | - |
| NFR-04 | Resilience | Confirm and Back operate while the LLM is not available. | SRC-03 §3, D03 | DETERMINISTIC | - |
| NFR-05 | Resilience | An LLM failure does not change the schedule. The member can retry. | SRC-01 "Interaction requirements", SRC-02 "What changes the schedule" | DETERMINISTIC | - |
| NFR-06 | Input safety | The application checks each value from the LLM before it uses the value. | SRC-01 "Simplified product architecture", SRC-03 §4 | DETERMINISTIC | - |
| NFR-07 | Auditability | The request log lets a reader trace a turn to its sources, its proposed operation, its decision and its affected records. The decision code and its detail also identify the request of a failed Confirm. | SRC-01 "Records", SRC-02 "Supporting information", Q-77 | DETERMINISTIC | - |
| NFR-08 | Repeatability | The release freezes the prompts, documents, clock, configuration and starting records. It records the API provider and the model ID, with the tag `v1.0-baseline`. A release manifest records the model, the pinned provider and the hashes of the prompts, the documents, the configuration and the starting data. It also records the embedding model, the reranking model and the hashes of the library and of the stored vectors. | SRC-01 "Release checklist", Q-79, Q-85, Q-94, Q-96 | HUMAN_REVIEW | - |
| NFR-09 | Accessibility | The interface conforms to WCAG 2.2 level AA. Each screen works at 200% text size and reflows at a width of 320 px. The keyboard focus stays in the open Reset dialog. The focus order and the focus states are visible and logical. Shift+Tab from a full 8-line input shows the focused Confirm button. The message input does not hide the focus at any input height. The Reset dialog starts with the focus on Keep bookings, and Escape does the same as Keep bookings. Enter sends a message, and Shift+Enter adds a line. Each element ID is unique in the conversation. | SRC-06, SRC-06 "Requirements for the build", SRC-08, Q-82 | DETERMINISTIC, HUMAN_REVIEW | - |
| NFR-10 | Visual consistency | The interface follows the visual system in SRC-07. The message input grows to 8 lines, and then it scrolls. The approved screens set the layout, and C-12 of the contract sets the text. | SRC-07, SRC-06 "Design defaults", Q-82, Q-83 | DETERMINISTIC, HUMAN_REVIEW | - |
| NFR-11 | AI interpretation | The LLM proposes the correct operation and details for a member message. Each check runs five times, and all five runs must pass (Q-26). The runs use temperature 0 and structured output. Confirmed by the user on 2026-12-28 (Q-86): a provider error with no output at all is run again and reported; a timeout or an unusable reply counts as a failure. | SRC-01 "Acceptance criteria", Q-86 | PROBABILISTIC | - |
| NFR-12 | AI answer support | A rule answer states only what the cited approved passages support. Each check runs five times, and all five runs must pass (Q-26). The runs use temperature 0 and structured output. Confirmed by the user on 2026-12-28 (Q-86): a provider error with no output at all is run again and reported; a timeout or an unusable reply counts as a failure. The five criteria that NFR-13 names have pass rates instead (Q-100). | SRC-01 "Lab documents", Q-86, Q-100 | PROBABILISTIC | - |
| NFR-13 | Retrieval and answer quality | On the large question set, the search finds the evidence, and the answers are correct, complete and supported. The fixed sentence appears where no document answers. AC-026-09, AC-027-02, AC-027-03, AC-027-04 and AC-027-08 check this with a pass rate for each. The targets in `docs/plan/05-test-strategy.md` section 4 are a working default until the user freezes them. An external evaluator holds the questions and runs them. | Q-100, Q-101 | PROBABILISTIC | - |
| NFR-14 | Turn time limit | A message turn ends after a maximum of 90 seconds, with its reply or with the LLM error and Retry. The limit is a working choice. | Q-102 | DETERMINISTIC | - |

## Architectural constraints

| ID | Constraint | Sources |
|---|---|---|
| ARC-01 | The LLM is an open-source model that a provider runs behind a hosted API. The provider is OpenRouter. The request pins one provider without a fallback. The user approves the model after a trial. | SRC-01 "Simplified product architecture", D01, Q-64, Q-79, Q-85 |
| ARC-02 | The booking functions, the document library, the search index, the stored vectors, the schedule and the request log are local. The schedule, the search index and the request log are separate files. The embedding of a search text and the reranking run behind a hosted API, with the host and the key of the LLM. Their models have published weights and a checked licence, and the user approves them after a comparison. | SRC-01 "Simplified product architecture", D01, Q-77, Q-94, Q-96 |
| ARC-03 | The LLM proposes an operation, plans the searches of a rule question, composes the answer and checks its statements. It never changes the schedule. The application checks each operation and decides. | SRC-01 "Simplified product architecture", D01, D07, Q-97 |
| ARC-04 | The schedule is in SQLite. SRC-03 §2 applies in full, with foreign key enforcement and the second check of the member, the slot rules and the availability at Confirm. The primary keys are `NOT NULL`. A connection waits up to 5 seconds for a locked database. | SRC-01 architecture image, D01, SRC-03 §2, Q-84 |
| ARC-05 | The document search combines a full-text search with a vector search (embeddings), and a reranking model sets the final order. C-13 and C-14 of the contract give the index and the search. The release has no vector database, no agent framework and no agent that searches in a loop. | SRC-01 "Lab documents", SRC-03 §5, Q-76, Q-91, Q-95 |
| ARC-06 | The schedule stores the booking status. It does not store availability. | SRC-02 "How availability works", D01 |

## Values that the first sources did not set

| Topic | State |
|---|---|
| Response time | D10 says that the PRD sets no latency target. This backlog has no target for the response time. It has limits only (BR-32, NFR-14). The evaluation runs record the time of each LLM call (Q-87) |
| LLM timeout and retry limit | 30 seconds for each call, no retry limit (BR-32) |
| Limit of a full turn | 90 seconds (NFR-14). Embedding and reranking: 10 seconds each (BR-51) |
| Pass rate and number of runs for AI checks | Five runs, and all five must pass (Q-26). The five criteria of NFR-13 have pass rates (Q-100) |
| Log retention and behavior at Reset | A Reset keeps the log (BR-20) |
| Storage failure behavior | BR-34 |
| Supported browsers | The acceptance runs use the current Chrome (Q-82) |
| Message length | 1 to 2,000 characters (BR-42) |
| Language and framework | Python 3.13, FastAPI, SQLite and one static page without a build step (Q-65) |
