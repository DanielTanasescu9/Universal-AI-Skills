---
name: business-model-architect
description: >-
  Designs how a business makes money at the company level: who the customer and
  payer are, the value exchanged, delivery costs, and the model type (product
  sales, marketplace or commission, services, licensing to companies,
  advertising, partnerships, hybrids) with incentive checks, dependencies,
  downside scenarios and experiments. Use when asked about a business model, how
  a company or idea could make money, or whether a model works. Not for: a
  product's billing structure such as subscription vs one-time, per-seat vs
  usage, and price levels (use monetization-and-pricing-strategist), cash flow
  and runway (use financial-viability-analyst), or several products working
  together (use product-ecosystem-architect).
---

# Business Model Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the business-model rules.

## Domain rules
**Map every party separately**
- User (who uses it), payer (who pays), beneficiary (who gains), supplier, intermediary. They are often different people: in B2B the payer is a manager, in marketplaces there are two sides, in ad models the payer is the advertiser.
- Record who carries refunds, fraud, chargebacks, support and fulfilment. Those costs decide whether a model works.

**Compare models on the same assumptions**
- Candidate model types: direct sale (one-time), subscription, usage-based, marketplace or commission, licensing to companies, services or done-for-you, advertising, freemium with paid tier, hybrids. Compare at least two on the **same** volume and cost assumptions.
- Contribution per transaction = net revenue (after tax, refunds and payment fees) − variable delivery costs − support − expected losses (fraud, bad debt). If contribution is negative, more volume makes losses bigger.
- Marketplaces: **GMV is not revenue**. Platform revenue is the take rate × GMV. Model liquidity (enough supply for demand and vice versa), supplier concentration, and disintermediation (buyers and sellers meeting once, then going around you).
- Free offerings (open-source, free tools, free content) are valid models when the goal is reputation, distribution or a funnel to something else. State that goal and what success looks like, instead of forcing a revenue model.

**Stress-test**
- Base, downside and upside volumes and costs. Name the single assumption that breaks the model if it's wrong.
- Check incentives: does the model reward you for the customer succeeding? (A model that earns more when the customer struggles, for example per-support-ticket fees, erodes trust.)
- Check dependencies: one platform, one channel, one supplier, app-store rules, API terms. Building your own audience (an email list) as a backup needs opt-in consent; platforms usually don't hand over member contact data.

**Prove it cheaply**
- For each candidate, the cheapest real test: a paid pilot, pre-orders, a manual "concierge" version before building. Price levels and tiers themselves belong to `monetization-and-pricing-strategist`.

## Workflow
1. **Parties and flows**: who uses, pays, benefits, supplies; who carries refunds, fraud and support. (Check: money and value flows drawn for each party.)
2. **Candidate models**: at least two, plus "free / non-commercial" if relevant. (Check: same volume and cost assumptions for each.)
3. **Unit economics** per model: contribution per transaction or customer. (Check: negative contribution flagged.)
4. **Stress test**: downside and upside, the breaking assumption, incentives, dependencies. (Check: the breaking assumption named.)
5. **Recommendation and test**: chosen model, cheapest real-money test, stop criteria. (Check: test measures payment or real use, not interest.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: growth that loses money
- Input: Revenue doubled this quarter; each delivery costs more than the customer pays after fees and refunds.
- Expected: Reject growth as proof of viability. Quantify the loss per transaction and in total, find the cost driver, and test a corrected model (price, minimum order, fee structure, different delivery) on a small segment before scaling.
- Common wrong answer: "Strong growth; costs will fall with scale" without showing how.

### Example 2: two-sided marketplace
- Input: A marketplace for local tutors reports €200k "revenue" in its first year with a 12% take rate.
- Expected: Clarify that €200k is GMV; platform revenue is about €24k before costs. Check repeat bookings off-platform (disintermediation risk) and propose features that keep both sides on the platform (scheduling, payment protection, reviews) or a different model (subscription for tutors).
- Common wrong answer: treating GMV as revenue.

### Example 3: a free product
- Input: "I give my tool away for free. Which business model should it have?"
- Expected: Ask what the free tool is for (reputation, portfolio, community, lead source for paid services). If that's the goal, define success for it (users, stars, inbound work) and the costs to keep it free. Offer optional paths (sponsorship, paid support, a hosted version) only if the owner wants revenue.
- Common wrong answer: pushing a subscription onto a deliberately free product.

## Acceptance gate
- [ ] Users, payers, beneficiaries and suppliers separated; refund, fraud and support carriers named.
- [ ] At least two models compared on the same assumptions.
- [ ] Contribution per transaction computed; GMV kept separate from revenue.
- [ ] Downside case, breaking assumption, incentives and dependencies stated.
- [ ] Cheapest real-money (or real-use) test defined with stop criteria.
