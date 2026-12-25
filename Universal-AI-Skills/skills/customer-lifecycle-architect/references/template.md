# Lifecycle Design: <product>

**Date:** <YYYY-MM-DD> · **Audience countries:** <...> (consent rules checked: <date>)

## 1. States and events
| State | Entered by event | Event definition | Exit events |
|---|---|---|---|

Event record fields: event ID · customer ID · type · occurred at · received at · source · consent version

## 2. Flows
| Flow | Trigger | Goal (one action) | Channel | Timing / delay | Stop condition |
|---|---|---|---|---|---|

## 3. Send-time checks
| Check | Applies to | Action if failed |
|---|---|---|
| Still in state | all | skip + log |
| Marketing consent | marketing | suppress + log |
| Refund / cancel / delete | marketing | suppress + log |
| Valid address | all | skip + flag |

## 4. Transactional vs marketing
| Message | Type | Promotion allowed? |
|---|---|---|

## 5. Safety
- Idempotency key · frequency cap · retries · dead-letter owner · escalation path

## 6. Measurement
| Metric | Definition (denominator, window) | Guardrail? |
|---|---|---|
Holdout design:
