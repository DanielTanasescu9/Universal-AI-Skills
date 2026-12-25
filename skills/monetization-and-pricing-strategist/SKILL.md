---
name: monetization-and-pricing-strategist
description: >-
  Sets prices and billing structure for software, SaaS, apps and digital
  products: value metric, tiers, subscription vs one-time, per-seat vs usage,
  free plans, trials and price changes, with a net-revenue waterfall (VAT, fees,
  refunds, per-user costs like AI tokens), break-even and a real
  willingness-to-pay test, using a bundled calculator. Use when asked what to
  charge, subscription or one-time, how to structure tiers, whether a tier is
  profitable, or how to raise prices. Not for: cash flow or runway (use
  financial-viability-analyst), how the company makes money overall (use
  business-model-architect), buyer motivation research (use
  customer-psychology-analyst), or pricing page copy (use
  professional-conversion-copywriter).
---

# Monetization and Pricing Strategist

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the pricing rules. This is not tax or legal advice; tax rules are flagged for verification.

## Domain rules
**Value first, cost as a floor**
- Price on the **value metric**: the unit the customer gets value from and that grows as they get more value (seats, projects, minutes generated, invoices sent). Cost sets the floor, not the price.
- A good value metric is easy to understand, easy to predict for the buyer, and moves with their success. Penalizing the action you want users to take (for example, charging per login) is a bad metric.

**The net-revenue waterfall: always do the arithmetic**
- List price → minus discounts → **minus VAT/sales tax** (never revenue) → minus payment processing (percentage + fixed fee per transaction) → minus platform or merchant-of-record fees → minus refunds and chargebacks → **net proceeds** → minus per-customer variable costs (hosting, storage, AI/API tokens, support time, email/SMS) → **contribution**.
- Fixed per-transaction fees crush low prices: a small fixed fee is a large share of a €3 sale. Check cheap tiers and micro-transactions especially.
- Fees and tax rules change. **Look up the current fee pages of the actual providers and record the date**; never use remembered numbers.
- Every fee, tax rate and benchmark price carries exactly one of these labels: `source: <page>, checked <YYYY-MM-DD>`, or `assumption, not checked: verify on <provider>'s fee page before use`. A figure with neither label is not allowed.
- Use the calculator for the arithmetic: `python scripts/unit_economics.py input.json` (input format in its header). It produces the waterfall, margin, break-even and a sensitivity table.

**Tax and selling-entity facts to verify (not legal advice)**
- In the EU, consumer prices must be shown **including VAT**, and digital sales to EU consumers are generally taxed at the **buyer's country rate**, usually reported via the OSS scheme unless a platform handles it.
- A **merchant of record** platform sells on your behalf and handles VAT collection; a plain payment processor does not. Check which one the seller uses; it changes both fees and obligations.
- EU B2B: cross-border sales to a business with a **valid VAT ID** are usually reverse-charged. A buyer without a VAT ID is not automatically a consumer in law, but the seller often can't prove B2B status without one and in practice treats the sale as B2C. Say "usually" and "verify", never "legally is".
- Cross-border B2C sales within the EU: below an EU-wide yearly threshold for distance sales (€10,000 across all EU countries) the seller's home-country VAT can usually apply; above it, the buyer's country rate. Verify the current rule.
- Small sellers may fall under a national VAT exemption threshold and not charge VAT at all. Ask the seller's country and status before assuming VAT applies.
- Selling as an individual vs a company can change tax registration duties. Flag it for the seller to check locally; don't assume.

**Structure**
- **Subscription needs recurring value** (ongoing service, hosting, content, updates, support). Without it, choose one-time purchase plus paid major upgrades, or a lifetime option.
- **Usage-heavy products (especially AI)**: model the cost distribution per user, not the average. A flat price with "unlimited" usage is a classic margin trap. Use included quotas, fair-use limits, or usage-based add-ons.
- Tiers: usually 2–4. Each tier differs on something its target segment actually needs (limits on the value metric, a must-have capability), not trivial features. Name who each tier is for.
- Free plan vs trial: a **free plan** must cost you little per user and lead naturally to the paid trigger; a **trial** should be as long as the time-to-first-value, not an arbitrary 30 days.
- Annual billing: a discount of about two months free is a common convention, not a rule; it trades price for cash upfront and lower churn.
- Anchoring: the presence of a higher tier changes how the middle one is perceived. Don't add a tier only as a decoy unless it's a real offer you'd honor.

**Willingness to pay: real money beats opinions**
- Survey methods (Van Westendorp, Gabor-Granger) give ranges, and stated intent overstates real buying. Label survey results as stated intent.
- Stronger evidence: paid pre-orders, a real checkout on a landing page, sales calls quoting a price, A/B tests on new visitors.
- "Fake door" tests must never take money without delivering or refunding immediately, and must be honest about availability.
- Success thresholds in a test plan ("≥ 5 pre-orders", "≥ 10% trial conversion") are the **owner's decision**. Label them "proposed threshold: your call", never present them as industry benchmarks unless sourced.

**Changing prices**
- Grandfather existing customers, or give clear advance notice. Honor contracts and published commitments. Subscription price changes may have legal notice requirements in the buyer's country: flag for verification.
- Raise for new customers first, measure, then decide on existing ones.

**No dark patterns**
- No fake countdowns or scarcity, no drip pricing (fees revealed at checkout), no hard-to-cancel subscriptions, no pre-checked add-ons. They are unethical, harm trust, and in the EU carry legal risk.

## Workflow
1. **Inputs**: product, segments, buyer (consumer or business), countries sold to, seller entity, payment platform, current costs, any current prices and conversion data. (Check: unknowns are listed as assumptions.)
2. **Value metric and segments**: pick the metric and who each tier serves. (Check: the metric grows with customer value.)
3. **Benchmarks**: competitor and substitute prices with source and date. (Check: every number has a source and date, or is marked as an assumption.)
4. **Unit economics**: run the calculator per tier, including the heaviest realistic user. (Check: no tier with negative contribution, or it's flagged with a fix.)
5. **Structure and price points**: compare 2–3 options (for example, one-time vs subscription, or 2 vs 3 tiers) with trade-offs. (Check: subscription is justified by recurring value.)
6. **Test plan**: the cheapest real-money test, with sample, duration and stop rules. (Check: the success metric is defined before the test.)

## Deliverable
Use [references/template.md](references/template.md). For a quick "what should I charge?", give a recommended price range, the waterfall for it, and one test.

## Worked examples
### Example 1: the cheap tier loses money
- Input: Basic tier €5/month incl. 25% VAT; processor ~3% + €0.30 per charge; 5% refunds; each Basic user costs ~€4/month in AI tokens and storage.
- Expected: Run the waterfall: ex-VAT €4.00; net proceeds about €3.35; contribution about −€0.65 per user. Flag it: every Basic customer loses money. Options: raise to a price with positive contribution, cap usage on Basic, or drop it and keep a limited free plan instead. Show the sensitivity.
- Common wrong answer: "€5 is a good entry price to attract users" with no cost check.

### Example 2: unlimited AI for a flat fee
- Input: AI writing tool at €12/month "unlimited". The average user costs €3 in API usage, but the top 5% cost €40+.
- Expected: The average hides the problem. Model the distribution: heavy users erase the margin. Fix with an included monthly quota plus top-ups, or a higher tier for heavy use; add rate limits. Show contribution for typical and heavy users.
- Common wrong answer: pricing on the average cost.

### Example 3: subscription with no recurring value
- Input: A one-person desktop tool that runs locally; updates are rare. The owner wants €9/month.
- Expected: Challenge the subscription: buyers resist paying monthly for something that doesn't change. Compare a one-time price (with a defined update period, then paid major upgrades) against a subscription justified by real ongoing value. Recommend testing both with real checkout pages.
- Common wrong answer: defaulting to subscription because "recurring revenue is better".

## Acceptance gate
- [ ] Gross charged, VAT, fees, refunds, net proceeds and contribution are kept separate; the calculator or shown arithmetic backs every number.
- [ ] Every tier has positive contribution for its realistic heavy user, or is flagged with a fix.
- [ ] Every fee, tax and benchmark figure has a "checked <date>" source or an "assumption, not checked" label.
- [ ] Test thresholds are labelled as the owner's decision, not benchmarks.
- [ ] Willingness to pay is labelled as stated intent or real purchases.
- [ ] No dark patterns; price changes protect existing customers' commitments.
