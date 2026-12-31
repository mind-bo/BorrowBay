# Status of all milestones

Index of the proof. The coordinator updates a line in the same commit as the results of the milestone. M0, A1, M1a, M1b, M2, M3, M4, M5, M6, M7, A2, A3, A4, A5, M8, M9 and M10 are accepted. The release is `v1.0-baseline` at `1b032e4`.

| Milestone | Branch | State | Commit checked | Accepted on, tag | Verdicts: reviewer, evaluator | Criteria passed | Summary |
|---|---|---|---|---|---|---|---|
| [M0](../docs/roadmap/M0.md) | `m0-walking-skeleton` | accepted | `e7881f6` | `m0-accepted` | PASS, PASS | none close here | [summary](m0-walking-skeleton/summary.md) |
| [M1a](../docs/roadmap/M1a.md) | `m1a-llm-client` | accepted | `4a96153` | `m1a-accepted` | PASS, PASS | none close here | [summary](m1a-llm-client/summary.md) |
| [M1b](../docs/roadmap/M1b.md) | `m1b-model-trial` | accepted | `ce2a224` | `m1b-accepted` | PASS, PASS | none close here | [summary](m1b-model-trial/summary.md) |
| [M2](../docs/roadmap/M2.md) | `m2-schedule` | accepted | `4f5a726` | `m2-accepted` | PASS, PASS | none close here | [summary](m2-schedule/summary.md) |
| [M3](../docs/roadmap/M3.md) | `m3-turns-and-search` | accepted | `21428bd` | `m3-accepted` | PASS, PASS | NFR-02 | [summary](m3-turns-and-search/summary.md) |
| [M4](../docs/roadmap/M4.md) | `m4-schedule-answers` | accepted | `9018c21` | `m4-accepted` | PASS, PASS | 31 of 31 | [summary](m4-schedule-answers/summary.md) |
| [M5](../docs/roadmap/M5.md) | `m5-reservations` | accepted | `125a506` | `m5-accepted` | PASS, PASS (second round) | 49 of 49 | [summary](m5-reservations/summary.md) |
| [M6](../docs/roadmap/M6.md) | `m6-cancellations` | accepted | `f6d2bb8` | `m6-accepted` | PASS, PASS (second round) | 41 of 41 | [summary](m6-cancellations/summary.md) |
| [M7](../docs/roadmap/M7.md) | `m7-rule-answers` | accepted | `8e53cba` | `m7-accepted` | PASS, PASS | 23 of 23 | [summary](m7-rule-answers/summary.md) |
| [A1](../docs/roadmap/A1.md) | `a1-document-library` | accepted | `b401ac0` | `a1-accepted` | PASS, PASS | none close here | [summary](a1-document-library/summary.md) |
| [A2](../docs/roadmap/A2.md) | `a2-passages-and-index` | accepted | `f38ee06` | `a2-accepted` | PASS, PASS (second round) | 5 of 5 | [summary](a2-passages-and-index/summary.md), [comparison](a2-passages-and-index/report.md) |
| [A3](../docs/roadmap/A3.md) | `a3-hybrid-retrieval` | accepted | `ac88d48` | `a3-accepted` | PASS, PASS (third round) | 6 of 6 | [summary](a3-hybrid-retrieval/summary.md), [comparison](a3-hybrid-retrieval/report.md) |
| [A4](../docs/roadmap/A4.md) | `a4-reasoned-answers` | accepted | `8e96dd0` | `a4-accepted` | PASS, PASS (second round) | 11 of 11 | [summary](a4-reasoned-answers/summary.md), [comparison](a4-reasoned-answers/report.md) |
| [A5](../docs/roadmap/A5.md) | `a5-answer-evidence` | accepted | `27a104a` | `a5-accepted` | PASS, PASS | 6 of 6 | [summary](a5-answer-evidence/summary.md), [report](a5-answer-evidence/report.md) |
| [M8](../docs/roadmap/M8.md) | `m8-conversation` | accepted | `77d20a5` | `m8-accepted` | PASS, PASS | 76 of 76 | [summary](m8-conversation/summary.md) |
| [M9](../docs/roadmap/M9.md) | `m9-demo-control-and-log` | accepted | `50ffb42` | `m9-accepted` | PASS, PASS | 59 of 59 | [summary](m9-demo-control-and-log/summary.md) |
| [M10](../docs/roadmap/M10.md) | `m10-release` | accepted | `1b032e4` | `m10-accepted`, `v1.0-baseline` | PASS, PASS | 306 of 306 | [summary](m10-release/summary.md) |

**States:** not started, building, in review, waiting for the user, accepted.

"Criteria passed" counts the story criteria that close in the milestone, with evidence of the external evaluator. Tasks, NFRs and U-cases are in the summary. For M10, the summary has all 306 criteria again, U1 to U15 and the journey.

Starting point: branch `baseline`, tag `baseline-v2`. Rules: [README.md](README.md). Plan: [ROADMAP.md](../docs/roadmap/ROADMAP.md).
