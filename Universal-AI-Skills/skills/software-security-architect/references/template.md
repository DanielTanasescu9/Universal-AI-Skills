# Security Review: <app or feature>

**Baseline:** <commit / environment> · **Date:** <YYYY-MM-DD> · **Authorized by:** <owner> · **Guidance used:** <e.g. OWASP ASVS version, framework docs version>

## 1. Summary
- Overall risk in one or two sentences, plus the top 3 actions
- Findings: <n> critical · <n> high · <n> medium · <n> low

## 2. Scope
- In scope: <apps, routes, environments>
- Out of scope: <and why>
- Data classification: <what sensitive data exists: credentials, PII, payment, health…>

## 3. Threat model
| Asset | Actor | Entry point | Threat | Existing control | Gap |
|---|---|---|---|---|---|

Trust boundaries: <browser ↔ API, API ↔ database, API ↔ third parties, jobs ↔ queue>

## 4. Access matrix
| Resource / action | Anonymous | User (own) | Other tenant | Disabled user | Admin | Service | Verified? |
|---|---|---|---|---|---|---|---|
| project: read | deny | allow | deny | deny | allow | allow | passed / failed / not run |
| project: update | | | | | | | |

## 5. Control review
| Area | Status (in place / partial / missing / n/a) | Evidence |
|---|---|---|
| Object-level authorization | | |
| Mass assignment | | |
| Password storage and auth rate limits | | |
| Session / JWT handling | | |
| Cookies and CSRF | | |
| Secrets (bundle, repo, logs) | | |
| Injection (SQL, template, command) | | |
| Output encoding / XSS | | |
| SSRF | | |
| File uploads | | |
| CORS | | |
| Webhook verification | | |
| Rate limits and cost abuse | | |
| Dependencies and supply chain | | |
| Security logging | | |

## 6. Findings
### S-01 <title>: <severity> · <confirmed / suspected>
- **Location:** <file:line / route>
- **Evidence and minimal proof:** <synthetic request, expected vs actual, redacted>
- **Impact / exploitability / exposure:**
- **Remediation:**
- **Retest:**

## 7. Residual risk and not covered
- <item and reason>
