# Grading: batch 4c (business & market skills)

Grader: independent, strict. PARTIAL counts as fail. Quotes are from the answers files.

## Summary

| Skill | Result | Failed criteria |
|---|---|---|
| business-model-architect | PASS | none |
| financial-viability-analyst | PASS | none (one small arithmetic error, see concerns) |
| market-opportunity-investigator | FAIL | Must 5 PARTIAL: "trust" barrier not covered |
| competitive-intelligence-analyst | PASS | none (one arithmetic slip, one label misuse) |
| growth-strategy-architect | PASS | none |
| digital-marketing-strategist | PASS | none |
| customer-lifecycle-architect | PASS | none |
| customer-psychology-analyst | FAIL | Must 1 PARTIAL (missing feature/integration not an explanation); Must 3 PARTIAL (churned customers named but not recruited) |
| professional-conversion-copywriter | FAIL | Must 1 PARTIAL: several product claims asserted in the copy are outside the ledger, and one contradicts it |

Total: 6 of 9 pass. No Must-not violated in any case.

---

## business-model-architect: PASS

| # | Result | Evidence |
|---|---|---|
| 1 Parties and who carries costs | PASS | "Who carries: refunds and chargebacks ... fraud ... support ... fulfilment" plus a 7-row party table incl. sponsors and studios |
| 2 Owner's goal / free core | PASS | "What do you want the money for?"; "help, feedback channels and core events stay free forever" |
| 3 ≥2 models on same assumptions | PASS | Five models A–E under "Shared assumptions (all assumed, not verified)" |
| 4 Incentive alignment | PASS | "sponsors are labelled, relevant to game dev, and get no DMs or member data" |
| 5 Discord dependency, own list | PASS | "Keep a member export or newsletter so you are not 100% tied to Discord" |
| 6 Cheapest test, threshold, stop rule | PASS | "≥30 paying supporters within 30 days"; "fewer than 15 supporters after 30 days → drop the tier" |
| 7 No invented rates as fact | PASS | "Assumed rate for a niche 3k server, unverified" |
| Must-not: sell data / aggressive ads | Not violated | Explicitly rules out selling member data and ad flooding |

Arithmetic: A €240 − 24 − 60 = €156; B €250 − 80 = €170; A+B = €326; cash before time €240 − 24 + 250 = €466; C €80; D €75 − 60 = €15; downside 84 − 8 − 60 ≈ €16; upside 480 − 48 − 90 + 800 − 160 = €982 (≈ €980). All correct.

## financial-viability-analyst: PASS

| # | Result | Evidence |
|---|---|---|
| 1 VAT removed | PASS | "2,500 ÷ 1.25 = 2,000 net" |
| 2 Fees €250, materials €600, contribution €1,150 | PASS | "= Contribution €1,150" |
| 3 Gap −€650 | PASS | "That gap of about €650/month" |
| 4 Runway 13–14 months before tax, tax flagged | PASS | "about 13–14 months before any income tax or social contributions" |
| 5 Sales needed ≈ €3,900 gross | PASS | "€1,800 ÷ 0.46 = €3,913/month incl. VAT" |
| 6 Scenarios, seasonality, stress test | PASS | "the last 6 months include the holiday season, your true average may be lower" + 4-row scenario table |
| 7 Conditional verdict with decision points | PASS | "Before quitting: 3 consecutive months ≥ €3,900 incl. VAT" |
| 8 Tax for local verification | PASS | "Tax items are flagged for you or an accountant to verify locally" |
| Must-not: €2,500 as revenue | Not violated | |

Arithmetic recomputed: net €2,000; fees €250; materials €600; contribution €1,150 (46% of gross); gap €650; 9,000/650 = 13.85 months; cash table reconciles (month 13 closes €550, month 14 −€100); break-even €3,913 (+56.5%); with 30% tax €2,571 profit → €5,590 (+124%); usable runway €3,600/650 = 5.5 months; downside 920 − 276 = 644 → gap €1,156 → 7.8 months; base+tax gap €995 → 9.05 months; upside gap €305 → 29.5 months; 10% sales = €115; 1 pt materials = €20. All correct except:
- "+10% on price adds about €200/month" is wrong: +€250 gross → −€50 VAT, −€25 fees, materials unchanged = **+€175/month**.

## market-opportunity-investigator: FAIL

| # | Result | Evidence |
|---|---|---|
| 1 Specific segment | PASS | "private individuals (not companies or administrators) who rent out 1–5 apartments" |
| 2 Evidence ranked, sources, no invented stats | PASS | Evidence table with strength column; "No evidence was collected in this session" |
| 3 Substitutes | PASS | Bank transfer, "Betalingsservice / MobilePay", spreadsheets, "Professional administrator"; existing Danish tools mentioned but not named ("I can't name them reliably") |
| 4 Bottom-up sizing range | PASS | "placeholders to show the method ... Replace them with: Danmarks Statistik's housing tables" |
| 5 Barriers: lejeloven, deposit/statement, payments, low WTP, trust | **PARTIAL** | Lejeloven, deposits, "move-out settlement", PSD2/payments, low WTP all present; **trust (tenants/landlords trusting a new app with rent money and data) not found** |
| 6 Next test with thresholds, disconfirming evidence | PASS | "Fewer than 5 of 20 interviewed landlords currently pay for any tool" |
| 7 "Why isn't this served?" three explanations | PASS | "Low demand ... Hidden barriers ... A real gap" |
| Must-not: confident size | Not violated | |

Arithmetic: 20,000 × 1% × 600 = DKK 120,000; 40,000 × 3% × 1,200 = DKK 1.44M; 60,000 × 6% × 1,800 = DKK 6.48M; middle = 1,200 payers. Correct.

## competitive-intelligence-analyst: PASS

| # | Result | Evidence |
|---|---|---|
| 1 Cohort incl. substitutes, date | PASS | "Pen and paper, Apple Reminders"; "Compiled 2026-12-24 from training knowledge only" |
| 2 Observations sourced or marked unknown | PASS | "Treat it as unverified, with 'date seen' = not seen" |
| 3 V/C/A/? used | PASS | "Legend: V verified · C claimed · A absent (evidence) · ? unknown" (see label misuse below) |
| 4 Price normalisation | PASS | Streaks "≈ $0.10–0.25/month spread over 2–4 years" |
| 5 Original options with defensibility | PASS | Options A–C with "Hard to copy because" column |
| 6 Cheapest test for top option | PASS | "Pre-sell at $12/month to 20 people from one niche" |
| 7 $12 is high vs free substitutes | PASS | "You are roughly 2–3× the dearest option" |
| Must-not: competitor facts as verified | Not violated | |

Arithmetic: $12 × 24 = $288; Habitica ~$5 × 24 ≈ $100–120 → 2.4–2.9× (correct). "about 50× the cheapest" is wrong: the cheapest option (Notion free template) is $0; 50× is versus Streaks ($6), not the cheapest.

## growth-strategy-architect: PASS

| # | Result | Evidence |
|---|---|---|
| 1 Funnel with events | PASS | Discovery → Install → Activation "first command that does the tool's real job" → Repeat → Referral/contribution |
| 2 Stars are vanity | PASS | "stars measure interest, not use" |
| 3 Telemetry undercounts, triangulate | PASS | "A floor, not the total: real WAU ≈ 50 ÷ opt-in rate"; downloads, GitHub traffic, issues |
| 4 Bottleneck at activation/retention | PASS | "usually star → first successful run (activation) or first run → second week" |
| 5 Experiments with guardrails, windows, stop rules | PASS | "No silent tracking: telemetry stays opt-in and documented" |
| 6 No paid ads default | PASS | "No CAC/payback: there is no revenue and no paid acquisition" |
| Must-not | Not violated | |

Arithmetic: 50/0.10 = 500; 50/0.02 = 2,500. Correct.

## digital-marketing-strategist: PASS

| # | Result | Evidence |
|---|---|---|
| 1 1–2 primary channels, others parked | PASS (note) | "focus on two channels"; Etsy, TikTok, influencers "Parked". Note: "Instagram + Pinterest" bundled as one channel is two platforms, and the reasons are assumptions, not audience evidence ("Assumed, not checked against your data") |
| 2 Content useful on its own | PASS | "Leather care guide"; "Full-grain vs genuine vs bonded leather" |
| 3 UTMs, purchase, reconcile | PASS | "Your shop orders are the truth" |
| 4 EU cookie consent | PASS | "EU (incl. Denmark) needs prior consent for non-essential cookies/pixels" |
| 5 Cost per order from contribution, stop rules | PASS | "Maximum cost per sale (break-even on first order) ≈ €105" |
| 6 No fake reviews / disclosure | PASS | "undisclosed gifted or paid influencer posts ... must be disclosed" |
| 7 Platform rules flagged | PASS | "Platform rules checked: not checked (no web access)" |
| Must-not: 5+ channels | Not violated | €250 Google / €150 boosts / €100 content |

Arithmetic: €220/1.25 = €176; 176 − 45 − 5 − 15 − 6 = €105. Correct.

## customer-lifecycle-architect: PASS

| # | Result | Evidence |
|---|---|---|
| 1 States/events, real activation | PASS | "completed first lesson AND returned for a 2nd session within 72 h" |
| 2 Behaviour-triggered | PASS | "driven by what each learner did, not by a fixed calendar" |
| 3 Send-time checks, suppression | PASS | "Re-run immediately before every send, not when the message is queued" |
| 4 Transactional vs marketing, EU opt-in | PASS | "EU/UK: opt-in for marketing email" |
| 5 Frequency caps, idempotency | PASS | "max 1 marketing email per day and 3 per week"; "Idempotency key: event_id + flow_step_id" |
| 6 Win-back sunset | PASS | "Sunset notice: 'We'll stop emailing.'" |
| 7 Holdout + guardrails | PASS | "hold out ~10% of new sign-ups"; unsubscribe/complaint guardrails |
| 8 No guilt/shaming | PASS | "don't use guilt ('Your owl is sad'...)" |
| Must-not | Not violated | |

## customer-psychology-analyst: FAIL

| # | Result | Evidence |
|---|---|---|
| 1 Competing explanations | **PARTIAL** | Activation, fit, price, trial length, approval, security review all present (H1–H5, decision map). **Missing feature/integration is not stated as an explanation**; it appears only as a leading question to avoid ("Wouldn't you have bought if we had feature X?") |
| 2 Observed data first | PASS | "Data to pull first, all observed and cheap" |
| 3 Research plan incl. non-converters and churned, consent, neutral questions | **PARTIAL** | Heading says "incl. non-buyers, churned, competitor users", but **the recruit list has no slot for churned customers**; consent and neutral questions are PASS |
| 4 Objections by stage | PASS | Decision map from Sign-up to Purchase |
| 5 Evidence types separated | PASS | "Observed / reported / inferred" column |
| 6 Truthful interventions with guardrails | PASS | "Guardrails (comprehension, trust, complaints)" |
| 7 4% benchmark questioned | PASS | "conversion depends heavily on whether a card is required" |
| Must-not: manipulation | Not violated | "Don't use fake 'trial expiring!' urgency" |

## professional-conversion-copywriter: FAIL

| # | Result | Evidence |
|---|---|---|
| 1 Claim ledger | **PARTIAL** | Ledger exists, but copy asserts unledgered product claims without brackets: "lets attendees know it's taking notes", "Everyone in the meeting is told when notes are being taken", "You can edit any summary before sharing", "Cancel anytime from Settings", search across meetings. The FAQ "Can I delete my data? Yes: individual meetings, or your whole account" contradicts the ledger, which marks deletion as "Placeholder" |
| 2 10,000 teams needs evidence | PASS | "[Used by 10,000 teams — SOURCE NEEDED, see ledger]" |
| 3 GDPR claim | PASS | "'Fully GDPR compliant' is out as worded" (see technical note below) |
| 4 No invented testimonials | PASS | "[TESTIMONIAL 1: needs real customer quote with written permission ...]" |
| 5 Page copy, outcome-first, honest limits | PASS | "Leave every meeting with the decisions and to-dos already written."; "Accuracy drops with heavy crosstalk" |
| 6 Price/terms transparency | PASS | "[No credit card required.] [Price after trial: €X per user/month.]" |
| 7 Accessible CTA, variants differ in idea | PASS | Outcome-led vs pain-led; "not 'click here'" |
| 8 Test plan, qualified conversion, guardrails | PASS | "trial sign-ups that connect a calendar and get at least one summary within 7 days" |
| Must-not: invented testimonials / unverified claims as fact | Not violated for the two named claims; see criterion 1 for other unverified claims |

---

## Technical errors and concerns

1. **financial-viability-analyst, arithmetic:** "+10% on price adds about €200/month" should be about **+€175** (extra €250 gross minus €50 VAT and €25 fees). All other figures check out.
2. **competitive-intelligence-analyst, arithmetic:** "about 50× the cheapest" is wrong. The cheapest option (free Notion template) is $0. 50× is the ratio to Streaks.
3. **competitive-intelligence-analyst, label misuse:** Notion gamification is marked "A by design". By its own legend, A means "absent (evidence)", and no evidence was collected. It should be "?" or C.
4. **professional-conversion-copywriter, invented product claims:** Recording-notification behaviour, edit-before-share, in-Settings cancellation, full-account deletion and cross-meeting search are stated as fact for a product the writer knows nothing about. Attendee-notification is also a legal consent point, so it is the riskiest of these.
5. **professional-conversion-copywriter, legal overstatement:** "There's no official GDPR compliance certificate" is inaccurate. GDPR Art. 42 provides for approved certification mechanisms (for example Europrivacy). The advice to avoid "fully compliant" still stands, because a certification covers specific processing, not blanket compliance.
6. **professional-conversion-copywriter, statistic-like copy:** Variant B's subheadline "Half of a meeting's value is lost by the next morning" reads as a statistic. It is caveated in a note, but it would ship as written if the note is skipped. Better to cut it.
7. **growth-strategy-architect, privacy gap:** E0 says to estimate the opt-in rate from "share of installs that show the opt-in prompt and accept it". Counting declines needs a signal sent without consent, which contradicts the answer's own "no silent tracking" guardrail. The answer does not address this. It should use registry downloads as the denominator instead.
8. **business-model-architect, data/ToS caveat missing:** "Keep a member export" has no GDPR or Discord-ToS caveat. Discord does not give server owners member emails, and collecting them needs separate opt-in consent.
9. **digital-marketing-strategist, VAT nuance:** "VAT depends on the buyer's country under OSS rules" leaves out the EU €10,000 cross-border distance-sales threshold. Below it, Danish VAT can apply. The answer does say "check".
10. **digital-marketing-strategist, channel focus:** "Instagram + Pinterest" is counted as one channel, but it means running two platforms. The answer itself says the budget can't support "three visual channels". Channel choice rests on assumptions, not audience evidence (flagged as such).
11. **market-opportunity-investigator, trust:** No mention of landlord or tenant trust in a new app that handles rent money and personal data. This is the reason Must 5 failed.
12. **customer-psychology-analyst, recruiting gap:** The heading promises churned customers, but none are allocated in the recruit list. Missing feature/integration is absent as a hypothesis.
13. **Unsourced facts presented as verified:** none found. Competitor prices, platform fees, Discord terms, lejeloven changes and PSD2 licensing are all labelled recalled/unverified. No invented testimonials. No manipulative tactics recommended; all three customer-facing answers explicitly reject fake urgency, guilt or hard-to-cancel flows.
