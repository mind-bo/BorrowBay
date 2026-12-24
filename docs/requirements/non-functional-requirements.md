# Non-functional requirements and constraints

Status: approved by the user on 2026-12-24 (Q-53). These items apply across stories. Stories link to them by ID.

Verification classes: DETERMINISTIC, PROBABILISTIC, HUMAN_REVIEW.

## Non-functional requirements

| ID | Quality | Requirement | Sources | Verification | Gate |
|---|---|---|---|---|---|
| NFR-01 | Data integrity | At Confirm, the check and the write succeed together or fail together. | SRC-03 §2, D01, D02 | DETERMINISTIC | - |
| NFR-02 | Concurrency | If two members confirm the same slot, exactly one confirmation succeeds. | SRC-01 (one active booking), SRC-03 U9 | DETERMINISTIC | - |
| NFR-03 | Privacy | No answer, list, lookup, refusal or conflict message shows data about another member. | SRC-01 "Schedule answers" and U6, SRC-02 "Member view", SRC-08 | DETERMINISTIC | - |
| NFR-04 | Resilience | Confirm and Back operate while the LLM is not available. | SRC-03 §3, D03 | DETERMINISTIC | - |
| NFR-05 | Resilience | An LLM failure does not change the schedule. The member can retry. | SRC-01 "Interaction requirements", SRC-02 "What changes the schedule" | DETERMINISTIC | - |
| NFR-06 | Input safety | The application checks each value from the LLM before it uses the value. | SRC-01 "Simplified product architecture", SRC-03 §4 | DETERMINISTIC | - |
| NFR-07 | Auditability | The request log lets a reader trace a turn to its sources, its proposed operation, its decision and its affected records. | SRC-01 "Records", SRC-02 "Supporting information" | DETERMINISTIC | - |
| NFR-08 | Repeatability | The release freezes the prompts, documents, clock, configuration and starting records. It records the API provider and the model ID, with the tag `v1.0-baseline`. | SRC-01 "Release checklist" | HUMAN_REVIEW | - |
| NFR-09 | Accessibility | The interface conforms to WCAG 2.2 level AA. Each screen works at 200% text size and reflows at a width of 320 px. The keyboard focus stays in the open Reset dialog. The focus order and the focus states are visible and logical. Shift+Tab from a full 8-line input shows the focused Confirm button. | SRC-06, SRC-06 "Requirements for the build", SRC-08 | DETERMINISTIC, HUMAN_REVIEW | - |
| NFR-10 | Visual consistency | The interface follows the visual system in SRC-07. The message input grows to 8 lines, and then it scrolls. | SRC-07, SRC-06 "Design defaults" | DETERMINISTIC, HUMAN_REVIEW | - |
| NFR-11 | AI interpretation | The LLM proposes the correct operation and details for a member message. Each check runs five times, and all five runs must pass (Q-26). | SRC-01 "Acceptance criteria" | PROBABILISTIC | - |
| NFR-12 | AI answer support | A rule answer states only what the cited approved passages support. Each check runs five times, and all five runs must pass (Q-26). | SRC-01 "Lab documents" | PROBABILISTIC | - |

## Architectural constraints

| ID | Constraint | Sources |
|---|---|---|
| ARC-01 | The LLM is an open-source model that a provider runs behind a hosted API. The provider is OpenRouter. | SRC-01 "Simplified product architecture", D01, Q-64 |
| ARC-02 | All other parts are local: document search, booking functions, schedule and request log. | SRC-01 "Simplified product architecture", D01 |
| ARC-03 | The LLM proposes an operation and composes rule answers. It never changes the schedule. The application checks each operation and decides. | SRC-01 "Simplified product architecture", D01, D07 |
| ARC-04 | The schedule is in SQLite. SRC-03 §2 applies in full, with foreign key enforcement and the second check of the member, the slot rules and the availability at Confirm. | SRC-01 architecture image, D01, SRC-03 §2 |
| ARC-05 | Document search uses keywords. The release does not need embeddings. | SRC-01 "Lab documents", SRC-03 §5 |
| ARC-06 | The schedule stores the booking status. It does not store availability. | SRC-02 "How availability works", D01 |

## Values that the first sources did not set

| Topic | State |
|---|---|
| Response time | D10 says that the PRD sets no latency target. This backlog has no latency requirement |
| LLM timeout and retry limit | 30 seconds for each call, no retry limit (BR-32) |
| Pass rate and number of runs for AI checks | Five runs, and all five must pass (Q-26) |
| Log retention and behavior at Reset | A Reset keeps the log (BR-20) |
| Storage failure behavior | BR-34 |
| Supported browsers | No source |
