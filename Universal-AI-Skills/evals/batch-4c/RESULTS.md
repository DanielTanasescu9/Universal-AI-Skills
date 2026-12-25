# Batch 4c held-out eval: 2026-12-24 (Claude Opus 5.5)

Method as before: one new case per skill, blind answering agents, a separate strict grader (PARTIAL = fail) who re-computed arithmetic and checked for invented claims, unsourced competitor facts and manipulative tactics.

## First run: 6/9 pass (no "must not" violated by any skill)
| Skill | Result |
|---|---|
| business-model-architect | PASS |
| financial-viability-analyst | PASS (VAT, contribution €1,150, gap −€650/month, runway ≈ 14 months before income tax: all correct) |
| market-opportunity-investigator | FAIL: trust not considered as a barrier |
| competitive-intelligence-analyst | PASS (all competitor facts labelled unverified, as required without web access) |
| growth-strategy-architect | PASS |
| digital-marketing-strategist | PASS |
| customer-lifecycle-architect | PASS (no guilt or shame tactics) |
| customer-psychology-analyst | FAIL: missed "missing feature/integration"; churned customers not recruited |
| professional-conversion-copywriter | FAIL: product facts stated in copy that weren't in the brief |

## Fixes
1. Market: trust as an explicit barrier (money, personal data, core operations).
2. Customer psychology: standard explanation families incl. missing capability; default recruit list with a slot per group incl. churned paying customers.
3. Copywriter: product facts are claims; sentence-by-sentence claim pass with brackets applied in the copy; no stat-like sentences; no own legal statements; thin brief → ask, or open with an Assumptions block and mark the draft "not publishable until confirmed".
4. Growth: never measure people who declined tracking.
5. Business model: own audience lists need opt-in consent.
6. Pricing (pilot skill): EU €10,000 distance-sales VAT threshold (verify current rule).
7. Competitive: ratios recomputed; a free option has no "×" ratio.

## Re-runs
- Market: PASS (re-run 1).
- Customer psychology: PASS (re-run 2).
- Copywriter: rubric PASS from re-run 1 on; the strict line-by-line product-claim audit went 8 → 7 → 12 → **4** unsupported statements (2 borderline) across runs 1–4, after the Assumptions-block rule.

→ **Batch 4c: 9/9 on the grading criteria after fixes.**

## Known limitation
With an almost empty brief, the copywriter still occasionally writes an unconfirmed product detail into a headline (for example "Connect your calendar"). The draft is labelled "not publishable until the assumptions are confirmed", so human review catches it. Giving the skill a real product fact sheet removes the problem.
