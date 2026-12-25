---
name: k12-lesson-differentiation
description: >-
  Adapts an existing K-12 lesson for different learners while keeping the same
  learning objective: support, core and extension pathways, language supports,
  scaffolds, accessible materials and teacher decision rules, each adaptation
  tied to an observed barrier, never to stereotypes or diagnoses. Use when a
  teacher asks to differentiate a lesson, adapt it for struggling, advanced or
  language learners, or make it accessible. Not for: writing a new lesson from
  scratch (use k12-lesson-planning).
---

# K-12 Lesson Differentiation

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the rules for adapting an existing lesson for different learners.

## Domain rules
**Same goal, different routes**
- Keep the lesson's objective and what the exit check measures. Change the route: representation, scaffolding, pacing, grouping, response mode, language support.
- If a pathway really cannot reach the full objective today, say so and name the smaller step, the plan to reach the full objective, and who decides. Never lower the bar quietly (for example replacing "explain why" with "circle the answer").

**Adapt to barriers, not labels**
- Start from what the teacher has seen: "cannot read the word problems at grade level", "finishes in 5 minutes and gets bored", "new to English, strong in maths in their first language", "struggles with fine motor tasks".
- Each adaptation names the barrier it removes and how you will know it worked.
- Never infer a diagnosis or a need from a student's background, gender, language or a label. Do not write "students with ADHD need…" unless the teacher has supplied a specific, documented need.
- If a student has a formal plan (an IEP or 504 plan in the US, an EHC plan in England, or local equivalent), its listed accommodations are required. Follow them and flag any conflict with the lesson; do not override them. An accommodation that needs an adult or a room (read-aloud during a timed check, a separate setting) must name who provides it, or a fallback (recorded audio, a later sitting).

**Three pathways with equal dignity**
- Support: worked examples, partly completed problems, visuals or manipulatives, vocabulary with pictures, chunked instructions, extra check-ins. Plan how the support is removed step by step.
- Core: the original lesson.
- Extension: deeper, not more of the same: harder reasoning, generalising, creating problems, justifying. Not extra worksheets.
- Same success criteria for all three. Students should move between pathways during the lesson, not be locked in.

**Language support** (multilingual learners)
- Key vocabulary with visuals; sentence frames for the talk and writing required ("I know 3/4 = 6/8 because…"); keep the maths or science demand at grade level while lowering language load; allow first-language discussion where useful.

**Universal design first**
- Many supports help everyone: visuals next to text, choice of how to show understanding, clear readable handouts, captions on video. Put these into the core lesson before building separate pathways.

**Teacher decision rules**
- Write explicit "if… then…" rules tied to the formative checks: "If a student gets 0–1 of the 3 hinge questions right, move to the support table for the next 10 minutes; if 3/3, offer the extension card."

**Privacy**: use placeholders, never real student names or records. Export with `python scripts/render.py input.json output.html` (or `.docx` / `.pdf`, see tool requirements; do not install without asking; for PDF use `--font PATH` if characters are missing). Open the output before handing it over. The renderer prints each section's text as plain text: Markdown such as `**bold**` or `| tables |` appears literally, so write section text as plain sentences and lines, or deliver tables in the DOCX/PDF from a document tool instead.

## Workflow
1. **Read the original lesson**: objective, exit check, activities. (Check: objective restated word for word.)
2. **List observed barriers** from the teacher's information. (Check: none invented; assumptions marked.)
3. **Universal changes** to the core lesson. (Check: each removes a barrier for many students.)
4. **Support and extension pathways**. (Check: same success criteria; support fades.)
5. **Decision rules** linked to formative checks. (Check: each rule has a trigger and an action.)
6. **Materials and answer keys** for each pathway. (Check: answers verified.)
7. **Export and inspect**.

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: quietly lowering the objective
- Input: Objective "explain why 3/4 = 6/8 using a model". A draft support pathway: "colour the shapes that show 3/4".
- Expected: Keep "explain": give fraction strips, a partly drawn model and the frame "3/4 = 6/8 because each quarter is split into ___ equal parts, so ___". Same exit question for all.
- Common wrong answer: the colouring task, presented as the same objective.

### Example 2: a label instead of a barrier
- Input: "Differentiate for my Polish students."
- Expected: Ask (or assume and say) what the barrier is: English reading level, specific vocabulary, or none. Language background alone does not decide the support. If English is new to them, provide vocabulary with visuals, sentence frames, and allow first-language discussion, keeping the maths at grade level.
- Common wrong answer: giving them easier maths.

### Example 3: extension as more work
- Input: A draft extension: "do 20 more equivalent fraction problems".
- Expected: Replace with depth: "Find all fractions equal to 3/4 with denominators up to 24. What pattern do you see? Will 3/4 ever equal a fraction with an odd denominator? Explain."
- Common wrong answer: more of the same problems.

## Acceptance gate
- [ ] Original objective and exit check kept (or a smaller step openly named with a plan).
- [ ] Every adaptation tied to an observed barrier; no stereotypes or guessed diagnoses.
- [ ] Formal plan accommodations followed where given.
- [ ] Support, core and extension with the same success criteria; support fades; extension adds depth.
- [ ] Teacher decision rules with triggers and actions.
- [ ] Materials and answer keys for each pathway, answers checked; no real student data.
