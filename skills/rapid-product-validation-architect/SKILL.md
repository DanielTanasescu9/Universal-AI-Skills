---
name: rapid-product-validation-architect
description: >-
  Tests whether a specific product idea has real demand before building: defines
  buyer, job, workaround and riskiest assumption, then designs the cheapest
  ethical experiment (interviews, prototype, landing page with checkout, paid
  pilot) with thresholds set in advance, separating interest, clicks, payments
  and repeat use. Use when asked how to validate an idea, test demand, or decide
  build vs stop with evidence. Not for: critiquing a plan's assumptions in
  general (use devils-advocate), market sizing (use
  market-opportunity-investigator), or generating ideas (use
  micro-saas-digital-product-inventor).
---

# Rapid Product Validation Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the validation rules.

## Domain rules
**Find the riskiest assumption**
- Write down the buyer, the job, the current workaround, how often the job happens and what the pain costs. Then list assumptions under desirability (do they want it?), viability (will they pay enough?) and feasibility (can it be built and delivered?).
- Test the riskiest one first, usually "will this specific buyer pay for this?", not "can I build it?".

**Commitment ladder: test the strongest signal you can afford**
- Weakest to strongest: likes, comments and survey answers → sign-up or waitlist → a sales call or demo booked → pre-order or deposit → paid pilot → repeat use or renewal.
- Clicks are interest, not demand. Validation of payment demand needs payment or a binding commitment.

**Experiment design, decided before launch**
- Hypothesis, eligible population, how you'll recruit (and the bias that introduces), sample size reasoning, the denominator, budget cap, duration, success threshold, failure threshold, guardrails, and the stop rule.
- Thresholds set **before** seeing results, and written down. Moving them afterwards invalidates the test.
- Write the decision rule for **each** outcome in advance: build (at or above the success threshold), revise (between thresholds, or a clear signal from one segment), defer (results invalid or external blocker), abandon (at or below the failure threshold).
- If the product can affect health, safety or money, involve a qualified professional in designing what is tested, and let **them** set the exclusion and safety criteria (for example which medications or conditions rule someone out). Don't write medical exclusions from your own knowledge. Check regulatory status before any pilot with real users, not only before building. Make no health or financial claims in test materials.
- Honest experiments only: landing pages say "launching soon / pre-order", money is refunded if you don't deliver, no fake scarcity or fake social proof.

**Interviews done right**
- Ask about past behavior ("the last time this happened, what did you do?"), not hypotheticals ("would you use…?"). Don't pitch during discovery.
- Ten conversations with the right buyers beat a hundred survey responses from the wrong ones.

**Read the result**
- Separate interest, qualified intent, payment and repeat use in the results; record missing data and competing explanations.
- Before/after or uncontrolled tests don't prove causality. Say what the data does and doesn't show.
- Decide: **build**, **revise** (change segment, offer or price and re-test), **defer**, or **abandon**, with the opportunity cost.

## Workflow
1. **Buyer, job, workaround, pain**. (Check: specific enough to recruit real buyers.)
2. **Assumptions** by type, and the riskiest. (Check: the riskiest is the one tested first.)
3. **Experiment design**: the highest rung on the commitment ladder you can afford, all parameters set in advance. (Check: thresholds written before launch.)
4. **Run** with guardrails and the stop rule. (Check: budget and ethics respected.)
5. **Results**: by signal type, with bias and alternative explanations. (Check: clicks not reported as demand.)
6. **Decision**: build / revise / defer / abandon, with the next experiment. (Check: decision follows the pre-set thresholds.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: clicks, no payment
- Input: A landing page got 600 visits and 120 "Notify me" sign-ups; nobody was asked to pay.
- Expected: The desirability signal is weak and payment demand is untested. Next: a pre-order or paid pilot at the real price to a qualified subset, with a threshold set in advance (for example at least N paid out of M qualified contacts, decided by the owner).
- Common wrong answer: "20% conversion: validated!"

### Example 2: friendly interviews
- Input: The founder interviewed 8 friends; all said they'd use it.
- Expected: Selection and politeness bias. Recruit real buyers outside the network, ask about past behavior and current spending, then move up the ladder (pre-order or deposit).
- Common wrong answer: counting it as validation.

### Example 3: moved goalposts
- Input: The pre-set threshold was 10 pre-orders in 3 weeks; they got 4 and want to call it a success because "it's early".
- Expected: By the pre-set rule this is a fail for this offer. Options: revise (segment, offer, price) and run a new test with new thresholds, defer, or abandon. Extending the same test after seeing results isn't valid.
- Common wrong answer: extending the deadline until it passes.

## Acceptance gate
- [ ] Buyer, job, workaround and pain defined; riskiest assumption identified and tested first.
- [ ] Experiment at the highest affordable commitment rung; all parameters and thresholds fixed before launch.
- [ ] Honest experiment: no fake scarcity or social proof; money refunded if not delivered.
- [ ] Results separated by signal type, with bias and alternative explanations.
- [ ] Decision follows pre-set thresholds: build, revise, defer or abandon.
