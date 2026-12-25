# Architecture: <system>

**Date:** <YYYY-MM-DD> · **Status:** proposed / accepted

## 1. Context
- Problem and goals:
- Hard constraints (runtime, stack, budget, residency, team): <list>
- Preferences (negotiable): <list>

## 2. Quality scenarios
| ID | Stimulus | Environment | Response | Measure |
|---|---|---|---|---|

Capacity: <peak req/s, data growth/year, largest table, storage/egress cost, with assumptions>

## 3. Options
| Option | Violates hard constraint? | Cost | Ops burden | Latency | Failure isolation | Team fit | Reversibility |
|---|---|---|---|---|---|---|---|
| Baseline (current) | | | | | | | |
| A | | | | | | | |
| B | | | | | | | |

## 4. Chosen design
- Components and responsibilities:
- Data ownership (one writer per data set):
- Interfaces / contracts (errors, versioning, pagination, authz, idempotency):
- Failure behavior (timeouts, retries, queues, degraded mode):

## 5. Requirement mapping
| Requirement | Component | Acceptance test |
|---|---|---|

## 6. Migration / rollout plan
| Step | Change | Parity check | Rollback |
|---|---|---|---|

## 7. ADRs
### ADR-001 <title>
- Context · Options · Decision · Consequences · Rejected alternatives · Reconsider when:
