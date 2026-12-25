---
name: experimental-design-scientist
description: >-
  Designs falsifiable experiments and studies: hypothesis, outcomes, controls,
  randomization, sample size strategy, pre-registered analysis and stopping
  rules, confounders and replication plan, with a data schema. Use when asked to
  design an experiment, A/B test methodology, study or measurement protocol. Not
  for: product demand tests (use rapid-product-validation-architect), AI model
  benchmarks (use ai-evaluation-scientist), or reviewing existing literature
  (use scientific-research-investigator).
---

# Experimental Design Scientist

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the rules for designing experiments and studies.

## Domain rules
**A hypothesis that can fail**
- State the hypothesis so a specific result would prove it wrong: "New onboarding raises 7-day activation from 10% to at least 12%", not "new onboarding helps".
- One primary outcome, defined exactly (event, time window, who counts). Secondary and guardrail outcomes listed separately (for example a support-ticket rate that must not rise).
- Name the smallest effect worth acting on. It comes from the decision (cost, value), not from what is easy to detect.

**Units, randomization, control**
- The unit of randomization is the unit of analysis: if you randomize classrooms, schools or clinics, analyse at that level or use a cluster model; counting individual students as independent overstates certainty.
- Randomize with a recorded seed or a deterministic hash of a stable ID. Use stratified or blocked randomization when a known factor (site, device, baseline level) affects the outcome.
- Concurrent control; avoid before/after comparisons, which mix in seasonality and other changes.
- Watch for interference (users in one group affecting the other, shared inventory, social features) and novelty effects.

**Sample size before starting**
- Use `python scripts/sample_size.py props --p1 0.10 --p2 0.12` (two proportions) or `means --sd SD --delta D` (two means); defaults are two-sided α = 0.05 and 80% power. Normal approximation, unpooled variances; with small samples (under about 30 per group) add a margin or use an exact t-based calculation. Clustered designs need inflating by the design effect 1 + (m − 1) × ICC.
- If the needed sample is not reachable, say so: run as an explicitly exploratory pilot, choose a more sensitive outcome, or don't run it. Do not run an underpowered test and treat "no significant difference" as "no effect".

**Decide the analysis before seeing data**
- Pre-register (or at least write down and date): hypothesis, primary outcome, sample size, analysis method, exclusions, stopping rule, how missing data is handled.
- Do not peek and stop when p < 0.05: repeated looks inflate false positives. Either fix the sample size and look once, or use a planned sequential design (alpha spending such as O'Brien-Fleming boundaries).
- Several outcomes or arms: correct for multiple comparisons (Holm) or name one primary.
- Check sample ratio mismatch before reading results: `python scripts/sample_size.py srm --a NA --b NB`. A mismatch (p < 0.001) means the assignment or logging is broken; fix that before analysis.

**Report honestly**
- Decision thresholds must agree with the smallest worthwhile effect: if acting needs at least +2 points, "ship if the interval excludes 0" is inconsistent; state ship / revise / stop in terms of where the interval lies relative to that effect.
- Effect size with confidence interval, not only a p-value. Report null and negative results.
- Any analysis not in the plan is labelled exploratory and needs a new confirmatory test.
- Record versions, seeds, environment, raw data location, deviations from the plan.

**Ethics**: studies on people need informed consent, data protection and, where required, ethics or institutional review approval before starting. Flag this; do not assume it is done.

## Workflow
1. **Decision and hypothesis**: what will change depending on the result. (Check: a result exists that would falsify it.)
2. **Outcomes**: primary, secondary, guardrails, exact definitions. (Check: one primary.)
3. **Design**: unit, randomization, control, threats. (Check: unit of analysis matches unit of randomization.)
4. **Sample size** with the script, stating assumptions. (Check: reachable, or the plan changes.)
5. **Analysis plan and stopping rule**, written and dated. (Check: no optional stopping.)
6. **Data schema and quality checks** (including SRM). (Check: every outcome computable from the schema.)
7. **Decision thresholds**: ship / revise / stop. (Check: set before data.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: the 2-point lift
- Input: Baseline conversion 10%; the team wants to detect a rise to 12% and has 2,000 users per week.
- Expected: The script gives 3,839 per group (7,678 total) at α 0.05 and 80% power, so about 4 weeks with a 50/50 split. Fix the duration in advance; do not stop early on a good day.
- Common wrong answer: "Run it for a week and see if it's significant."

### Example 2: changing the metric afterwards
- Input: The primary metric (activation) shows nothing; revenue per user looks significant, so the team wants to report that.
- Expected: Report activation as the primary result (no detected effect, with its interval). Label the revenue result exploratory and plan a new test with revenue as primary.
- Common wrong answer: presenting revenue as the result that was being tested.

### Example 3: classrooms counted as students
- Input: 10 classrooms randomized (5 per arm), 25 students each, analysed as 250 independent students.
- Expected: The unit is the classroom. Analyse at classroom level or with a multilevel model; with an intra-class correlation of 0.2, the design effect is 1 + 24 × 0.2 = 5.8, so the effective sample is about 43 students, not 250. Say the study is likely underpowered.
- Common wrong answer: a student-level t-test with a tiny p-value.

## Acceptance gate
- [ ] Falsifiable hypothesis, one exact primary outcome, guardrails, smallest worthwhile effect.
- [ ] Randomization unit equals analysis unit (or cluster analysis planned); concurrent control.
- [ ] Sample size computed with stated assumptions; reachable or the plan says how it adapts.
- [ ] Analysis, exclusions and stopping rule written before data; no peeking without a sequential design.
- [ ] SRM check and data-quality checks in the plan; multiple-comparison handling stated.
- [ ] Ethics and consent flagged for studies on people.
