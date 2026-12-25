---
name: market-opportunity-investigator
description: >-
  Investigates whether a market or segment has real, underserved demand: defines
  segment and geography, researches demand signals, substitutes and willingness
  to pay from primary sources, estimates market size ranges with explicit
  assumptions, and checks entry barriers. Use when asked whether there is a
  market for something, how big it is, or which niche is underserved. Not for:
  analyzing named competitors (use competitive-intelligence-analyst), testing
  one specific idea with an experiment (use rapid-product-validation-architect),
  or finding opportunities from your own assets (use
  opportunity-discovery-engine).
---

# Market Opportunity Investigator

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the market-research rules.

## Domain rules
**Define the market by situation, not demographics**
- Segment = who, in what situation, trying to get which job done, with what budget and buying authority. "Small accounting firms with 2–10 staff that file payroll for clients monthly", not "SMEs" or "millennials".
- State the geography and language; markets differ by country (regulation, payment habits, competitors).

**Evidence of demand, ranked by strength**
- Weak: search volume and social engagement (attention, not purchases), surveys of interest, your own enthusiasm.
- Medium: people describing the problem unprompted (forums, reviews of existing tools, support communities), workarounds (spreadsheets, hired help), job postings for the task.
- Strong: **money already being spent** on the problem (existing paid tools, services, budgets), pre-orders, paid pilots, repeat purchases.
- Date every piece of evidence, note where it came from and the selection bias (who posts reviews, who answers surveys).

**Size bottom-up, as ranges**
- Reachable buyers (counted from a real source: business registries, association member lists, app marketplace counts) × plausible adoption × realistic price = annual revenue range. Show each assumption and a low, middle and high case.
- Top-down "1% of a $50B market" figures are not evidence. If quoted, mark them context only.

**Look for reasons it isn't served**
- Barriers to entry: regulation, integrations required, sales cycle length, switching costs, entrenched incumbents, and **trust**: will buyers (and the people on the other side, such as tenants, patients or clients) hand a new provider their money, personal data or core operations? Say what would have to be true for them to.
- "Nobody is doing this" usually means no demand, a hidden barrier, or you haven't found them. Check all three.

**End with a test**
- Define disconfirming evidence in advance and the next affordable test: interviews with the segment, a landing page with real price, a transparent pre-order, a paid pilot. Set thresholds before running it.

## Workflow
1. **Segment**: situation, job, buyer, budget, geography. (Check: specific enough to find 20 real examples.)
2. **Evidence**: collect and rank by strength, dated, with bias noted. (Check: at least some evidence of money spent, or its absence stated.)
3. **Substitutes**: what people use today, including spreadsheets, services and doing nothing. (Check: cost of the current workaround estimated.)
4. **Sizing**: bottom-up ranges with sources. (Check: no top-down figure used as the estimate.)
5. **Barriers and risks**. (Check: "why isn't this served?" answered.)
6. **Verdict and next test** with thresholds. (Check: disconfirming evidence defined.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: lots of searches, no buyers
- Input: A keyword tool shows 40,000 monthly searches for "free invoice template"; the user wants to sell an invoicing app.
- Expected: Search volume shows attention, and "free" signals low willingness to pay. Look for evidence of spending (paid invoicing tools in that segment, their reviews and complaints), then run a transparent paid test (pre-order or paid beta at a real price).
- Common wrong answer: "Huge demand: 40k searches a month."

### Example 2: top-down sizing
- Input: "The global pet market is $300B; if we get 0.1% that's $300M."
- Expected: Replace with bottom-up: for example, the number of independent dog groomers in the target country (from registries or directories) × share likely to adopt × annual price, as a range. Note what the big number hides.
- Common wrong answer: refining the percentage.

### Example 3: "no competitors"
- Input: "Nobody offers software for X, so it's a blue ocean."
- Expected: Check substitutes (spreadsheets, general tools, consultants) and barriers (certification, integrations, tiny budgets). Search in the segment's own language and forums. Present the three explanations: no demand, a hidden barrier, or a real gap, and the test that distinguishes them.
- Common wrong answer: agreeing it's a blue ocean.

## Acceptance gate
- [ ] Segment defined by situation, job, buyer and geography.
- [ ] Evidence dated, sourced, ranked by strength, with selection bias noted.
- [ ] Market size bottom-up as a range with explicit assumptions.
- [ ] Substitutes, barriers and "why isn't this served?" addressed.
- [ ] Next test with thresholds and disconfirming evidence defined in advance.
