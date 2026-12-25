# Release Decision: <product> <version>

**Candidate:** <commit hash / artifact digest> · **Target:** <environment> · **Date:** <YYYY-MM-DD> · **Decider:** <name>

## Decision: GO / GO WITH CONDITIONS / NO-GO
<one or two sentences>

## Gate evidence
| Gate | Required? | Status (pass / fail / waived / not run) | Evidence for THIS candidate | Notes |
|---|---|---|---|---|
| Critical journeys | | | | |
| Security (authz, isolation, secrets, advisories) | | | | |
| Data integrity (migration rehearsal, backup restore tested) | | | | |
| Deployment and rollback | | | | |
| Observability and alerting | | | | |
| Payments / legal / privacy | | | | |

## Test run inspection
- Total tests this run vs previous: <n> vs <n>, explained by: <...>
- Skipped / pending / xfail: <list and reason>

## Independent checks performed
| Check | Command or steps | Result |
|---|---|---|

## Blockers (NO-GO) or conditions (GO WITH CONDITIONS)
| Item | Owner | Deadline | Evidence that clears it |
|---|---|---|---|

## Waivers
| Gate | Risk owner | Reason | Expiry | Compensating control |
|---|---|---|---|---|

## Residual risk
- <item>
