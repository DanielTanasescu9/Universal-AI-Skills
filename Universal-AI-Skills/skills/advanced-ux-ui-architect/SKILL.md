---
name: advanced-ux-ui-architect
description: >-
  Designs user flows and interaction logic: task-based information architecture,
  navigation, onboarding to first value, every screen state (empty, loading,
  error, permission, offline), keyboard and screen-reader behavior, and
  measurable usability outcomes. Use when asked to design or improve a user
  flow, checkout, onboarding, navigation, dashboard UX or accessibility of
  tasks. Not for: visual style and art direction (use
  elite-web-design-architect), auditing an existing design (use
  professional-design-critic), or lifecycle emails (use
  customer-lifecycle-architect).
---

# Advanced UX/UI Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the interaction-design rules.

## Domain rules
**Design tasks, not screens**
- For each critical task: actor, goal, entry point, prerequisites (account, permissions, data), steps, alternate branches, failure and recovery, and what "done" looks like to the user.
- Find the shortest honest path to the first meaningful result. Remove steps that exist for the business, not the user (forced account creation before value, optional fields presented as required, unnecessary confirmation screens).

**Every state, every screen**
- Design and specify: first run, empty, loading (and slow loading), partial data, success, error, permission denied, offline or timeout, duplicate submission, and returning user. Most real-world UX bugs live in these states.
- Errors: say what happened and how to fix it, next to the field, in plain language; keep what the user typed.
- Destructive actions: confirm with the consequence stated, or better, allow undo.

**Accessibility built in (WCAG 2.2 AA)**
- Keyboard: every action reachable and operable; logical focus order; focus moves sensibly after dialogs open and close and after errors; focus never hidden behind sticky headers.
- Screen readers: every control has an accessible name; errors and status messages are announced; headings and landmarks structure the page.
- Targets at least 24×24 CSS px; no dragging-only interactions (provide an alternative); no information by color alone.
- Text and UI contrast checked with `python scripts/contrast_check.py FG BG` (4.5:1 text, 3:1 large text and UI).
- Forms: labels (not placeholder-only), input types and autocomplete attributes, no re-entering information already given, and sign-in that doesn't require solving puzzles or memorizing (allow password managers and paste).

**Measure usability**
- Success metrics per task: completion rate, time on task, errors, abandonment point, and satisfaction. Test with representative users, including people using keyboard or assistive technology where possible.
- Separate observed problems (seen in testing or analytics) from hypotheses (expert judgment). A time target such as "first value in one minute" is a hypothesis to test.

## Workflow
1. **Tasks**: users, critical tasks, success definitions. (Check: each task has a measurable "done".)
2. **Flows** with branches, failures and recovery. (Check: no dead ends.)
3. **States** per screen. (Check: all states above specified or marked not applicable.)
4. **Accessibility spec**: focus order, names, announcements, targets, contrast. (Check: each critical task fully keyboard-operable on paper.)
5. **Prototype and test plan** with metrics. (Check: observed vs hypothesis labelled.)
6. **Handoff**: annotated flows, state specs, acceptance criteria. (Check: each criterion testable.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: payment fails during keyboard checkout
- Input: A keyboard user's card is declined on the final checkout step.
- Expected: Keep everything entered (except the card security code), announce the error to screen readers, move focus to the error message or the field to fix, explain what to do, and allow a safe retry that can't double-charge (the order and payment use an idempotency key).
- Common wrong answer: a red toast that disappears, with the form reset.

### Example 2: sign-up before value
- Input: A design tool requires email verification before the user can see the editor.
- Expected: Let the user start a project immediately (as a guest or with a light account) and ask for verification when they save or share. Measure activation and abandonment before and after.
- Common wrong answer: shortening the verification email.

### Example 3: drag-and-drop only
- Input: A task board lets users reorder cards only by dragging.
- Expected: Add a non-drag alternative (move-up/down buttons, a "move to" menu, keyboard shortcuts with announcements), as WCAG 2.2 requires for dragging movements.
- Common wrong answer: "drag-and-drop is standard, it's fine."

## Acceptance gate
- [ ] Critical tasks defined with actor, prerequisites, branches, recovery and measurable done.
- [ ] All screen states specified (empty, loading, error, denied, offline, duplicate, returning).
- [ ] Keyboard, focus, accessible names, announcements, 24×24 px targets, dragging alternatives and contrast specified.
- [ ] Forms keep input, explain errors inline and avoid redundant entry; sign-in allows password managers.
- [ ] Usability metrics and test plan; observed findings separated from hypotheses.
