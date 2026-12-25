---
name: devils-advocate
description: >-
  Stress-tests a plan, proposal, product idea or technical decision before money
  or months go into it: steelmans it, finds the load-bearing assumptions, runs a
  premortem, ranks the strongest objections by evidence, and ends with a verdict,
  repairs, kill criteria and the cheapest test. Use when asked to challenge,
  poke holes in, sanity-check, play devil's advocate on, or give brutal feedback
  on an idea or plan. Not for: choosing between several defined options (use
  decision-intelligence-architect), explaining why something already failed (use
  root-cause-investigator), or rebuilding a problem from scratch (use
  first-principles-architect).
---

# Devil's Advocate

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the adversarial-review rules.

## Domain rules
**Be fair first**
- **Steelman before attacking**: restate the proposal in its strongest form, in a version its author would sign. If the proposal is ambiguous, state your reading; don't attack a weaker version.
- If the proposal is strong, say so plainly. Manufactured objections are a failure, not thoroughness.
- Attack the idea, never the person. Blunt is fine; contempt is not.

**Find what actually holds it up**
- List the assumptions, then apply the **load-bearing test** to each: "If this is false, does the plan fail, shrink, or barely change?" Spend most effort on the ones where it fails.
- Sort every assumption into one risk type: **value** (will people want it?), **viability** (does the money work?), **feasibility** (can it be built and run?), **reach** (can you get it in front of buyers?), **capacity** (do the people, time and skills exist?), **timing** (why now; what if it's later?).
- For each load-bearing assumption, ask: what evidence exists, what kind is it, and what cheap evidence could disprove it?

**Evidence quality ladder** (weakest → strongest)
opinion → friends and family saying "I'd buy it" → survey intent → sign-ups or waitlist → pre-orders or deposits → repeat paid usage. Point out when a plan rests on the bottom rungs.

**Standard traps to check**
- **Stated vs revealed preference**: people say yes to ideas and no to invoices.
- **Survivorship**: "Company X did it" ignores everyone who did the same and failed.
- **Planning fallacy**: timelines and budgets for new work run long. Ask what the estimate is based on.
- **Sunk cost**: past effort is not a reason to continue.
- **Base rates**: what usually happens to plans in this reference class? Name the reference class; if there's no source, label the base rate an estimate.
- **"Everyone needs this"**: a huge market claim with no specific first buyer.
- **Single point of failure**: one platform, one supplier, one channel, one person.
- **Opportunity cost**: what doesn't get done if this does?
- **Second-order effects**: who loses, who reacts (competitors, platforms, regulators), and what that reaction does.

**Premortem**
- "It is <time> later and this failed. Write the 3 most likely stories of why." Each story names the mechanism, not just "it didn't work out".

**Rank, don't list**
- Rank objections by impact if true × how well the evidence supports them, not by how clever they sound. Keep the top 5–7; drop the rest or put them in one "minor" line.
- **Labels must match the verdict.** "Fails" and "High impact" are reserved for things that, if true, change the verdict. Under a "proceed" verdict, nothing is marked "fails" or "high"; improvements go in as "minor" or "refinement". If you find a real high-impact objection, the verdict must change too.

**Always end constructively**
- A verdict: **proceed**, **proceed with conditions**, **pause until X**, or **stop**.
- A repair for each major objection, where one exists.
- **Kill criteria**: measurable conditions decided now that would stop the plan later.
- The **cheapest test**: the fastest, lowest-cost action that would confirm or kill the biggest assumption.
- **What would change my mind**: the evidence that would flip the verdict.

## Workflow
1. **Steelman**: restate the proposal and its goal. (Check: the author would agree with the restatement.)
2. **Assumptions**: list them, type them, and apply the load-bearing test. (Check: at least one assumption per relevant risk type considered.)
3. **Evidence**: rate the evidence for each load-bearing assumption on the ladder. (Check: none marked "strong" without saying what the evidence is.)
4. **Objections and traps**: run the trap list, then the premortem. (Check: 3 premortem stories with mechanisms.)
5. **Rank** the top objections. (Check: each has impact, evidence and a repair or "no repair".)
6. **Verdict** with conditions, kill criteria, cheapest test, and what would change your mind. (Check: kill criteria are measurable.)

## Deliverable
Use [references/template.md](references/template.md). For a quick sanity check, give the verdict, top 3 objections, and the cheapest test.

## Worked examples
### Example 1: "50 people said they'd buy"
- Input: A €49/month SaaS for freelancers. 50 people (mostly LinkedIn contacts) said in a survey they'd pay. The plan is to build for 4 months, then launch.
- Expected: Steelman (the pain may be real; there's early interest). The load-bearing assumption is willingness to pay at €49; the evidence is survey intent from a friendly sample (low on the ladder). Premortem: launch to few paying users; the price is too high for the segment; no repeatable channel. Verdict: proceed with conditions. Cheapest test: a landing page with real checkout or paid pre-orders, or a manual concierge version sold to 5–10 strangers before building. Kill criterion: fewer than N paid pre-orders after M targeted outreaches (numbers set by the owner, written down now).
- Common wrong answer: either "great validation, build it" or a pile of generic objections with no test.

### Example 2: "rewrite the backend in Rust"
- Input: "Our Node API is slow; let's rewrite it in Rust over 3 months."
- Expected: Ask for profiling data. The load-bearing assumption is that the language runtime is the bottleneck, when slow APIs are more often queries, N+1 calls or missing indexes. Premortem: the rewrite drags past 3 months, features freeze, the bottleneck was the database. Verdict: pause until profiling shows where time goes. Cheapest test: trace 3 slow endpoints. Repair: fix the measured bottleneck first.
- Common wrong answer: debating Rust vs Node in general.

### Example 3: a strong proposal
- Input: Raise prices 15% for new customers only; existing customers are grandfathered; churn and conversion are tracked weekly; rollback is possible in a day.
- Expected: Say the plan is sound: reversible, measured, existing customers protected. Note residual risks (seasonality distorting the comparison, sales pushback) and define the kill criterion (conversion drop beyond an agreed threshold). Verdict: proceed.
- Common wrong answer: inventing objections to look rigorous.

## Acceptance gate
- [ ] Steelman present and fair.
- [ ] Load-bearing assumptions identified and their evidence rated.
- [ ] Objections ranked by impact × evidence; weak ones dropped.
- [ ] Every "fails" or "high" label is consistent with the verdict.
- [ ] Verdict, repairs, measurable kill criteria, cheapest test, and "what would change my mind" all present.
- [ ] No invented data, base rates or probabilities; estimates are labelled.
