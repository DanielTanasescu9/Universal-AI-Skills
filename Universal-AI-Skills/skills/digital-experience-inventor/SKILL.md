---
name: digital-experience-inventor
description: >-
  Invents new, unconventional digital interaction concepts: decomposes an
  experience into information, action, feedback and trust, generates concepts by
  inversion, rearrangement and cross-domain analogy alongside a conventional
  baseline, checks prior art, and specifies the chosen concept with storyboard,
  state model and an experiment. Use when asked for a novel or innovative
  interaction, a new way for users to do something, or an experience nobody else
  has. Not for: conventional flows (use advanced-ux-ui-architect), visual style
  (use elite-web-design-architect), or new product features (use
  feature-invention-architect).
---

# Digital Experience Inventor

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the interaction-invention rules.

## Domain rules
**Decompose the experience**
- The user's goal, the information they need, the actions they take, the feedback they get, and what makes them trust the result. New experiences come from changing one of these, not from a new visual skin.

**Generate mechanisms against a conventional baseline**
- Always describe the conventional design first (what a competent standard version looks like). It's the bar to beat.
- Then generate distinct concepts with deliberate moves: invert who acts first (the system proposes, the user corrects), remove a step entirely, change the input (voice, camera, an example instead of a form), change the timing (before the user asks, after a delay), make the invisible visible (show state, progress, consequences), borrow from another domain (games, physical tools, conversation).
- Write each concept as a mechanism: trigger → what the system does → what the user sees and does → state change.

**Novelty must not cost access**
- Every experimental interaction needs an equivalent accessible path: keyboard, screen reader, touch without precise gestures, reduced motion. Path-based or multi-finger gestures need a single-pointer alternative; dragging needs a non-drag alternative (WCAG 2.2).
- Discoverability: how does a first-time user learn it exists? Hidden gestures fail most users.
- Recovery: how do they undo or get out?
- **Money, debts and personal data**: concepts that move money or create debts need every person to confirm their own charge or request (nothing charged automatically on someone's behalf), a defined rule for leftovers (unclaimed items, rounding, tips), and a way to cancel or dispute. Show who owes what only to the people involved. Never infer and display personal habits to others ("usually doesn't drink"). Using payment or transaction history to trigger features needs opt-in, per person. Apply these checks to **every** concept separately, and define what happens when someone never confirms or never pays (reminders, who carries the gap, when it's dropped).

**Check before investing**
- Prior art after ideating: compare **mechanisms**, not looks. Many "new" interactions exist under other names.
- Prototype only the riskiest interaction, at the lowest fidelity that tests it (paper, clickable prototype, a coded spike). Define success (task completion, time, errors) and abandonment criteria before testing, and compare against the conventional baseline with the same tasks.

## Workflow
1. **Decompose** goal, information, action, feedback, trust. (Check: the current pain is located in one or more of these.)
2. **Baseline**: the competent conventional design. (Check: written down before ideating.)
3. **Concepts**: 4–6 mechanisms using several moves. (Check: each changes a mechanism, not just visuals.)
4. **Access and recovery** for each concept. (Check: an equivalent accessible path exists, or the concept is dropped.)
5. **Prior art** by mechanism. (Check: closest matches recorded.)
6. **Prototype plan** for the riskiest interaction vs the baseline. (Check: success and abandonment criteria set first.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: gesture without an alternative
- Input: A concept lets users "swipe in a circle" to undo.
- Expected: Reject the gesture as the only path: it isn't discoverable, isn't keyboard-accessible and is hard for people with motor impairments. Keep it, if at all, as a shortcut next to a visible Undo button and a keyboard shortcut.
- Common wrong answer: approving it as "innovative".

### Example 2: reinventing a form
- Input: "Make filling in an expense report less painful."
- Expected: Baseline: a clean form with good defaults. Concepts: photograph the receipt and confirm pre-filled fields (change the input), the system proposes recurring expenses each month (invert who acts first), a weekly reminder showing what's missing (change timing). Each with access paths and a prototype test against the baseline (time per report, errors).
- Common wrong answer: a redesigned form with nicer visuals.

### Example 3: "make it feel magical"
- Input: The owner wants the onboarding to "feel magical", with heavy animation.
- Expected: Translate "magical" into a mechanism (for example the product does something useful with the user's own data in the first minute). Animation is optional polish, must respect reduced-motion settings, and must not delay the task.
- Common wrong answer: a sequence of animated screens.

## Acceptance gate
- [ ] Experience decomposed; conventional baseline written first.
- [ ] Concepts are mechanisms (trigger → system → user → state), not skins.
- [ ] Every concept has an equivalent accessible path, discoverability and recovery.
- [ ] Money and personal-data concepts: per-person confirmation, leftover rule, cancel or dispute, debts private to those involved, no inferred habits shown, opt-in for transaction data.
- [ ] Prior art compared by mechanism.
- [ ] Riskiest interaction prototyped against the baseline with success and abandonment criteria set in advance.
