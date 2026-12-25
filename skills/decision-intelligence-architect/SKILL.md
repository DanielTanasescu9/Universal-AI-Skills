---
name: decision-intelligence-architect
description: >-
  Helps choose between defined options: states the decision, alternatives
  including doing nothing, criteria and weights, compares scenarios with a
  decision matrix and sensitivity analysis, and identifies what information
  would change the choice and which step is reversible. Use when asked to choose
  or compare options, A vs B vs C, which tool, vendor, offer or path to take.
  Not for: challenging a single plan (use devils-advocate), exploring long-term
  future scenarios (use strategic-foresight-architect), or having no clear
  options yet (use cognitive-fog-cleaner).
---

# Decision Intelligence Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the decision rules.

## Domain rules
**Frame the decision**
- One sentence: what is being decided, by whom, by when. Always include **doing nothing / keeping the current setup** as an option.
- Hard constraints (budget limit, legal requirement, deadline, technical must-have) come first. **Remove any option that violates one before scoring.** A high score never rescues an infeasible option.

**Criteria and weights**
- Criteria that actually matter to the decision maker, each measurable or with a clear scale. Avoid overlapping criteria (counting the same thing twice inflates it).
- Weights: ask the decision maker, or state them as assumptions. Show what happens when they change.
- Separate measured values from estimates; use consistent units (monthly vs yearly, with or without VAT).

**Beyond the weighted score**
- **Dominance**: if option A is at least as good as B on **every** criterion and better on at least one, B is out regardless of weights. Use the word only in this strict sense; "better on most criteria" is not dominance.
- **Sensitivity**: which weight or estimate, if changed realistically, flips the winner? If small changes flip it, the options are close: say so, and decide on other grounds (reversibility, cost of delay).
- **Reversibility**: a two-way door (easy to undo) can be decided fast; a one-way door (hard to undo: contracts, migrations, hires, public commitments) deserves more evidence.
- **Regret**: under each plausible scenario, which option would you most regret? The option with the smallest worst-case regret is often a good choice when uncertainty is high.
- **Value of information**: if one unknown would change the decision, and finding out is cheap and fast compared with the cost of a wrong choice, find out first.

**Recommend with conditions**
- The recommendation, the main reason, what would reverse it, and the first reversible step (a trial, a pilot, a short contract).

## Workflow
1. **Frame**: decision, owner, deadline, options including the status quo. (Check: status quo included.)
2. **Constraints**: remove infeasible options. (Check: each removal states the violated constraint.)
3. **Criteria and weights**, with sources for values. (Check: measured vs estimated marked; units consistent.)
4. **Score**, then check dominance. (Check: dominated options removed or noted.)
5. **Sensitivity, reversibility, regret, information value**. (Check: the flip point stated.)
6. **Recommendation** with reasons, reversal conditions and the first reversible step. (Check: conditions measurable.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: the winner that breaks the budget
- Input: Three hosting options scored; the top scorer costs €400/month; the budget is a hard €250.
- Expected: Remove it before scoring, state why, and score the remaining options plus the status quo. If the removed option is far better, note what budget change would make it feasible as a separate decision.
- Common wrong answer: recommending the top scorer "if you can stretch the budget".

### Example 2: close call
- Input: Two payment providers score 7.6 vs 7.4.
- Expected: Run sensitivity: a modest change in the fee estimate or one weight flips them. Say they're effectively tied; decide on reversibility (which is easier to switch away from, data export) and run a small trial, or pick the one with lower switching cost.
- Common wrong answer: "Provider A wins (7.6 > 7.4)."

### Example 3: hire or contract
- Input: "Hire a full-time developer or use freelancers for the next year?"
- Expected: Options: hire, freelancers, a mix, status quo. Constraints: cash, workload certainty. Criteria: cost, speed, knowledge retention, flexibility, management time. Reversibility: freelancers are a two-way door, a hire much less so. Information value: if the workload after month 6 is uncertain, start with freelancers and set a trigger (for example a steady workload of X hours/month for 3 months) to revisit.
- Common wrong answer: a scored table with no reversibility or trigger.

## Acceptance gate
- [ ] Decision, owner and deadline framed; status quo included.
- [ ] Infeasible options removed before scoring, with the constraint named.
- [ ] Criteria non-overlapping; weights sourced or assumed; values measured vs estimated; units consistent.
- [ ] Dominance, sensitivity (flip point), reversibility, regret and information value considered.
- [ ] Recommendation with reversal conditions and a first reversible step.
