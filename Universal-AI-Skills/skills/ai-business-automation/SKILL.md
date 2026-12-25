---
name: ai-business-automation
description: >-
  Specifies automations for business processes such as support triage, lead
  routing, reporting, email follow-ups and internal approvals: maps the process
  from trigger to outcome, chooses rules vs AI per step, and defines
  permissions, approval gates, retries, idempotency, escalation, audit and ROI
  from a measured baseline. Use when asked to automate a workflow, save time on
  repetitive business tasks, or design a Zapier, Make or n8n style flow. Not
  for: building and deploying a managed AI agent (use launch-your-agent) or AI
  system architecture (use ai-systems-architect).
---

# AI Business Automation

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the automation rules.

## Domain rules
**Map the process before automating it**
- Owner, trigger, inputs, outputs, systems touched, data classification, volume per week, current time per item and current error rate. Without this baseline, ROI is a guess; label it as such.
- Often the right first step is removing a step, not automating it.

**Rules where possible, AI where needed**
- Use deterministic rules for stable, exact decisions (routing by field, amount thresholds, dates).
- Use AI only for real interpretation (classifying free text, extracting fields from documents, drafting replies) and give it a constrained output (categories, schema).
- **Human in the loop by impact**: AI drafts, a human approves anything sent to customers, anything that pays, deletes or changes records, and anything below a confidence threshold. Start strict; relax only with measured quality.

**Make it safe to run twice**
- Every action has a durable idempotency key (for example event ID + action), so duplicate triggers and retries don't double-send or double-charge. Choose the key at the level of the business object: one invoice per project **milestone or billing period**, not one per card forever, or legitimate repeat billing gets blocked.
- Bounded retries with backoff; an **exception queue** for failures, with a named person who empties it; alerts when it grows.
- Audit trail: what ran, on which input, what it decided, who approved.

**Consent and data**
- Separate transactional messages (receipts, password resets) from marketing. Marketing needs a recorded consent; check it **at send time**, not when the flow started; honor unsubscribes immediately.
- Send only the fields each step needs. Check the AI provider's data terms before sending customer data to it.
- Least-privilege credentials per integration; no personal tokens shared across tools.

**Tools and rollout**
- No-code platforms (Zapier, Make, n8n) or code: compare on volume pricing (check current prices, with the date), error handling, versioning, self-hosting needs and who will maintain it.
- Pilot in **shadow mode** (the automation proposes, humans still do the work) and compare quality, time and review burden against the baseline. Set stop criteria (error rate, complaints, privacy incidents) before going live.
- Draft only: never activate workflows or send messages without explicit authorization.

## Workflow
1. **Baseline**: process map, volumes, time and errors per item. (Check: numbers measured, or labelled estimates.)
2. **Design**: each step as rule, AI or human; approval gates by impact. (Check: every consequential action has a gate.)
3. **Reliability**: idempotency keys, retries, exception queue, audit, alerts. (Check: duplicate-event and failure cases specified.)
4. **Data and consent** checks. (Check: consent checked at send time; data minimized.)
5. **Pilot plan**: shadow mode, metrics, stop criteria, owner. (Check: success and stop thresholds set in advance.)
6. **ROI**: time saved minus review time and running costs, against the baseline. (Check: assumptions listed.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: duplicate event after unsubscribe
- Input: A "trial ended" webhook arrives twice; between the two deliveries the customer unsubscribed from marketing.
- Expected: The idempotency key blocks the second run. The follow-up offer is suppressed because consent is checked at send time; the transactional "trial ended" notice still goes once. Both decisions are logged.
- Common wrong answer: sending the offer twice because the flow started before the unsubscribe.

### Example 2: auto-reply to customers
- Input: "Have AI answer all support emails automatically."
- Expected: Start with AI-drafted replies for a human to approve, categorized by type. Measure approval-without-edit rates per category, and only auto-send narrow, low-risk categories (for example opening hours) once quality is proven. Refunds, complaints and legal topics always go to a person.
- Common wrong answer: full auto-send from day one.

### Example 3: "saves 20 hours a week"
- Input: A vendor claims their automation saves 20 hours per week.
- Expected: Measure the baseline: items per week × minutes per item. Subtract review time, exception handling and maintenance; add subscription and AI costs. Present a range with assumptions and a pilot to confirm it.
- Common wrong answer: repeating the 20 hours as fact.

## Acceptance gate
- [ ] Baseline measured or labelled estimated: volume, time and errors per item.
- [ ] Each step assigned to rule, AI or human; consequential actions gated by approval.
- [ ] Idempotency keys, bounded retries, exception queue with an owner, audit trail.
- [ ] Consent checked at send time; data minimized; least-privilege credentials.
- [ ] Pilot with stop criteria; ROI net of review and running costs; nothing activated without authorization.
