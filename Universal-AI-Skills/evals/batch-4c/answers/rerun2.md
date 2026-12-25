# customer-psychology-analyst

**Short answer:** Nobody can tell you why yet, and you can't either, from the 4% figure alone. A 4% trial-to-paid rate is a single observed outcome. It doesn't show *where* people drop off or *why*. Several very different causes produce the same 4%, and each needs a different fix. So the honest answer is a short list of competing explanations, the data that separates them (most of which you probably already have), and a small interview study that includes the people who didn't buy.

Two things to settle before calling 4% "bad":
- **Is a card required to start the trial?** Opt-in (no card) and opt-out (card upfront) trials convert at very different rates, so they can't be compared with each other. I won't quote an industry benchmark here because I have no source I can check. Compare against your own history and against cohorts split by acquisition channel.
- **Who counts as a "trial"?** If the 4% includes everyone who signed up, including students, competitors, people who never logged in again, and solo users on a team product, the real problem may be who you attract rather than whether they buy.

---

# Customer Research: Why do 96% of B2B trial users not convert to paid?

**Date:** 2026-12-24

## 1. Research question
Among trial users of the past [N] months, what stops them from converting to a paid plan by day 14? At which stage does each group stall: never activating, activating but not seeing enough value, or seeing value but blocked by price, approval, procurement or timing?

## 2. Existing evidence
| Evidence | Kind | n | Source |
|---|---|---|---|
| 4% of trials convert to paid | Observed (outcome only) | Not given: [CONFIRM: number of trials and time window] | You, in this conversation |
| 14-day trial length | Observed (product fact) | — | You, in this conversation |
| Everything else | **Not yet collected** | — | — |

Nothing else has been supplied, so every explanation below is a **hypothesis**. Before any interviews, pull this from data you already have (all observed):

1. **Funnel by stage:** signed up → completed setup → reached the "aha" action (define it: first project created, first integration connected, first teammate invited, first report run) → came back in week 2 → visited pricing → started checkout → paid.
2. **Conversion split by activation:** conversion rate of users who reached the aha action versus those who didn't. This single cut tells you which half of the problem to work on.
3. **Split by segment:** acquisition channel, company size, role of the signup (decision-maker vs individual contributor), solo vs multi-seat trial, card/no-card if you've ever run both.
4. **Timing:** day of conversion. Do people convert *after* day 14 (when the trial lapses, or via sales)? A cluster of conversions at day 20–40 points to procurement timing, not lack of interest.
5. **Pricing page and checkout:** visits, time spent, and drop-off at checkout, including errors and payment method failures.
6. **Text you already have:** support tickets, chat logs, sales-call notes and any cancellation or "why are you leaving" responses from trial users. Tag every mention, and keep each tag as *self-reported* with a count.
7. **Technical:** error rates, failed integration connections, browser/SSO issues during the trial.

## 3. Research plan
- **Recruit** (target 12–16 interviews, 30–45 minutes each, within ~30 days of their trial ending so memory is fresh):
  | Group | Slots | How to reach them |
  |---|---|---|
  | Trial, **did not activate**, did not convert | 3–4 | Email from a named person (not marketing), short request, incentive such as a gift card |
  | Trial, **activated**, did not convert | 3–4 | Same; prioritize multi-seat trials |
  | **Churned paying customers** (cancelled within first 3–6 months) | 2–3 | Account email; offer the incentive regardless of outcome |
  | **Chose a competitor or nothing** (from sales notes or exit-survey answers) | 2 | Same lists, filtered by their answer |
  | **Recent buyers** (converted in the last 60 days) | 2–3 | In-app or account-manager email |

  If a group can't be filled, say so in the findings. With no recent buyers you can't tell which factors *distinguish* buyers; with no churned customers you can't tell whether the people who do convert actually stay.
- **Plus a short exit survey:** one or two questions shown when the trial ends ("What's the main reason you didn't continue?", with multiple choice built from the explanation families below plus an open "other"). Treat answers as self-reported and use them to direct the interviews, not as the verdict.
- **Method:** semi-structured interviews, ideally with screen share so they can show you where they got stuck. One interviewer plus one note-taker.
- **Consent:** explain purpose, recording and how notes are used, and get explicit consent before recording. Store recordings with access limited and a deletion date. State that the incentive doesn't depend on what they say. No pitching or "saves" during the call. Sales follow-up only if they ask for it.
- **Questions** (about past behavior, neutral):
  1. Take me back to when you signed up. What was happening that made you look for something like this?
  2. What were you using or doing before? What else did you look at?
  3. Walk me through your first session. What did you try to do first? What happened?
  4. Was there a moment where it was clearly useful, or clearly not? Tell me about it.
  5. Who else was involved in the decision? What did they need to see?
  6. What happened around the end of the trial? What did you do?
  7. Was there anything that almost stopped you from trying it, or from continuing?
  8. What are you using now for this? How is that going?
  9. (Buyers only) What finally made you decide to pay? What nearly made you not?

  Avoid: "Was the price too high?" (leading), "Would you buy if we added X?" (hypothetical), "Didn't you find onboarding confusing?" (leading).

## 4. Decision map (hypothesized, to be filled with evidence)
| Stage | Trigger / job | Alternatives considered | Risks felt | Objections | Trust needs |
|---|---|---|---|---|---|
| Sign-up | A specific pain or project; often one person exploring | Spreadsheet, existing tool, competitor, doing nothing | Wasting time on setup | "Is this even for companies like mine?" | Clear who it's for; no card surprises |
| Setup / first value | Get the first real result | Going back to the old way | Effort; data import; integration work | "It won't work with our data or stack" | Working integrations; help when stuck |
| Team adoption | Show colleagues | Keep it as a personal tool | Looking foolish if it fails | "My team won't switch" | Easy invites; visible shared value |
| Approval / purchase | Budget or renewal cycle | Wait for next quarter; cheaper option | Budget; vendor risk | "Not now", "Price not justified", "Need security review" | Transparent pricing, security docs, DPA, invoices/PO |
| Post-trial | Trial expires | Let it lapse | Losing work done in trial | "We'll come back later" | Clear what happens to data; ability to extend |

## 5. Insights: competing explanations to rule in or out
None is confirmed. Each line says what would show it.

| Explanation | Observed / reported / inferred | Count | What would confirm or rule it out |
|---|---|---|---|
| **A. Didn't reach value (activation):** most trials never reach the aha action | Inferred (hypothesis) | 0 of 0 so far | Low share reach the aha action, and those who do convert far better than those who don't |
| **B. Wrong-fit users:** traffic brings people who were never going to buy (students, solo users, tiny companies, competitors) | Inferred | 0 of 0 | Conversion differs sharply by channel or company size; many signups never log in twice |
| **C. Price or value doubt:** activated users don't see enough value for the price | Inferred | 0 of 0 | Activated users visit pricing and leave; interview and survey mentions of price **alongside** comparisons to the alternative |
| **D. Missing capability or integration:** a must-have feature or integration is missing | Inferred | 0 of 0 | Support tickets and feature requests during trial; failed integration attempts; competitor named as winner for a specific feature |
| **E. Effort to switch:** migration or retraining cost outweighs the gain | Inferred | 0 of 0 | Stalls at import/setup; "we'll do it later" answers |
| **F. Trust or security review:** IT, legal or security can't approve in time | Inferred | 0 of 0 | Requests for security docs/DPA; deals stall at larger companies |
| **G. Internal approval or budget timing (B2B):** the user wants it but the buyer is someone else, or budget isn't available now | Inferred | 0 of 0 | Conversions arriving well after day 14; signup is not the budget owner; "next quarter" answers |
| **H. 14 days is too short for a B2B decision cycle** | Inferred | 0 of 0 | Activated users still mid-evaluation at day 14; trial extension requests |
| **I. Technical problems** | Inferred | 0 of 0 | Error logs, failed payments, SSO/browser issues concentrated in non-converters |

Note on self-reports: "too expensive" is the most socially comfortable answer to give an interviewer, so it is often over-reported. Count it, but check it against behavior (did they ever reach value? did they visit pricing?).

## 6. Interventions and tests
Pick from this list only after the data in section 2 shows which explanations hold. Each test also measures whether people understood what they were buying, and complaints.

| Objection / cause | Truthful response | Metric | Guardrails |
|---|---|---|---|
| A. Didn't reach value | Shorter path to the aha action: templates, sample data, guided setup, a human setup call for multi-seat trials | % reaching aha by day 3; trial-to-paid | Support tickets per trial; no forced or unskippable tours |
| B. Wrong fit | Clearer "who it's for" on the site; qualify at signup; move spend away from channels that don't convert | Qualified signups; trial-to-paid by channel | Don't hide the product from small teams; watch total paid customers, not just the rate |
| C. Value doubt | Show the value they got during the trial (usage summary); transparent pricing; a smaller entry plan if the data supports it | Trial-to-paid; pricing-page drop-off | Refunds; complaints; comprehension check ("what will you pay and when?") |
| D. Missing capability | Be honest about limits on the site; build or partner if the same gap recurs | Conversion in affected segment | Don't promise roadmap items as features |
| F. Trust / security | Public security page, DPA, sub-processor list, only certifications you actually hold | Time from security request to decision | No unverified compliance claims |
| G/H. Timing | Allow self-serve trial extension; "send to your manager" summary; invoice/PO option | Conversions within 60 days of signup | Don't auto-charge without clear prior notice |

**Not recommended:** fake countdowns, "only 2 seats left at this price", guilt-trip cancellation screens, or auto-converting to paid without clear notice. They damage trust with B2B buyers, raise refunds and complaints, and fake urgency or scarcity can break EU consumer protection rules.

## Next actions
1. Pull the funnel and the activated-vs-not split (section 2, items 1–2). This tells you whether to start with explanation A or C–H.
2. Add the one-question exit survey at trial end.
3. Recruit and run the 12–16 interviews per the table above.
4. Synthesize with every insight tagged observed / reported / inferred, with counts, then choose one test.

**What I need from you to go further:** card required or not; number of trials and time window; your aha action, if you have one defined; price and plans; whether sales touches trials.

## Acceptance gate
- Observed / self-reported / inferred separated with counts: **passed** (only one observed data point exists; all else marked as hypothesis, counts 0 of 0).
- Sample includes non-buyers and churned users; recruitment and consent documented: **passed** (plan only; **not run**).
- Questions about past behavior, neutral: **passed**.
- Objections mapped by stage with competing explanations: **passed** (hypothesized; not yet evidenced).
- Interventions truthful, tested on comprehension, trust and complaints: **passed** (plan only; **not run**).

---

# professional-conversion-copywriter

**Bottom line:** Below is a ready-to-edit landing page in two variants. Three of the things you asked for I can't write as stated without evidence. I've left them as clearly marked placeholders rather than making them up:

1. **3 testimonials:** you didn't give me any real ones, and I won't invent quotes. There are placeholders plus a short process to collect real ones in a week.
2. **"Trusted by 10,000 teams":** kept as a placeholder until you confirm the number and what counts as a "team" (paying teams? signups? active in the last 30 days?). If it's sign-ups, the honest wording is "10,000 teams have signed up", not "trust".
3. **"Fully GDPR compliant":** I've reworded it. No product can show it is "fully compliant" as a fact on a landing page; GDPR compliance depends on processing, contracts and how the customer uses the tool. What you can state is the specific things you do (EU data hosting, DPA available, deletion on request, and so on), once your privacy or legal contact confirms them.

I also know almost nothing about the product itself (integrations, recording consent, price, trial terms), so those are `[CONFIRM: …]` placeholders as well. Fill those in and it's ready to ship.

---

# Copy: Landing page, AI meeting-notes tool

**Date:** 2026-12-24 · **Channel limits checked:** not run (no web access). Meta title kept under about 60 characters and description under about 155 characters as a common search-display guide; verify against current search-engine guidance.

## 1. Brief
- **Audience and situation:** assumed: team leads and members at small to mid-size companies who spend hours a week in video meetings and lose decisions and action items. [CONFIRM: target audience and company size]
- **Offer (what, price, terms):** AI meeting notes. [CONFIRM: platforms supported (Zoom / Google Meet / Teams), price per seat, free plan or trial length, card required or not, what happens when the trial ends]
- **Main objections (assumed):** "Is it accurate?", "Is my meeting data safe / where does it go?", "Do participants know they're being recorded?", "Another tool to set up?", "Will my team actually use it?"
- **Voice:** assumed: plain, calm, confident. No hype.
- **Missing inputs:** product name, all product facts above, real testimonials, evidence for the 10,000 figure, privacy documentation.

## 2. Claim ledger
| Claim (exact wording) | Evidence (source, date) | Scope | Status |
|---|---|---|---|
| "Trusted by 10,000 teams" | Your brief, 2026-12-24; no source data | Unknown what a "team" is or whether active/paying | **placeholder**: `[CONFIRM: 10,000 — define: paying / active / signed up; source]` |
| "Fully GDPR compliant" | Your brief; no documentation | Legal statement | **cut**, replaced by specific verifiable practices, each `[CONFIRM]` by privacy/legal contact |
| 3 customer testimonials | None supplied | — | **placeholder** ×3 |
| The product produces AI meeting notes | Your brief | Core product | ok |
| Summaries, decisions, action items | Not in brief | — | **placeholder** `[CONFIRM]` |
| Works with Zoom / Meet / Teams | Not in brief | — | **placeholder** `[CONFIRM]` |
| Joins the call / records / transcribes | Not in brief | — | **placeholder** `[CONFIRM]` |
| Participants are notified of recording | Not in brief | — | **placeholder** `[CONFIRM]` |
| Data hosted in the EU; DPA available; deletion on request; data not used to train models | Not in brief | — | **placeholder** `[CONFIRM]` each |
| Price, trial length, card requirement, cancellation | Not in brief | — | **placeholder** `[CONFIRM]` |
| Time saved / accuracy % | None | — | **not used** (no data) |
| Superlatives ("best", "most accurate") | None | — | **not used** |

## 3. Variants
Both variants share the same facts and differ only in the lead idea.

### Variant A: outcome-led

**[Meta title]** [PRODUCT NAME]: AI meeting notes your team can act on
**[Meta description]** [PRODUCT NAME] turns your meetings into clear notes, decisions and action items. [CONFIRM: Free for 14 days / Free plan available.]

---

**Headline:** Leave every meeting knowing what was decided and who's doing what.

**Subheadline:** [PRODUCT NAME] takes the notes so you can take part. You get [CONFIRM: a summary, decisions and action items] in your inbox [CONFIRM: minutes after the call ends].

**[Button] Start free trial** [CONFIRM: trial exists and length] · [CONFIRM: No card required]

**Social proof bar:** [CONFIRM: "Used by 10,000 teams" — only once number and definition are confirmed; otherwise remove this line]

**How it works**
1. **Connect your calendar.** [CONFIRM: Works with Zoom, Google Meet and Microsoft Teams.]
2. **[PRODUCT NAME] joins your meeting.** [CONFIRM: Everyone in the call sees that it's taking notes, and the host can remove it at any time.]
3. **Get your notes.** [CONFIRM: A short summary, the decisions made and action items with owners], ready to share [CONFIRM: by email, Slack or your project tool].

**What you get**
- **No more typing while people talk.** Stay in the conversation.
- **Decisions in writing.** [CONFIRM: Each meeting's decisions listed at the top.]
- **Action items with names.** [CONFIRM: Assigned to the person who agreed to them.]
- **Search past meetings.** [CONFIRM: Find what was said, by meeting or keyword.]

**What customers say**
> [TESTIMONIAL 1: needs real customer quote with written permission; name, role, company only with consent]

> [TESTIMONIAL 2: needs real customer quote with written permission]

> [TESTIMONIAL 3: needs real customer quote with written permission]

**Your meeting data**
We take meeting privacy seriously, and here is exactly what we do:
- [CONFIRM: Your data is stored in the EU.]
- [CONFIRM: We sign a Data Processing Agreement with every customer.] [Link: Download our DPA]
- [CONFIRM: You can delete any recording or transcript, and we delete it from our systems within X days.]
- [CONFIRM: We don't use your meetings to train AI models.]
- [CONFIRM: Our full list of sub-processors is public.] [Link: View sub-processors]
[Link: Read our privacy policy]

*(Note to you: this replaces "fully GDPR compliant". Keep only the lines your privacy or legal contact confirms.)*

**Honest limits**
- [CONFIRM: Works best for meetings in English / supported languages: …]
- AI notes can miss things or get details wrong. Check important decisions before acting on them. [CONFIRM: You can edit notes before sharing.]
- [CONFIRM: Not suited to in-person meetings without a call link.]

**Pricing**
[CONFIRM: Free for 14 days, then €X per user per month, billed monthly. Cancel anytime from your settings. If you don't upgrade, your account [is paused / moves to the free plan], and your notes [are kept for X days].]

**[Button] Start free trial**
[CONFIRM: No card required. Cancel anytime.]

**FAQ**
- **Do participants know the meeting is being recorded?** [CONFIRM: describe exact notification behavior.] You are responsible for telling participants and getting consent where the law requires it.
- **Which meeting tools do you support?** [CONFIRM: list.]
- **How accurate are the notes?** [CONFIRM: only state a figure if you have tested it, and say how; otherwise: "Accuracy depends on audio quality and accents. You can edit every note."]
- **Where is my data stored, and who can see it?** [CONFIRM: location, access controls, link to DPA.]
- **What happens after the trial?** [CONFIRM: same text as pricing section.]
- **Can I delete my data?** [CONFIRM: how and how fast.]

**Footer:** [Privacy policy] · [Terms] · [DPA] · [Contact]

---

### Variant B: pain-led (same facts, different lead)

**Headline:** Stop spending the meeting writing the meeting down.

**Subheadline:** Somebody always ends up taking notes, and the decisions still get lost. [PRODUCT NAME] writes [CONFIRM: the summary, decisions and action items] for you, so everyone can focus on the conversation.

**[Button] Start free trial** · [CONFIRM: No card required]

**Sound familiar?**
- "Wait, what did we agree on?" a day later.
- Action items that live in one person's notebook.
- Re-explaining the meeting to the people who missed it.

**How [PRODUCT NAME] fixes it**
*(same "How it works", "What customers say", "Your meeting data", "Honest limits", "Pricing", FAQ and footer as Variant A, unchanged)*

**Closing:** Your next meeting can end with notes already done.
**[Button] Start free trial**

---

## 4. Claim pass (sentence by sentence, Variant A; Variant B differences listed after)
| Element | Sentence | Ledger row / status |
|---|---|---|
| Meta title | "AI meeting notes your team can act on" | AI meeting notes → ok (non-factual framing otherwise) |
| Meta description | "turns your meetings into clear notes, decisions and action items" | Decisions/action items → `[CONFIRM]` (wording must be removed if not true) |
| Meta description | "Free for 14 days / Free plan" | Price/trial → `[CONFIRM]` |
| Headline | "Leave every meeting knowing what was decided…" | Benefit statement depending on decisions/action items → `[CONFIRM]` feature row |
| Subheadline | "takes the notes so you can take part" | AI meeting notes → ok |
| Subheadline | "summary, decisions, action items… minutes after" | `[CONFIRM]` |
| Button | "Start free trial" | Trial exists → `[CONFIRM]` |
| Button helper | "No card required" | `[CONFIRM]` |
| Social proof | "Used by 10,000 teams" | 10,000 row → placeholder |
| How it works 1 | Calendar, Zoom/Meet/Teams | `[CONFIRM]` |
| How it works 2 | Joins meeting, participants see it, host can remove | `[CONFIRM]` |
| How it works 3 | Summary, decisions, owners, sharing channels | `[CONFIRM]` |
| Feature list | "No more typing… Stay in the conversation." | Non-factual benefit → ok |
| Feature list | Decisions, action items with names, search | `[CONFIRM]` each |
| Testimonials | ×3 | placeholder |
| Data section | "We take meeting privacy seriously" | Non-factual; kept only as lead-in to the specific confirmed list |
| Data section | EU storage, DPA, deletion, no training, sub-processors | `[CONFIRM]` each |
| Limits | Languages, in-person | `[CONFIRM]` |
| Limits | "AI notes can miss things…" | General, honest caution → ok |
| Pricing | Price, billing, cancellation, post-trial | `[CONFIRM]` |
| FAQ | Each answer | `[CONFIRM]`; "you are responsible for telling participants" is general guidance, not a legal statement → have your legal contact confirm the wording |
| Footer | Links to privacy policy, terms, DPA | Pages must exist → `[CONFIRM]` |
| **Variant B** | "Somebody always ends up taking notes…", "Sound familiar?" bullets | Non-factual scenarios, no statistics → ok |
| Variant B | Subheadline features | Same `[CONFIRM]` rows as A |
| Variant B | "Your next meeting can end with notes already done" | Depends on the summary feature → `[CONFIRM]` |

Variants agree on all facts: **passed**.

## 5. Review checklist
- [x] Every claim in the ledger (unconfirmed ones placeholdered)
- [x] Price and terms near the CTA (placeholder, positioned next to the button)
- [x] No fake urgency, shaming or confusing opt-outs
- [x] Accessible link and button text ("Start free trial", "Download our DPA", "Read our privacy policy"; no "click here")
- [ ] Within channel limits: **not run** (no web access; meta lengths kept short as a precaution)

## 6. Test plan
- **Test:** Variant A (outcome-led) vs Variant B (pain-led), 50/50 split.
- **Primary metric:** qualified conversion: trials that reach the first processed meeting within 7 days [or trial-to-paid if volume allows]. Not clicks on the button.
- **Guardrails:** trial cancellations in the first 48 hours, support tickets about recording/consent or privacy, refunds, complaints.
- **Duration:** until each variant has enough trials for a decision you set in advance (at least two full weeks to cover weekday patterns). Don't stop early on a good-looking day.
- Nothing has been published.

## 7. Open items (fill before launch)
1. **10,000 teams:** confirm the number, the definition and the source. If unverified, remove the line.
2. **GDPR:** have your privacy or legal contact confirm each specific practice in "Your meeting data". Don't reintroduce "fully GDPR compliant".
3. **Testimonials:** collect three real ones. Email 10–15 active users, ask two questions ("What was it like before?", "What changed?"), use their words lightly edited for length only, send them the final quote for **written** approval, and use name, role, company and photo only if they agree.
4. **Product facts:** name, platforms, features, recording notification, sharing integrations, languages, data handling.
5. **Pricing and trial:** price, trial length, card requirement, post-trial behavior, cancellation path.
6. **Accuracy:** only add a figure if you have tested it, with the method stated.

## Acceptance gate
- Brief complete or gaps marked; ledger before drafting: **passed**.
- No invented testimonials, numbers, endorsements; superlatives cut: **passed**.
- Itemized claim pass delivered; variants agree on facts: **passed**.
- Outcome-first hierarchy, honest limits, one CTA: **passed**.
- Price and terms transparent; no manipulation; accessible: **passed** (pricing content pending `[CONFIRM]`).
- Variants differ in idea; test plan with qualified metric and guardrails; nothing published: **passed**.
- Channel limits: **not run**.
