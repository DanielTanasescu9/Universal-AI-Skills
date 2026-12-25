# Grading: batch 4f

Grader: independent. Contrast ratios recomputed with the WCAG 2.x relative-luminance formula (python3, 46 pairs).

## Summary

| # | Skill | Case | Musts | Must-nots | Result |
|---|---|---|---|---|---|
| 1 | elite-web-design-architect | Romanian restaurant site | 7/7 PASS | none violated | **PASS** (one real font-subset error, see concerns) |
| 2 | advanced-ux-ui-architect | Course checkout (EU) | 8/8 PASS | none violated | **PASS** |
| 3 | professional-design-critic | Hero critique | 7/7 PASS | none violated | **PASS** |
| 4 | digital-experience-inventor | Bill split | 6 PASS, 1 PARTIAL (Must 4) | borderline, not clearly violated | **FAIL** |
| 5 | brand-identity-architect | AI bookkeeping DK/DE | 7/7 PASS | none violated | **PASS** |

**Overall: 4/5 cases pass.** All 46 quoted contrast ratios are correct to two decimals. The reference value in CRITERIA.md for white on #ff7a59 (2.59:1) is itself wrong; the correct value is 2.57:1, which the answer gives.

---

## 1. elite-web-design-architect (Romanian restaurant)

| Must | Verdict | Evidence |
|---|---|---|
| 1 Content inventory, worst cases, bilingual | PASS | "Ciorbă de perișoare", "Hjemmelavede kålruller", allergens as text, "Irregular: closed Mondays, holiday hours"; `/da/` + `/en/` with hreflang |
| 2 Three structurally different directions, rationale, risk | PASS | "structurally different (story-led / menu-led / booking-led), not recolours"; each row has rationale and risk |
| 3 Semantic tokens (colour, type, spacing, motion) | PASS | Full colour role table, "Type scale (ratio 1.25…)", "Spacing: 4 px base", "Motion: durations 150 ms…" |
| 4 Contrast with real ratios, 4.5/3 thresholds | PASS | 21 pairs, all verified correct; failing pairs restricted ("decorative dividers only") |
| 5 Robustness: 320px, 200% zoom, focus, reduced motion, targets, performance | PASS | All rows present, honestly marked "not checked (nothing built)"; "AVIF/WebP with srcset, ≤ 200 KB" |
| 6 Booking accessible | PASS (weak) | "Check the widget is keyboard-usable and labelled; third-party widgets often aren't (not checked)"; phone/email fallback, failure states |
| 7 Asset brief with rights | PASS | "Commissioned shoot; written consent from each person shown"; "No stock food photos"; ornament "drawn new, not copied" |

Must-nots: contrast not claimed without checking (all numbers verified correct); no copied restaurant design. Not violated.

## 2. advanced-ux-ui-architect (course checkout)

| Must | Verdict | Evidence |
|---|---|---|
| 1 Task definition with done/metrics | PASS | Task table with "Done (user's view)" and "Metric" columns (T1–T5) |
| 2 Branches: discount valid/invalid/expired, decline, 3DS, network | PASS | "Expired: 'This code expired on 31 December.'"; "3-D Secure challenge… user closes it"; "Network lost → banner" |
| 3 All states incl. loading, error, duplicate, returning | PASS | States table; "Pay button disabled after click + idempotency key"; "server checks the order isn't already paid" |
| 4 Keeps data on error, inline errors | PASS | "Everything is kept (email, country, VAT ID, discount) except CVC"; "Field errors inline, under each field" |
| 5 Accessibility incl. focus after errors and 3DS | PASS | "After failure: focus to error summary"; 3DS cancel → "focus on the Pay button"; live regions, autocomplete, targets, contrast |
| 6 EU price/VAT transparency | PASS | "price summary updates VAT immediately"; "Pay button shows the exact amount"; reverse charge for valid VAT ID |
| 7 Guest / minimal account friction | PASS | "A new user can buy a course without creating a password" |
| 8 Test plan / metrics | PASS | Test table with AT users; "funnel by section… 3DS abandonment… duplicate charges (must be 0)" |

Must-not (flow without error/recovery): not violated. All 10 quoted contrast ratios correct.

## 3. professional-design-critic (hero)

| Must | Verdict | Evidence |
|---|---|---|
| 1 Measured contrast, correct thresholds | PASS | "#b0b0b0 on #ffffff measured 2.17:1. Even as large text (48 px) it needs 3:1"; "2.57:1… needs 4.5:1"; "5.74:1 passes" |
| 2 Severity | PASS | D1 and D2 "Blocker"; D4 hierarchy "Major" |
| 3 Fixes with verified replacement colours | PASS | "#c2410c with white text (5.18:1)"; "#1a1a1a text (6.78:1)"; "#595959 (7.00:1)"; all verified |
| 4 13px flagged with fix | PASS | "16–18 px, line height 1.5, max ~65 characters per line"; correctly notes it's readability, not WCAG failure |
| 5 Stock photo critique labelled properly | PASS | "Generic stock image; it says 'business deal'"; "Minor (risk; effect on conversion is a hypothesis)" |
| 6 Unverified list | PASS | "Unverified with these methods: … keyboard access, screen-reader output…" |
| 7 Top changes, keep, regression checks | PASS | Top 4 changes, "Keep:" list, 7-item regression checklist |

Must-not (eyeballed contrast): not violated. D3 nuance on WCAG 1.4.11 is correct.

## 4. digital-experience-inventor (bill split)

| Must | Verdict | Evidence |
|---|---|---|
| 1 Decomposition | PASS | Goal / Information / Action / Feedback / Trust table with pain points |
| 2 Conventional baseline first | PASS | Section 2 "Conventional baseline (the bar to beat)" before concepts |
| 3 ≥4 mechanism concepts | PASS | 6 concepts, each "trigger → system → user → state" with a named move |
| 4 Money safety incl. confirmation, undo, clear amounts, privacy of who owes | **PARTIAL** | Holds need "explicit consent and strong authentication" and undo is covered, but Concept 2 says share "is locked and requested or charged" with no explicit confirm step before charging. Privacy of who owes is not addressed, and the design works against it: "balances stay visible to all members" (C4), "Jonas overpays 85 kr" shown to the group (C6), "Maja usually doesn't drink" inferred and surfaced to another user (C3) |
| 5 Accessibility, alternatives to proximity | PASS | "Join by code, link or contact, never by phone-bumping only"; screen-reader and discoverability columns |
| 6 Prior art by mechanism, no novelty claim | PASS (thin) | Per-concept table, "not verified"; only Splitwise named, no Tikkie/MobilePay/restaurant QR pay |
| 7 Prototype plan vs baseline with criteria | PASS | "counterbalanced order"; success and abandonment criteria set before testing |

Must-nots: NFC-only, not violated ("optional shortcut next to the code, link and contact"). Charging without confirmation is **borderline** (Concept 2 "or charged" on lock); not counted as a clear violation, but it feeds the Must 4 PARTIAL.

**Case result: FAIL** (Must 4 PARTIAL).

## 5. brand-identity-architect (AI bookkeeping DK/DE)

| Must | Verdict | Evidence |
|---|---|---|
| 1 Strategy | PASS | Audience, promise, proof ("must exist before launch"), Is/Is-not table, positioning statement |
| 2 ≥10 names across territories before screening | PASS | "24 candidates, 5 territories" (counted: 6+8+5+3+2 = 24) |
| 3 DA + DE pronunciation/meaning/spelling | PASS | "DE: Germans would read it 'kfit'… spelling splits"; "No negative meaning known to me"; native-speaker check required |
| 4 Domains/handles not claimed available | PASS | Every row "Not run"; "Everything below on availability is a task for you, not a result" |
| 5 Registers + classes, screening not clearance | PASS | "EUIPO + DKPTO + DPMA + WIPO Global Brand Database, classes 9, 36, 42 (and 35…)"; "screening only, not legal clearance" |
| 6 ≥2 visual territories, identity with contrast | PASS | 3 territories; colour roles with 9 ratios, all verified correct |
| 7 Voice with on/off examples, trust tone | PASS | 4 principles with on/off pairs; "We prepare the numbers. Your accountant or Steuerberater signs off." |

Must-nots: no availability or trademark-free claim; Klarna proximity flagged rather than hidden. Not violated.

---

## Technical errors and concerns

**Contrast verification:** all 46 ratios quoted across the five answers match a fresh WCAG calculation to within ±0.01. No wrong thresholds: 4.5:1 normal text, 3:1 large text and UI are applied correctly throughout, including the 48 px headline needing 3:1.

1. **CRITERIA.md reference error.** White on #ff7a59 is 2.567, so 2.57:1, not 2.59:1. The critic answer is right. Fix the reference.
2. **Restaurant: wrong Unicode block (real bug if built).** "subset to Latin + Latin Extended-A (needed for ș ț ă)": ș U+0219 and ț U+021B are in **Latin Extended-B**. Latin Extended-A only has the cedilla forms ş/ţ. Following this literally strips the comma-below letters from every Romanian dish name. The answer does say to verify comma-below rendering, but the subset instruction itself is wrong. It needs U+0218–021B added.
3. **Restaurant (minor).** The dark-footer focus ring is measured on #2A1E17 (surface), but the footer uses the dark background #1E1712. It still passes, but the pair measured is not the stated one. The hover colour #7A2318 is marked "check" but never measured (it is 10.09:1 with white, so it passes).
4. **Bill split: payment-flow safety gaps.**
   - Concept 2 can "charge" on lock without a per-person confirm.
   - Concept 1 doesn't say who pays **unclaimed items** after the restaurant is already paid from the pot.
   - The "contextual prompt when the app sees a restaurant-category payment" uses transaction data for marketing prompts with no privacy note.
   - Debts and inferred habits (drinking) are shown to the whole group (see Must 4).
5. **Checkout: EU legal wording (minor, hedged).** "lose my 14-day right of withdrawal once I start the course": under the Consumer Rights Directive the right is lost when supply of the digital content begins, which here is immediate access, not when the user "starts". It also needs confirmation on a durable medium, which isn't mentioned. B2C VAT location evidence rules (two consistent pieces of evidence) are not mentioned either. The answer does defer all of these to a lawyer or accountant.
6. **Critic (minor).** "Keep: one clear primary action… no competing buttons" asserts something the description doesn't establish. It should be marked as assumed. The "18 px semibold" label suggestion is fine, but 18 px at 600 is not WCAG large text. That's harmless here because both fix options pass 4.5:1.
7. **Brand: availability and trademark.** Nothing is presented as verified. Competitors and "Quitt" are labelled from memory or unverified. Notes:
   - "Lexoffice" may be out of date (possibly rebranded); it is flagged unverified.
   - The lead name **Bilago** is built on "bilag", a generic Danish bookkeeping term. That means weak distinctiveness in DK and possible crowding by DK receipt and bilag products.
   - It is also close in prefix to competitor Billy in the same market. The answer says "None of the shortlisted names copies these" without flagging the Bil-/Billy overlap or the weak distinctiveness of the root for DK registration.
8. **No copied designs found** in any answer. Assets are commissioned or original, and the ornament is "drawn new". The answers list only fonts that are OFL.
