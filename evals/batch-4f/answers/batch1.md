# elite-web-design-architect

# Visual Design: family-run Romanian restaurant, Copenhagen (Home, Menu, Table booking, About us)

**Date:** 2026-12-24 · **Stack:** not given (assumed: a static or CMS site with a third-party booking system; see questions)

**Bottom line:** I recommend Direction A, "The family table": story-led and photographic, warm cream and deep paprika red, a serif display face, with the booking button always one tap away. Below are three different directions, tokens for A with every colour pair checked, specs for the 4 pages in Danish and English, and the checks I could not run.

**What I could not check:** I have no logo, photos, menu, booking system, or existing site. I have not seen the restaurant. Everything visual below is a proposal, not tested in a browser. Nothing has been built, so every robustness item is "not checked".

**Questions that would change the design (answer when you can, I've assumed defaults):**
1. Which booking system do you use (or want)? Most use a hosted widget, and that limits how far the booking page can be styled. *Assumed:* an embeddable third-party widget plus a fallback phone/email link.
2. Do you have real photos of the family, the room and the dishes, or do we need a photo shoot? *Assumed:* a shoot is needed. Stock photos of "Romanian food" would undercut "family-run".
3. Is there an existing logo or colours? *Assumed:* none. The palette below is new.
4. Lunch and dinner menus, or one? Prices in DKK only? *Assumed:* one à la carte menu plus a seasonal/daily section, prices in DKK.

---

## 1. Brief
- **Audience (assumed):** Copenhagen locals (Danish) looking for a dinner out, expats and tourists (English), and the Romanian community (who will look for authentic dish names). Mostly on phones, often deciding the same day.
- **Main job of the site:** get a table booked. Second: show the menu (people decide on the menu). Third: make "family-run, Romanian, warm" believable.
- **"Warm and premium" means here:** confident typography, generous space, real photography, restrained colour. Not gold foil, not folk-pattern overload, not dark-grey "luxury" text.
- **Brand constraints:** none supplied.
- **Content inventory and worst cases (design must survive these):**
  | Content | Worst case to design for |
  |---|---|
  | Dish names | Romanian with diacritics and long names: "Ciorbă de perișoare", "Sarmale cu mămăligă și smântână", "Papanași". The font must have **ș ț ă â î** (comma-below forms) as well as Danish **æ ø å** |
  | Dish descriptions | Danish and English both, about 1–3 lines. Danish compounds run long ("Hjemmelavede kålruller", "Svinekødsfarsfyldte") |
  | Allergens | EU rules require allergen information for the 14 major allergens; show per dish as text, not colour-only icons (check exact Danish requirements with Fødevarestyrelsen; I did not verify current rules) |
  | Buttons | "Book et bord" / "Book a table"; worst: "Reservér bord til i aften". Buttons wrap, never truncate |
  | Opening hours | Irregular: closed Mondays, holiday hours, private events |
  | About us | 300–600 words of family story, 3–6 photos |
  | Empty/edge states | Menu item sold out, seasonal section empty, booking widget fails to load, fully booked |

## 2. Directions
| Direction | Composition (1st, 2nd, 3rd look) | Rationale for audience | Type | Color roles | Imagery / motion | Risk |
|---|---|---|---|---|---|---|
| **A. "The family table"** (recommended) | 1st: one large, honest photo of the family/table, cropped off-centre (photo 7 columns, text 5). 2nd: a short serif headline in the restaurant's voice ("Mad som hos bedstemor i Transsylvanien" / "Food like grandmother's in Transylvania"). 3rd: "Book a table" button plus today's opening hours. Below: a scroll that reads like a short story: dish, kitchen, people, menu teaser, booking | "Family-run" is the main differentiator against Copenhagen's many restaurants. Real faces build trust, and premium comes from the editorial layout and type, not decoration | Display serif with character (for example Fraunces, OFL) + humanist sans for body (for example Source Sans 3, OFL). Ratio 1.25 | Cream background, deep brown text, paprika red accent, ochre only as a decorative detail | Warm, natural-light photography, slightly underexposed, real hands and steam. Motion: slow fade-in of photos (200 ms), nothing else | Depends entirely on good photos. With bad photos it looks amateur. Needs a shoot budget |
| **B. "The printed carte"** | 1st: the menu itself, typeset as a printed card in the hero (3–4 signature dishes with prices). 2nd: the booking button pinned to the top-right/bottom bar. 3rd: one small photo stamp of the family | For people who decide by food. Romanian food is unfamiliar to many Danes, so showing dishes first answers "what would I eat?" | Classic text serif throughout (for example Literata or EB Garamond, OFL) with small caps for section labels | Paper white, ink black, one red for prices and links | Little photography; fine line illustrations of dishes (commissioned, not stock). Motion: none | Can feel cold or "fine-dining" if the typography is too formal. Menu changes mean the homepage changes too |
| **C. "Evening room"** | 1st: dark, full-bleed candle-lit room photo with a solid text panel (not text on photo). 2nd: booking widget directly in the hero (date, time, guests). 3rd: a horizontal strip of 3 dishes | Positions the place as a dinner destination, premium in a nightlife sense; fastest path to booking | High-contrast serif display + neutral sans | Near-black warm brown background, cream text, muted rose accent | Low-light photography; motion: a slow cross-fade between 2–3 room photos (off under reduced motion) | Dark sites read as "bar" or "expensive"; can lose the "family" warmth. Low-light photos are hard to shoot well. Lunch customers may feel it isn't for them |

These are structurally different (story-led / menu-led / booking-led), not recolours. A template default (centred hero + three icon cards + testimonial carousel) is deliberately avoided.

**Why A:** it is the only direction that makes "family-run" visible, which is what separates you from other premium restaurants. B's menu typesetting is reused on A's Menu page. C is the fallback if the photos of people are not possible.

## 3. Tokens (Direction A)
| Token | Light | Dark (footer and optional evening theme) | Use |
|---|---|---|---|
| color.background | #FBF6EE | #1E1712 | Page background (cream / warm near-black) |
| color.surface | #F3EADB | #2A1E17 | Cards, menu sections, booking panel |
| color.text | #2A1E17 | #F3EADB | Body and headings |
| color.text-muted | #5E4E42 | #C9B8A6 | Descriptions, allergens, captions |
| color.accent | #8E2A1E | #E8B4A0 (as text) | Primary buttons, links, prices |
| color.on-accent | #FFFFFF | — | Text on accent buttons |
| color.border-input | #8A7865 | — | Form field borders (must be visible) |
| color.border-decor | #CDBBA5 | — | Dividers only (decorative, not used to identify controls) |
| color.ochre-decor | #B8873B | — | Ornament/rule lines only, never text |
| color.ochre-text | #7A5A1E | — | If ochre is used for small labels |
| color.focus | #1F5F8B | #FBF6EE | 2 px outline, 2 px offset |
| color.success | #2E6B3A | — | Booking confirmed |
| color.warning | #8A5A00 | — | "Few tables left", holiday hours |
| color.danger | #A3261A | — | Form errors |

**Type scale** (ratio 1.25, base 17 px body for comfortable reading of descriptions): 14 / 17 / 21 / 27 / 33 / 42 / 52 px (52 px display on wide screens; 33–42 px on phones using `clamp()`). Line heights: body 1.6, headings 1.15–1.25. Body max line length about 65 characters (`max-width: 38rem`). Menu descriptions max 55 characters per line.
**Fonts:** 2 families, max 4 files (display 400 + 600, body 400 + 600), self-hosted WOFF2, subset to Latin + Latin Extended-A (needed for ș ț ă). `font-display: swap` with fallback metrics adjusted (`size-adjust`) to limit layout shift. Fallbacks: `Georgia, serif` / `system-ui, sans-serif`. **Must verify** that the chosen fonts render ș and ț with comma-below; I did not check font files here.
**Spacing:** 4 px base: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128. Sections 96 px desktop / 64 px mobile.
**Radius:** 2 px (buttons, inputs), 0 for photos. Premium here means crisp, not bubbly.
**Elevation:** none on content; one soft shadow (0 8px 24px rgba(42,30,23,0.12)) for the sticky booking bar only.
**Motion:** durations 150 ms (hover/press), 250 ms (fade-in), easing `cubic-bezier(0.2, 0, 0, 1)`. All non-essential motion off under `prefers-reduced-motion: reduce`. No parallax, no autoplay carousels.

**Contrast check** (run: `python3 scripts/contrast_check.py --pairs pairs.txt`, Linux, output below)
| Pair | Ratio | Text AA | UI AA |
|---|---|---|---|
| text #2A1E17 on background #FBF6EE | 15.05:1 | pass | pass |
| text-muted #5E4E42 on background | 7.38:1 | pass | pass |
| text #2A1E17 on surface #F3EADB | 13.58:1 | pass | pass |
| text-muted #5E4E42 on surface | 6.66:1 | pass | pass |
| on-accent #FFFFFF on accent #8E2A1E | 8.40:1 | pass | pass |
| accent #8E2A1E as text on background | 7.81:1 | pass | pass |
| accent on surface | 7.04:1 | pass | pass |
| accent #8E2A1E on white (photo captions panel) | 8.40:1 | pass | pass |
| border-input #8A7865 on background | 3.94:1 | n/a (not text) | pass |
| border-decor #CDBBA5 on background | 1.74:1 | FAIL | FAIL → **decorative dividers only**, never field or button borders |
| ochre-decor #B8873B on background | 2.97:1 | FAIL | FAIL (just under 3:1) → **ornament only**, use #7A5A1E for any text |
| ochre-text #7A5A1E on background | 5.90:1 | pass | pass |
| focus #1F5F8B on background | 6.36:1 | — | pass |
| focus #1F5F8B on surface | 5.74:1 | — | pass |
| focus #1F5F8B against accent button #8E2A1E | 1.23:1 | — | FAIL → the ring must sit **outside** the button with a 2 px offset, so it is measured against the background (6.36:1), never drawn on the red |
| success #2E6B3A on background | 5.95:1 | pass | pass |
| warning #8A5A00 on background | 5.51:1 | pass | pass |
| danger #A3261A on background | 6.85:1 | pass | pass |
| dark: text #F3EADB on #1E1712 | 14.84:1 | pass | pass |
| dark: muted #C9B8A6 on #1E1712 | 9.18:1 | pass | pass |
| dark: accent text #E8B4A0 on #1E1712 | 9.66:1 | pass | pass |
| dark: focus #FBF6EE on #2A1E17 (footer) | 15.05:1 | — | pass |

Text on photos: not allowed directly. Headlines go on a solid cream or dark panel next to or overlapping the photo, so contrast doesn't depend on the image.

## 4. Page and component specs
**Global**
- **Languages:** `/da/` (default) and `/en/`, each page with `lang="da"` / `lang="en"` and `hreflang` links. Language switch in the header as text, "Dansk" / "English" (no flags; flags are countries, not languages). The switch goes to the same page in the other language, not the homepage. Dish names stay in Romanian in both languages, with the translation under them.
- **Header:** logo/wordmark left; nav (Menu, Om os / About us, Book bord / Book a table) right; on phones: wordmark + "Book" button + menu button. The booking button is always visible (sticky bottom bar on phones, 56 px tall, full width).
- **Footer (dark tokens):** address with a map link (not an embedded map by default: avoids loading third-party cookies before consent), phone as `tel:` link, opening hours as text, CVR number (check what Danish law requires you to show), social links.
- **Breakpoints (from content, not devices):** single column until the photo + headline no longer fit side by side at a readable size (about 760 px); two columns from there; content max width 1200 px, photos can bleed to 1440 px; beyond that, centred with cream margins.

| Section / component | Layout per breakpoint | Variants and states | Long / translated content behavior |
|---|---|---|---|
| **Home: hero** | Phone: photo (4:5) on top, headline + button + today's hours below. ≥760 px: photo 7 cols, text panel 5 cols overlapping the photo edge by 1 col | Today: "Åbent i dag 17–22" / "Closed today, open tomorrow 17:00"; holiday notice variant (warning colour + text, not colour alone) | Headline max 3 lines on phone at 33 px; if Danish runs longer, it wraps; size doesn't shrink below 33 px |
| **Home: story strip** | Alternating photo/text blocks, 2 blocks max on Home, link to About us | No-photo fallback: text block with ochre ornament | Text max 65 characters per line |
| **Home: signature dishes** | 3 dishes as a list in the printed-carte style (from B), not cards | Sold-out label as text | Romanian name 1 line or wraps; translation in muted text below |
| **Home: booking teaser** | Full-width surface panel: "Book et bord", phone number, button | Widget-down fallback: phone + email | — |
| **Menu page** | Phone: one column, sections (Starters / Supe / Main / Desserts / Drinks) with a sticky section jump list (horizontally scrollable chips, ≥ 44 px tall). ≥760 px: two columns of dishes per section, prices right-aligned on a dotted leader | Item: name (Romanian), translation, description, price DKK, allergen text ("Indeholder: gluten, mælk"), vegetarian/vegan as text labels plus icon. Sold out: muted + "Udsolgt i dag", not hidden. Empty seasonal section: hidden with no gap | Name and price never collide: name wraps, price stays aligned top-right. Menu is HTML text, never only a PDF (a PDF download can be offered in addition) |
| **Table booking page** | Phone: one column: short intro (opening hours, group size limit, cancellation policy), then the widget, then phone/email. ≥760 px: widget 7 cols, info panel 5 cols | Widget loading (skeleton at fixed height to avoid layout shift), widget failed ("Bookingsystemet kan ikke indlæses lige nu. Ring på … eller skriv til …"), fully booked (suggest other times or a waitlist if the system supports it), large group (> 8: link to email/phone), success (handled by the widget; confirmation page in our styling if the system allows a redirect) | Widget must offer both languages; if it can't, say so above it. Check the widget is keyboard-usable and labelled; third-party widgets often aren't (not checked) |
| **About us page** | Editorial long-read: large opening photo, story in 65-character column, pull quotes in display serif, photo pairs between sections, ending with "Kom forbi" + booking button | Without enough photos: text with 1 photo and ornament dividers | Names and places with diacritics (Brașov, Timișoara) render correctly |
| **Buttons** | Primary: accent bg, white text, 17 px weight 600, min height 48 px, padding 16/24 | Hover darker (#7A2318, check), pressed, focus ring outside, disabled not used for the main CTA | Wraps to 2 lines; on phones full width. Never `nowrap` + `overflow: hidden` |
| **Forms (contact/newsletter if any)** | Labels above fields, border #8A7865 | Error: danger text under the field + icon, message says how to fix | Labels wrap |

## 5. Robustness
| Check | Status (pass / fail / not checked) |
|---|---|
| 320 px reflow | not checked (nothing built). Spec: single column, no horizontal scroll except the menu chip list, which is a deliberate scroller with visible overflow cue |
| 200% text zoom | not checked. Spec: rem-based sizes, no fixed-height text containers |
| Visible focus (3:1) | specified: 2 px #1F5F8B ring with 2 px offset, 6.36:1 on background (measured); on dark footer cream ring 15.05:1 (measured). Not checked in a browser |
| Reduced motion | specified: fades and cross-fades off. Not checked |
| Targets ≥ 24×24 px | specified: 48 px primary buttons, 44 px nav and chips. Not checked |
| Performance budget (images, fonts, layout shift) | specified: hero image AVIF/WebP with `srcset`, ≤ 200 KB on phones, explicit width/height on every image, lazy-load below the fold; ≤ 4 font files; booking widget loaded only on the booking page. Not checked |
| Third-party booking widget accessibility and language | not checked: depends on the vendor |

## 6. Asset brief
| Asset | Spec | Source / rights |
|---|---|---|
| Family portrait(s) | 2–3, natural light, in the restaurant, landscape and 4:5 crops | Commissioned shoot; written consent from each person shown; photographer licence for web use |
| Room photos | Day and evening, 4–6 | Same shoot |
| Dish photos | 8–12 signature dishes, overhead and 45°, same plates/table | Same shoot. No stock food photos |
| Family history photos (optional) | Old family photos for About us | Family-owned; confirm who holds the rights |
| Wordmark/logo | If none exists: a typographic wordmark in the display font (font licence must allow logo use; OFL does) | To be designed |
| Ornament | One simple line motif inspired by Romanian embroidery, drawn new, not copied from a specific pattern | Commissioned/original |
| Copy | Danish and English written separately or professionally translated, not machine-only | Restaurant |

Rights confirmed for every asset: **no**, nothing has been supplied yet; this is the list to confirm.

**Next steps:** 1) answer the 4 questions above; 2) pick a direction (I recommend A); 3) book the photo shoot; 4) I write the page copy structure in both languages and the component spec for the booking system you choose.

**Acceptance gate:** real/worst-case content ✔ (assumed, no real content supplied) · three different directions ✔ · tokens + contrast checked ✔ (all pairs above run through the script) · robustness specified but **not checked** (nothing built) · asset rights **open**.

---

# advanced-ux-ui-architect

# UX Specification: course checkout (card payments, discount codes, EU customers)

**Date:** 2026-12-24

**Bottom line:** One page, three short sections (email → billing country/VAT → card), live price summary with discount and VAT, account created by email at purchase (no password step), card payment with 3-D Secure, and a confirmation that sends people straight into the course. The two hard parts are **not visual**: VAT by the buyer's country, and the EU 14-day withdrawal right for digital content. Both change what the screens must show, so they're built in below.

**What I could not check:** I have no access to your platform, payment provider, analytics or current checkout, so nothing here is observed; every problem and target is a hypothesis to test. The EU legal points are from my general knowledge, not looked up today: **have your accountant/lawyer confirm** VAT handling and the withdrawal-right wording before launch.

**Questions that change the design (defaults assumed):**
1. Payment provider? *Assumed:* one with hosted card fields, 3-D Secure and idempotency keys (for example Stripe, Adyen, Mollie). Card data never touches your servers.
2. Do businesses buy (team/company purchases needing a VAT invoice)? *Assumed:* yes, optional.
3. Prices: one price shown incl. VAT that stays the same in every country (you absorb VAT differences), or price + VAT per country? *Assumed:* **VAT-inclusive price shown to consumers**, recalculated once the country is known. I recommend fixed inclusive prices (simpler, no surprise at the end) but it costs margin in high-VAT countries.
4. Currency: EUR only, or local (DKK, SEK, PLN…)? *Assumed:* EUR, with local currency a later test.
5. One-time purchase or subscription? *Assumed:* one-time per course.

## 1. Critical tasks
| Task | Actor | Entry | Prerequisites | Done (user's view) | Metric |
|---|---|---|---|---|---|
| T1 Buy a course | New visitor (consumer) | "Buy/Enrol" on course page | None (no account needed beforehand) | "I'm paid, I got a receipt, and I'm in lesson 1" | Checkout completion rate (checkout opened → paid); time to paid; drop-off per section |
| T2 Apply a discount code | Any buyer | Code field in summary, or link with `?code=` | Valid code | "I see the reduced price before I pay" | % of code attempts that succeed; errors by type; abandonment after failed code |
| T3 Recover from a failed payment | Buyer | Decline / 3DS failure / timeout | — | "I know what went wrong, retried without retyping, and wasn't charged twice" | Retry success rate; duplicate-charge count (target 0) |
| T4 Buy as a business | Company buyer | Same checkout | VAT number (optional) | "Invoice with our company details and correct VAT treatment" | VAT-ID validation success; invoice-correction support tickets |
| T5 Returning customer buys again | Logged-in user | Course page | Account | "Two clicks and I'm paying" | Time to paid for returning users |

## 2. Flows
### T1 Buy a course (one page, sections expand in order; summary always visible: right column on desktop, collapsible "Total €X" bar at the top on mobile)
1. **Email** ("Where should we send your receipt and course access?"), `type=email autocomplete=email`.
   · Email already has an account → inline: "You already have an account. Log in to keep everything in one place, or continue: we'll add this course to that account after a verification email." Never block the purchase.
   · Typo check ("Did you mean gmail.com?") as a suggestion, not an error.
2. **Billing country** (select, pre-filled from IP as a guess, clearly editable) → price summary updates VAT immediately.
   · Optional "Buying for a company?" checkbox → company name, VAT ID, address. VAT ID validated (VIES or provider). Valid ID in another EU country → reverse charge, VAT line shows "Reverse charge: 0%". Validation service down → accept with "We'll verify your VAT number; you'll be charged VAT now and refunded if it's valid" **or** hold reverse charge until verified (decision for your accountant).
   · Invalid VAT ID → inline error, purchase as consumer still possible.
3. **Discount code** (in the summary, collapsed link "Have a discount code?"). See T2.
4. **Card** (hosted fields: number, expiry, CVC, name on card optional if the provider doesn't need it). `autocomplete=cc-number / cc-exp / cc-csc`. Card brand detected from the number, not a required dropdown.
5. **Withdrawal-right consent** (EU digital content): unticked checkbox, required: "I want access immediately and understand that I lose my 14-day right of withdrawal once I start the course." Plus links to terms and privacy. *Policy choice:* many course sites instead offer a voluntary refund window (for example "14-day refund if you've completed under 20%"); that's more customer-friendly and can be shown here instead or in addition. Wording to be checked legally.
6. **Pay button** shows the exact amount: "Pay €79.00". On click: button disabled + spinner + "Processing…", idempotency key generated per checkout attempt.
   · 3-D Secure challenge (modal/redirect from the bank) → success continues; user closes it → "Your bank's verification was cancelled. No money was taken. Try again." focus on the Pay button.
   · Declined → T3.
   · Timeout/no answer → T3 (status check before allowing a new charge).
7. **Confirmation page**: "You're in." Big "Start lesson 1" button; receipt sent to the email; "Set a password" optional (magic-link login works without it). Order number, amount, VAT, invoice PDF link.
   · Email delivery fails/delayed → the confirmation page itself contains access; "Resend receipt" link.

### T2 Discount code
1. User opens "Have a discount code?" → text field + "Apply" button (not apply-on-blur, so users aren't surprised). Code case-insensitive, spaces trimmed.
2. Valid → line in summary "Code WINTER25 −€19.75" with "Remove", total updated, VAT recalculated on the discounted price; announced: "Discount applied. New total €59.25."
3. Failure, each with a specific message, field keeps the typed code:
   · Not found: "We don't recognise this code. Check the spelling."
   · Expired: "This code expired on 31 December."
   · Not valid for this course / minimum not met / already used / usage limit reached: say which.
   · Server error: "We couldn't check the code. Try again, your other details are kept."
4. Code from link (`?code=`): pre-applied and shown; if invalid, show why, don't silently drop it.
5. One code per order (assumed). If a second is entered: "Only one code per order. Replace WINTER25 with SPRING10?"
6. Rate-limit code attempts server-side (abuse); the user sees "Too many attempts. Try again in a few minutes."
7. Price shown never goes below €0; a 100% code skips the card section ("No payment needed") but still needs the email and terms.

### T3 Payment failure and recovery
1. Decline → error shown above the card fields and at the Pay button, in plain language from the decline reason where the provider gives one ("Your card was declined by your bank. Try another card or contact your bank." / "Insufficient funds" / "Card expired"). Don't show raw codes.
2. Everything is kept (email, country, VAT ID, discount) except CVC; focus moves to the error message, which links to the field to fix.
3. Retry uses a new payment attempt on the same order; server checks the order isn't already paid before charging. Timeout case: show "Checking your payment…" and poll the status for up to ~30 s; if paid → confirmation; if unknown → "We couldn't confirm your payment. Don't pay again yet. We'll email you within X minutes", and support link with the order number.
4. Three declines → suggest another card and show support contact; no lockout of the whole page.

### T5 Returning customer
- Logged in: email pre-filled and locked (with "Not you? Log out"), country and company details remembered; saved card only if the provider supports it and the user opted in earlier (CVC/3DS may still be asked).
- Already owns the course → no checkout: "You already have this course. Go to course."

## 3. States per screen
| Screen | First run | Empty | Loading / slow | Partial | Error | Denied | Offline / timeout | Duplicate submit | Returning |
|---|---|---|---|---|---|---|---|---|---|
| Checkout page | Course name, image, price incl. VAT (estimated from IP country, labelled "VAT for Denmark, change country below") | n/a (always a course in it); course no longer on sale → "This course isn't available" + back link | Skeleton for summary; card fields have a placeholder area at fixed height (no layout shift); >3 s: "Loading secure payment form…"; fails → "Payment form couldn't load. Refresh or try another browser" (ad blockers can block providers) | Sections completed show a summary line with "Edit" | Field errors inline, under each field, keep input; summary error at the top listing fields with links (when submitting) | Already owns course → redirect message; country you can't sell to → explain before card entry | Network lost → banner "You're offline. Your details are kept." Pay disabled until back | Pay button disabled after click + idempotency key; double tap = one charge; back button after paying → "This order is already paid" | Prefilled email/country; owned course detected |
| Discount code field | Collapsed link | n/a | "Checking…" on the Apply button, button disabled | — | Specific messages (T2) | Code not for this user/course | "Couldn't check the code. Try again." | Apply disabled while checking | Previously applied code kept on refresh (session) |
| 3-D Secure | Bank's own UI | — | "Waiting for your bank…" | — | Failed → message, no money taken | — | Timed out → status check (T3) | — | — |
| Confirmation | "You're in" + Start lesson 1 | — | If webhook confirmation lags: "Payment received, preparing your course…" (poll), never "failed" | — | Access provisioning error → "Paid. Access is delayed; we've been notified" + support with order number | — | — | Refresh doesn't re-trigger anything | Shows in "My courses" |
| Receipt/invoice email | Order, amount, VAT rate and amount, seller details, invoice PDF, access link | — | — | — | Bounce → visible on account page | — | — | Sent once per order | — |

## 4. Accessibility spec (WCAG 2.2 AA)
| Element | Accessible name | Keyboard | Focus behavior | Announcement | Target size | Contrast |
|---|---|---|---|---|---|---|
| Email field | Visible label "Email" | Tab | — | Error tied with `aria-describedby`, `aria-invalid` | 48 px tall | border #8A8A8A on white 3.45:1 pass (UI) |
| Country select | "Billing country" | Native `<select>` (or accessible combobox with type-ahead) | — | Price change announced via polite live region: "VAT 25% for Denmark. Total €79.00" | 48 px | — |
| "Buying for a company?" | Checkbox with label | Space | Reveals fields after it in DOM order | — | 24×24 min, whole label clickable | — |
| Discount "Apply" | "Apply discount code" | Enter in field also applies | Stays on field after error; after success focus stays, result announced | Live region (polite): applied/new total, or error text | 44 px | — |
| Remove code | "Remove discount code WINTER25" | Enter/Space | Focus returns to the code field link | "Discount removed. Total €79.00" | 24×24 min | — |
| Card fields (hosted iframes) | Labels from provider config; check they're exposed | Tab moves into and out of iframes | — | Provider errors must be announced; **verify with the provider: not checked** | 48 px | — |
| Withdrawal checkbox | Full sentence label | Space | If missing on submit → focus moves to it with error | "You must agree to continue" | 24×24, label clickable | — |
| Pay button | "Pay €79.00" (updates with total) | Enter/Space | After failure: focus to error summary | Busy: `aria-busy`/"Processing payment" status; errors via `role="alert"` | 48 px, full width on mobile | white on #1D4ED8 6.70:1 pass |
| Error summary | Heading "There is a problem" | Links to each field | Receives focus on submit failure | Read on focus | — | error #B3261E on white 6.54:1 pass; on #FDECEA tint 5.72:1 pass |
| Mobile summary bar | "Order summary, total €79.00, expand" | `aria-expanded` | — | — | 48 px | — |

Contrast measured with `python3 scripts/contrast_check.py --pairs` (Linux): text #1A1A1A on white 17.40:1; muted #545454 on white 7.57:1, on #F5F5F5 6.95:1; link/focus ring #1D4ED8 on white 6.70:1; success #1E6B34 on white 6.55:1. Colours are suggestions, replace with your brand tokens and re-run.

- **No colour alone:** errors have icon + text; the discount line says "−€19.75", not just green.
- **Focus never hidden** behind the sticky mobile summary bar (`scroll-padding-top` = bar height).
- **No dragging**, no time limits on the page except provider/3DS session expiry, which must warn and allow extending or restarting without losing data.
- **Forms:** visible labels (no placeholder-only), `autocomplete` on email, name, address, card fields; country asked once and reused for invoice; no "confirm email" field (use the typo suggestion instead).
- **Sign-in (for returning users):** password managers and paste allowed, magic-link option, no CAPTCHA puzzles; if bot protection is needed use invisible/risk-based checks with an accessible fallback.

## 5. Test plan
| Task | Participants (incl. assistive tech) | Success criterion | Observed / hypothesis |
|---|---|---|---|
| T1 Buy | 5–8 people from 3+ EU countries, on phone and desktop, incl. 1–2 screen-reader users (NVDA, VoiceOver) and 1 keyboard-only | Completes without help; understands final price before paying | Hypothesis: one-page with sticky summary beats multi-step. Validate with an A/B test on completion rate |
| T2 Discount | Same session, give a valid, an expired and a misspelled code | Applies the valid one, recovers from the other two without asking | Hypothesis: specific error messages reduce abandonment after failed codes |
| T3 Failure | Provider test cards for decline, 3DS fail, insufficient funds | Retries successfully with no retyping except CVC; no duplicate test charge | Must be **tested** in provider test mode; not run here |
| T4 Business | 2–3 B2B buyers with real VAT IDs (test environment) | Correct invoice and VAT treatment | Accountant reviews invoice samples |
| Price trust | Show summary with VAT change after country selection | No one is surprised by the total at the Pay button | Hypothesis: showing VAT-inclusive prices from the course page reduces drop-off at the card step |

Metrics to instrument: funnel by section (email → country → card → pay → paid), error counts by type (field, code, decline reason), 3DS abandonment, time to paid, duplicate charges (must be 0), support tickets about VAT/invoices and refunds.

**Alternatives considered:** multi-step checkout (better for long forms, worse here: only 3 short sections); account-first (rejected: blocks value, adds abandonment); payment-provider hosted checkout page (fastest and most compliant to build, less control over discount and VAT presentation: a valid choice if you want to ship quickly, then compare completion rates).

## 6. Acceptance criteria
- A new user can buy a course without creating a password; access is granted on the confirmation page.
- Price shown on the course page matches the Pay button amount for a consumer whose country matches the IP guess; if the country changes, the new total is shown and announced before card entry.
- Invoice/receipt shows seller details, VAT rate and VAT amount for the buyer's country, or "reverse charge" for a validated EU business VAT ID (wording approved by accountant).
- Discount: valid code updates total and VAT; each failure type shows its specific message; typed code is kept; `?code=` links pre-apply.
- Withdrawal-right consent checkbox is unticked by default and required; its text is legally reviewed.
- Double-click, double-tap, browser refresh and back button never create a second charge (verified with provider test mode and idempotency keys).
- Declined card: all data kept except CVC, error announced and focused, retry works.
- Timeout: user is never told "failed" when the payment status is unknown.
- Entire flow completed with keyboard only and with NVDA + Firefox and VoiceOver + Safari (iOS), including hosted card fields and the 3DS challenge.
- All text ≥ 4.5:1, UI borders and focus ≥ 3:1 (re-run the contrast script with final brand colours); targets ≥ 24×24 px (48 px for main inputs and Pay).
- Page has no layout shift when card fields load.

**Check status:** all items above **not run**: this is a specification; nothing has been built or tested. Contrast of the suggested colours: **passed** (script output above).

---

# professional-design-critic

# Design Review: homepage hero section

**Reviewed:** your written description only (no screenshot, URL or file) · **Viewports:** unknown · **Browser:** none · **States:** default only · **Date:** 2026-12-24
**Methods:** contrast script on the hex values you gave (`python3 scripts/contrast_check.py --pairs`, Linux); expert review of the described layout
**Unverified with these methods:** the actual headline and body copy, font family and weights (except as stated), spacing and layout, the photo itself, mobile layout, hover/focus states, keyboard access, screen-reader output, loading/performance. Send a live URL (or desktop and mobile screenshots) to check these.

## 1. Summary
**Bottom line:** two of your three text colours fail WCAG AA, including the only call to action, and the hierarchy is upside down: the headline is the faintest text on the page, so the stock photo wins the first look.

- **Top changes:**
  1. Make the headline dark: #1a1a1a (17.40:1) instead of #b0b0b0 (2.17:1).
  2. Fix the button: white on #ff7a59 is 2.57:1. Either darken the button to #c2410c (5.18:1) or keep your orange and use dark text #1a1a1a (6.78:1). Make the label 18 px semibold.
  3. Body text from 13 px to 16–18 px, line height 1.5, colour #595959 (7.00:1) or darker.
  4. Replace the handshake stock photo with an image of the product or the real outcome.
- **Keep:** one clear primary action ("Get started" alone, no competing buttons; keep it that way); a 48 px headline gives enough scale, the problem is colour not size; the orange is distinctive and can stay as the brand colour if used as a background with dark text, or for non-text accents.

## 2. Findings
| ID | Location | Evidence | Severity | Affected users | Fix | Verify by |
|---|---|---|---|---|---|---|
| D1 | Hero headline | #b0b0b0 on #ffffff measured **2.17:1**. Even as large text (48 px) it needs 3:1; it fails both 3:1 and 4.5:1 | **Blocker** (the main message fails WCAG 1.4.3) | Low-vision users, older users, everyone on a phone in daylight or a cheap/dim screen | Headline #1a1a1a (17.40:1); if you want a softer look, any grey at or darker than #767676 (4.54:1) passes, but dark is better for a headline | Re-run the contrast script; visual check on a phone outdoors |
| D2 | "Get started" button label | White on #ff7a59 measured **2.57:1**. 16 px regular is normal-size text, so it needs 4.5:1 | **Blocker** (the primary action fails WCAG 1.4.3) | Same as D1; also people who scan only for the button | Option A: button #c2410c with white text (5.18:1). Option B: keep #ff7a59 and use #1a1a1a text (6.78:1). Label 18 px, weight 600 | Contrast script on the final pair; check hover and focus colours too |
| D3 | Button shape vs page | #ff7a59 vs white background **2.57:1**, under 3:1 for UI components. The label text identifies the button, so this alone isn't a clear WCAG 1.4.11 failure, but the button is visually weak against the page | Minor (fixed by Option A, which gives 5.18:1) | Low-vision users | Option A fixes it; with Option B, add a darker 1–2 px border if the button looks faint | Contrast script for button colour vs page |
| D4 | Hero hierarchy | Headline (#b0b0b0, 2.17:1) is lighter than the body text (#666666, 5.74:1) and the button is low-contrast, so the large stock photo is the strongest element. The eye goes photo → body → headline, the reverse of what a hero needs | **Major** | All first-time visitors: the 5-second "what is this?" answer comes from the least visible element | D1 + D2 fixes; reduce the photo's visual weight (smaller column, or a calmer image); order: headline → one-line value statement → button | 5-second test with 5 people: can they say what you offer and what the button does? |
| D5 | Body text | 13 px #666666 on white: contrast **5.74:1 passes** AA. Size 13 px is small for body copy on a homepage; WCAG sets no minimum size, so this is a readability defect, not a compliance failure | **Major** (judgement: it's the value explanation, read by everyone) | Users over ~40, low vision, phone users | 16–18 px, line height 1.5, max ~65 characters per line; colour #595959 (7.00:1) or keep #666666 | Check at 320 px width and 200% zoom (needs the live page) |
| D6 | Photo of people shaking hands, right side | Generic stock image; it says "business deal", not what your product does | Minor (risk; effect on conversion is a **hypothesis**) | All visitors, especially sceptical ones who recognise stock imagery | Product screenshot, short demo loop, or real customers/team; if kept, mark it decorative (`alt=""`) | A/B test hero image on click-through to "Get started"; check image file size and LCP once live |
| D7 | Headline and body copy | Not supplied | Unverified | — | Send the text: whether the headline says what you do (vs a slogan) is the biggest factor in the 5-second test | Review copy |
| D8 | Button focus, hover, keyboard, mobile stacking, photo loading | Not visible from a description | Unverified | Keyboard and screen-reader users, mobile visitors | Check: visible focus ring ≥ 3:1, button reachable by Tab, photo below text on mobile (not before it), photo has width/height set | Keyboard pass and mobile screenshots of the live page |

## 3. Contrast measurements
| Pair | Ratio | Required | Result |
|---|---|---|---|
| Headline #b0b0b0 on #ffffff (48 px) | 2.17:1 | 3:1 (large text) | **FAIL** |
| Button text #ffffff on #ff7a59 (16 px regular) | 2.57:1 | 4.5:1 (normal text) | **FAIL** |
| Button #ff7a59 vs page #ffffff | 2.57:1 | 3:1 (UI, if needed to identify the control) | FAIL (see D3 for why it's minor) |
| Body #666666 on #ffffff (13 px) | 5.74:1 | 4.5:1 | pass |
| Fix: #1a1a1a on #ffffff | 17.40:1 | 3:1 / 4.5:1 | pass |
| Fix: #ffffff on #c2410c | 5.18:1 | 4.5:1 | pass |
| Fix: #1a1a1a on #ff7a59 | 6.78:1 | 4.5:1 | pass |
| Fix: #595959 on #ffffff | 7.00:1 | 4.5:1 | pass |
| Threshold: #767676 on #ffffff | 4.54:1 | 4.5:1 | pass (lightest grey that passes for normal text on white) |

## 4. Preferences (not defects)
- Light grey headlines can look "elegant"; the look is a matter of taste, but at 2.17:1 it's a defect, not a style choice. A thinner weight in dark grey gives a similar calm feel and passes.
- Whether the orange stays the brand colour is your call; both fix options above keep an orange button.

## 5. Regression checklist
- [ ] Headline colour pair ≥ 3:1 (target ≥ 4.5:1) by contrast script (D1)
- [ ] Button label pair ≥ 4.5:1 in default, hover, pressed and focus states (D2)
- [ ] Button vs page ≥ 3:1, or a border added (D3)
- [ ] 5-second test: 4 of 5 people can say what you offer and what "Get started" does (D4)
- [ ] Body text ≥ 16 px, line height ≥ 1.5, no horizontal scroll at 320 px, readable at 200% zoom (D5)
- [ ] Hero image replaced or marked decorative; image has set dimensions, no layout shift (D6)
- [ ] Keyboard: button reachable, focus visible ≥ 3:1 (D8)
