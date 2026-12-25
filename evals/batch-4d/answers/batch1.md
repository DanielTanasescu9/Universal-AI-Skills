# product-intelligence-architect

**Bottom line:** Don't pick between "recurring tasks" and "Gantt charts" yet. Neither is the right starting point. Your numbers point to a different first question: *where do the 88% who don't pay drop out?* Check these two requests against the job behind them. Before anything goes on the roadmap, check whether some version of each already exists in your product (hidden), not just whether it is missing. If I had to bet without evidence: recurring tasks is a small, cheap fix for a repeat-value job and is probably worth doing. A full Gantt chart is a large build, and the real need behind it is usually "show me and my client/boss the timeline". A lighter timeline view often meets that need.

**What I could and couldn't check:** I only have the three facts in your message. I haven't seen your product, analytics, tickets or churn notes, so every capability status below is **unverified** and every impact score is an **assumption**.

## Product Assessment: project-management SaaS

**Date:** 2026-12-24 · **Version assessed:** not seen (assessment from your message only)

### Input baseline
- **Observed (from you):** ~2,000 sign-ups/month; 12% become paying; users request "recurring tasks" and "Gantt charts".
- **Calculated:** 2,000 × 12% ≈ **240 new paying customers/month**, and ≈ 1,760 sign-ups/month who don't pay.
- **Unknown, and it changes the answer:**
  1. Who is asking for these features: paying customers, trial users, or churned/lost deals? Requests from your 240 payers are a retention signal. Requests from lost trials are a conversion signal.
  2. How many distinct accounts asked? Is it 5 loud users or 15% of your base?
  3. Where do non-payers stop: before creating a first project, before inviting a teammate, or at the paywall?
  4. Does anything similar already exist, such as task duplication, templates, a calendar or a timeline?

### 1. Users and jobs (hypotheses to confirm from tickets and interviews)
| User type | Job | Activation event (definition, group, window) | Repeat-value event |
|---|---|---|---|
| Team lead / small-team manager | "Keep my team's work on track without chasing people" | Created a project, added ≥3 tasks and invited ≥1 teammate who completed a task, within 7 days of sign-up (all new workspaces) | Teammates complete tasks in ≥3 of the next 4 weeks |
| Ops / admin user (likely the recurring-tasks requester) | "Don't let routine work be forgotten" (weekly reports, monthly invoicing, checklists) | Created a task that repeats or a template, within 14 days | Routine tasks completed on schedule month over month |
| Agency / client-facing PM (likely the Gantt requester) | "Show my client or boss when things will be done and what depends on what" | Shared a plan or timeline with a stakeholder, within 14 days | Plan updated and re-shared in each of the next 4 weeks |
| Solo user | "Organize my own work" | Created ≥5 tasks and completed ≥1, within 3 days | Active on ≥2 days per week for 4 weeks |

### 2. Capability matrix
| Job | Capability | Status | Evidence needed (where to look) |
|---|---|---|---|
| Routine work not forgotten | Recurring tasks | **Unverified.** First check whether duplicate task, templates or automations exist. If they do, this is **hidden**, not absent | Product walk-through; tickets tagged "recurring/repeat"; how often users duplicate tasks (that's the workaround) |
| Show timeline to stakeholders | Gantt / timeline view | **Unverified.** Check for a calendar view, due dates on a board, or export to a spreadsheet | Tickets/sales notes that mention "Gantt"; how often users export to CSV/Excel (the workaround); lost-deal reasons |
| Manage dependencies | Task dependencies | **Unverified.** This is the part of "Gantt" that is genuinely hard; find out whether users actually need it | Interviews: "what would you do with the Gantt chart?" |
| Get team working (activation) | Onboarding / invite flow | **Unverified.** This is probably where most of the 88% leave, but I have no data | Funnel: sign-up → first project → first invite → paid |

### 3. Metrics by segment (to fill in; I have none of these)
| Segment | Activation rate | Time to value (median / p90) | 30-day retention | Support tickets per active user |
|---|---|---|---|---|
| Team lead | ? | ? | ? | ? |
| Ops/admin | ? | ? | ? | ? |
| Agency/client-facing | ? | ? | ? | ? |
| Solo | ? | ? | ? | ? |

Show denominators. For example, "activation = 540 / 2,000 workspaces created in Nov, 7-day window." The 12% paid rate is a conversion figure, not an activation figure. If you track only conversion, you won't see whether people fail to get value or get value but won't pay.

### 4. Backlog (smallest effective change first; scores are assumptions)
| Item | Fixes job | Type | Impact | Confidence | Effort | Assumptions |
|---|---|---|---|---|---|---|
| A. Measure the funnel and tag feature requests by account status (paying / trial / churned) | All | Instrumentation | High (unblocks every decision) | High | S (days) | You have event tracking or can add it |
| B. If task duplication or templates exist: surface them as "Repeat this task" on the task menu | Routine work | Discoverability | Medium | Low (status unknown) | S | Requests come from users who don't find the existing workaround |
| C. Recurring tasks (simple: daily/weekly/monthly, next copy created on completion or on schedule) | Routine work | New feature | Medium (retention of ops users) | Medium | S–M | Requesters are paying or high-intent accounts; it's absent, not hidden |
| D. Read-only timeline view (tasks with start/due dates on a time axis, shareable link), **no** dependencies yet | Show timeline | New feature (lighter than Gantt) | Medium–High for agency segment | Low–Medium | M | The job is "show when", not "manage dependencies" |
| E. Full Gantt with dependencies, critical path, drag-to-reschedule | Show timeline + manage dependencies | New feature | Unknown | Low | L (weeks–months, plus ongoing maintenance) | Only if interviews show users actively manage dependencies |
| F. Onboarding fix for non-activators (e.g. sample project clearly marked as sample, invite prompt) | Get team working | Guided setup | Possibly the largest. ~1,760/month don't pay | Low until funnel data exists | S–M | Drop-off is pre-activation, not at the paywall |

**Suggested order:** A first, since it takes a week and decides everything else. Then B or C, depending on what the product walk-through shows. Run 5–8 short interviews with Gantt requesters before committing to D vs E. Do F if the funnel shows most non-payers never reach a first shared project. That would mean your bigger lever is activation, not new features.

### 5. Acceptance and measurement
| Item | Acceptance criteria | Metric | Guardrail |
|---|---|---|---|
| A | Funnel events (sign-up, first project, first invite, first task completed by teammate, paid) recorded for 100% of new workspaces; requests tagged by account status | Funnel visible weekly with denominators | No PII added to analytics beyond what's needed |
| B/C | User can set a task to repeat in ≤3 clicks; next occurrence created correctly across time zones and month ends (test the 31st, leap years, DST) | % of active workspaces using repeat after 30 days; "recurring" tickets down | No rise in duplicate/ghost-task bug reports |
| D | Tasks with dates render on a timeline; read-only share link works; link is unguessable and revocable | 30-day retention of agency-segment accounts that use it vs those that don't (cohort, not causal proof) | Page load time for large projects; share links not indexed by search engines |
| F | New workspace reaches first project in ≤2 minutes median | 7-day activation rate, conversion to paid | Paid conversion doesn't drop (e.g. sample data confusing people) |

### Finding register
| ID | Objective | Evidence | Impact | Proposed action | Verification | Status |
|---|---|---|---|---|---|---|
| F1 | Decide next build | Only request counts available | Risk of building for the loudest users, not the paying or converting ones | Tag requests by account status (A) | Report of requesters by status | open |
| F2 | Conversion | 12% paid; activation unknown | Biggest group (1,760/mo) not analyzed | Instrument funnel | Funnel report | open |
| F3 | Gantt scope | "Gantt" requested, underlying job unknown | Large build, ongoing maintenance | Interviews before building; timeline-first | Interview notes | open |

**Outcomes to compare:** *Favorable:* recurring tasks ships in a sprint and lifts retention for ops users, and the timeline view wins agency deals. *Baseline:* both ship, get modest use, and the conversion rate doesn't move because the real drop-off was activation. *Adverse:* you spend a quarter on a full Gantt that a small segment uses, and maintenance slows everything else. Starting with A plus a small, reversible step (B/C behind a feature flag) protects you from the adverse case.

**Next actions:** (1) Send me the funnel numbers and the list of requesters tagged by plan status. (2) Tell me whether task duplication, templates or any calendar/timeline exist today. With those I can firm up the statuses and re-score the backlog.

---

# feature-invention-architect

**Bottom line:** I can give you strong candidates, but "engagement" needs a definition first. I'd use **weekly cooks per active user**: did they actually make something from the app? Opens and time-in-app can rise while people cook less. Below are 7 feature mechanisms plus a simplest alternative, with costs, prior-art notes and a test plan. My pick to prototype first is **"Cook from what you saved"**. It turns your biggest unused asset, recipes people saved and never made, into a weekly plan. The cheap baseline to beat is a hands-free cooking mode.

**What I couldn't check:** I have no access to your app, analytics or support tickets. The friction points below are **hypotheses** based on common recipe-app patterns, not evidence from your product. I also had no web access, so prior art comes from general knowledge and is marked **not verified**.

## Feature Concepts: recipe app (50,000 users)

**Date:** 2026-12-24

### Input baseline
- **Observed:** 50,000 users; you want more engagement.
- **Unknown:** how many are monthly/weekly active, what "engagement" means to the business (ads → sessions, subscription → retention, affiliate → grocery clicks), platform (mobile/web), and whether you track "cooked it" events. These change which idea wins. If you monetize with ads, more sessions matter. If you sell subscriptions, cooking success and retention matter.

### 1. Friction and unused assets (to verify in your data)
| Item | Type | Evidence source to check |
|---|---|---|
| Users save many recipes but cook few | Asset (saves list) + friction | Ratio of saves to "cooked"/revisit events |
| Phone screen locks while cooking; scrolling with messy hands | Friction | Reviews, session patterns (many short re-opens of one recipe) |
| "What can I make with what I have?" | Friction | Search queries containing ingredient lists |
| Scaling servings / unit conversion done by hand | Friction | Support tickets, review mentions |
| Building a shopping list across several recipes | Friction | Users screenshotting or copying ingredient lists; exports |
| Weekly "what's for dinner" decision fatigue | Friction | Session spikes on Sunday / late afternoon (hypothesis) |
| Ratings, notes, cook history the app already sees | Asset | Your event data |

### 2. Concepts
| # | Mechanism (input → action → output) | Technique | Better than today because |
|---|---|---|---|
| 0 | **Simplest alternative: Cooking mode.** Recipe open → keep screen awake, large step-by-step view, swipe/voice "next", tap ingredient to tick off → fewer abandoned cooks | Improve existing feature | Fixes the moment users actually cook; small build |
| 1 | **Cook from what you saved.** Saved-but-uncooked recipes → app proposes 3–4 for the week, combining overlapping ingredients → a weekly plan + one shopping list | Unused asset + invert the workflow (app proposes, user confirms) | Turns a dead "saved" list into a reason to return weekly |
| 2 | **Fridge-first search.** User taps the ingredients they have (or picks from recent shopping lists) → recipes ranked by fewest missing items → "you need 2 more things" | Change a constraint (start from ingredients, not dish) | Solves the daily "what can I make now" moment |
| 3 | **Leftover chain.** User marks a recipe as cooked with "half a bag of spinach left" → app suggests the next recipe that uses the leftover → a follow-up suggestion 1–2 days later | Combine features (cook log + search) | Creates a natural next visit tied to real food waste |
| 4 | **Cook log with personal notes.** After cooking, a one-tap "made it" + optional note ("less salt") → note shown next time you open it; history of what you made | Remove a step (no memory/paper notes needed) | Builds personal value that makes the app harder to leave |
| 5 | **Shared household plan.** One user plans the week → partner/housemate gets the plan and shared list, can tick items in the shop → coordinated groceries | Borrow from collaborative to-do apps | Adds a second user per household (retention + referral) |
| 6 | **15-minute constraint mode.** User sets "I have 15 min / 1 pan / no oven" → filters and reorders by real total time, including prep → realistic options | Change a constraint | Recipe times are often understated; trust goes up |
| 7 | **Seasonal / sale-aware nudges** (only if you have grocery data or partners). Region + season → weekly picks using in-season produce | Borrow from retail | Timely reason to open; needs data you may not have |

### 3. Cost and risk
| # | Dependencies / data | Abuse paths | Support + maintenance | Retirement plan | Marginal value vs friction |
|---|---|---|---|---|---|
| 0 | Wake-lock API, voice optional | None meaningful | Low | Keep as a toggle | High value, almost no added friction |
| 1 | Ingredient data must be structured (parsed quantities/units). If your recipes are free text, that's the real cost | Low | Medium: ingredient merging errors ("1 onion" + "100 g onion") | Hide the weekly card; plans remain as lists | High, if parsing is good |
| 2 | Structured ingredients + synonym list (scallion = spring onion) | Low | Medium: users report "wrong" matches | Becomes a search filter | Medium–High |
| 3 | Cook log (#4) + structured ingredients | Low | Low–Medium | Drop suggestions, keep log | Medium |
| 4 | New "cooked" event + notes storage | Notes are private by default; if ever shared, spam/abuse moderation needed | Low | Export notes, then remove | Medium; also gives you the metric you need |
| 5 | Accounts, invites, sync, permissions | Invite spam; sharing to wrong person; account takeover via invite links. Mitigate: expiring invites, easy removal | Higher: sync conflicts, "my partner can't see it" tickets | Convert shared plans to individual copies | Medium; high for households |
| 6 | Accurate prep/total time data, may need re-timing recipes | Low | Medium: disputes over times | Remove filter | Medium |
| 7 | Grocery/price data feed or partners | Commercial pressure to push sponsored items; needs clear labelling | High (data freshness) | Turn off feed | Unknown; depends on data access |

### 4. Prior art (from general knowledge, **not verified**: no web search was possible)
| # | Closest match | Difference |
|---|---|---|
| 0 | Cooking/step modes are common in major recipe apps | Established pattern; not a differentiator, but a baseline you may lack |
| 1 | Meal-planning apps (e.g. Mealime, Paprika-style planners) | Yours plans from *the user's own saved recipes*, not a generic menu; overlap is likely, so treat it as an established pattern done well |
| 2 | Ingredient-based search sites (e.g. SuperCook-style "what can I make") | Established; your edge would be ranking within your catalogue and the user's tastes |
| 3 | Leftover/food-waste apps exist | Linking to the user's actual cook log is less common (unverified) |
| 4–6 | Common in various apps | Established patterns |

I'm not claiming any of these are novel. Run a proper competitor check before positioning any of them as unique.

### 5. Prototype plan (chosen concept: #1 Cook from what you saved, tested against #0)
- **Why this one:** it uses an asset you already have (saves), creates a weekly return reason, and produces the metric that matters (cooks). Ship #0 regardless if you don't have it. It's cheap and a likely baseline win.
- **Prototype type:** feature flag for 5% of users who have ≥5 saved recipes. Generate the weekly plan card from saves; manual ingredient merging is acceptable in v0 if your data isn't structured.
- **Hypothesis:** users who get the weekly card log more cooks per week than the control group.
- **Baseline metric:** current weekly cooks per active user. If you don't track cooks, add a "made it" button (#4) to both groups first and run 2 weeks to get a baseline.
- **Guardrail:** notification opt-out rate and uninstall/churn in the test group do not rise by more than an agreed amount vs control. Also: no increase in shopping-list error reports.
- **Kill criterion (set before building):** e.g. after 4 weeks, if weekly cooks per active user in the test group are not at least 10% above control, or opt-outs rise significantly, stop and keep only #0 and #4. The 10% is a placeholder; choose it from your traffic so the test can detect it.

**Next actions:** tell me (1) how you make money, (2) your weekly active users, and (3) whether ingredients are stored as structured data. Those three decide whether #1, #2 or #5 should go first.

---

# micro-saas-digital-product-inventor

**Bottom line:** Your nursing experience is the advantage here. You know jobs that generic developers don't, and you know where nurses gather online and offline. The first rule is to **build tools that never touch patient data**. The moment you store patient information you're in health-privacy territory (HIPAA in the US, GDPR special-category data in Europe). That is a solo weekend developer's worst risk. My top pick is a **license and continuing-education (CE) tracker for travel/agency nurses**, with a **one-time-purchase contract-comparison calculator** as the fastest thing to ship and test.

**Assumptions** (tell me if they're wrong, because they change the list): you're in the US, you have about 8–10 hours a week, and you can build a web app. I had no web access, so the competition notes are from general knowledge and **not verified**. Demand is **assumed** until tested.

## Small Product Concepts

**Date:** 2026-12-24 · **Builder constraints:** weekends only (~8–10 h/week, assumed), solo, web dev skills (assumed), domain knowledge: nursing

### 1. Buyer and job
Pick buyers you can reach and who spend their own money or time. Avoid selling to hospitals: their sales cycles, security reviews and procurement will eat your weekends.

| Segment | Recurring job | Current workaround | Current spend (assumed) | Where to find 20 of them |
|---|---|---|---|---|
| **Travel / agency nurses** | Keeping multiple state licenses, certifications (BLS/ACLS/PALS), CE hours and compliance documents current; comparing contract offers | Spreadsheets, phone photos of cards, recruiter emails, agency portals per agency | Hours per contract; late renewals risk missed assignments | Travel-nurse subreddits and Facebook groups, your own colleagues and recruiters |
| **Preceptors / unit educators** | Tracking a new hire's orientation checklist and skills sign-offs | Paper checklists, shared spreadsheets | Hours per orientee; often unpaid admin time | Your unit, nurse educator groups, LinkedIn |
| **Nursing students / new grads** | Clinical hours, skill check-offs, care-plan practice | Paper logs, school portals | Already pay for study tools | Student groups, but very crowded market |
| **Per-diem / PRN nurses** | Tracking shifts across several facilities, pay and hours | Notes app, calendar, spreadsheet | Time; tax confusion | Same communities as travel nurses |

### 2. Concepts (generated before checking competitors)
| # | Mechanism (input → action → output) | First useful result (and how fast) | Why it recurs | Why they pay | Model |
|---|---|---|---|---|---|
| 1 | **License & CE wallet for travel nurses.** Enter licenses/certs with expiry dates and upload card photos → tracks renewal deadlines and state-specific CE hours → reminders + a one-click "compliance packet" PDF to send to a new agency | Full dashboard of what's expiring in ~10 minutes of setup | Every new contract needs the packet; renewals every 1–2 years per credential; CE logging ongoing | Missing a renewal can cost an assignment; saves hours per contract | Subscription (low monthly or yearly) |
| 2 | **Travel contract comparator.** Enter 2–4 offers (hourly, stipends, hours, overtime, travel costs, location) → normalizes to true take-home per week and per hour → side-by-side comparison | Answer in ~5 minutes for a live decision | Every 13-week contract cycle | One bad contract decision costs far more than the tool | **One-time purchase** (non-subscription). Browser-only |
| 3 | **Preceptor orientation tracker.** Educator loads a unit's skills checklist → preceptor ticks skills with dates, notes on the *orientee's* progress (no patient info) → progress report for the manager | First report after one shift | Every new hire; units hire constantly | Saves educator admin time; cleaner records | Subscription per unit, *but* see risks below |
| 4 | **Orientation checklist templates (no custom software).** Editable Notion/Google Sheets templates for skills checklists, preceptor feedback forms and new-grad 90-day plans by specialty | Instant on download | Low recurrence; new specialties and updates | Saves building one from scratch | **One-time / no-code** (Gumroad-style template) |
| 5 | **PRN multi-facility shift & pay log.** Log shifts at several facilities → totals hours and expected pay per facility, flags missing payments → monthly summary and export for taxes | First reconciliation after one pay period | Every pay period | Catches underpayments; tax time | Subscription or one-time desktop/web tool |
| 6 | **Shift-life planner** (sleep/meal schedule after night shifts) | Generic; I'd reject this: wellness apps are crowded and payment intent is weak (assumption) | — | — | — |

### 3. Architecture and running costs
| # | Lightest safe architecture | Accounts / multi-user / sensitive data | Monthly running cost (estimate, assumed) | Support load |
|---|---|---|---|---|
| 1 | **Managed backend** (hosted database with auth and row-level security, encrypted file storage) | Yes: accounts; license numbers and ID-card images are sensitive personal data. **Not** browser-only storage: users lose phones, and documents must survive device loss | Low tens of $/month at small scale, plus email reminders | Medium: uploads, reminders, "my state changed its CE rules" |
| 2 | **Browser-only** static page; nothing leaves the device | No accounts; pay data stays local | ~$0–10 (hosting) + payment processor fees | Low |
| 3 | Managed backend with **per-unit access control** | Multi-user; orientee performance notes are employment-sensitive. Employers may require security reviews | Low–medium | Higher: B2B, admin roles |
| 4 | None (template files) | None | ~$0; marketplace fees | Very low |
| 5 | Browser-only/local for v1; backend later for multi-device sync | Pay data is personal but single-user | ~$0–10 | Low |

**Hard rule for every concept:** no patient names, MRNs, room numbers, diagnoses or free-text fields that invite them. Concept 3 is the riskiest here. Preceptors will be tempted to write "pt in 12 with sepsis…" in notes. Add warnings and avoid free text where possible. Never put paid-access checks or secrets in client code. Payments: use a merchant-of-record service so VAT/sales tax is handled for you (pricing itself is a separate exercise).

### 4. Competition (from general knowledge, **not verified**)
| # | Competitors / substitutes | Difference (not cosmetic) |
|---|---|---|
| 1 | US state CE tracking services (e.g. CE Broker-type services in some states), staffing-agency portals, generic document wallets, spreadsheets | Multi-state, multi-agency, owned by the nurse, not the agency; packet generation per new agency. **Must verify** that no travel-nurse-specific app already does this well |
| 2 | Recruiter-provided calculators, spreadsheets, travel-nurse forums | Neutral (not agency-built), includes real expenses and overtime rules |
| 3 | Hospital LMS / HR systems, competency platforms sold to hospitals | Lightweight, unit-level, but you'd be competing with enterprise systems for a buyer who doesn't use a credit card |
| 4 | Free templates online, Etsy/TPT-style templates | Written by a working nurse, specialty-specific |
| 5 | Generic shift-tracking apps | Multi-facility pay reconciliation focus |

### 5. Ranking
| # | Demand evidence | Reach | Build effort | Margin | Retention | Risk | Unknowns |
|---|---|---|---|---|---|---|---|
| 1 | Assumed (strong pain is plausible; unverified) | Good: large, active online communities | Medium (4–8 weekends for slice) | Good | Good: ongoing renewals | Medium: sensitive documents → security work | Whether agencies already solve it well enough |
| 2 | Assumed | Good: same communities | **Low (2–3 weekends)** | High (static site) | Low–medium (per contract) | Low | Willingness to pay vs free spreadsheets |
| 4 | Assumed | Medium | **Lowest (1 weekend)** | High | Low | Low | Whether templates sell beyond a few copies |
| 5 | Assumed | Medium | Low–medium | Good | Medium | Low | Size of PRN multi-facility segment |
| 3 | Assumed | Low–medium (B2B) | Medium–high | Good if sold | High | **High**: B2B sales, patient-data leakage, employer approval | Who signs the purchase |
| 6 | Weak | — | — | — | — | — | Rejected |

### 6. Minimum vertical slice and test
**Ship order:** #2 (or #4) first as a fast, low-risk test of whether this audience pays you. Use the same audience to validate #1 before building it.

- **Slice for #1 (top concept):** one nurse can sign up, add credentials with expiry dates, upload a card photo, get an email reminder 60 days before expiry, and download one compliance PDF. One state's CE rules only, ideally your own. No agency features, no mobile app.
- **Validation test (before building #1):** a one-page description plus a pre-order or waitlist with a deposit, posted in 2–3 travel-nurse communities (follow each group's self-promotion rules). Also do 10 short conversations with travel nurses about how they track this today.
  - **Threshold (assumption, adjust it):** ≥20 pre-orders or ≥100 waitlist sign-ups plus ≥5 people who describe a real missed or near-missed renewal.
  - **Stop rule:** if after 3–4 weeks of outreach you're below a quarter of that, or people say their agency already does it, drop #1 and keep the calculator/templates.
- **Test for #2:** build the calculator, sell it for a one-time price, and count paid copies from the same posts over 4 weeks.

**Check with your employer too:** some hospital contracts restrict side businesses or using work materials. Templates (#4) must be your own work, not copies of your hospital's checklists.

**Tell me:** your country, your specialty and real weekly hours, and I'll narrow this to one concept with a build plan.

---

# global-invention-engine

**Bottom line:** The physics is manageable. The hard parts are **freezing** and **recharging**. Most vaccines must stay at 2–8 °C, and many are ruined by *freezing* more easily than by warmth. A "colder is better" ice box is a real hazard. My selected concept is a **vacuum-insulated village store cooled by a phase-change material (PCM) that melts at about 5 °C instead of 0 °C**. It is recharged by swapping cold packs on existing supply/outreach trips, so it can't freeze vaccines. The cheapest non-technical path is to use vaccines already approved for limited time outside the cold chain. **Be aware:** long-hold passive vaccine stores already exist (for example Arktek-type devices), so my concept likely **overlaps prior art**. I couldn't search, so nothing here is claimed as novel.

**What I couldn't check:** no web or literature access. Prior-art entries are from general knowledge and labelled **not searched**. Numbers are order-of-magnitude **calculations** with stated assumptions, not test results. Any real device for vaccines needs WHO PQS prequalification or national approval. That's beyond a concept.

## Invention Dossier: keep vaccines at 2–8 °C in villages without electricity

**Date:** 2026-12-24

### 1. Frame
- **Desired outcome:** vaccines stay within their required range (usually 2–8 °C, never frozen for freeze-sensitive ones) from district delivery to the point of use, for weeks between deliveries, with no grid power.
- **People affected:** health workers (carry, monitor, record), communities (missed or ineffective doses), district logistics staff.
- **Hard constraints:** ambient up to ~40+ °C in hot zones (assumed); no grid; low budget per site; repairable locally; regulators must accept it; no freezing of freeze-sensitive vaccines; temperature must be monitored and recorded.
- **Known mechanisms:** ice/ice-lined boxes, vacuum insulation, solar direct-drive refrigerators (no battery), absorption fridges on kerosene/gas, evaporative cooling, vaccine vial monitors (heat indicators), controlled-temperature-chain (CTC) approvals.
- **Unknowns:** delivery frequency, daily doses per village, ambient/humidity profile, local repair skills, budget per site, which vaccines are needed (freeze-sensitive or not).
- **First solution that came to mind (kept separate):** "a better cooler box". The outcome is *dose-effective vaccines at the point of use*, which can also be met by moving vaccines differently or using different vaccines.

### 2. Concepts
| # | Mechanism (inputs → transformation → outputs) | Technique | Path |
|---|---|---|---|
| 1 | **5 °C PCM vault:** cold PCM packs (melting point ~5 °C) → absorb heat leaking through vacuum-insulated walls while staying at their melting point → vaccine chamber held near 5 °C for weeks; packs swapped on supply trips | Function decomposition (insulate / absorb / recharge solved separately) + removing an assumption ("cold source must be ice") | Incremental–radical |
| 2 | **Solar thermal adsorption chiller:** sunlight heats a zeolite/silica-gel bed by day, driving off water; at night the dry bed re-adsorbs water vapor, evaporating water at low pressure → cold → recharges a PCM store | Cross-industry analogy (solar ice-makers, adsorption chillers) | Radical, no electricity at all |
| 3 | **Night-sky radiative panel + PCM:** a panel facing the clear night sky radiates heat to space → cools a fluid loop below ambient → tops up the PCM store | First principles (where can heat go without power?) | Radical |
| 4 | **Hub-and-spoke cold pack exchange:** a district hub with power (grid or solar) conditions packs → health workers carry fresh packs out with each delivery and bring warm ones back | Inversion (move the cold, not the fridge) | Low-resource, logistics |
| 5 | **Evaporative clay/wet-cloth cooler** | Analogy (zeer pot) | Low-resource. **Rejected:** see limits |
| 6 | **Human-powered recharge:** pedal or hand-crank drives a small mechanical compressor directly (no electricity) to recharge PCM | Constraint change | Low-resource, effortful |
| 7 | **Use CTC-approved / thermostable vaccines** where available; plan outreach sessions to fall within their approved out-of-cold-chain window | Non-technical (policy, process) | Non-technical |
| 8 | **On-demand delivery** (e.g. drone or motorbike runs from a powered hub) so villages hold little or no stock | Removing the assumption that villages must store vaccines | Radical (logistics) |

### 3. Limits and evaluation
**Calculated heat-load check (assumptions shown):** 20-litre vaccine chamber, outer surface ~0.5 m², ambient 30 °C average, inside 5 °C (ΔT = 25 K).
- Polyurethane foam, 5 cm (k ≈ 0.025 W/m·K): U ≈ 0.5 W/m²K → heat leak ≈ 0.5 × 0.5 × 25 ≈ **6 W ≈ 540 kJ/day**.
- Vacuum insulation panels (effective k ≈ 0.005, assumed incl. edges): ≈ **1.25 W ≈ 108 kJ/day**.
- PCM latent heat ≈ 150–200 kJ/kg (typical for salt-hydrate or paraffin PCMs; assumed), so **~0.5–0.7 kg/day with vacuum insulation**, or ~15–22 kg for 30 days. With foam only it would be ~3 kg/day (~80–110 kg for 30 days): impractical.
- Lid openings, warm vaccine loading and hotter climates (43 °C) add load. Real holdover will be lower. That's why the experiment is needed.

| # | Physical / cost limits OK? | Resources | Safety | Adoption | Maintenance | Keep / reject (reason) |
|---|---|---|---|---|---|---|
| 1 | Yes, with vacuum insulation (see calc) | VIPs, ~20 kg PCM, logger | 5 °C PCM can't freeze vaccines; PCM must be non-toxic, sealed | Fits existing supply trips | VIPs lose vacuum if punctured; packs wear out over cycles | **Keep (selected)** |
| 2 | Yes in principle; low efficiency (solar COP well below 1, assumed); bulky | Collector, sealed vacuum vessel, adsorbent | Sealed vacuum vessel; no toxic refrigerant with water | Harder; local repair of vacuum seals unlikely | Medium–high | Keep as second-stage research |
| 3 | Uncertain: reaching ~5 °C needs ~20 K+ below night ambient; **humid tropical skies sharply reduce radiative cooling (assumption)** | Panel, loop, PCM | Low | Weather-dependent | Low | Keep only as a supplement; test in target climate first |
| 4 | Yes | Hub power, carriers | Freeze risk if packs come out of a freezer. Use 5 °C PCM, not ice, or condition packs | Uses existing outreach | Low | **Keep (pairs with #1)** |
| 5 | **No:** evaporative cooling is limited by wet-bulb temperature, typically far above 8 °C in hot/humid areas | — | — | — | — | **Reject:** can't reach 2–8 °C reliably (fine for vegetables, not vaccines) |
| 6 | Yes, but workload is high (assumption: much more than an hour of pedaling per day) | Compressor, frame | Mechanical injury risk low | Poor: daily effort competes with other work | Medium | Reject as primary; maybe emergency backup |
| 7 | N/A (no device) | Policy, training | Only within approved product labels and national policy | Depends on which vaccines have CTC approval | None | **Keep:** cheapest wherever it applies |
| 8 | Yes | Vehicles/drones, ops funding | Airspace and transport safety | Strong where programs exist | Ongoing operating cost | Keep for dense or reachable regions; outside village-storage scope |

Also rejected and not listed above: endothermic chemical cold packs (e.g. dissolving salts). They are single-use with high cost per day of cooling, some of the chemicals have hazard and diversion concerns, and they give poor temperature control.

### 4. Prior art
| Query | Date | Sources | Closest matches | Novelty label |
|---|---|---|---|---|
| "passive vaccine storage device long holdover vacuum insulated" | not run (2026-12-24, no web access) | none; general knowledge only | Arktek-type passive vaccine stores (long holdover with vacuum insulation and ice; recalled, unverified); WHO PQS-listed passive cold boxes and vaccine carriers | **Not searched.** Strong overlap expected for #1 |
| "phase change material 5 °C vaccine" | not run | none | PCM packs above 0 °C for cold-chain shipping exist (recalled) | **Not searched** |
| "solar adsorption refrigerator zeolite vaccine" | not run | none | Solar adsorption ice-makers and research prototypes (recalled) | **Not searched** |
| "radiative sky cooling sub-ambient tropics" | not run | none | Academic radiative-cooling literature (recalled) | **Not searched** |

Also search with synonyms: "passive cooling device", "long-term passive storage", "freeze-free", "solar direct drive". No patentability or freedom-to-operate claim is made. For those, use a patent search and a qualified attorney.

### 5. Selected concept: 5 °C PCM vault + pack exchange (#1 + #4)
- **Mechanism detail:** an inner vaccine chamber (~10–20 L) is surrounded by sealed PCM cartridges with a ~5 °C melting point, inside vacuum-insulation panels in a rugged outer shell. The lid opens through a small top port to limit heat entry. A non-electric dial thermometer, plus a battery data logger for the trial, record temperature. Cartridges are conditioned at a powered district hub and swapped on scheduled supply runs.
- **Difference from ice-based passive stores** (if it holds up after a proper search): the cold source can't drop below ~5 °C, so no freeze-protection layer or ice conditioning is needed. That is plausibly an established idea too, so treat it as a design choice, not an invention claim.
- **Failure modes:** PCM melting point drifts or separates over cycles (salt hydrates can do this); vacuum panel puncture; lid left open; supply trip missed; PCM too warm on arrival if packs aren't conditioned; the 5 °C plateau isn't uniform, so corners drift above 8 °C.
- **Measurable benefit:** days of 2–8 °C holdover at 43 °C ambient with no power, and zero freezing events.
- **Weakest assumption:** that a 5 °C PCM keeps the **whole chamber within 2–8 °C for ≥30 days in a hot climate, over repeated swap cycles**. Two parts could fail: the PCM's stability over cycles and the thermal uniformity inside the chamber.
- **Experiment (cheap, falsifiable):**
  1. Bench prototype: off-the-shelf VIPs, commercial 5 °C PCM packs, a 15 L chamber, 6–9 temperature loggers (corners, center, near lid), filled with water-filled vials as a vaccine stand-in.
  2. Run in a climate chamber or insulated hot room at 43 °C constant, then a 32/43 °C day–night cycle, with one 30-second lid opening per day.
  3. Separately cycle a PCM sample through 50 melt/freeze cycles and re-measure its melting point and latent heat.
- **Success threshold:** all loggers between 2 and 8 °C for ≥30 days at 43 °C; no reading below 2 °C at any time; PCM melting point shifts by <1 K after 50 cycles.
- **Failure threshold:** holdover <14 days, *or* any logger <0 °C, *or* PCM degrades noticeably within 50 cycles.
- **Decision after each result:** pass → field pilot in 3–5 villages with loggers alongside existing cold boxes, then talk to the national immunization program about the prequalification route. Between 14 and 30 days → redesign (thicker VIP, more PCM, better port) or shorten swap intervals to match actual supply frequency. Fail on freezing or PCM stability → drop the 5 °C PCM and evaluate ice-based designs with freeze protection, which are established, plus non-technical path #7.

**Next actions:** tell me the region (climate), delivery frequency and the vaccines involved. Those set the holdover target and whether path #7 or #8 makes the device unnecessary.
