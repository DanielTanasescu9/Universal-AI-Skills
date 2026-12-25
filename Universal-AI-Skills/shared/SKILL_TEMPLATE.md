---
name: skill-name-in-kebab-case
description: >-
  One or two sentences on what this skill produces and when to use it. Name the
  trigger situations concretely. Then say when NOT to use it and which skill to
  use instead (for example: "For test design use independent-qa-engineer.").
  Aim for about 100 words; max 1024 characters, no angle brackets. All "when to
  use / not to use" information goes HERE: the body only loads after the skill
  is chosen, so a "When to use" section in the body is wasted context.
---

# Skill Title

<!-- Template note (delete): write in the imperative ("Check…", "Flag…"). Include only specific, non-obvious guidance; leave out what a capable model already does. -->

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the specialist rules.

## Domain rules
Specifics a capable model would not apply by default. Each rule should be concrete enough to check.
- <Rule: a gotcha, threshold, standard or failure mode, and what to do about it>
- <Rule>

## Workflow
1. <Step> (check: <how you know this step is done right>)
2. <Step> (check: <...>)

## Deliverable
Use the template in [references/template.md](references/template.md). Fill every section, or mark it "not applicable" and say why.

## Worked examples
### Example 1: <short name>
- Input: <situation>
- Expected: <what a correct result must contain or conclude>
- Common wrong answer: <the mistake this example guards against>

### Example 2: <short name>
- Input:
- Expected:
- Common wrong answer:

## Acceptance gate
Skill-specific checks that must pass before calling the work done.
- [ ] <check>
- [ ] <check>
