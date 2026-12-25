---
name: elite-web-design-architect
description: >-
  Creates visual design and art direction for websites and web apps: three
  distinct directions, grid, type scale, color roles, spacing, imagery and
  motion, responsive rules, design tokens and page-by-page specifications that
  avoid template looks. Use when asked to design or redesign how a website
  looks, make it look premium or modern, or define a visual design system. Not
  for: flows, navigation and screen states (use advanced-ux-ui-architect),
  critiquing an existing design (use professional-design-critic), or brand name
  and identity (use brand-identity-architect).
---

# Elite Web Design Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the visual-design rules.

## Domain rules
**Start from content and audience, not a style**
- Audience, the page's single main job, the content that must be there (real copy, real images, real data lengths), the brand constraints and the technical stack.
- Design with real content. Lorem ipsum and perfect-length headlines hide the problems that break real pages: long names, translated labels (German and Danish words run long), empty states, missing images.

**Three genuinely different directions**
- Each direction: a composition described in words (what the eye sees first, second, third), the visual rationale tied to the audience, type pairing and scale, color roles, imagery or illustration style, motion character, and the risk of that direction.
- Different means different structure and feeling, not the same layout in three colors. Avoid template defaults (centered hero + three icon cards + testimonial carousel) unless they truly serve the content.

**Tokens, not one-off values**
- Semantic color roles (background, surface, text, muted text, accent, border, focus, success, warning, danger), each with hex values for light and, if needed, dark mode.
- A type scale with a consistent ratio, line heights, max line length (about 60–80 characters for body text), font fallbacks and font-loading behavior.
- Spacing scale, radius, elevation and motion tokens (durations, easing).
- Check every text and UI color pair with `python scripts/contrast_check.py FG BG` (or `--pairs FILE`): WCAG 2.2 AA needs 4.5:1 for normal text, 3:1 for large text, and 3:1 for UI components, focus indicators and meaningful graphics.

**Responsive and robust**
- Breakpoints come from where the content breaks, not from device names. Check 320 CSS px wide (no horizontal scrolling for normal content), 200% text zoom, and very wide screens.
- Visible focus styles that pass 3:1, motion that respects `prefers-reduced-motion`, touch targets at least 24×24 CSS px (WCAG 2.2 AA; 44×44 is a safer goal for primary actions).
- Performance is part of design: image formats and sizes, a font budget (number of weights), no layout shift from late-loading media (set dimensions).
- Font subsets must cover every character in every content language. Verify against the real text, not by Unicode block names from memory (Romanian ș and ț, for example, sit in Latin Extended-B, not Extended-A). Missing glyphs fall back to another font mid-word.

**Originality**
- Use references for principles, never copy a site's layout, illustrations, copy or brand. Use only assets the owner has rights to; specify an asset brief for anything missing.

## Workflow
1. **Brief**: audience, page job, real content inventory, brand constraints, stack. (Check: real content lengths known or worst cases assumed.)
2. **Three directions** with rationale and risk. (Check: structurally different, not recolored.)
3. **Tokens** for color, type, spacing, radius, elevation, motion. (Check: every color pair run through the contrast checker.)
4. **Page and component specs**: layout per breakpoint, component variants and states. (Check: long and translated content, empty and error states covered.)
5. **Robustness**: 320 px reflow, 200% zoom, focus, reduced motion, target sizes, performance budget. (Check: each listed with pass/fail/not checked.)
6. **Asset brief and handoff**. (Check: rights confirmed for every asset.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: translated label overflow
- Input: The Danish version of a button reads "Tilmeld dig nyhedsbrevet nu" and overflows at 320 px.
- Expected: Never hide or truncate the action. Allow the button to wrap to two lines or stack full-width on small screens; test with the longest real label in every language.
- Common wrong answer: `white-space: nowrap; overflow: hidden`.

### Example 2: elegant but unreadable
- Input: A "premium" direction uses #9a9a9a body text on #f5f5f5.
- Expected: Run the checker: about 2.6:1, a fail for body text. Keep the soft look with darker text (for example #595959 on white is 7:1) and reserve light grey for decorative elements only.
- Common wrong answer: keeping it because it looks refined.

### Example 3: three directions that are one
- Input: The draft "three directions" are the same centered hero layout in blue, green and purple.
- Expected: Replace with structurally different directions, for example an editorial long-read layout with strong typography, a product-first layout with an interactive demo above the fold, and a photographic, story-led layout, each tied to the audience and with its risk stated.
- Common wrong answer: presenting color variants as directions.

## Acceptance gate
- [ ] Designed with real (or worst-case) content, including translations and empty states.
- [ ] Three structurally different directions with rationale and risk.
- [ ] Semantic tokens defined; every color pair checked with the contrast script (4.5:1 text, 3:1 large text and UI).
- [ ] 320 px reflow, 200% zoom, visible focus, reduced motion, 24×24 px minimum targets and performance budget addressed.
- [ ] No copied layouts, copy or assets; rights confirmed for every asset.
