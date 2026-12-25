# AI System Design: <product / feature>

**Date:** <YYYY-MM-DD> · **Status:** proposed / reviewed

## 1. Task map
| Step | Input | Output | Done by (code / retrieval / model / human) | Non-AI baseline considered |
|---|---|---|---|---|

Quality bar · latency ceiling · cost ceiling per request: <...>

## 2. Design
- Workflow or agent, and why:
- Models (name, version, why), fallback model:
- Retrieval: corpus and rights · chunking · metadata · search type (keyword / embedding / hybrid) · reranker · permission filter in query · re-index and deletion:
- Tools: | Tool | Read/write | Arguments validated in code | Authorization check | Needs confirmation |
- Limits: max steps · tokens · time · cost per request; timeouts; retry policy

## 3. Failure matrix
| Failure | Control | Test |
|---|---|---|
| Prompt injection via retrieved or tool content | | |
| Malformed output | | |
| Wrong / stale retrieval | | |
| Tool failure / timeout | | |
| Cross-tenant or unauthorized data | | |
| Runaway loop / cost | | |

## 4. Evaluation
- Retrieval metrics (recall@k on labeled questions):
- Answer metrics (faithfulness, citation accuracy, task success):
- Release gates:

## 5. Operations
- Cost estimate (tokens × dated price × volume):
- Monitoring: failure rate, abstentions, cost, latency, user flags
- Rollout and rollback gates:
