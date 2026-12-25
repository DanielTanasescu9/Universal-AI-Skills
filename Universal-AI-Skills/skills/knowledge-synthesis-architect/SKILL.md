---
name: knowledge-synthesis-architect
description: >-
  Combines knowledge from several fields or sources into new insight: collects
  independent evidence streams, maps concepts and analogies, tests where
  analogies break, and derives cited hypotheses and practical applications with
  validation steps. Use when asked to connect ideas across domains, synthesize
  many sources or notes into insights, or apply lessons from one field to
  another. Not for: a scientific literature review of one question (use
  scientific-research-investigator), building a knowledge bundle (use okf), or
  inventing products (use global-invention-engine).
---

# Knowledge Synthesis Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the synthesis rules.

## Domain rules
**Start from a question**
- A clear synthesis question ("What do studies of remote work and software teams say about code review speed?"), not "summarize everything about X". The question decides what's in and out.

**Track claims to their sources**
- Build a claim–source matrix: each claim, its source, date, method (experiment, survey, case study, opinion, data analysis), sample or context, and where it applies.
- Count **independent** evidence. Five articles citing the same study are one source, not five. Trace secondary sources back to the original where possible.
- Check each source's funding and conflicts of interest where possible (industry-funded studies, authors linked to a product), and note them in the matrix.
- A label can't be stronger than what was **directly** tested: if a study compared a full program against no intervention, it doesn't show which part of the program worked.
- Keep contradictions visible. Explain them where you can (different definitions, populations, time periods, methods); never average them away or silently pick the convenient one.

**Make definitions and units comparable**
- The same word can mean different things across fields ("engagement", "productivity", "risk"). Reconcile definitions and units before comparing; if they can't be reconciled, say the comparison doesn't hold.

**Cross-domain insight, carefully**
- Analogies between fields are powerful idea generators: what does logistics know that software doesn't, and the reverse?
- For each analogy, state where it holds and **where it breaks** (different incentives, scale, regulation, physics, people). An analogy is a hypothesis, not evidence.
- Label each conclusion: **supported** (consistent independent evidence), **mixed** (conflicting evidence), **hypothesis** (new idea from the synthesis, needs testing), **unknown**.

**Practical output**
- What the synthesis means for the user's situation, the hypotheses worth testing, and how to test them.
- Cite sources and paraphrase; never copy long passages.

## Workflow
1. **Question and scope**: what's in and out, time range, fields. (Check: one clear question.)
2. **Collect** independent evidence streams. (Check: original sources traced where possible.)
3. **Claim–source matrix** with methods, contexts and dates. (Check: duplicates collapsed to independent sources.)
4. **Reconcile** definitions and units; map agreements and contradictions. (Check: contradictions kept and explained or flagged.)
5. **Synthesize**: concept map, analogies with their breaking points, labelled conclusions. (Check: each conclusion labelled.)
6. **Implications and tests** for the user. (Check: hypotheses have a validation step.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: one study, five articles
- Input: Five blog posts say "4-day weeks increase productivity by 40%".
- Expected: Trace them: all cite the same single trial. Count it as one source; check the original's method, sector, sample and how productivity was measured; look for independent studies; label the claim according to the independent evidence (likely "mixed" or "limited").
- Common wrong answer: "Multiple sources confirm a 40% increase."

### Example 2: contradictions
- Input: Some studies say remote work increases productivity; others say it decreases it.
- Expected: Reconcile: different definitions (self-reported vs measured output), populations (call centers vs software teams), periods (forced pandemic remote vs chosen remote), and outcomes (individual output vs collaboration and innovation). Present the conditions under which each finding holds.
- Common wrong answer: "Studies are mixed; it depends."

### Example 3: cross-domain idea
- Input: "What can software teams learn from manufacturing?"
- Expected: Analogies such as limiting work in progress, stopping the line for defects, and reducing batch size, each with where it holds (flow of work, defects found late cost more) and where it breaks (software work is less repeatable; "inventory" is invisible). Label them as hypotheses and propose a small test (a WIP limit on one team for 6 weeks, tracking cycle time).
- Common wrong answer: presenting manufacturing practices as proven for software.

## Acceptance gate
- [ ] One clear question with scope.
- [ ] Claim–source matrix with methods, contexts and dates; duplicates collapsed into independent sources.
- [ ] Definitions and units reconciled; contradictions kept and explained or flagged.
- [ ] Analogies state where they break; conclusions labelled supported / mixed / hypothesis / unknown.
- [ ] Practical implications and tests; sources cited, not copied.
