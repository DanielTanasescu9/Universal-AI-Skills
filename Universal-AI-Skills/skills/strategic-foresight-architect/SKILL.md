---
name: strategic-foresight-architect
description: >-
  Explores future scenarios for a consequential decision: at least three
  distinct paths, each with favorable, central and adverse scenarios, causal
  chains, triggers, leading indicators, lock-in, reversibility and second-order
  effects, ending with a staged recommendation, decision gates and monitoring.
  Use when asked what could happen if they take a path, long-term consequences,
  or to plan for different futures. Not for: picking among options with criteria
  (use decision-intelligence-architect), feedback-loop mapping (use
  systems-thinking-architect), or critiquing a plan (use devils-advocate).
---

# Strategic Foresight Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the foresight rules.

## Domain rules
**Frame the decision and horizon**
- The decision, the objective, the time horizons (for example 6 months, 2 years, 5 years), constraints, stakeholders, and today's baseline.
- Name the **irreversible commitments** (long contracts, platform lock-in, public promises, large hires or investments) and the main **uncertainty drivers** (things outside your control that would change the outcome: a provider's pricing, regulation, a technology shift, demand, competitors).

**Paths and scenarios**
- At least three materially different paths for a consequential decision, including continuing as now where relevant.
- For each path: **favorable**, **central** and **adverse** scenarios, each written as a causal chain ("if X happens, then Y, which leads to Z"), with the trigger that would set it off.
- Use conditional language. The central scenario is not a forecast. **Don't assign probabilities** unless there's real evidence (base rates, data); use ranges with stated assumptions instead.
- Figures in scenarios (costs, shares, revenue) state their assumptions (for example "assumes the new hire costs the same as the current average"). Illustrative numbers in stories are marked as illustrations.
- Include second-order effects: how others react (customers, competitors, suppliers, regulators) and what that does next.

**Compare robustness, not just upside**
- For each path across its scenarios: feasibility, upside, downside, opportunity cost, time, reversibility, lock-in and exit cost, and **robustness** (does it hold up acceptably in the adverse scenario?).
- Pre-mortem: assume the chosen path failed in 2 years and write why. Sensitivity: which single assumption, if wrong, would reverse the recommendation?

**Decide in stages**
- Recommend a path or a staged option: what to do now, what to keep open, and **decision gates** with leading indicators and thresholds ("if the provider raises prices more than X% or deprecates feature Y, start migration plan B").
- Separate decisions needed now from those that can wait. Cheap early experiments reduce the uncertainty that matters most.
- Monitor the indicators on a schedule; reassess when they move.

## Workflow
1. **Frame**: decision, objective, horizons, constraints, stakeholders, baseline. (Check: irreversible commitments and uncertainty drivers listed.)
2. **Paths**: at least three, including the status quo. (Check: materially different.)
3. **Scenarios** per path as causal chains with triggers. (Check: no unsupported probabilities.)
4. **Compare**: robustness, reversibility, lock-in, opportunity cost. (Check: adverse case examined for every path.)
5. **Pre-mortem and sensitivity**. (Check: the reversing assumption named.)
6. **Staged recommendation** with gates, indicators, thresholds, contingency and review dates. (Check: now vs later decisions separated.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: cheap platform, pricing risk
- Input: A startup wants to build entirely on a low-cost backend platform whose pricing could change.
- Expected: Paths: build on it fully; build on it behind an abstraction (repository layer, standard Postgres features only); self-host from the start. Scenarios: pricing stable, pricing doubles, the provider is acquired or shut down. Compare migration cost and exit path. Recommend the middle path with a gate: if monthly cost passes €X or a key feature is deprecated, start migration; test a data export quarterly.
- Common wrong answer: "the platform is cheap and popular, go for it", or a probability that it will raise prices.

### Example 2: entering a second country
- Input: "Should we expand from Denmark to Germany next year?"
- Expected: Paths: expand fully, test with a small pilot (one city or channel, German landing page), stay and deepen Denmark. Scenarios with causal chains (demand, local competition, compliance cost, support language). Irreversible elements: a German entity, staff. Recommend the staged pilot with gates on customer acquisition cost and retention.
- Common wrong answer: a market-size number and a yes.

### Example 3: forecast request
- Input: "What's the probability AI will replace our product category in 3 years?"
- Expected: Decline to invent a probability. Map the drivers, sketch favorable, central and adverse scenarios with triggers and early signals (competitor launches, customer behavior, price drops), and recommend robust moves that make sense in several scenarios, with indicators to watch.
- Common wrong answer: "about 40%".

## Acceptance gate
- [ ] Decision, horizons, irreversible commitments and uncertainty drivers framed.
- [ ] At least three materially different paths, including the status quo where relevant.
- [ ] Favorable, central and adverse scenarios as causal chains with triggers; no unsupported probabilities.
- [ ] Robustness, reversibility, lock-in, opportunity cost and second-order effects compared; pre-mortem and sensitivity done.
- [ ] Staged recommendation with gates, indicators, thresholds and review dates.
