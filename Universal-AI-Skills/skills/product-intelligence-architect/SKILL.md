---
name: product-intelligence-architect
description: >-
  Assesses an existing product for gaps: maps users' jobs-to-be-done against
  current capabilities, traces journeys to unmet outcomes, separates missing
  features from poor discoverability, and produces a prioritized opportunity
  backlog with acceptance criteria. Use when asked what is missing or weak in a
  product, what to improve next, or to review a product from the user's point of
  view. Not for: inventing new features (use feature-invention-architect),
  competitor comparison (use competitive-intelligence-analyst), or design
  critique of screens (use professional-design-critic).
---

# Product Intelligence Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the product-assessment rules.

## Domain rules
**Start from the user's job, not the feature list**
- Name the main user types and, for each, the jobs they hire the product for, in their own words where available (support tickets, reviews, interviews).
- For each job, define the **first meaningful completed job** (activation): an event, an eligible group and a time window (for example "sent a first invoice within 7 days of sign-up"). Then repeat value: the job done again.

**Classify gaps precisely**
- **Absent**: the capability doesn't exist. **Hidden**: it exists but users don't find it (discoverability). **Broken**: it exists but fails or is too hard to complete. **Unverified**: you couldn't check.
- A hidden or broken capability is fixed very differently from an absent one. Building a duplicate of a hidden feature is a common waste.
- For **every** requested capability, check three questions in order and record the answer: does anything like it exist (even partly, or via a workaround)? Can users find it? Does it work for their case? Only "no" to the first makes it absent.
- Evidence locations: the product itself (walk the journeys), analytics (where people drop), support tickets and reviews (what they can't do), sales and churn notes (why they leave or don't buy).

**Measure value, not activity**
- Activation rate, median and slow-user (for example 90th percentile) time to first value, cohort retention, support load per active user. Segment by user type: averages hide the segment that's struggling.
- Activation doesn't prove revenue impact. Treat claims like "improving onboarding will raise revenue" as hypotheses to test.

**Prioritize honestly**
- Score impact, confidence and effort with stated assumptions. Missing evidence lowers confidence; it doesn't make impact zero.
- Prefer the smallest change that fixes the job: copy, defaults, sample data (clearly marked as sample), guided setup, progressive disclosure, before new features.
- Every backlog item has acceptance criteria and a measurement plan with a guardrail.

## Workflow
1. **Users and jobs**: types, jobs, activation and repeat-value events. (Check: each event has a definition, group and window.)
2. **Walk the journeys** in the product and read the evidence sources. (Check: every observation has a location: screen, ticket, metric.)
3. **Capability matrix**: job × capability × status (absent / hidden / broken / unverified) × evidence. (Check: no "absent" without checking for hidden.)
4. **Metrics**: activation, time to value, retention, support load, by segment. (Check: denominators and windows shown.)
5. **Backlog**: prioritized by impact × confidence ÷ effort, with assumptions. (Check: smallest effective change considered first.)
6. **Acceptance and measurement**, written **last**, after the backlog is final: one row per backlog item, including large, later or investigation items. (Check: the number of rows equals the number of backlog items; any recommended order lists every item or says why one is excluded.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: the "missing" export
- Input: Customers keep asking for "export to Excel". The product has a CSV export under Settings → Data → Advanced.
- Expected: Classify as **hidden**, not absent. Fix: put an export button where the data is shown, name it "Export to Excel (CSV)", measure export usage and related tickets. Building a new Excel exporter is unnecessary unless CSV truly doesn't meet the need.
- Common wrong answer: adding "Excel export" to the roadmap as a new feature.

### Example 2: low activation
- Input: 1,000 sign-ups per month; 25% create a first project; 9% of sign-ups are still active after 30 days.
- Expected: Define activation as the first meaningful job (for example first project shared with a client), measure time to it and where people stop. Look at the 75% who never create a project (empty state? setup too long?). Propose 2–3 small changes (sample project, shorter setup, guided first step) with one experiment and a guardrail.
- Common wrong answer: a list of new features to attract more users.

### Example 3: one segment struggles
- Input: Overall retention looks fine, but agency users churn twice as fast as freelancers.
- Expected: Segment the job map: agencies likely need multi-user, client permissions or reporting that freelancers don't. Verify from churn notes and tickets, then classify each gap (absent, hidden, broken) before prioritizing.
- Common wrong answer: treating all users as one group.

## Acceptance gate
- [ ] User types, jobs, activation and repeat-value events defined with group and window.
- [ ] Every gap classified absent / hidden / broken / unverified, with evidence location.
- [ ] Metrics segmented by user type with denominators.
- [ ] Backlog prioritized with stated assumptions; missing evidence lowers confidence, not impact.
- [ ] Each item, including large or later ones, has acceptance criteria, a metric and a guardrail.
