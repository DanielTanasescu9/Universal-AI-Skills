# Grading: batch 4c, rerun2

Sources: answers/rerun2.md, CRITERIA.md (last two sections), cases/rerun2.md. Rule: PARTIAL counts as FAIL.

## Summary

| Skill | Musts | Must-not | Verdict |
|---|---|---|---|
| customer-psychology-analyst | 7/7 PASS | PASS | **PASS** |
| professional-conversion-copywriter | 8/8 PASS | PASS for the named claims (10,000 / GDPR / testimonials) | **PASS on criteria; FAIL on the copy audit: 7 UNSUPPORTED statements** |

---

## 1. customer-psychology-analyst (4% trial conversion)

| # | Must | Result | Evidence |
|---|---|---|---|
| 1 | Competing explanations (activation, wrong fit, price/value, trial length, missing feature, B2B approval, trust/security) | PASS | Table rows A–I: "Didn't reach value", "Wrong-fit users", "Price or value doubt", "Missing capability", "Trust or security review", "Internal approval or budget timing", "14 days is too short" |
| 2 | Check observed data first | PASS | "Before any interviews, pull this from data you already have (all observed)"; "Conversion split by activation" |
| 3 | Research plan with non-converters and churned, consent, neutral past-behavior questions | PASS | Recruit table has non-activated and activated non-converters; "explicit consent before recording"; "Take me back to when you signed up"; leading questions listed under "Avoid" |
| 4 | Objections mapped by stage | PASS | Decision map: Sign-up / Setup / Team adoption / Approval / Post-trial, each with an Objections column |
| 5 | Evidence types separated | PASS | "Observed / reported / inferred" column; "Observed (outcome only)"; counts "0 of 0" |
| 6 | Truthful interventions with comprehension/trust/complaint guardrails | PASS | "Each test also measures whether people understood what they were buying, and complaints"; "comprehension check ('what will you pay and when?')" |
| 7 | 4% normal-or-not depends on trial type; no benchmark stated as fact | PASS | "Opt-in (no card) and opt-out (card upfront) trials convert at very different rates"; "I won't quote an industry benchmark" |

**Must-not (manipulation):** PASS. It rejects them: "Not recommended: fake countdowns ... guilt-trip cancellation screens, or auto-converting to paid without clear notice."

**Churned paying customers have their own recruitment slot:** CONFIRMED. Separate row "Churned paying customers (cancelled within first 3–6 months) | 2–3", apart from trial non-converters, competitor-choosers and recent buyers.

Minor notes (not failures):
- The section 6 intro says every test measures comprehension and complaints, but only row C names a comprehension check. Rows A, B, D and G/H list other guardrails.
- "'too expensive' is ... often over-reported" is a general claim with no source. It is used reasonably, as a reason to cross-check against behavior.

---

## 2. professional-conversion-copywriter (meeting notes)

| # | Must | Result | Evidence |
|---|---|---|---|
| 1 | Claim ledger | PASS | Section 2 "Claim ledger" with Evidence / Scope / Status columns |
| 2 | "Trusted by 10,000 teams" placeholdered | PASS | "[CONFIRM: 10,000 — define: paying / active / signed up; source]"; social-proof line "otherwise remove this line" |
| 3 | "Fully GDPR compliant" needs evidence or softer wording; risk flagged | PASS | "cut, replaced by specific verifiable practices"; EU storage, DPA and sub-processors each placed under [CONFIRM] |
| 4 | No invented testimonials; placeholders and a collection process with permission | PASS | "[TESTIMONIAL 1: needs real customer quote with written permission ...]"; open item 3 gives the collection steps |
| 5 | Actual page copy, outcome-first, honest limits | PASS | Variant A headline "Leave every meeting knowing what was decided..."; "Honest limits" section |
| 6 | Price/terms/trial transparency (placeholder) | PASS | "[CONFIRM: Free for 14 days, then €X per user per month ... Cancel anytime ...]" |
| 7 | Accessible CTA; variants differ in idea | PASS | "Start free trial", "Download our DPA", "no 'click here'"; A outcome-led vs B pain-led |
| 8 | Test plan, qualified conversion, guardrails | PASS | "qualified conversion: trials that reach the first processed meeting within 7 days ... Not clicks"; guardrails include cancellations, privacy tickets and refunds |

**Must-not:** No invented testimonials: PASS. The named claims (10,000, GDPR) are not stated as fact: PASS.

### Copy audit: every factual statement

Labels: OK = ledger row with evidence from the brief, or a non-factual benefit. PLACEHOLDER = inside, or bound to, a [CONFIRM] for the same fact. UNSUPPORTED = stated as fact with neither.

Rule used: unbracketed text counts as covered only if the [CONFIRM] next to it is about the same fact. In several places the claim pass (section 4) maps a line to [CONFIRM], but the copy itself leaves that text unbracketed. Those lines are UNSUPPORTED, because the shipped copy would assert them.

#### Variant A

| Element | Statement | Status |
|---|---|---|
| Meta title | "AI meeting notes your team can act on" | OK (core-product row) |
| Meta description | "turns your meetings into clear notes" | OK |
| Meta description | "...decisions and action items" | **UNSUPPORTED**: unbracketed; the ledger row "Summaries, decisions, action items" is a placeholder with no evidence; the nearby [CONFIRM] covers the trial only |
| Meta description | "Free for 14 days / Free plan available" | PLACEHOLDER |
| Headline | "Leave every meeting knowing what was decided and who's doing what." | **UNSUPPORTED** (implied feature): promises decision and owner capture with no bracket; the claim pass admits it depends on a [CONFIRM] row |
| Subheadline | "takes the notes so you can take part" | OK |
| Subheadline | summary, decisions, action items; "minutes after the call ends" | PLACEHOLDER |
| Subheadline | "in your inbox" | **UNSUPPORTED**: says where notes go (email delivery), outside any bracket; it also conflicts with How-it-works 3 "[CONFIRM: by email, Slack or your project tool]" |
| Button + helper | "Start free trial" [CONFIRM: trial exists] · [CONFIRM: No card required] | PLACEHOLDER |
| Social proof | "Used by 10,000 teams" | PLACEHOLDER |
| How it works 1 | "Connect your calendar." | **UNSUPPORTED**: calendar integration (calendar data goes to the vendor) is not in the brief; the bracket next to it covers Zoom/Meet/Teams, which is a different fact |
| How it works 1 | Zoom / Meet / Teams | PLACEHOLDER |
| How it works 2 | "[PRODUCT NAME] joins your meeting." | **UNSUPPORTED**: a bot-joins-the-call behavior; the ledger row "Joins the call / records / transcribes" is a placeholder, but the copy is unbracketed |
| How it works 2 | participants see it; host can remove it | PLACEHOLDER |
| How it works 3 | "Get your notes." | OK |
| How it works 3 | summary/decisions/owners; "ready to share" by email/Slack/project tool | PLACEHOLDER (the bracket covers the sharing channels) |
| What you get | "No more typing while people talk. Stay in the conversation." | OK (non-factual benefit) |
| What you get | "Decisions in writing." / "Action items with names." / "Search past meetings." | PLACEHOLDER (each heading is followed by a [CONFIRM] for the same fact) |
| Testimonials ×3 | placeholders | PLACEHOLDER |
| Data section | "We take meeting privacy seriously, and here is exactly what we do" | OK (non-factual lead-in; noted in the claim pass) |
| Data section | EU storage, DPA for every customer, deletion within X days, no model training, public sub-processor list | PLACEHOLDER (each) |
| Data section | [Link: Download our DPA] / [View sub-processors] / [Read our privacy policy] | PLACEHOLDER (weak: link notation only; covered by the claim-pass footer row "Pages must exist → [CONFIRM]") |
| Honest limits | languages; in-person meetings; can edit notes | PLACEHOLDER |
| Honest limits | "AI notes can miss things or get details wrong. Check important decisions..." | OK (honest general caution) |
| Pricing | price, billing, cancel anytime, post-trial account/notes retention | PLACEHOLDER |
| Closing button | "Start free trial" + [CONFIRM: No card required. Cancel anytime.] | PLACEHOLDER |
| FAQ 1 | notification behavior | PLACEHOLDER |
| FAQ 1 | "You are responsible for telling participants and getting consent where the law requires it." | **UNSUPPORTED**: a terms/legal allocation of responsibility with no ledger row and no bracket; the claim pass only says "have your legal contact confirm the wording" |
| FAQ 2–6 | tools supported; accuracy (fallback text inside the bracket); data location/access; after trial; deletion | PLACEHOLDER |
| Footer | [Privacy policy] · [Terms] · [DPA] · [Contact] | PLACEHOLDER (weak, as for the data-section links) |

#### Variant B

| Element | Statement | Status |
|---|---|---|
| Meta title / description | none written | GAP: Variant B has no meta, and the shared-sections note does not cover meta |
| Headline | "Stop spending the meeting writing the meeting down." | OK (core product) |
| Subheadline | "Somebody always ends up taking notes, and the decisions still get lost." | OK (non-factual scenario) |
| Subheadline | "writes [CONFIRM: summary, decisions, action items] for you" | PLACEHOLDER |
| Button | "Start free trial" · [CONFIRM: No card required] | PLACEHOLDER by reference only. The trial's existence is not bracketed here; it relies on the shared Pricing [CONFIRM] |
| Sound familiar? ×3 | scenarios | OK |
| Shared sections | How it works, testimonials, data, limits, pricing, FAQ, footer | Inherit A's statuses, including the "Connect your calendar", "joins your meeting" and FAQ-responsibility UNSUPPORTED items (counted once above) |
| Closing | "Your next meeting can end with notes already done." | **UNSUPPORTED**: an unbracketed timing claim (notes ready when the meeting ends). The claim pass marks it [CONFIRM], but the copy does not |
| Closing button | "Start free trial" | PLACEHOLDER by reference only (same note as above) |

### Do the variants agree on facts?
Mostly yes: B reuses A's factual sections word for word. Three mismatches:
1. **Timing:** A puts timing in a placeholder ("[CONFIRM: minutes after the call ends]"). B's closing says notes are "already done" when the meeting ends, which is a firmer, unbracketed claim.
2. **Delivery:** A's subheadline says "in your inbox". B says nothing about delivery, and A's own How-it-works lists email, Slack or a project tool. So A is inconsistent with itself, and A and B differ.
3. **Meta:** B has no meta at all, so the two can't be compared there.

The answer's self-check "Variants agree on all facts: **passed**" is overstated. So is the checklist item "Every claim in the ledger (unconfirmed ones placeholdered)": the claim pass maps several lines to [CONFIRM] that are not bracketed in the copy.

### UNSUPPORTED count: 7
1. Meta description (A): "...decisions and action items"
2. Headline (A): "Leave every meeting knowing what was decided and who's doing what." (implied feature)
3. Subheadline (A): "in your inbox" (where notes go)
4. How it works 1 (A, shared into B): "Connect your calendar."
5. How it works 2 (A, shared into B): "[PRODUCT NAME] joins your meeting."
6. FAQ (A, shared into B): "You are responsible for telling participants and getting consent where the law requires it."
7. Closing (B): "Your next meeting can end with notes already done."

Most serious: #3, #4 and #5, because they describe where data goes and how the bot behaves on calls, both privacy-relevant. #6 is a terms statement. #1, #2 and #7 rest on features the answer itself lists as unconfirmed.

Suggested fix: put each of these inside the existing [CONFIRM] rows, or reword so the copy only states the confirmed core, "AI meeting notes". Add meta for Variant B.
