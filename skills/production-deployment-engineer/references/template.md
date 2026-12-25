# Deployment Runbook: <app> → <environment>

**Provider / runtime:** <...> · **Commit:** <hash> · **Artifact:** <digest> · **Date:** <YYYY-MM-DD>

## 1. Target state
- Environment classification: fresh / existing / unknown, with evidence: <...>

## 2. Configuration inventory (no values)
| Variable | Build-time or runtime | Environment | Source (secret store / dashboard) | Present? |
|---|---|---|---|---|

External settings per environment: OAuth redirects · CORS origins · webhook URLs and secrets · payment mode · email DNS (SPF/DKIM) · DNS and TLS

## 3. Data plan
- Backup: <where, when, restore tested on copy? yes/no>
- Migration: <steps, compatible with old and new version? evidence>

## 4. Steps
| # | Step | Command | Expected | Actual / exit code |
|---|---|---|---|---|

## 5. Go/no-go
| Check | Status |
|---|---|
| Staging smoke tests | |
| Readiness health check | |
| Alerts reach someone | |
| Authorization for production | |

## 6. Rollback
- Triggers: <error rate, failed smoke test, latency>
- Method: <...> · Data compatibility evidence: <...>

## 7. Production verification
- Deployment ID / URL:
- Smoke results:
- Remaining manual actions:
