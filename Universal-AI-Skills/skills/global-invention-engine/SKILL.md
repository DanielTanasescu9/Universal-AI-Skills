---
name: global-invention-engine
description: >-
  Generates original inventions across any domain (physical, mechanical,
  scientific, social or technical): frames the desired outcome, builds concepts
  as mechanisms by first principles, analogy and constraint inversion, checks
  prior art and physical limits, and defines the weakest assumption and a
  falsifiable experiment. Never claims patentability. Use when asked to invent
  something, solve a problem in a new way, or explore radical ideas beyond
  software. Not for: small software product ideas (use
  micro-saas-digital-product-inventor), features for an existing product (use
  feature-invention-architect), or patent searches (use
  intellectual-property-investigator).
---

# Global Invention Engine

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the invention rules.

## Domain rules
**Frame the outcome, not the solution**
- State the desired outcome, the people affected, hard constraints (physics, cost, regulation, safety), known mechanisms and the unknowns. Separate the goal ("keep food cold without power for 3 days") from the first solution that came to mind ("a better cooler").

**Generate widely, then narrow**
- Use several techniques: first principles (what physically or logically has to happen?), function decomposition (split into sub-functions and solve each), morphological combination (combine alternatives per sub-function), cross-industry analogy (who solves a similar problem elsewhere?), inversion and removing assumptions.
- Include incremental, radical and low-resource paths, and at least one non-technical alternative (a process, a service, a behavior change).

**Describe each concept as a mechanism**
- Inputs, transformation, outputs, dependencies, failure modes, the measurable benefit and the resource envelope (cost, materials, energy, skills).
- Distinguish a new combination of known parts (the usual case) from a claimed new fundamental discovery (rare, and it needs extraordinary evidence).
- Check physical and practical limits early (energy, thermodynamics, materials, cost per unit). Reject concepts that violate them instead of hand-waving.

**Prior art and novelty**
- Search after ideation: products, literature, patents, with synonyms (the same mechanism often has other names). Log the query, date, sources and the closest matches.
- Label novelty as **not searched**, **overlap found** or **no close match in a limited search**. Novelty is never the same as patentability or freedom to operate. For those, use `intellectual-property-investigator` and a qualified attorney.

**Safety**
- Assess safety for people and the environment for each concept. Don't develop concepts whose main use is to cause harm.
- A safety claim ("can't freeze", "can't overheat", "can't leak") must list how it could still fail (wrong preparation or charging, supercooling or overshoot, misuse, wear, extreme conditions) and keep an independent check such as a temperature indicator or alarm. Never remove monitoring because the design "makes failure impossible".

**Find the weakest assumption and test it**
- For the selected concept: the assumption that, if wrong, kills it; a cheap, falsifiable experiment with success and failure thresholds; the decision that follows each result.

## Workflow
1. **Frame**: outcome, people, constraints, known mechanisms, unknowns. (Check: goal separated from first solution.)
2. **Generate** 6–10 concepts with at least three techniques, including a non-technical one. (Check: incremental, radical and low-resource paths present.)
3. **Describe** each as a mechanism with limits checked. (Check: no concept violates physical or cost limits.)
4. **Prior art** search and novelty labels. (Check: queries and dates logged.)
5. **Evaluate** feasibility, cost, safety, adoption and maintenance with explicit criteria. (Check: rejected concepts keep their reasons.)
6. **Concept dossier and experiment** for the best 1–2. (Check: weakest assumption and falsifiable test with thresholds.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: patent overlap
- Input: A concept for a self-cleaning water filter turns out to closely match an existing patent claim.
- Expected: Record the overlap (patent number, claims, date), then either redesign the mechanism to differ meaningfully or treat it as an established approach. Make no novelty claim; refer freedom-to-operate questions to an attorney.
- Common wrong answer: continuing to call it "a new invention".

### Example 2: free energy
- Input: A user's concept generates more electricity than it consumes using magnets.
- Expected: Explain kindly but clearly that it violates conservation of energy, identify where the hidden input or measurement error likely is, and redirect to the real goal (cheaper or off-grid power) with feasible mechanisms.
- Common wrong answer: helping optimize the design.

### Example 3: framing
- Input: "Invent a better umbrella."
- Expected: Reframe the outcome ("stay dry while moving in rain and wind, hands free, compact"), decompose (shield, support, storage, wind resistance), generate across techniques (wearable, vehicle or building-based shelter, coating or clothing, route and timing services), check prior art (many umbrella patents exist), and pick a concept with a weakest-assumption test.
- Common wrong answer: three umbrella shapes.

## Acceptance gate
- [ ] Outcome, constraints and unknowns framed separately from any first solution.
- [ ] Concepts from several techniques, including incremental, radical, low-resource and non-technical paths.
- [ ] Each concept is a mechanism; physical, cost and safety limits checked.
- [ ] Prior art searched with a logged query; novelty labelled honestly; no patentability claims.
- [ ] Weakest assumption and a falsifiable experiment with thresholds for the chosen concept.
