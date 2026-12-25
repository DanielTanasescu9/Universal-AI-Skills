---
name: product-launch-architect
description: >-
  Plans a commercial product launch: readiness gates for core journeys,
  payments, support, legal and monitoring; positioning, channels, launch assets
  and calendar with owners and budget; scenarios for low demand, support
  overload and outages; and post-launch metrics. Use when asked to plan a
  launch, prepare to go live with customers, or create a launch checklist or
  calendar. Not for: technical deployment (use production-deployment-engineer),
  the release go/no-go on software quality (use release-acceptance-authority),
  or ongoing marketing campaigns (use digital-marketing-strategist).
---

# Product Launch Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the launch rules.

## Domain rules
**Readiness before marketing**
- Launch gates, each with an owner, evidence and status: core user journeys work end to end; payments charge correctly and every successful payment leads to fulfilment (access, delivery, license); refunds work; support can handle the expected volume; legal basics are in place (terms, privacy policy, cookie consent where required, consumer rights such as withdrawal or refund rules for the markets sold to, seller identity and contact details, which EU law requires from online sellers, plus a formal imprint where a country requires one; verify for the markets served); monitoring and alerts; backups and a rollback path.
- Enthusiasm is not evidence. A gate passes only with evidence (a test purchase, a support dry run, a restore test). Technical deploy steps belong to `production-deployment-engineer`; the final software go/no-go to `release-acceptance-authority`.

**Payment to fulfilment is the critical path**
- Test real end-to-end purchases in test mode and one small live purchase if possible. Reconcile: every successful payment event matches an order and a fulfilment.
- If payment succeeds but fulfilment fails: pause the affected flow, reconcile the provider's events with orders, fulfil or refund under a stated policy, never charge twice, and tell affected customers.

**Positioning and channels from evidence**
- One-sentence positioning: for whom, what job, why this over the alternative. Original wording, no copied competitor claims.
- Channels where the audience already is (communities, marketplaces, newsletters, launch platforms, partners), chosen with evidence. Prepare assets (demo, screenshots, short video, docs, FAQ) and a launch calendar with owners and budget.

**Plan for the bad scenarios**
- Low demand, a spike in support tickets, payment failures, an outage, negative feedback in public. For each: the trigger (a number), who responds, and what they do. Define stop conditions (for example pause paid promotion if refunds exceed X%).

**Measure the launch properly**
- Qualified acquisition, activation, revenue net of refunds, retention after the first weeks, incidents and support load. Schedule a review (for example at 2 and 6 weeks) and decide what to improve.
- Never publish, spend money or deploy without the owner's authorization.

## Workflow
1. **Scope and goal**: product, buyer, evidence of demand, price, launch objective, dependencies. (Check: objective is measurable.)
2. **Readiness gates** with owners and evidence. (Check: payment-to-fulfilment reconciliation tested.)
3. **Positioning, channels, assets, calendar, budget**. (Check: channels backed by audience evidence.)
4. **Scenario plan**: triggers, responders, actions, stop conditions. (Check: thresholds are numbers.)
5. **Launch runbook**: day-by-day steps with owners and rollback. (Check: authorization points marked.)
6. **Measurement and review** dates. (Check: revenue counted net of refunds.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: paid but not delivered
- Input: On launch day, 30 customers paid but received no license key because of a webhook bug.
- Expected: Pause promotion, reconcile payment events with orders, issue keys manually or via a fixed process (without charging again), email affected customers with an apology and their key, then fix and re-test the webhook path before resuming.
- Common wrong answer: telling customers to "buy again".

### Example 2: "we launch Monday"
- Input: "We're launching on Monday. The landing page and ads are ready."
- Expected: Ask for gate evidence: a completed test purchase including fulfilment, the refund process, the support plan, terms and privacy policy, monitoring. List the missing gates as blockers or accepted risks with an owner, before spending on ads.
- Common wrong answer: a social media posting schedule only.

### Example 3: launching a free tool
- Input: Launching a free open-source toolkit.
- Expected: Gates adapt: installation works on the stated platforms, README quick start tested by someone new, license and notice files present, issue templates and a support boundary ("community support only"), a known-issues list. Channels: the communities where its users ask about the problem. Measure installs, first successful runs, issues and contributions.
- Common wrong answer: payment and pricing gates for a free product.

## Acceptance gate
- [ ] Readiness gates with owners and evidence; payment-to-fulfilment reconciled (or not applicable for free products).
- [ ] Legal basics, support capacity, monitoring and rollback addressed.
- [ ] Positioning original; channels chosen from audience evidence; calendar with owners and budget.
- [ ] Bad scenarios with numeric triggers, responders and stop conditions.
- [ ] Metrics net of refunds with review dates; nothing published, spent or deployed without authorization.
