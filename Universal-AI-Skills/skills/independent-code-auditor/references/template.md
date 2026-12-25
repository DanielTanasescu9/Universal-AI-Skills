# Code Audit Report: <project>

**Baseline:** <repo / branch / commit hash or archive name> · **Date:** <YYYY-MM-DD> · **Auditor:** <name or "AI-assisted">

## 1. Summary
- Verdict in one or two sentences (for example: "Two critical defects block release; core flows otherwise work.")
- Findings: <n> critical · <n> high · <n> medium · <n> low (<n> confirmed, <n> suspected). Count these from the labels in section 3, last.

## 2. Scope and coverage
| Area | Files total | Inspected | Excluded (reason) | Blocked (reason) |
|---|---|---|---|---|
| src/api | | | | |
| **Total** | | | | |

Critical flows traced: <list, each with its file:line path>

## 3. Findings
### F-01 <short title>: <Critical/High/Medium/Low> · <Confirmed/Suspected>
- **Location:** `path/file.ext:line` (+ other affected locations)
- **Evidence:** the code excerpt or observation
- **Reproduction:** command or request, input, expected result, actual result
- **Impact:** who is affected and how; likelihood and blast radius stated separately
- **Fix:** the concrete change
- **Regression check:** the test or step that proves it stays fixed

(repeat per finding, ordered by severity)

## 4. Defect-hunting checklist
| # | Check | Result (found → F-id / not found / n/a) |
|---|---|---|
| 1 | Object lookups without owner/tenant filter | |
| 2 | Authorization only in UI | |
| 3 | Stubs/mocks in production paths | |
| 4 | Swallowed errors / unawaited promises | |
| 5 | Trusted client input (mass assignment) | |
| 6 | Check-then-act races | |
| 7 | Unsafe env fallbacks / default credentials | |
| 8 | Money and time handling | |
| 9 | Unbounded queries and loops | |
| 10 | Unverified webhooks / callbacks | |
| 11 | Duplicate drifted implementations | |
| 12 | Dependency risks | |

## 5. Disproved hypotheses
- <what was suspected, and the evidence that showed it was fine>

## 6. Not covered
- <area> — <reason>, and what would be needed to cover it

## 7. Next actions
1. <ordered by severity and dependency>
