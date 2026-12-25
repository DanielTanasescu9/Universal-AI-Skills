---
name: growth-strategy-architect
description: >-
  Designs growth experiments across the funnel: acquisition, activation,
  retention and referral, with funnel metrics, channel economics, activation and
  repeat-use drivers, cohort-based experiments and stop rules. Use when asked
  how to get more users or customers, improve conversion or retention, or build
  a growth plan or experiment backlog. Not for: specific campaigns, channels and
  SEO (use digital-marketing-strategist), onboarding and retention message
  sequences (use customer-lifecycle-architect), or writing copy (use
  professional-conversion-copywriter).
---

# Growth Strategy Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the growth rules.

## Domain rules
**Define the funnel precisely**
- Each stage is an event with a definition, an eligible population and a time window: discovery → qualified visit → sign-up → **activation** (the first moment of real value, for example "created and sent first invoice", not "logged in") → purchase → repeat use → renewal → referral.
- Deduplicate (one person, one count), and keep denominators visible. Avoid vanity metrics (page views, followers, raw sign-ups) unless they connect to a later stage.

**Find the real bottleneck**
- Compare stage-to-stage conversion by cohort and channel. Usually one stage loses most people; fix that before adding traffic.
- Retention first: if people don't stay, acquisition money leaks. Plot cohort retention curves (share still active by month since joining); a curve that flattens means a retained core exists, one that keeps falling to zero means there's no product–market fit for that segment yet.
- Compare cohorts at equal maturity (month 3 of one cohort vs month 3 of another).

**Money metrics on contribution, not revenue**
- CAC = attributable acquisition spend ÷ new paying customers, paid and blended reported separately.
- Payback = CAC ÷ monthly contribution per customer (after fees, refunds and servicing costs), not ÷ revenue.
- Growth spend is justified only when payback fits the cash you have (see `financial-viability-analyst`).

**Experiments, not anecdotes**
- Each experiment: baseline, hypothesis, the one metric it should move, guardrail metrics that must not get worse (refunds, complaints, unsubscribes, activation quality), budget cap, minimum meaningful effect, observation window and stop rule, written before starting.
- Before/after comparisons don't prove causation (seasonality, other changes). Use randomized splits or holdouts where possible; label everything else observational.
- Small numbers: with few conversions, differences are noise. Estimate how long the test needs before running it.

**Free products grow too**
- Privacy: never measure people who declined tracking (even counting "declines" sends data without consent). Use public signals (downloads, package registry stats, issues) or ask users directly.
- For something given away for free (open-source, free tools), growth means adoption and reach: installs or downloads, active users, retention, stars or mentions, contributions, referrals. The same funnel and experiment rules apply.

## Workflow
1. **Funnel definitions** with events, windows and deduplication. (Check: activation defined as real value.)
2. **Baseline** per stage, by cohort and channel. (Check: denominators shown.)
3. **Bottleneck and retention** analysis. (Check: retention curves examined before acquisition.)
4. **Economics**: CAC, contribution, payback (or reach metrics for free products). (Check: payback on contribution.)
5. **Experiment backlog** ranked by expected impact × confidence ÷ effort. (Check: each has guardrails, budget cap and stop rule.)
6. **Roadmap** with review dates. (Check: next review tied to experiment windows.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: sign-ups up, retention down
- Input: Sign-ups grew 60% after a new ad channel; revenue from 3-month-old cohorts fell.
- Expected: Split cohorts by channel: the new channel likely brings lower-intent users who don't activate or retain. Compare activation and month-3 retention by channel; cut or retarget the channel before increasing spend.
- Common wrong answer: doubling the ad budget on the "winning" channel.

### Example 2: the leaky middle
- Input: 10,000 visitors/month, 800 sign-ups, 60 paying. The user wants more traffic.
- Expected: Find the stage that loses most (for example only 15% of sign-ups reach activation). Investigate why (onboarding friction, unclear first step) and run an activation experiment before buying traffic.
- Common wrong answer: an SEO and ads plan to double visitors.

### Example 3: before/after "win"
- Input: "We changed the pricing page in December and conversions went up 20%."
- Expected: December has seasonal effects and other changes may have shipped. Treat it as observational; confirm with a randomized split or a comparison against last year's same period, with enough conversions to tell signal from noise.
- Common wrong answer: crediting the page change.

## Acceptance gate
- [ ] Funnel stages defined as events with populations, windows and deduplication; activation = real value.
- [ ] Bottleneck found from stage conversion by cohort and channel; retention checked first.
- [ ] CAC and payback on contribution (or reach metrics for free products).
- [ ] Every experiment has a hypothesis, guardrails, budget cap, minimum effect, window and stop rule.
- [ ] Causal claims only from randomized or credible comparisons.
