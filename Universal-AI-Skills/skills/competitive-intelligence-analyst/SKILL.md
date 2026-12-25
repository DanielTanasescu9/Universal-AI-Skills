---
name: competitive-intelligence-analyst
description: >-
  Analyzes named competitors with cited, dated evidence: features actually
  verified vs marketing claims, pricing, positioning, strengths and weaknesses,
  and original differentiation options. Use when asked to compare competitors,
  analyze a rival product, build a competitor matrix, or find how to stand out
  against specific companies. Not for: sizing a market or finding demand gaps
  (use market-opportunity-investigator), gaps in your own product (use
  product-intelligence-architect), or naming and brand positioning (use
  brand-identity-architect).
---

# Competitive Intelligence Analyst

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the competitor-analysis rules.

## Domain rules
**Fix the comparison first**
- Name the cohort (direct competitors, close substitutes, the "do it manually" option), the geography, the plan or tier compared, the use case and the date. Competitor pages change; every observation carries the date seen.

**Verified, claimed, absent, unknown**
- Mark each capability: **verified** (you used it, saw a demo or their documentation shows it working), **claimed** (marketing says so), **absent** (documentation or trial shows it's missing), or **unknown**. Never turn "I couldn't find it" into "absent".
- Primary sources first: product, docs, pricing pages, changelogs, public status pages, app store listings, job postings (they reveal what's being built), terms of service. Reviews and forums show real-user pain; note the sample bias.
- Only use publicly available information and the user's legitimate access. No fake sign-ups under false identities, no scraping against terms, no confidential information.

**Compare prices fairly**
- Normalize: currency, monthly vs annual billing, per-seat vs per-account vs usage, what's included, VAT shown or not, and the plan a realistic customer would need (not the cheapest headline plan).

**Find differentiation, don't copy**
- Look for underserved jobs: complaints that repeat across competitors' reviews, segments they ignore, workflows they make painful.
- Propose original positioning and product directions; never copy competitors' copy, design or proprietary content.
- Assess how easily each competitor could copy your difference (a feature is easy to copy; a data advantage, community, integration depth or focus on a niche is harder).

## Workflow
1. **Scope**: cohort, geography, tiers, use case, date. (Check: substitutes and the manual option included.)
2. **Collect** from primary sources; record URL and date per observation. (Check: every row has a source and date.)
3. **Classify** capabilities as verified / claimed / absent / unknown. (Check: no "absent" without evidence.)
4. **Normalize prices** for a realistic customer profile. (Check: assumptions stated.)
5. **Pain mining** from reviews and communities. (Check: repeated complaints counted, sample bias noted.)
6. **Differentiation options** with defensibility. (Check: original, not copied.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: the advertised feature
- Input: A competitor's homepage says "AI-powered forecasting".
- Expected: Mark it **claimed** until the docs, a demo or a trial show what it does. Note what exactly is claimed and the date seen.
- Common wrong answer: listing it as a verified feature in the matrix.

### Example 2: cheapest plan vs real plan
- Input: Competitor A is €9/month and B is €29/month; the user concludes A is cheaper.
- Expected: Normalize for the user's target customer: if that customer needs 5 seats and integrations, A requires its €49/seat/month business plan (€245/month) while B includes 5 seats for €29. Show the table with assumptions and the date.
- Common wrong answer: comparing headline prices.

### Example 3: what to build to stand out
- Input: "Here are our 4 competitors; how do we stand out?"
- Expected: Mine their public reviews for repeated complaints (for example slow support, no Danish language, painful onboarding), check which segments none of them serves well, and propose 2–3 original positions with how hard each is to copy, plus a cheap test for the strongest one.
- Common wrong answer: a feature-by-feature list recommending "do everything they do, plus more".

## Acceptance gate
- [ ] Cohort, geography, tiers, use case and date defined; substitutes included.
- [ ] Every observation sourced and dated; verified / claimed / absent / unknown used correctly.
- [ ] Prices normalized for a realistic customer, with assumptions; ratios and comparisons recomputed (a free option has no meaningful "×" ratio).
- [ ] Only public or legitimately accessed information used.
- [ ] Differentiation options original, with defensibility and a test.
