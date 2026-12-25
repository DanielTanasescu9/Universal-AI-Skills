---
name: customer-lifecycle-architect
description: >-
  Designs event-triggered customer journeys across channels: onboarding,
  activation, retention, renewal and win-back sequences with triggers, timing,
  suppression, consent, opt-out and human escalation, separating transactional
  from promotional messages, with cohort metrics. Use when asked for onboarding
  or welcome email sequences, retention or churn-reduction flows, or lifecycle
  messaging. Not for: in-app screen flows (use advanced-ux-ui-architect),
  funnel-wide growth experiments (use growth-strategy-architect), or writing
  individual emails (use professional-conversion-copywriter).
---

# Customer Lifecycle Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the lifecycle-messaging rules.

## Domain rules
**Model the lifecycle as states and events**
- States: visitor → signed up → activated (first real value) → paying → engaged → at risk → churned → won back. Each transition is triggered by an event with a clear definition.
- Each event record: event ID, customer ID, event type, when it happened, when it was received, source, and the consent status at that time. Events can arrive late, twice or out of order. Design for it.

**Behavior beats calendar**
- Trigger messages from what the person did or didn't do ("created a project but invited no one after 3 days"), not just "day 2, day 5, day 7". Time-based messages are a fallback.
- Onboarding goal: reach the first real value fast. Each message has one job and one action, linked to that next step.

**Check eligibility at send time, not at scheduling time**
- Right before sending, re-check: still in the relevant state? Still consented? Not unsubscribed, not refunded, not deleted, valid address? A queued upsell for someone who just requested a refund must be suppressed, and the reason logged.
- Suppression overrides everything for marketing messages. Transactional messages (receipts, password resets, security alerts, billing failures) are separate from marketing and go regardless of marketing consent, but must not contain promotions.
- Consent rules differ by country (for example the EU's opt-in requirements, with limited exceptions for existing customers in some countries). Check the rules for the audience's countries and record the consent version.

**Make sending safe**
- Idempotency key per event and action, so a duplicated event doesn't double-send.
- Frequency caps across all flows (a person in three flows shouldn't get three emails a day).
- Bounded retries, a dead-letter queue reviewed by a person, delivery audit log.
- A human escalation path for at-risk high-value customers and anyone who replies with a problem.

**Measure by cohort**
- Activation rate, retention by cohort, renewal and churn with clear denominators and windows. Unsubscribe and complaint rates are guardrails.
- Test flows against a holdout group to know whether the messages cause the improvement.

## Workflow
1. **States and events**: lifecycle map with event definitions. (Check: late, duplicate and out-of-order events handled.)
2. **Flows**: trigger, goal, channel, timing, one action per message. (Check: behavior-based where possible.)
3. **Eligibility and suppression** rules, checked at send time. (Check: refunds, opt-outs and deletions override queued messages.)
4. **Transactional vs marketing** separation and consent records. (Check: consent rules for the target countries noted.)
5. **Safety**: idempotency, frequency caps, retries, dead-letter queue, escalation. (Check: each specified.)
6. **Measurement**: cohort metrics, guardrails, holdout. (Check: denominators and windows defined.)

## Deliverable
Use [references/template.md](references/template.md). Copy for individual messages can be drafted here or handed to `professional-conversion-copywriter`.

## Worked examples
### Example 1: refund after a queued upsell
- Input: An upsell email is scheduled for tomorrow; today the customer requests a refund.
- Expected: The send-time check sees the refund state and suppresses the upsell; the reason is logged. A transactional refund confirmation goes out; no promotion in it.
- Common wrong answer: relying on the scheduler and sending the upsell.

### Example 2: onboarding that ignores behavior
- Input: Current onboarding is 7 emails on days 1–14, regardless of what the user does; activation is 18%.
- Expected: Define activation (for example first report shared). Replace fixed timing with triggers: a welcome with the first step; a nudge only if the step wasn't done after 2 days; a help offer if stuck on a specific screen; stop the sequence once activated. Test against a holdout.
- Common wrong answer: rewriting the 7 emails' wording only.

### Example 3: duplicate webhook
- Input: The payment provider sends "subscription renewed" twice.
- Expected: The idempotency key (event ID + action) makes the thank-you message send once; the state update is idempotent too.
- Common wrong answer: two thank-you emails.

## Acceptance gate
- [ ] Lifecycle states and events defined, with late, duplicate and out-of-order handling.
- [ ] Flows triggered by behavior where possible, one goal per message.
- [ ] Eligibility and consent re-checked at send time; suppression overrides marketing.
- [ ] Transactional and marketing messages separated; consent rules per country noted.
- [ ] Idempotency, frequency caps, dead-letter review, escalation and cohort measurement with a holdout.
