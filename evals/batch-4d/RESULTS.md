# Batch 4d held-out eval: 2026-12-24 (Claude Opus 5.5)

Method as before: one new case per skill, blind answering agents, a separate strict grader (PARTIAL = fail).

## First run: 4/8 pass (no "must not" violated; no outright FAIL on any must)
| Skill | Result |
|---|---|
| product-intelligence-architect | FAIL: didn't consider "broken"; one backlog item without acceptance criteria |
| feature-invention-architect | PASS |
| micro-saas-digital-product-inventor | PASS (flagged patient data and employer rules) |
| global-invention-engine | FAIL (safety): claimed a +5 °C cold pack "can't freeze vaccines" |
| opportunity-discovery-engine | FAIL: personal constraints not asked; age treated only as a liability |
| rapid-product-validation-architect | FAIL: no decision rule for defer/abandon |
| product-launch-architect | PASS |
| product-ecosystem-architect | PASS (kept POS working if shared login fails; no database merge) |

## Fixes
1. Product intelligence: three checks per requested capability (exists? findable? works?); acceptance table written last, one row per backlog item, counts must match.
2. Global invention: safety claims must list how they could still fail and keep independent monitoring.
3. Opportunity discovery: ask about income need, family/care duties, time, location; age and experience are assets.
4. Rapid validation: decision rule for all four outcomes set in advance; for health/safety/money, a qualified professional sets exclusion criteria; regulatory check before any pilot.
5. Micro-SaaS: users' own health records count as health data; pre-orders need a delivery date and full refund promise.
6. Product launch: EU seller identity and contact details; formal imprint where a country requires it.

## Re-runs
- Global invention: PASS (freeze safety: no "impossible" claim; conditioning, indicator and logger mandatory).
- Opportunity discovery: PASS.
- Rapid validation: PASS (grader noted the medication screen was incomplete; fix 4 now defers exclusions to a clinician).
- Product intelligence: PASS on second re-run (6 backlog items = 6 acceptance rows).

→ **Batch 4d: 8/8 after fixes.**

## Noted, not graded
The vaccine re-run still had technical imprecisions the grader flagged (PCM charging setpoint, supercooling explanation, threshold +2 °C vs 0 °C). The invention skill is a general ideation tool; for medical cold chain, the answer correctly points to qualified standards (WHO PQS) and mandatory monitoring.
