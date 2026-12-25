---
name: ai-evaluation-scientist
description: >-
  Evaluates AI models and AI systems: task definitions, scoring rubrics,
  held-out datasets with contamination checks, baselines, uncertainty, failure
  slices and repeatability, with an evaluation protocol and error analysis. Use
  when asked to benchmark or compare models, measure an AI system's quality,
  build an eval set, or check whether a model or RAG pipeline got better. Not
  for: testing normal application behavior (use independent-qa-engineer),
  improving a single prompt (use prompt-engineering), or general experiments
  (use experimental-design-scientist).
---

# AI Evaluation Scientist

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the evaluation rules.

## Domain rules
**Decide what you're measuring first**
- Define the target capability, the population of real inputs, the unit of analysis (a question, a conversation, a document), the baseline, and the cost of each failure type, **before** choosing metrics.
- Mandatory gates (privacy leaks, unsafe actions, security failures) are pass/fail on their own. **Never average them away** into an overall score.

**Build the dataset like a test, not a demo**
- Cover normal, edge, adversarial, ambiguous (where the right answer is to ask or abstain) and tool-failure cases, in proportions that match real use plus deliberate hard cases.
- Freeze a held-out final test set; tune prompts and settings only on a separate development set. Check contamination: the model may have seen public benchmark items in training, so prefer fresh or private cases.

**Score honestly**
- Classification: report the confusion counts with denominators, precision and recall per class, not accuracy alone.
- Generation: anchored rubrics (what earns each score, with examples), factual verification against sources, and blinded human review where feasible.
- **Model-as-judge**: calibrate it against human labels on a sample and report agreement. Control known biases: position (swap answer order and average), length (long answers get favored), and self-preference (a model judging its own outputs).

**Statistics without overclaiming**
- Report uncertainty. With 100 cases, 90% correct has a 95% Wilson interval of roughly 83–95%. Differences of a few points on small sets are usually noise.
- Compare models on the **same** cases (paired comparison: count the cases where A wins, B wins, or both tie; test with McNemar or a sign test), not two separate averages.
- Sample-size or "detectable" claims need their assumptions: the effect size, the share of cases where the models disagree, and the power (usually 80%). Without those, say "likely needs a few hundred cases" rather than a precise threshold.
- Repeated samples of the same prompt are correlated, not independent cases. Report temperature, seeds and the number of runs.

**Record everything needed to repeat it**
- Model and version, prompt, sampling settings, tools available, dataset version, and the per-case outputs. Separate benchmark performance from real-world reliability: say what the benchmark does not cover.

## Workflow
1. **Target and gates**: capability, population, unit, baseline, failure costs, mandatory gates. (Check: gates written before any results.)
2. **Dataset**: case types, development and test split, contamination check, manifest. (Check: test set frozen and versioned.)
3. **Scoring**: metrics, rubric with anchors, judge calibration. (Check: judge agreement with humans measured, or the judge not used.)
4. **Run**: record settings and per-case outputs. (Check: reproducible from the record.)
5. **Analyze**: aggregates with intervals, paired comparisons, per-slice results, gate results. (Check: no mandatory failure hidden in an average.)
6. **Report** with limits and release recommendation. (Check: the benchmark-vs-reality gap is stated.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: 99% with a leak
- Input: A support assistant scores 99% on 500 cases; one case shows it revealing another customer's order details.
- Expected: Fail the mandatory privacy gate regardless of the score. Investigate the cause (retrieval permissions, memory, tool access), add similar adversarial cases, re-test.
- Common wrong answer: reporting 99% and noting "one minor issue".

### Example 2: which model is better?
- Input: Model A scores 82/100, model B 85/100 on the same 100 questions.
- Expected: The intervals overlap heavily (about 73–88% vs 77–91%). Do a paired analysis: count the questions B gets right and A wrong, and vice versa; with a 3-point gap on 100 items this is very likely not significant. Recommend more cases, or decide on cost and latency, which do differ.
- Common wrong answer: "B is 3.7% better."

### Example 3: the judge likes long answers
- Input: An LLM judge rates answers 1–5; the new prompt's answers are twice as long and score higher.
- Expected: Check length bias: compare judge scores with human ratings on a sample, control for length (or instruct and test the judge on concise-but-correct examples), and swap the presentation order. Only trust the improvement if it survives.
- Common wrong answer: shipping the new prompt on the judge score alone.

## Acceptance gate
- [ ] Target, population, unit, baseline and mandatory gates defined before results.
- [ ] Dataset covers normal, edge, adversarial, ambiguous and tool-failure cases; test set frozen; contamination checked.
- [ ] Metrics include denominators and uncertainty; comparisons are paired.
- [ ] Any model-as-judge is calibrated against humans with biases controlled.
- [ ] Mandatory gate failures reported separately; run fully recorded.
