---
name: first-principles-architect
description: >-
  Rebuilds a problem from fundamentals: separates hard facts and real
  constraints from inherited conventions, breaks the problem into causal
  mechanisms, reconstructs solutions from essentials, and compares them with
  established approaches using falsification tests. Use when asked to think from
  first principles, question why something is done a certain way, or find a
  fundamentally different approach. Not for: simplifying an existing system (use
  complexity-management-architect), diagnosing a failure (use
  root-cause-investigator), or inventing new mechanisms broadly (use
  global-invention-engine).
---

# First Principles Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the first-principles rules.

## Domain rules
**Separate the goal from the inherited solution**
- Restate the problem as the outcome wanted, not the current way of getting it ("move 500 parcels a day to customers within 24 h", not "we need more vans").
- List everything taken for granted and sort each item into one of four kinds:
  - **Hard constraint**: physics, mathematics, law, money actually available, time.
  - **Resource limit**: what you have now, which could change.
  - **Convention**: "how it's done in the industry", tools everyone uses, habits.
  - **Preference**: what someone likes.
- Only hard constraints are untouchable. Conventions are the usual place to find big improvements; preferences are negotiable with the owner.

**Rebuild from essentials**
- Break the problem into its basic mechanisms: inputs, transformations, outputs, and what each costs (time, money, energy, attention).
- Find the theoretical floor where you can: the minimum cost or time if only hard constraints applied (for example raw material cost vs current price, or the number of steps that truly must happen vs the steps that do). The gap between floor and current state shows where to look.
- State the base of every per-unit figure (per unit made vs per unit sold, before or after waste, with or without VAT) and keep it consistent.
- Check derived ideas with sanity tests: consistent units, extreme cases (what happens at zero or at 10× scale?), order-of-magnitude estimates.

**Compare with the conventional answer**
- Conventions often exist for a reason: safety, regulation, coordination, lessons learned. Find that reason before discarding one ("Chesterton's fence").
- Compare each new approach with the conventional baseline on cost, risk, time and reversibility. First principles don't guarantee a better answer; they show which assumptions are worth testing.

**Test the cheapest assumption first**
- For each rebuilt approach, name the assumption that would make it fail and the cheapest way to falsify it.
- A mechanism that violates a hard constraint (conservation of energy, a legal ban, a budget that doesn't exist) is rejected, not "optimized".

## Workflow
1. **Outcome**: restate the goal without the current solution. (Check: no solution words in the goal.)
2. **Assumption map**: every given sorted as hard constraint, resource limit, convention or preference. (Check: each hard constraint has a reason it's hard.)
3. **Decompose** into mechanisms and costs; estimate the theoretical floor. (Check: units consistent; floor stated with its assumptions.)
4. **Rebuild** 2–4 approaches from essentials. (Check: each removes or changes at least one convention.)
5. **Compare** with the conventional baseline; find the reason behind conventions. (Check: baseline included.)
6. **Falsification test** for the most promising approach. (Check: cheapest test that could kill it.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: the impossible mechanism
- Input: A proposed generator produces more power than it takes in.
- Expected: Reject: it violates conservation of energy, a hard constraint, not a design preference. Look for the hidden input or the measurement error, then go back to the real goal (cheaper or independent power) and rebuild from there.
- Common wrong answer: suggesting design improvements.

### Example 2: "we need more vans"
- Input: A delivery company says it needs 5 more vans to handle growth.
- Expected: Goal: parcels delivered within the promised time at the lowest cost. Decompose: stops per route, time per stop, empty driving, failed deliveries, loading time. Conventions to question: fixed routes, delivery windows, single daily departure. Find the floor (driving time for an optimized route) vs current. Candidates: route optimization, pickup points, a second departure wave. Test: re-plan one week of routes on paper and compare.
- Common wrong answer: comparing van models.

### Example 3: a fence with a reason
- Input: "Why do we need two people to approve every payment? It's slow. From first principles, remove it."
- Expected: Find the reason: fraud and error prevention, possibly an audit or legal requirement. Classify it (hard constraint if legally required, otherwise a control with a purpose). Rebuild: keep the protection but change the mechanism, for example dual approval only above a threshold, with automated checks below it.
- Common wrong answer: removing the control because it's "just a convention".

## Acceptance gate
- [ ] Goal stated without the current solution.
- [ ] Every given sorted into hard constraint, resource limit, convention or preference, with reasons.
- [ ] Mechanisms decomposed; theoretical floor estimated with consistent units.
- [ ] Rebuilt approaches compared with the conventional baseline; reasons behind conventions found.
- [ ] Cheapest falsification test named; hard-constraint violations rejected.
