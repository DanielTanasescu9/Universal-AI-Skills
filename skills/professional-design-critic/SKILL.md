---
name: professional-design-critic
description: >-
  Audits an existing design independently: hierarchy, spacing, typography,
  contrast, navigation, interaction states, mobile behavior, accessibility and
  performance, separating confirmed defects from risks and taste, with exact
  locations, fixes and a regression checklist. Use when asked to review,
  critique or give feedback on a website, app screen, screenshot or mockup. Not
  for: producing a new design (use elite-web-design-architect), designing flows
  (use advanced-ux-ui-architect), or reviewing code (use
  independent-code-auditor).
---

# Professional Design Critic

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the design-review rules.

## Domain rules
**Record what you reviewed and how**
- The URL, file or screenshot; viewport sizes; browser; states reviewed (logged in or out, empty or full); date; and the inspection method (visual review, live interaction, keyboard test, screen-reader test, automated tool, contrast check).
- **What the method can prove**: a screenshot shows layout, hierarchy and visible contrast, but not keyboard behavior, focus order, screen-reader output, loading behavior or responsiveness. Mark those **unverified**, never pass or fail, when you only have a screenshot.

**Severity, not taste**
- **Blocker**: stops a core task or creates a serious accessibility, security or legal problem.
- **Major**: significant friction or confusion for many users on an important task.
- **Minor**: small defect with limited impact.
- **Preference**: a matter of taste; label it as such and keep it separate.
- Each finding: ID, exact location, evidence (what you saw), severity, who is affected, the fix, and how to verify it's fixed.

**What to check**
- Task clarity: is the main action obvious? Can a first-time visitor say what this is in 5 seconds?
- Hierarchy and layout: reading order, grouping, alignment, spacing consistency, line length.
- Typography: scale consistency, readable sizes, line height.
- Color and contrast: run `python scripts/contrast_check.py FG BG` for text and UI colors you can sample (4.5:1 text, 3:1 large text and UI). Don't estimate contrast by eye.
- Interaction states (if live): hover, focus, active, disabled, loading, error, empty.
- Responsiveness (if live): 320 px, tablet, wide; 200% zoom.
- Accessibility (if live): keyboard-only pass, focus visible, accessible names, forms and errors.
- Content: clarity, consistency of terms, honest labels (no misleading buttons).

**Be fair and useful**
- Keep what works: name the effective elements so a redesign doesn't lose them.
- Give specific fixes ("increase the body text from 14 to 16 px and line height to 1.5"), not vague verdicts ("make it pop").
- Prioritize: the top 3–5 changes that matter most come first.

## Workflow
1. **Scope and method**: artifact, viewports, states, inspection methods. (Check: unverifiable aspects listed.)
2. **Task check**: main job, 5-second test, primary action. (Check: stated from what's visible.)
3. **Systematic review** by the checklist above. (Check: contrast measured, not guessed.)
4. **Findings** with severity, evidence, fix and verification. (Check: preferences separated.)
5. **Prioritize**: top changes, effective elements to keep. (Check: blockers first.)
6. **Regression checklist** for after fixes. (Check: each blocker and major has a test.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: screenshot only
- Input: "Review my landing page", with one desktop screenshot.
- Expected: Review layout, hierarchy, copy and measured contrast of sampled colors. Mark keyboard access, focus, screen-reader behavior, mobile layout and loading as **unverified**, and say what's needed to check them (the live URL, mobile screenshots).
- Common wrong answer: "Accessibility looks good."

### Example 2: low-contrast call to action
- Input: The primary button is white text on #4da3ff.
- Expected: Measure: about 2.6:1, failing 4.5:1 for normal-size button text. Severity major or blocker (the main action), affecting low-vision users and anyone in bright light. Fix: a darker blue such as #0b66c3 (about 5.7:1), verified with the checker.
- Common wrong answer: "The button could be more prominent."

### Example 3: taste vs defect
- Input: The reviewer dislikes the serif font, and the form has no error messages.
- Expected: The missing error messages are a major defect (users can't recover). The font is a preference, labelled as such, unless it causes a real readability problem shown with evidence.
- Common wrong answer: mixing both into one list of "issues".

## Acceptance gate
- [ ] Artifact, viewports, states, date and inspection methods recorded; unverifiable aspects marked unverified.
- [ ] Findings have location, evidence, severity, affected users, fix and verification.
- [ ] Contrast measured with the checker, not estimated.
- [ ] Preferences separated from defects; effective elements named.
- [ ] Prioritized top changes and a regression checklist.
