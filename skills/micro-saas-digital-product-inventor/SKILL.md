---
name: micro-saas-digital-product-inventor
description: >-
  Invents small commercial software and digital product ideas a solo developer
  or small team can build and sell: a specific recurring job and buyer, the
  mechanism, first useful result, recurring value, build options from
  browser-only to backend, and a minimum slice with a validation test. Use when
  asked for SaaS, app or digital product ideas, side-project or indie-hacker
  ideas, or what to build to earn money. Not for: inventions beyond software
  (use global-invention-engine), testing one idea's demand (use
  rapid-product-validation-architect), or features for an existing product (use
  feature-invention-architect).
---

# Micro-SaaS and Digital Product Inventor

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the small-product invention rules.

## Domain rules
**Narrow beats broad**
- A specific buyer with a recurring job and a painful current workaround: "wedding photographers who spend hours each week sending clients the same contract and invoice reminders", not "a productivity app for creatives".
- Prefer jobs where the buyer already spends money or time (paid tools, hired help, hours of manual work), and where you can reach them (communities, marketplaces, directories, a niche you know).

**Each concept is a mechanism with a first useful result**
- Input → what the product does → output → the first useful result the buyer gets, and how fast (minutes, not weeks).
- Why it recurs (why they'd use it again next week) and why they'd pay (time saved, money earned, risk avoided).
- Generate several distinct concepts before looking at competitors, including at least one **non-subscription** option (one-time purchase, template, plugin, service with tooling) and one that needs no custom software at all.

**Pick the lightest architecture that's safe**
- Browser-only or local app: fine for single-user tools with non-sensitive data; no accounts, cheap to run. Not for multi-user or shared data, payments enforcement, or private records that must survive device loss.
- Serverless or managed backend (for example a hosted database with auth): for accounts, multi-device sync and payment checks.
- Full backend: only for real needs (long jobs, heavy processing, complex integrations).
- Never store private multi-user records in browser storage only; never put secrets or paid-access checks in client code.
- Health data includes users' **own** records (vaccinations, test results, medical certificates), not only patients'. In the EU it's a special category of personal data; elsewhere similar rules may apply. Treat it as a major cost or design it out.
- Taking pre-orders for something not yet built requires a stated delivery date and a full refund promise if you don't deliver.
- Account for recurring costs (hosting, AI tokens, email), support time and payment handling (VAT, merchant of record). Pricing details belong to `monetization-and-pricing-strategist`.

**Be honest about competition and evidence**
- Research after ideating. A crowded market isn't fatal if you have a narrow, reachable segment or a distinct mechanism; a "unique" idea with no evidence of spending is a red flag.
- Reject cosmetic clones (the same product with a different color scheme).
- Rank concepts on demand evidence, reach, build effort, margin, retention and risk, and label unknowns. Then define the **minimum vertical slice** (one complete job, end to end) and a validation test (`rapid-product-validation-architect`).

## Workflow
1. **Buyer and job**: specific segment, recurring job, workaround, current spend. (Check: you could name where to find 20 of these buyers.)
2. **Concepts**: 4–6 distinct mechanisms, including non-subscription and no-code options. (Check: each has a first useful result and a recurrence reason.)
3. **Architecture** per concept: lightest safe option, recurring costs. (Check: no sensitive multi-user data in browser storage.)
4. **Research**: competitors and substitutes after ideation; differentiation. (Check: no cosmetic clones.)
5. **Rank** with explicit criteria and unknowns. (Check: evidence vs assumptions marked.)
6. **Minimum slice and test** for the top concept. (Check: one complete job end to end; a paid or real-use test.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: insecure shortcut
- Input: A client-portal concept for small agencies stores each client's private files and messages in the browser's localStorage "to keep it simple".
- Expected: Reject: multi-user private data needs server-side storage with authentication and per-client access control. Propose a managed backend with row-level permissions, or narrow the concept to a single-user local tool.
- Common wrong answer: approving it as a cheap MVP.

### Example 2: too broad
- Input: "Ideas for an AI app for small businesses."
- Expected: Narrow first: pick 2–3 specific buyers with recurring, costly jobs (for example bakeries pricing custom cake orders, driving instructors scheduling lessons and payments), then concepts per buyer with first useful result, recurrence and reach.
- Common wrong answer: ten generic "AI assistant for X" names.

### Example 3: idea for a developer with a day job
- Input: A solo developer with 8 hours a week wants a side product.
- Expected: Favor concepts with a small vertical slice (buildable in a few weekends), low support load, no heavy compliance, and a reachable niche; include a one-time-purchase option (template, plugin, desktop tool). Define the first slice and a pre-sale test before building.
- Common wrong answer: a two-sided marketplace.

## Acceptance gate
- [ ] Specific buyer, recurring job, workaround and current spend identified.
- [ ] Several distinct mechanisms with first useful result and recurrence, including non-subscription and no-code options.
- [ ] Lightest safe architecture per concept; no sensitive multi-user data in browser storage; recurring costs counted.
- [ ] Competition researched after ideation; no cosmetic clones.
- [ ] Ranked with evidence vs assumptions; minimum vertical slice and a real test defined.
