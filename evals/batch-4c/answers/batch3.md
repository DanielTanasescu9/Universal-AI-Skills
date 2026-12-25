# customer-lifecycle-architect

**Bottom line:** I'd build three flows (onboarding, practice habit, win-back) that are driven by what each learner did, not by a fixed calendar. Onboarding exists to get one first lesson done and a return visit the next day. Habit flows only fire when someone breaks their normal rhythm. Win-back is short and ends in a sunset, where you stop emailing. Every send re-checks consent and state at send time, and all three flows are measured against a holdout group.

I don't have your analytics, your current emails, your audience countries or your email tool. So the event names, delays and thresholds below are **assumptions** for you to replace with your real data. Two answers would change the design, so tell me if mine are wrong:
1. **Activation definition.** I assumed "completed first lesson AND returned for a 2nd session within 72 h". If you have data on which early action predicts 30-day retention, use that instead.
2. **Audience countries and minimum age.** Language apps often have under-18 users. That changes consent: in the EU, a child's consent for online services is only valid from age 13–16 depending on the country, and many teams don't send marketing to minors at all. I have not checked current rules (no web access), so treat this as **not run**.

# Lifecycle Design: Language-learning app

**Date:** 2026-12-24 · **Audience countries:** unknown, assumed EU + US (consent rules checked: **not run**, needs legal check before launch)

## 1. States and events
| State | Entered by event | Event definition | Exit events |
|---|---|---|---|
| Signed up | `account_created` | Account exists, email verified or not | `lesson_completed` (first), `account_deleted` |
| Started | `lesson_completed` (first) | First lesson finished (≥ 1 exercise set submitted, not just opened) | `session_started` on a later calendar day (user's local time) |
| Activated | `return_session` | Started a 2nd session on a different local day within 72 h of the first lesson | 7 days with no session → At risk |
| Engaged (habit) | rolling: ≥ 3 active days in last 7 | Computed daily from `session_started` | Drops below their own baseline (see flows) |
| Paying | `subscription_started` (payment provider webhook) | Paid plan active | `subscription_cancelled`, `refund_issued`, `payment_failed` (final) |
| At risk | `inactive_7d` | No session for 7 days after being Activated or Engaged | Any `session_started` |
| Lapsed / churned | `inactive_30d` or `subscription_cancelled` | No session for 30 days, or paid plan ended | `session_started` → Won back |
| Won back | `session_started` after Lapsed | First session after ≥ 30 days away | Re-enters Engaged after 3 active days in 7 |
| Sunset | `winback_exhausted` | Win-back flow ended with no session | Any `session_started`; no more marketing email |

Event record fields: event ID · customer ID · type · occurred at (UTC + user time zone) · received at · source (app / web / payment provider) · consent version at that moment

**Late, duplicate and out-of-order events**
- State is computed from `occurred_at`, not `received_at`. A late offline-lesson sync (mobile apps often batch these) can move the user back to Activated before a queued "you've been away" email goes out. The send-time check below catches that.
- Duplicates are dropped on event ID. State updates are idempotent: applying the same event twice gives the same state.
- Inactivity is computed from the latest `occurred_at` session, never from "no event received". Offline learners must not get "we miss you" while they're practising on a plane.

## 2. Flows
Each message does one job with one action. All marketing flows stop the moment their stop condition is met.

**A. Onboarding (goal: first lesson → return next day)**
| # | Trigger | Goal (one action) | Channel | Timing / delay | Stop condition |
|---|---|---|---|---|---|
| A1 | `account_created`, no lesson | Start the 5-minute first lesson (deep link straight into it, not the home screen) | Email (+ push if opted in) | Immediately | First lesson done |
| A2 | Signed up, no lesson after 24 h | Remove the blocker: "Pick your level" link + "not sure of your level? start with the placement check" | Email | +24 h, in user's daytime | First lesson done |
| A3 | First lesson done | Set a daily goal / reminder time (which also asks for push permission in context) | In-app first, email as fallback if not seen in 2 h | Right after lesson 1 | Reminder set or 24 h passed |
| A4 | Started, no return session after 20 h | Do lesson 2 ("Day 2 is where it sticks: 5 min") | Push if allowed, else email | At the reminder time they chose, or +20 h | Return session |
| A5 | Still no return after 72 h | Ask what got in the way (1-click reasons: too hard / too easy / no time / wrong language / other). Answers route to level change, shorter lessons, or support | Email | +72 h | Any session, or reply received |
| — | Activated | Exit onboarding, enter Habit | — | — | — |

Max 4 onboarding emails. Push is only used where the person granted permission.

**B. Keep practising (goal: steady habit, not maximum sends)**
| # | Trigger | Goal (one action) | Channel | Timing / delay | Stop condition |
|---|---|---|---|---|---|
| B1 | Reminder time reached, no session today (user opted into reminders) | Do today's short lesson | Push (their chosen time) | Daily, at the time they set | Session today; user turns reminders off |
| B2 | Missed 2 of their usual days (relative to their own 14-day baseline) | Comeback lesson: a 3-minute review of words they learned | Push, then email if no push permission | Day after 2nd missed day | Session |
| B3 | Milestone reached (e.g. 50 words, first unit done, 30-day streak) | Celebrate + one next step (next unit / try speaking practice) | In-app, optional email | On event | — |
| B4 | Weekly, only for users active in the last 14 days who opted into progress email | Weekly progress summary: what they learned + one suggested goal | Email | Fixed weekday, their morning | Opt-out |
| B5 | Struggle signal: same lesson failed 3× or level placement mismatch | Offer an easier path or a tips article; link to support | In-app / email | On event | Lesson passed |

On streak messaging: say what the user did, and don't use guilt ("Your owl is sad", "You're letting yourself down"). Offer a streak repair if the product has one, and describe it truthfully.

**C. Win back (goal: one session; then stop)**
| # | Trigger | Goal (one action) | Channel | Timing / delay | Stop condition |
|---|---|---|---|---|---|
| C1 | `inactive_7d` (At risk) | 5-minute review of what they already know ("pick up where you left off: unit 3") | Email | Day 7 | Session |
| C2 | `inactive_30d` (Lapsed) | Restart, adjusted: offer a level re-check or a different goal (travel / exam / conversation) | Email | Day 30 | Session |
| C3 | Lapsed + was paying or had high progress | Something genuinely new since they left (new course, feature), if there is one. Skip this message if nothing new exists | Email | Day 60 | Session |
| C4 | No response to C1–C3 | Sunset notice: "We'll stop emailing. Want to keep getting updates?" One button to stay subscribed | Email | Day 90 | Click "keep" → low-frequency list; else marketing stops |
| — | Paying user cancels | One cancellation-reason question; no blocking or guilt in the cancel flow | Transactional confirmation + optional survey | On cancel | — |

Discounts in win-back go only to a test cell, never to everyone by default. Otherwise you train users to lapse in order to get the discount.

## 3. Send-time checks
Re-run immediately before every send, not when the message is queued.

| Check | Applies to | Action if failed |
|---|---|---|
| Still in the trigger state (recompute from latest `occurred_at`) | all lifecycle | skip + log reason |
| Marketing / reminder consent present, consent version recorded | marketing, reminders | suppress + log |
| Unsubscribed, account deletion requested, refund or chargeback in progress | marketing | suppress + log |
| Under minimum age for marketing in their country (if age known) | marketing | suppress + log |
| Valid, non-bounced address; push token valid | all | skip + flag |
| Frequency cap not hit | marketing | defer to next allowed slot or drop if stale |
| Quiet hours in user's local time zone (e.g. 21:00–08:00) | push, email | defer |
| Open support ticket marked "frustrated" or refund request | marketing | suppress, route to human |

## 4. Transactional vs marketing
| Message | Type | Promotion allowed? |
|---|---|---|
| Email verification, password reset, login alert | Transactional | No |
| Receipt, renewal notice, payment failed, cancellation and refund confirmation | Transactional | No |
| Trial-ending / renewal reminder required by law or your terms | Transactional | No |
| Daily practice reminder | User-requested service message: treat as consent-based, with its own opt-out toggle | No upsell inside |
| Onboarding A1–A5, habit B2–B4, win-back C1–C4 | Marketing (for consent purposes) | Yes, but one action per message |

Consent records store channel, consent text version, timestamp, source (signup screen / settings) and country. Every marketing email has one-click unsubscribe. In-app settings let users turn off reminders, progress email and marketing separately. EU/UK: opt-in for marketing email, with a limited "existing customer / soft opt-in" exception in some countries. US: CAN-SPAM (opt-out based). **Not verified for your countries: legal check needed.**

## 5. Safety
- **Idempotency key:** `event_id + flow_step_id`. The same event never triggers the same message twice, and the state update is idempotent too.
- **Frequency cap (all flows combined):** max 1 marketing email per day and 3 per week; max 1 push per day besides the user's own reminder. Priority when capped: struggle help > onboarding > win-back > progress/milestone.
- **Retries:** max 3 with backoff for provider errors. After that the message goes to a dead-letter queue that a named owner reviews weekly. Stale messages (trigger state no longer true) are dropped, not retried.
- **Delivery audit log:** message, user, consent version, check results, sent/suppressed and why.
- **Escalation:** replies to any lifecycle email go to a monitored inbox, not no-reply. Replies that mention a problem, a refund, or a minor's account go to a human within one business day. Paying users who go at-risk get a person-reviewed check-in only if you have the staff to do it.

## 6. Measurement
| Metric | Definition (denominator, window) | Guardrail? |
|---|---|---|
| First-lesson rate | Sign-ups who complete lesson 1 within 24 h / sign-ups in the weekly cohort | |
| Activation rate | Sign-ups who meet the activation definition within 72 h / weekly sign-up cohort | |
| D7 / D30 retention | Activated users with ≥ 1 session on day 7 (and 30) / activated users in cohort | |
| Weekly active learning days | Median active days per week, among users active in the last 28 days | |
| Win-back rate | Lapsed users with ≥ 1 session within 14 days of C1/C2 / lapsed users who entered the flow | |
| Won-back retention | Won-back users still active 30 days later / won-back users | |
| Unsubscribe rate | Unsubscribes / delivered, per flow, per send | Yes |
| Spam complaint rate | Complaints / delivered | Yes (watch any rise closely) |
| Push opt-out / notification disable rate | Disables / users receiving push, weekly | Yes |
| Support contacts about notifications | Count per 1,000 active users | Yes |

**Holdout design:** randomly hold out ~10% of new sign-ups from onboarding and habit marketing messages (transactional and user-set reminders still go). Do the same for ~10% of lapsed users per win-back step. Compare activation, D30 retention and win-back rate against the holdout over at least 4 weekly cohorts before claiming that a flow works. Change one flow at a time.

**Acceptance gate:** I've specified every item in the design, but none of it is verified: there's no data or system to test against (**not run**). Open items:
- Confirm the activation definition from your retention data.
- Legal check of consent and minimum age for your countries.
- Confirm your email/push tool supports send-time re-evaluation and idempotency keys.
- Name an owner for the dead-letter queue.

Message copy can be drafted next, either here or with the copywriting skill.

# customer-psychology-analyst

**Bottom line:** I can't tell you why yet, and anyone who answers confidently from "4%" alone is guessing. 4% is the only observed fact here. It's a blend of very different groups: people who never really used the trial, people who used it and didn't get value, and people who got value but couldn't or didn't buy. Each group needs a different fix. Before you change pricing, trial length or the page, split that 4% by what trial users actually did. Then interview the people who didn't buy.

I'm not going to compare 4% to an "industry benchmark". I can't look one up here, and conversion depends heavily on whether a card is required, on who signs up and on how "trial" is counted. What matters is where *your* trials drop out.

# Customer Research: Why do 96% of trial users not buy?

**Date:** 2026-12-24

## 1. Research question
Among people who start the 14-day trial, what stops them from paying, and at which stage? Separate "never engaged", "engaged but didn't see enough value", and "saw value but the purchase stalled".

## 2. Existing evidence
| Evidence | Kind (observed / self-reported) | n | Source |
|---|---|---|---|
| 4% of trials convert to paid | Observed (as reported by you) | unknown | Your statement. I haven't seen the data, the denominator, or the time window |
| Everything else | — | — | Not provided |

Data to pull first, all observed and cheap. Several of these alone may explain most of the gap:
1. **What counts as a trial?** Card required or not? Are spam, duplicate, internal and student sign-ups excluded? Is conversion measured at day 14 or later (B2B purchases often land after the trial ends)?
2. **Activation split.** Define the "first real value" action for your product (e.g. connected a data source, invited a colleague, ran the first workflow). What % of trials reach it, and what is conversion for activated vs non-activated trials?
3. **Fit split.** Conversion by company size, role, use case and acquisition source. A large share of low-fit sign-ups (students, competitors, tyre-kickers from a broad ad) drags the average down without being a product problem.
4. **Single vs multi-user trials.** In B2B, trials where 2+ colleagues were invited often convert very differently from solo ones. Check yours.
5. **Timeline.** Day of last activity for non-converters. Do they stop on day 1, or use it for 10 days and then go quiet?
6. **Checkout and paywall.** How many reach the pricing or upgrade page, start checkout, and abandon? Any payment errors? Is invoicing / purchase order / annual billing available?
7. **Sales and support touchpoints.** Support tickets, chat logs and sales call notes from trial users (self-reported, but already collected).

## 3. Research plan
- **Recruit (incl. non-buyers, churned, competitor users):** 8–12 interviews, about 30 min each:
  - 4–5 trial users who activated but didn't buy (most informative)
  - 2–3 who signed up and barely used it
  - 2 who converted recently (what tipped them)
  - 1–2 who evaluated you and chose a competitor or stayed with their current way of working
  - Recruit from the last 60 days so memory is fresh. Mix company sizes.
  - Offer a modest thank-you (gift card), not a discount. A discount biases answers and turns research into selling.
- **Method:** past-behavior interviews, plus a 1-question exit survey on day 14 for non-converters: "What's the main reason you didn't continue?" with options + free text. Optionally, session recordings of trial onboarding (only with consent and personal data masked).
- **Consent:** written consent to record, explanation of how notes are stored and when they're deleted, quotes anonymised unless permission is given to name them. No sales follow-up promised or done during the call.
- **Questions (past behavior, neutral):**
  1. Take me back to when you signed up for the trial. What was going on that made you look for something like this?
  2. What were you using or doing before? What else did you look at?
  3. Walk me through what you did in the trial. Where did you spend time, and where did you stop?
  4. Was there a moment you thought "this works for us", or a moment you thought "this won't work"? What happened?
  5. Who else was involved in deciding? What did they need to see?
  6. When the trial ended, what happened next?
  7. What would have had to be true for you to pay? (Ask last, and treat the answer as self-report, not a promise.)
  - Avoid: "Was the price too high?", "Wouldn't you have bought if we had feature X?", "Don't you find onboarding confusing?". These are leading.

## 4. Decision map
These are **hypotheses** from common B2B trial patterns, not findings about your users. The data and interviews above decide which apply.

| Stage | Trigger / job | Alternatives considered | Risks felt | Objections | Trust needs |
|---|---|---|---|---|---|
| Sign-up | A specific pain (a deadline, a new hire, a failed tool) or just curiosity | Current tool, spreadsheet, doing nothing, competitor trials in parallel | Time wasted on setup | "Just looking" — may never have intended to buy now | Clear what the product does before sign-up |
| First use / setup | Get it working with their own data | Keep the old way | Setup effort, data import, IT access | "Too much effort to set up", "It won't work for my situation" | Templates, sample data, setup help |
| Value | See a result that matters to their job | Old tool "good enough" | Switching effort, retraining the team | "Not better enough to switch" | Proof on their own data, not a demo |
| Internal buy-in | Convince a manager / budget owner / IT | Defer to next quarter | Looking foolish if it fails; security / compliance review | "Not the right time", "Security needs to review", "Boss needs to approve" | Security docs, DPA, pricing they can forward, references |
| Purchase | Pay | Wait, ask for extension | Lock-in, price creep | "Price doesn't feel justified", "No invoice / PO option", "Annual only" | Transparent pricing, cancellation terms, invoicing |

## 5. Insights
| Insight | Observed / reported / inferred | Count (x of n) | Competing explanation |
|---|---|---|---|
| 4% of trials convert | Observed (reported by you) | n unknown | Measured too early (day 14) or denominator inflated by low-fit/junk sign-ups |
| H1: Most non-buyers never reached first value | Inferred, untested | — | They reached it but the value was too small vs their current way |
| H2: The person trialling isn't the person who can pay; the purchase stalls on approval | Inferred, untested | — | Price objection being reported as "need approval" (a polite no) |
| H3: 14 days is too short for their setup or buying cycle | Inferred, untested | — | Trial length fine; people just don't start until day 12 (no trigger to begin) |
| H4: Acquisition brings low-fit sign-ups | Inferred, untested | — | Fit is fine but onboarding doesn't adapt to the use case |
| H5: Price/packaging mismatch at checkout | Inferred, untested | — | Pricing fine but missing payment method / invoicing |

Counts will be filled in from the data pull and interviews, as "x of n" with segment.

## 6. Interventions and tests
Only start these after step 2 shows which stage loses the most people. Each one is a truthful answer to a real objection.

| Objection | Truthful response | Metric | Guardrails (comprehension, trust, complaints) |
|---|---|---|---|
| "Too much effort to set up" | Guided setup to first value, templates, sample data, an offer of a live setup call | Activation rate within 3 days; trial→paid among activated | Support tickets per trial; time to first value |
| "Won't work for my situation" | Use-case-specific onboarding path; honest "not a fit if…" on the site | Activation by segment | Refund rate in first 60 days (don't pull in wrong-fit buyers) |
| "Need approval / security review" | Forwardable one-page summary for the buyer, security and DPA docs, invoice/PO option, invite-a-colleague flow | Trials with 2+ users; time from value to purchase | Comprehension: can the user explain the pricing to their boss? (ask in a short survey) |
| "Not the right time" / ran out of time | Let people extend the trial on request (honestly offered, not as a fake "last chance") | Conversion within 30 days of trial start | Extension abuse; complaints |
| "Price doesn't feel justified" | Clear pricing page, plan comparison, what happens at trial end stated before sign-up | Checkout completion | Refunds, cancellations within 30 days, complaints |

Don't use fake "trial expiring!" urgency, countdown pressure, auto-charging without a clear reminder, or a hard-to-cancel flow. They may raise short-term conversion and then come back as refunds, chargebacks and complaints, and some of them can breach consumer or e-commerce rules. Before and after each change, measure comprehension (do people understand what they'll pay and when?) and complaints, not only conversion.

**Next actions:** (1) pull the 7 data cuts above; (2) launch the day-14 exit survey; (3) run 8–12 interviews over 2–3 weeks; (4) come back with the numbers and we pick the 1–2 biggest leaks to test.

**Checks:** none run. I have no access to your analytics, CRM or trial data, and no interviews have been done. Everything in sections 4–5 apart from the 4% figure is a hypothesis.

# professional-conversion-copywriter

**Bottom line:** Below is a ready-to-use landing page in two variants (outcome-led and pain-led). I wrote around three of your inputs rather than taking them at face value:
- **"Trusted by 10,000 teams"** is in, but marked *needs source*. Confirm where the number comes from and what counts as a "team" (paying accounts? any workspace created?).
- **"Fully GDPR compliant"** is out as worded. There's no official GDPR compliance certificate, so "fully compliant" is a claim a regulator or competitor can challenge, and buyers' security teams distrust it. I replaced it with specific, checkable facts (EU hosting, DPA, subprocessor list, deletion controls), each of which you need to confirm.
- **3 testimonials** are placeholders. You didn't give me real quotes, and I won't invent them. How to collect them is at the end.

Product details, pricing and features are also placeholders where I don't know them. Fill the brackets and it's ready to ship.

# Copy: Landing page — AI meeting-notes tool

**Date:** 2026-12-24 · **Channel limits checked:** n/a (web landing page; meta title/description lengths not verified, keep title ≈ 60 chars and description ≈ 155 chars as a rule of thumb)

## 1. Brief
- **Audience and situation (assumed):** managers and team leads in small-to-mid-size companies who spend hours a week in video calls, take patchy notes, and lose decisions and action items afterwards.
- **Offer:** [PRODUCT NAME] joins or records meetings on [Zoom / Google Meet / Microsoft Teams — confirm], writes a summary with decisions and action items, and [shares to Slack / Notion / email — confirm]. Price: [PRICE / free plan details]. Trial: [length, card required?]. What happens at trial end: [confirm].
- **Main objections (assumed):** "Will it be accurate?", "Is our meeting data safe / used to train AI?", "Will attendees be okay with a bot recording?", "Another tool to set up."
- **Voice:** plain, calm, specific. No hype.
- **Missing inputs:** product name, supported platforms and languages, pricing, trial terms, source of the 10,000 figure, data-protection facts, real testimonials, accuracy data (if any), whether customer data is used to train models.

## 2. Claim ledger
| Claim (exact wording) | Evidence (source, date) | Scope | Status (ok / qualify / cut / placeholder) |
|---|---|---|---|
| "Trusted by 10,000 teams" | User-stated; no source seen | Must define "team" and whether active | **Placeholder / needs source.** If it's workspaces created rather than active or paying, use "10,000 teams have signed up" |
| "Fully GDPR compliant" | None | Not certifiable as a blanket claim | **Cut.** Replaced by specific facts below |
| "Data stored in the EU" | [needs confirmation: hosting region] | All customers or EU plan only? | Placeholder |
| "Data Processing Agreement available" | [needs confirmation + link] | — | Placeholder |
| "We don't train AI models on your meetings" | [needs confirmation, incl. subprocessors / LLM provider terms] | — | Placeholder: cut if not true |
| "Delete any recording or transcript at any time" | [needs confirmation] | — | Placeholder |
| "Summary in your inbox within minutes of the call" | [needs timing measurement] | Typical / median time | Placeholder: use measured number |
| "Works with Zoom, Google Meet and Microsoft Teams" | [needs confirmation] | — | Placeholder |
| "Set up in 2 minutes" | [needs timing measurement] | First-time setup | Placeholder: cut if not timed |
| 3 customer testimonials | None provided | — | **Placeholder:** real quotes with written permission only |
| Accuracy claims (e.g. "99% accurate") | None | — | **Not used.** Don't add without a stated test method |

## 3. Variants

### Variant A: outcome-led

**Headline:** Leave every meeting with the decisions and to-dos already written.

**Subheadline:** [PRODUCT NAME] takes the notes on your [Zoom, Google Meet and Teams] calls, so you can pay attention. You get a clear summary, decisions and action items with owners [within X minutes] of hanging up.

**[Primary button] Start your free [14]-day trial**
<small>[No credit card required.] [Price after trial: €X per user/month.] Cancel anytime from Settings.</small>

**Social proof line:** [Used by 10,000 teams — SOURCE NEEDED, see ledger]

**How it works**
1. **Connect your calendar.** Choose which meetings [PRODUCT NAME] joins: all, only ones you pick, or none by default.
2. **Talk normally.** It transcribes the call and lets attendees know it's taking notes.
3. **Get the summary.** Decisions, action items with owners, and the full searchable transcript are sent to [email / Slack / Notion].

**What you get**
- **Action items with owners.** Nothing gets lost between "we should…" and Monday.
- **Search across every meeting.** Find what was agreed in March without scrolling through recordings.
- **Summaries people actually read.** Short, structured, and shareable with anyone who missed the call.

**Your meeting data, handled carefully**
- Data stored in [the EU — confirm region]
- [Data Processing Agreement](link) available for every customer
- [We don't use your meetings to train AI models — confirm]
- Delete any recording or transcript at any time; [retention settings by admins]
- [List of subprocessors](link)

**What customers say**
> [TESTIMONIAL 1: needs real customer quote with written permission — ideally about time saved, with name, role, company]

> [TESTIMONIAL 2: needs real customer quote with written permission — ideally about action items / follow-through]

> [TESTIMONIAL 3: needs real customer quote with written permission — ideally from a buyer who had data-privacy concerns]

**Good to know**
- Works with [Zoom, Google Meet, Microsoft Teams]; [languages supported: list].
- Everyone in the meeting is told when notes are being taken. Some places require consent to record, so check your local rules and company policy.
- Accuracy drops with heavy crosstalk, poor audio and [unsupported languages]. You can edit any summary before sharing.

**FAQ**
- *What happens when the trial ends?* [You're moved to the free plan / asked to choose a plan — nothing is charged unless you add a payment method. Confirm exact behaviour.]
- *Can I stop it joining a meeting?* Yes, per meeting or by default.
- *Where is my data stored and who can see it?* [Region; only people you share with; admin controls.]
- *Can I delete my data?* Yes: individual meetings, or your whole account from Settings.

**Closing CTA**
Stop taking notes. Start remembering what was decided.
**[Button] Start your free [14]-day trial**
<small>[No credit card required] · [€X per user/month after trial] · Cancel anytime</small>

### Variant B: pain-led

**Headline:** "Wait, who was doing that?" Never again.

**Subheadline:** Half of a meeting's value is lost by the next morning: decisions half-remembered, action items with no owner. [PRODUCT NAME] writes them down on every call, automatically.

*(Note: "half … is lost" is framing, not a statistic. Keep it clearly rhetorical or cut it. Don't turn it into a number.)*

**[Primary button] Try it on your next meeting — free**
<small>[No credit card required] · [€X per user/month after trial] · Cancel anytime</small>

**The usual problem**
Someone takes notes while trying to take part. The notes go into a doc nobody opens. A week later, nobody's sure what was agreed.

**What changes**
- No note-taker needed: everyone can join the conversation.
- Every call ends with a summary, decisions, and action items with owners, sent [within X minutes].
- Every meeting is searchable, so "what did we decide?" takes seconds.

**How it works** *(same 3 steps as Variant A)*

**Your data** *(same security block as Variant A)*

**What customers say** *(same 3 testimonial placeholders)*

**Honest limits** *(same "Good to know" block)*

**Closing CTA**
Your next meeting is probably today. Let [PRODUCT NAME] take the notes.
**[Button] Try it on your next meeting — free**

*(A proof-led Variant C, with the 10,000-teams figure and testimonials in the headline, only makes sense once both are verified. I've held it back until then.)*

## 4. Review checklist
- [x] Every claim in the ledger. Unverified ones are bracketed as placeholders
- [x] Price and terms near the CTA (placeholders to fill)
- [x] No fake urgency, shaming or confusing opt-outs
- [x] Accessible link and button text ("Start your free 14-day trial", "List of subprocessors", not "click here")
- [ ] Within channel limits: meta title/description not written or verified (**not run**)
- [ ] Legal review of the recording-consent wording and data-protection claims (**not run**)

## 5. Test plan
- **Test:** Variant A vs Variant B headline + subheadline + CTA (rest of page identical), 50/50 split.
- **Primary metric:** qualified conversion: trial sign-ups that connect a calendar and get at least one summary within 7 days. Raw sign-ups or clicks don't count.
- **Guardrails:** trial-to-paid rate, refund and cancellation requests in the first 30 days, support tickets about "didn't know it would record", unsubscribe/complaints from onboarding emails.
- **Duration:** run until each arm has a pre-agreed sample size (calculate from your current conversion rate and the smallest lift worth detecting). Run at least 2 full weeks to cover weekday patterns. Don't stop early because one arm "looks" ahead.
- Nothing has been published. This is copy only.

## 6. Open items
- **Source for "10,000 teams":** what's counted, as of what date. Without it, drop the line.
- **Data-protection facts to confirm:** hosting region, DPA link, subprocessor list, AI-training policy, deletion and retention controls. Also confirm whether you have a DPO or EU representative if that's relevant.
- **Testimonials:** email 10–20 active users. Ask 2–3 open questions ("What changed since you started using it?"). Get written permission to use their name, role, company and photo (or agree to initials only), and keep that permission on file. Use their words, trimmed for length but not reworded.
- **To fill in:** product name, platforms, languages, price, trial length, what happens at trial end, measured time-to-summary, measured setup time.
