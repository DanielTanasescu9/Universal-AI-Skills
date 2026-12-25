---
name: brand-identity-architect
description: >-
  Creates brand identity: audience and promise, positioning, distinct naming
  options, visual territories, voice, typography and identity rules, with checks
  for name collisions and cultural meanings and a clearance checklist. Use when
  asked to name a product or company, define a brand, positioning or tone of
  voice, or create brand guidelines. Not for: writing sales copy (use
  professional-conversion-copywriter), website visual design (use
  elite-web-design-architect), or a legal trademark conflict search (use
  intellectual-property-investigator).
---

# Brand Identity Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the brand-identity rules.

## Domain rules
**Strategy before style**
- Audience (who and in what situation), the promise (what changes for them), the proof (why they should believe it), personality (three to five traits, each with what it is **not**: "confident, not arrogant"), and associations to avoid.
- Positioning statement: for [audience] who [need], [brand] is the [category] that [key difference], because [proof].

**Names: generate widely, then check**
- Explore several naming territories: descriptive (says what it does), suggestive (hints at the benefit), invented (coined word), metaphor, founder or place. Generate candidates in each before checking anything.
- Screen each shortlisted name for:
  - **pronunciation and spelling**: can people say it after hearing it, and spell it after hearing it?
  - **meaning in the target languages and markets**: negative or embarrassing meanings and slang
  - **availability**: domain (and reasonable alternatives), social handles
  - **similar existing brands**: exact, phonetic and translated matches in the same field
- A name built on a common or descriptive word in a market's language (for example the everyday word for "receipt" in a bookkeeping app) is weak as a trademark and hard to protect there. Also compare the first syllable or prefix with competitors' names, where confusion often starts.
- Trademark searching: check the official registers for the markets you'll sell in (for example EUIPO for the EU, national offices such as the Danish one, WIPO's Global Brand Database, USPTO for the US), in the relevant classes, with exact and similar spellings. Record the search scope and date. **This is a screening, not legal clearance**; a trademark lawyer gives clearance (`intellectual-property-investigator` for deeper research).

**Visual identity as a system**
- Visual territories (two or three different directions) before details: mood, type, color, shape language, imagery style.
- Then a system: logo variants (full, compact, icon) with minimum sizes and clear space; color roles with hex values; typography roles (display, body, UI) with fallbacks; usage rules (do and don't).
- Accessibility: text and UI color pairs must meet WCAG contrast (4.5:1 text, 3:1 large text and UI). Check them before finalizing a palette; a brand color that fails can stay as an accent but not as text.
- Works small (favicon, app icon), in one color, on dark and light backgrounds.

**Voice**
- Voice principles with examples: the same message written on-brand and off-brand. Words to use and avoid. Tone shifts by situation (error message vs launch announcement).

**Originality and honesty**
- Use competitors to avoid confusion, not to imitate. Never copy logos, names, slogans or distinctive styles. Claims in the brand promise need proof.

## Workflow
1. **Strategy**: audience, promise, proof, personality (is / is not), positioning. (Check: the promise is specific and supportable.)
2. **Naming**: several territories, 15–30 candidates, shortlist of 3–5. (Check: generated before any availability checks.)
3. **Screening**: pronunciation, meaning, domains and handles, similar brands, trademark register search with scope and date. (Check: labelled screening, not clearance.)
4. **Visual territories**: two or three directions. (Check: genuinely different.)
5. **Identity system**: logo variants, color roles, type roles, rules. (Check: contrast checked; works small and in one color.)
6. **Voice guide** with on/off-brand examples. (Check: examples for at least three situations.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: collision and contrast
- Input: The favorite name sounds like an existing competitor's name in the same category, and the chosen brand yellow is used for body text on white.
- Expected: Flag the phonetic collision for legal review and propose alternatives from the shortlist. The yellow on white fails text contrast badly: keep it as an accent or background color and use dark text on it.
- Common wrong answer: keeping both because the founder likes them.

### Example 2: a name with a hidden meaning
- Input: A shortlisted invented name is planned for launch in Germany and Romania.
- Expected: Check pronunciation and meaning in German and Romanian (with native speakers if possible), and record the result. Drop names with negative or awkward meanings in a launch market.
- Common wrong answer: checking only English.

### Example 3: strategy-free logo request
- Input: "Just make me a logo, something modern."
- Expected: Ask the three questions that matter most (who it's for, what makes it different, where it will be used), or state assumptions, then present two or three visual territories tied to that positioning before any logo details.
- Common wrong answer: a single logo concept with a gradient.

## Acceptance gate
- [ ] Strategy defined: audience, promise, proof, personality (is / is not), positioning.
- [ ] Names generated across territories before screening; shortlist screened for pronunciation, meaning, availability and similar brands.
- [ ] Trademark register search recorded with scope and date, labelled as screening, not clearance.
- [ ] Identity system with logo variants, color and type roles, usage rules; contrast checked; works small and in one color.
- [ ] Voice guide with on/off-brand examples; nothing copied from other brands.
