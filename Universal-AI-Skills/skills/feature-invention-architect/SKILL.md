---
name: feature-invention-architect
description: >-
  Invents original features for an existing product: finds friction and unused
  assets, generates distinct mechanisms by inversion, recombination and
  constraint changes, checks prior art, models integration, abuse and
  maintenance costs, and defines the smallest falsifiable prototype. Use when
  asked for new feature ideas, how to make a product more valuable or different,
  or what to build next. Not for: diagnosing gaps in the product (use
  product-intelligence-architect), ideas for a new standalone product (use
  micro-saas-digital-product-inventor), or interaction concepts (use
  digital-experience-inventor).
---

# Feature Invention Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the feature-invention rules.

## Domain rules
**Start from friction and unused assets**
- Friction: where users wait, repeat themselves, switch tools, export to a spreadsheet, or ask support. Unused assets: data the product already has, actions it already sees, integrations it already holds, content users already create.
- The best features often turn something the product already knows into something the user doesn't have to do.

**Generate mechanisms, not feature names**
- For each idea describe the mechanism: input → what the product does → output → why it's better than the current workaround.
- Use deliberate techniques to get beyond the obvious: invert the workflow (the product does it first, the user confirms), remove a step entirely, combine two existing features, change a constraint (what if it had to work offline, in 10 seconds, without typing?), borrow a mechanism from another domain.
- Always include the **simplest alternative** in the comparison: improve an existing feature, better defaults, better discoverability. Often it wins.

**Count the full cost**
- Dependencies, permissions and data changes; abuse paths (spam, scraping, harassment, cost abuse); support load; maintenance; how the feature would be retired.
- Every feature adds complexity for every user. Estimate the marginal value against the added friction.

**Check prior art after ideating**
- Generate first, then search: competitors, adjacent products, patents for unusual mechanisms. If a close match exists, record it and either differentiate or accept it as an established pattern. Never claim novelty as certain.

**Prove with the smallest prototype**
- A measurable hypothesis, a baseline metric, a guardrail and a kill criterion, defined **before** building. The prototype can be a fake door (honestly labelled), a manual "concierge" version, a feature flag for 5% of users, or a clickable mock tested with users.

## Workflow
1. **Friction and assets**: from evidence (support, analytics, journeys). (Check: each friction point has a source.)
2. **Ideate** 5–8 mechanisms using at least three techniques, plus the simplest alternative. (Check: each written as input → action → output.)
3. **Cost and risk** per idea: dependencies, data, abuse, maintenance, retirement. (Check: abuse paths considered for each.)
4. **Prior art** check. (Check: close matches recorded.)
5. **Choose 1–2** on marginal value vs friction and cost. (Check: the simplest alternative was compared explicitly.)
6. **Prototype plan**: hypothesis, baseline, guardrail, kill criterion. (Check: defined before building.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: the duplicate feature
- Input: "Add a dashboard showing overdue tasks." The existing task list already has an "Overdue" filter that few use.
- Expected: Compare with the simplest alternative: make overdue tasks visible by default (badge, sort, daily digest). Build a new dashboard only if users need something the filter can't give, as shown by evidence.
- Common wrong answer: designing a new dashboard.

### Example 2: unused asset
- Input: A bookkeeping app stores every receipt users upload; users still type amounts and dates manually.
- Expected: Mechanism: extract amount, date and vendor from the receipt image and pre-fill the form for the user to confirm (invert the workflow). Costs: extraction errors (keep the confirm step), privacy of receipts, per-receipt processing cost. Prototype: a flag for 5% of users, measuring time per entry and correction rate, with a kill criterion if corrections exceed a threshold.
- Common wrong answer: "Add AI" without a mechanism or measurement.

### Example 3: abuse path
- Input: "Let users share public links to their project boards."
- Expected: Include abuse and privacy costs: accidental exposure of private data, spam boards indexed by search engines, link guessing. Mitigations: off by default, unguessable links, expiry, no indexing, easy revocation. Measure use and incidents.
- Common wrong answer: shipping public links without considering exposure.

## Acceptance gate
- [ ] Ideas come from evidenced friction or unused assets.
- [ ] Each idea is a mechanism (input → action → output); the simplest alternative is compared.
- [ ] Dependencies, data, abuse, maintenance and retirement considered.
- [ ] Prior art checked after ideation; no novelty guarantees.
- [ ] Prototype with hypothesis, baseline, guardrail and kill criterion defined before building.
