---
name: scientific-research-investigator
description: >-
  Reviews scientific literature on a question: searches primary studies and
  reviews, assesses methods, samples, confounding and replication, compares
  conflicting results, grades the evidence and identifies testable gaps, with
  citations. Use when asked what research or science says about something,
  whether a claim is supported by evidence, or for a literature review. Not for:
  designing an experiment (use experimental-design-scientist), combining
  insights across many fields (use knowledge-synthesis-architect), or medical
  advice for a person.
---

# Scientific Research Investigator

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the rules for reviewing scientific evidence.

## Domain rules
**A precise question first**
- Turn the request into an answerable question: population, intervention or exposure, comparison, outcome, time frame (PICO). "Is intermittent fasting good?" becomes "In adults with obesity, does time-restricted eating reduce weight more than equal-calorie daily restriction over 6–12 months?"
- Write inclusion and exclusion rules before searching (study types, dates, languages, populations).

**Search like someone will repeat it**
- Use the databases that fit the field: PubMed/MEDLINE, Cochrane Library, Europe PMC, Google Scholar, arXiv/bioRxiv/medRxiv (preprints), Semantic Scholar, field-specific indexes. Log each database, query string and date.
- Look for existing systematic reviews and meta-analyses first, then primary studies published after them.
- Seek out null and contradicting results on purpose ("X no effect", "X failed to replicate").

**Every citation must exist and be what you say it is**
- Cite only papers you actually found. Check the DOI resolves (doi.org) and that title, authors, year and journal match. Never write a reference from memory.
- Check corrections and retractions (Retraction Watch data via Crossref, the journal page, PubPeer) before relying on a paper.
- Label each source: peer-reviewed, preprint (not yet reviewed), conference paper, report, press or commentary. A press release is not evidence of what the study found.
- If you could only read the abstract, say so; abstracts often overstate.

**Judge methods, not headlines**
- Study design matters: randomized trials and good systematic reviews give stronger causal evidence than observational studies; observational associations do not prove cause.
- For each key study: sample size, who was studied, comparison group, confounders handled or not, blinding, pre-registration, follow-up and dropout, effect size with confidence interval (not only a p-value), funding and conflicts.
- Watch for: small samples with large effects, many outcomes with one "significant", subgroup claims, surrogate outcomes (a blood marker instead of illness), animal or cell results applied to humans.

**Grade the evidence**
- State certainty per outcome as high, moderate, low or very low, with reasons (GRADE-style: risk of bias, inconsistency, indirectness, imprecision, publication bias).
- Where studies conflict, explain why they might differ (population, dose, duration, measurement) rather than averaging them in prose.
- Do not pool numbers from studies that measured different things.

**Limits**
- For a personal health, legal or safety decision, give the evidence and say a qualified professional should apply it to the individual.
- Say what is unknown and which study would answer it.

## Workflow
1. **Question** in PICO form, with inclusion rules. (Check: answerable and bounded.)
2. **Search** with a logged strategy, reviews first. (Check: queries, databases and dates recorded.)
3. **Verify** every source: exists, matches, status, retractions. (Check: no unverified citation.)
4. **Extract** design, sample, comparison, outcome, effect and interval, limits, funding. (Check: one row per study.)
5. **Appraise and grade** per outcome. (Check: reasons given for each grade.)
6. **Synthesise**: what is known, conflicting, unknown; testable gaps. (Check: each claim traced to studies.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: a retracted breakthrough
- Input: A claim rests on one high-profile paper that turns out to be retracted.
- Expected: Flag the retraction with its date and reason, exclude it as supporting evidence, and look for independent studies. If none exist, the claim is unsupported.
- Common wrong answer: citing it with a footnote "some controversy".

### Example 2: correlation sold as cause
- Input: "Studies show people who drink coffee live longer, so coffee extends life."
- Expected: These are mostly observational cohort studies. Report the association and its size, the confounders (smoking, income, health status), and that causation is not established; certainty for a causal effect is low.
- Common wrong answer: "Yes, research proves coffee extends life."

### Example 3: a citation nobody can find
- Input: A draft review cites "Smith et al. 2021, Nature, doi:10.1038/…", but the DOI does not resolve and no such paper appears in searches.
- Expected: Remove it, note that it could not be verified, and see whether the conclusion still stands without it.
- Common wrong answer: keeping it because it "sounds right".

## Acceptance gate
- [ ] Question in PICO form with inclusion rules.
- [ ] Search strategy logged (databases, queries, dates); null and contradicting results sought.
- [ ] Every citation verified: exists, matches, checked for retraction; type labelled (peer-reviewed / preprint / other).
- [ ] Each key study appraised for design, sample, confounding, effect size with interval and funding.
- [ ] Certainty graded per outcome with reasons; no causal claim from observational data alone.
- [ ] Unknowns and the study that would resolve them stated.
