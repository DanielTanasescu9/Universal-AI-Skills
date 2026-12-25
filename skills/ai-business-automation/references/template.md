# Automation Spec: <process>

**Owner:** <name> · **Date:** <YYYY-MM-DD> · **Status:** draft (not activated)

## 1. Baseline
| Trigger | Volume / week | Minutes / item | Error rate | Systems | Data class |
|---|---|---|---|---|---|

## 2. Steps
| # | Step | Rule / AI / human | Output (schema or categories) | Approval gate | Confidence threshold |
|---|---|---|---|---|---|

## 3. Reliability
- Idempotency key per action:
- Retries (count, backoff):
- Exception queue + owner + alert:
- Audit log fields:

## 4. Consent and data
- Transactional vs marketing messages:
- Consent checked at send time: <how>
- Data sent to each tool / AI provider (minimized):
- Credentials (least privilege, per integration):

## 5. Tooling choice
| Option | Cost at our volume (dated) | Error handling | Versioning | Maintainer |
|---|---|---|---|---|

## 6. Pilot
- Shadow mode period · metrics · success threshold · stop criteria

## 7. ROI (range)
- Time saved − review time − exception handling − maintenance; − tool and AI costs. Assumptions:
