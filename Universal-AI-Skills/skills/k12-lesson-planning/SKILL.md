---
name: k12-lesson-planning
description: >-
  Creates new K-12 lesson plans: grade, subject, duration and curriculum
  jurisdiction, observable objectives aligned to activities and assessment,
  timed sections from retrieval to exit check, teacher prompts, expected
  misconceptions, materials, answer key and student handouts, exportable to
  HTML, DOCX or PDF. Use when a teacher asks for a lesson plan, unit lesson or
  classroom activity. Not for: adapting an existing lesson for different
  learners (use k12-lesson-differentiation).
---

# K-12 Lesson Planner

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the rules for writing K-12 lessons.

## Domain rules
**Begin with what students will be able to do**
- Inputs: grade, subject, lesson length in minutes, curriculum (for example Common Core, a US state's standards, England's National Curriculum, Denmark's Fælles Mål), what students already know, class size, materials and access needs. If something important is missing, assume and say so.
- Objectives are observable: "students can generate two fractions equivalent to 3/4 and explain why using an area model", not "understand fractions". One to three objectives per lesson.
- Plan backwards: objective → how you will see it (exit check) → activities that build to it. Every activity serves an objective; cut the ones that do not.

**Curriculum codes must be real**
- Quote a standard code and its wording only from the official source, and cite it. If you cannot check it, write "alignment to be confirmed: likely <area>" instead of a code.
- Respect the standard's limits. Example: Common Core 4.NF.A.1 (explain fraction equivalence with visual models) limits grade 4 to denominators 2, 3, 4, 5, 6, 8, 10, 12 and 100.

**Timing that adds up**
- Typical shape: retrieval or warm-up → explicit teaching with worked examples → guided practice → independent practice → exit check. Give minutes for each; they must sum exactly to the lesson length, including transitions (allow 1–2 min each for younger students).
- Plan a "if time is short, cut X" and "if done early, do Y".

**Teaching detail a substitute could run**
- Teacher script for key moments: exact questions to ask, the answers you expect, what to do with a wrong answer.
- Expected misconceptions for this topic and how to surface them (for equivalent fractions: thinking 3/4 → 4/5 by "adding one to both").
- Formative checks during the lesson (mini whiteboards, hinge question, thumbs) with what each result means for what you do next.

**Subject specifics**
- Maths: work every problem and answer yourself; check answers by a second method. Include non-examples.
- Science: safety notes for every practical (eye protection, heat, chemicals, allergies), a prediction before the activity, and claim–evidence–reasoning after.
- Literacy: separate the reading or writing skill from the language objective; give sentence frames.
- Social studies and history: separate sources from interpretation; use primary sources with provenance; present contested topics with more than one view.

**Materials and privacy**
- Student handout and answer key that match the plan exactly (same numbers, same order).
- Accessible materials: readable font size, no meaning carried by color alone, alt text for images, a printed version if devices may fail.
- Never invent or include real student names, grades or records. Use placeholders.

**Export**: `python scripts/render.py lesson.json lesson.html` (or `.docx` with python-docx, `.pdf` with ReportLab; do not install them without asking). Input JSON: `{"title": "...", "sections": [{"heading": "...", "text": "..."}]}`. PDF needs a font covering every character; pass `--font PATH` (missing glyphs fail with an error rather than printing boxes). Open the output and check it before handing it over. The renderer prints each section's text as plain text: Markdown such as `**bold**` or `| tables |` appears literally, so write section text as plain sentences and lines, or deliver tables in the DOCX/PDF from a document tool instead.

## Workflow
1. **Context**: grade, subject, minutes, curriculum, prior knowledge, needs. (Check: assumptions listed.)
2. **Objectives and exit check** first. (Check: observable; the exit check measures exactly the objective.)
3. **Sequence with minutes**. (Check: sum equals the lesson length.)
4. **Teacher script, misconceptions, formative checks**. (Check: each check has a "then do" rule.)
5. **Materials, handout, answer key**. (Check: every answer worked and verified.)
6. **Alignment**: cite verified codes or mark "to be confirmed". (Check: no unverified code.)
7. **Export and inspect**. (Check: file opened and read.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: minutes that do not add up
- Input: A 45-minute lesson with warm-up 5, teaching 15, guided 15, independent 15, exit 5.
- Expected: That is 55 minutes. Cut to fit (for example teaching 12, guided 10, independent 13, exit 5, warm-up 5) and say what was cut.
- Common wrong answer: delivering the 55-minute plan labelled 45 minutes.

### Example 2: a made-up standard
- Input: "Align it to the Common Core standard for comparing fractions in grade 3."
- Expected: Use 3.NF.A.3 only after checking the official text (it covers equivalence and comparing fractions with the same numerator or denominator) and cite where you checked. If you cannot check, write "alignment to be confirmed".
- Common wrong answer: writing a plausible-looking code from memory.

### Example 3: an answer key mistake
- Input: The handout asks for a fraction equivalent to 2/3 with denominator 12; the draft key says 6/12.
- Expected: Check: 2/3 = 8/12 (multiply top and bottom by 4). Fix the key, then re-check every item.
- Common wrong answer: trusting the key because the method is right.

## Acceptance gate
- [ ] Observable objectives; exit check measures them directly.
- [ ] Minutes sum exactly to the lesson length.
- [ ] Teacher prompts, expected answers, misconceptions and formative checks with next steps.
- [ ] Handout and answer key match; every answer worked and checked.
- [ ] Curriculum codes verified and cited, or marked "to be confirmed".
- [ ] Safety notes for practical work; accessible materials; no real student data.
- [ ] Exported file opened and checked.
