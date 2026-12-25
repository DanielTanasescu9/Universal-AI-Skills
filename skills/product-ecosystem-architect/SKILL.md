---
name: product-ecosystem-architect
description: >-
  Designs how several products work together: product boundaries, shared users
  and capabilities, cross-product journeys, shared identity, consent and data
  contracts, integration cost, and when to share services vs keep products
  independent, with a rollout plan. Use when the user has or plans multiple
  products, apps or services and asks how to connect them, share accounts or
  data, or build a product family. Not for: gaps in a single product (use
  product-intelligence-architect), the business model (use
  business-model-architect), or system architecture of one app (use
  principal-software-architect).
---

# Product Ecosystem Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the multi-product rules.

## Domain rules
**Map before connecting**
- For each product: who it's for, what it owns (data, features), its tech stack, its owner, its revenue or purpose, and its users.
- Shared candidates: identity and accounts, billing, user data, design system, notifications, analytics, support.
- Cross-product journeys: the moments when one product's user would benefit from another (and the ones where linking them would annoy or confuse).

**Share only with a reason and a recovery plan**
- Every shared service creates a shared failure: if single sign-on goes down, every product goes down. Write down the blast radius and how each product behaves when the shared part fails (degraded mode, local fallback, independent recovery).
- Compare independent operation vs shared services on: user benefit, build and running cost, coupling, failure propagation, and how hard it would be to separate later (exit cost).
- Start loose: links and shared design first, shared accounts next, shared data last.

**Data and consent across products**
- Each product's privacy notice and consent cover its own purposes. Using data from product A in product B (for example for recommendations or marketing) may need a new legal basis or consent. Check with `regulatory-and-compliance-investigator`.
- Who is the data controller for each product? If products sit under different legal entities or owners, sharing data is a transfer that needs agreements.
- Users must be able to see, export and delete their data per product, and revoking access in one place should work as expected everywhere.

**Contracts, not shortcuts**
- Products talk through versioned interfaces (APIs, events), never by reading each other's databases directly.
- Each shared service has an owner, a service level, and cost allocation per product.

**Value and rollout**
- State the value hypothesis for each connection (for example "users of A who also use B retain longer") and how you'll measure it.
- Roll out one connection at a time with a way back.

## Workflow
1. **Inventory**: products, owners, users, data, stacks, purposes. (Check: data ownership clear per product.)
2. **Journeys**: helpful and harmful cross-product moments. (Check: each linked to user evidence or labelled hypothesis.)
3. **Shared-service options** with blast radius and exit cost. (Check: failure behavior defined per product.)
4. **Data and consent** check. (Check: controllers and purposes per product listed; legal review flagged.)
5. **Contracts and ownership**: interfaces, versions, service levels, cost allocation. (Check: no direct database coupling.)
6. **Rollout**: one connection at a time, with value metric and rollback. (Check: each step reversible.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: shared login outage
- Input: A company moved its 4 apps to one shared identity service; an outage locked users out of all of them, including a simple calculator app that doesn't need accounts.
- Expected: Record the blast radius. Propose: apps that don't need accounts stay usable without login; session caching so signed-in users continue during short outages; a status page; independent recovery steps. Re-evaluate whether each app needed the shared login.
- Common wrong answer: "add more servers to the identity service" only.

### Example 2: cross-selling with data
- Input: "Use the data from our fitness app to market our nutrition app to the same people."
- Expected: Check purposes and consent: fitness-app data was collected for that app's purposes; using it for marketing another product likely needs consent (and health-related data is sensitive). Propose an opt-in cross-product offer inside the fitness app instead, and flag a legal check.
- Common wrong answer: merging the user databases for marketing.

### Example 3: solo founder with several products
- Input: A solo developer runs 5 small products with separate stacks and asks whether to unify them.
- Expected: Compare costs and benefits. A shared design system and shared billing account may save time; shared login and data may not be worth the coupling unless users actually use several products. Recommend the smallest useful sharing first, with a measure of whether users cross over.
- Common wrong answer: a full platform rewrite.

## Acceptance gate
- [ ] Products, owners, data and purposes mapped.
- [ ] Cross-product journeys tied to evidence or labelled hypotheses.
- [ ] Each shared service has a blast-radius analysis, failure behavior and exit cost.
- [ ] Data controllers, consent and purposes per product checked; legal review flagged where needed.
- [ ] Versioned interfaces, ownership, cost allocation and a one-at-a-time reversible rollout.
