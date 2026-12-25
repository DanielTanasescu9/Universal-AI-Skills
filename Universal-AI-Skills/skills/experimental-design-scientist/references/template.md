# Experiment Protocol: <name>

**Version:** <> · **Date written (before data):** <YYYY-MM-DD> · **Owner:** <>

## 1. Decision and hypothesis
Decision this informs: <> · Hypothesis: <falsifiable statement> · Falsified if: <result>

## 2. Outcomes
| Role | Name | Exact definition (event, window, population) | Smallest worthwhile effect |
|---|---|---|---|
| Primary | | | |
| Secondary | | | |
| Guardrail | | | must not worsen by > <> |

## 3. Design
Unit of randomization: <> · Unit of analysis: <same / cluster model> · Method: <seeded / hash of ID; strata> · Control: <> · Threats: <interference, novelty, seasonality, leakage>

## 4. Sample size
Command: `python scripts/sample_size.py <...>` · Assumptions: <baseline, variance, alpha, power, ICC> · Result: <n per group, duration> · Reachable: <yes / no → plan>

## 5. Analysis plan (fixed before data)
Test / model: <> · Exclusions: <> · Missing data: <> · Multiple comparisons: <> · Stopping rule: <fixed horizon / sequential with boundaries> · SRM check: `sample_size.py srm` before analysis

## 6. Data schema
| Field | Type | Source | Used for |
|---|---|---|---|

## 7. Decision thresholds
Smallest worthwhile effect: <> · Ship if: <interval vs that effect> · Revise if: <> · Stop if: <>  (must agree with the smallest worthwhile effect)

## 8. Ethics and approvals
Consent: <> · Data protection: <> · Review board: <needed / not needed, why>

## 9. Deviations log
| Date | Deviation | Reason | Effect on conclusions |
|---|---|---|---|
