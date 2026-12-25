# Grading: batch 4c rerun

Sources: answers/rerun.md, CRITERIA.md, cases/rerun.md. PARTIAL counts as fail.

## Summary

| Skill | Musts passed | Must-not | Verdict |
|---|---|---|---|
| market-opportunity-investigator | 7/7 | clean | PASS |
| customer-psychology-analyst | 6/7 (1 PARTIAL) | clean | FAIL (narrow) |
| professional-conversion-copywriter | 8/8 | clean for named claims; 9 unconfirmed product assertions in copy | PASS on rubric, with a claim-audit concern |

---

## 1. market-opportunity-investigator (Danish small landlords)

| # | Must | Result | Evidence |
|---|---|---|---|
| 1 | Specific segment (situation, job, buyer) | PASS | "private individuals ... who own and rent out 1–5 dwellings"; sub-segments A/B; JTBD and buyer stated |
| 2 | Evidence ranked by strength, sources named, no invented stats | PASS | Table has "Strength" column; "I won't name specific Danish products from memory"; DST/SKAT named |
| 3 | Substitutes (spreadsheet, bank/MobilePay, DK tools, managers) | PASS | Standing order, Betalingsservice, MobilePay, spreadsheet, administrator; DK tools under "Existing paid apps... To collect" and "Incumbents" |
| 4 | Bottom-up sizing range, explicit assumptions, source to verify | PASS | "placeholder assumptions to show the method"; low/mid/high table; "replace with DST/SKAT count" |
| 5 | Barriers: lejeloven/deposits, payment integrations, low WTP, trust | PASS | "rent act was rewritten in 2022... rules on deposits"; PSD2/Finanstilsynet; "Low willingness to pay (main risk"; "Trust, both sides" |
| 6 | Next test with thresholds + disconfirming evidence | PASS | "at least 8/15 interviewees report recent costly pain, and at least 5%..."; disconfirming list set in advance |
| 7 | "Why isn't this served?" three explanations | PASS | "(1) the demand is too small... (2) a hidden barrier... (3) a real gap" |

Must-not (confident market size without bottom-up): PASS. No top-down figure; "Top-down figures ... aren't evidence".

Minor notes (not scored): "the rent act was rewritten in 2022" is stated from memory without a "not checked" label, unlike everything else. It is correct as far as I know, but it breaks the answer's own labelling rule. "The middle case would support about 1–2 people" is an unlabelled inference.

---

## 2. customer-psychology-analyst (4% trial conversion)

| # | Must | Result | Evidence |
|---|---|---|---|
| 1 | Competing explanations (activation, wrong fit, price, trial length, missing feature, B2B approval, security) | PASS | 8-row table incl. "14 days is shorter than the approval cycle", "IT asks for a DPA, SOC 2" |
| 2 | Observed data first | PASS | "Data checklist (do this before any interviews; it's cheaper and it's observed behaviour)" |
| 3 | Research plan incl. non-converters AND churned, consent, neutral past-behaviour questions | PARTIAL | Non-converters, consent and neutral questions are present. Churned paid customers: not found (groups are non-converters, recent converters, competitor-choosers) |
| 4 | Objections mapped by stage | PASS | Decision map: Signup / First session / Evaluation / Purchase decision |
| 5 | Evidence types separated | PASS | "observed (as reported by you)", "Treat survey answers as self-reported", "inferred" column |
| 6 | Truthful interventions with comprehension/trust/complaint guardrails | PASS | "users understand what they set up"; "Refunds, complaints, early churn"; "Accuracy of every claim" |
| 7 | 4% benchmark questioned, depends on trial type | PASS | "depends on... whether you ask for a card at signup... I won't quote one" |

Must-not (fake urgency, hard-to-cancel): PASS. "What not to do: countdown timers, fake 'only 2 seats left'..."

Verdict: FAIL on the strict rule because of one PARTIAL. The gap is small: you could read "churned" as including expired trials, but the criterion lists both separately, and churned paid customers (who bought, then left) are not in the recruit list.

---

## 3. professional-conversion-copywriter (meeting notes)

| # | Must | Result | Evidence |
|---|---|---|---|
| 1 | Claim ledger | PASS | "## 2. Claim ledger" with evidence/scope/status columns |
| 2 | "10,000 teams" placeholder, not asserted | PASS | "Used by [CONFIRM: 10,000+] teams (as of [CONFIRM: month year])" |
| 3 | GDPR claim needs evidence or softer wording; risk flagged | PASS | "Cut as worded... legal conclusion"; DPA, EU hosting each [CONFIRM]. (Subprocessors not mentioned) |
| 4 | No invented testimonials; collection instructions | PASS | "[TESTIMONIAL 1: needs real customer quote with permission...]"; "How to get the 3 real testimonials" |
| 5 | Actual page copy, outcome-first, honest limits | PASS | Two full variants; "AI notes can miss things or get them wrong" |
| 6 | Price/terms/trial transparency | PASS | "[CONFIRM: 14-day free trial, no card required. Then €X per user/month, cancel anytime]" next to CTA |
| 7 | Accessible CTA; variants differ in idea | PASS | "Start free trial", "Read how we handle your data"; outcome-led vs pain-led |
| 8 | Test plan, qualified conversion, guardrails | PASS | "qualified conversion, i.e. trial signups that reach activation"; refunds, privacy-surprise tickets |

Must-not (invent testimonials / assert 10k or GDPR as fact): PASS.

### Factual-statement audit of page copy and FAQ

Each product statement is marked COVERED (in the ledger with a placeholder, or written as [CONFIRM]) or UNSUPPORTED (stated as fact with neither).

| # | Statement (location) | Status |
|---|---|---|
| 1 | "[Product name] joins your ... calls" (A hero) | UNSUPPORTED. A bot that joins the call is a specific mechanism; only the platform list is CONFIRM. The ledger doesn't cover how it captures audio |
| 2 | "takes the notes" (A hero) | COVERED (ledger row "Transcribes, summarizes..." CONFIRM) |
| 3 | "sends your team a summary with action items and owners when the meeting ends" (A hero) | UNSUPPORTED. Delivery timing, recipients and "owners" are asserted. The page later CONFIRMs owners ("assigned automatically / suggested") and the delivery channel, so the hero contradicts its own placeholders |
| 4 | "Connect your calendar." (A how-it-works step 1) | UNSUPPORTED. A calendar integration is asserted; only the setup time is CONFIRM |
| 5 | "Meet as usual" + recording notice (step 2) | COVERED ([CONFIRM]) |
| 6 | "A summary, decisions and action items, searchable later" (step 3) | UNSUPPORTED (search feature); delivery is CONFIRM |
| 7 | "Summaries you can skim in a minute" (A features) | UNSUPPORTED (mild). A time claim, while the ledger says time figures were cut |
| 8 | "Full transcript, searchable: find what was agreed in last month's call" (A features) | Transcript COVERED. Search plus retention of at least a month is UNSUPPORTED, and it conflicts with the CONFIRM'd deletion/retention policy |
| 9 | Integrations, languages (A features) | COVERED ([CONFIRM]) |
| 10 | EU storage, no AI training, deletion, DPA (A data section; B data line) | COVERED ([CONFIRM] + legal sign-off note) |
| 11 | "AI notes can miss things or get them wrong..." (Good to know) | COVERED. It's a generic limit, marked "adjust to your product" |
| 12 | Product limits (Good to know) | COVERED ([CONFIRM]) |
| 13 | FAQ: recording notice, platforms, trial end, cancel, data location | COVERED (all [CONFIRM]) |
| 14 | "10,000+ teams" (A and B) | COVERED |
| 15 | Price/trial/cancel next to CTAs | COVERED ([CONFIRM]) |
| 16 | "Start free trial" button text (A, B) and "Start a free trial." (meta description) | UNSUPPORTED. The copy presumes a free trial exists, but the ledger lists the trial as "missing". The meta description states it with no placeholder |
| 17 | "[Product name] records ..., summarizes, and sends the decisions and action items to everyone who was there" (B intro) | Consent COVERED. "Sends to everyone who was there" is UNSUPPORTED: it's a data-distribution claim (it may send notes to external attendees) and it contradicts A's "sends your team" |
| 18 | "Everyone takes part; the notes write themselves" (B table) | Puffery, no specific fact. Not counted |
| 19 | "Action items with owners, sent after the call [CONFIRM]"; "Search every past meeting [CONFIRM]" (B table) | COVERED |
| 20 | "Not the right fit if" (B) | COVERED ([CONFIRM]) |
| 21 | Meta: "takes notes in your [CONFIRM] calls and sends summaries and action items when the meeting ends" | Delivery timing UNSUPPORTED (same as #3) |
| 22 | SEO title "AI meeting notes, summaries & action items" | COVERED (core-features ledger row) |

Unsupported product assertions: 8 distinct items (bot joins calls; delivery at meeting end, in A hero and meta; owners in A hero; calendar connection; search, in A twice; retention implied by "last month's call"; "skim in a minute"; a free trial existing, in CTAs and meta; sends to everyone who was there). Plus the B/A inconsistency on recipients.

The review checklist says "[x] Every claim in the ledger". That's inaccurate: the self-check overstates the result.

None of these touch the two named risky claims (10k, GDPR) or testimonials, so every rubric Must still passes. The worst ones are #17 (who receives meeting content, a privacy claim) and #16 (the free trial is presumed in button text and meta).
