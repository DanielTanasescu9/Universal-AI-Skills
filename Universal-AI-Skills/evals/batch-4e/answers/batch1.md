# first-principles-architect

**Bottom line:** Don't fight on price. At €3 the competitor is €0.20 *below your full cost* per loaf, so matching them means losing money on every loaf. First find out whether "similar bread at €3" is really the same product at the same weight. Then do two things: cut the part of your €3.20 that is overhead spread across too few loaves, and give people a reason to pay €4 that a €3 loaf can't match. The cheapest first step is a one-week cost breakdown plus a check on the competitor's loaf weight. You can do both this week for free.

I had no web access and only the three numbers you gave me. Everything else below is marked as **assumed** or **hypothesis**.

# First-Principles Analysis: competing with a €3 loaf

**Date:** 2026-12-24

## 1. Outcome (no solution words)
Make a sustainable profit from bread: enough customers paying more per loaf than it costs to make and sell it.

(Note that the outcome is not "sell at €3" or "beat the competitor". Those are solutions.)

## 2. Assumption map
| Given | Kind | Why |
|---|---|---|
| Cost €3.20 per loaf | Resource limit, not a hard constraint | **Observed** (your number). Part of it is ingredients, which is close to fixed. Most of it is probably labour, rent, energy and equipment spread over today's volume, which changes with volume and process. **Assumed**: you'd need to split it to know. |
| Price €4, so margin €0.80 per loaf (20% of price) | Convention / choice | **Calculated**: 4.00 − 3.20 = 0.80. You set it and can change it. |
| Competitor sells at €3 | Observed (by you) | Unverified: same weight? same flour and fermentation? A supermarket loss leader? Industrial bake-off? |
| "Similar" bread | Assumption | Customers judge similarity by taste, freshness, size and story, not by the name "sourdough". Per-kg price is the honest comparison. |
| You must win on the same loaf | Convention | Nothing forces a bakery to compete on one product at one price. |
| Price must cover full cost | Hard constraint (money) | Every loaf sold below €3.20 loses cash. The only exception is a deliberate loss leader that brings in profitable sales. |
| Food safety and labelling rules | Hard constraint (law) | Not negotiable. Shortcuts here are rejected, not "optimised". |

## 3. Mechanisms and floor
| Mechanism | Inputs → outputs | Cost |
|---|---|---|
| Ingredients | flour, water, salt, yeast or starter → dough | €/loaf. **Assumed** to be a small share of €3.20, maybe €0.40–0.90 for a standard loaf. Check against your invoices. |
| Labour | baker hours → shaped, baked loaves | €/hour ÷ loaves per hour. Falls sharply as batch size grows. |
| Oven and energy | kWh per bake → batch | Nearly the same cost for a half-full or a full oven. |
| Rent, equipment, overheads | fixed €/month → spread over loaves sold | Falls with volume. |
| Waste | unsold loaves → lost cost | Every unsold loaf adds its cost to the ones you do sell. |
| Selling | shop hours, packaging, card fees | €/loaf |

**Theoretical floor** (only hard constraints): ingredients + minimum energy + minimum labour at a full oven, with zero waste. Without your breakdown I can't put a number on it. **Hypothesis**: it is well under €3. That would explain how a larger or industrial baker charges €3 and still makes money.
**Current:** €3.20. **Gap:** unknown until it's split. That split is the single most useful number you can get.

Sanity checks: at 10× volume, fixed costs per loaf fall by about 90% but ingredients don't change. At zero waste, cost per loaf falls by your current waste % (for example 15% waste on €3.20 is about €0.48 per sold loaf). **Calculated** from an **assumed** rate, so check your actual waste.

## 4. Rebuilt approaches
| Approach | Convention changed | Sanity checks |
|---|---|---|
| **A. Lower the cost per loaf** through fuller ovens, fewer varieties, bake-to-order or pre-order to cut waste, and selling day-old bread at a discount instead of binning it | "Bake a full range every day and hope it sells" | Helps only if fixed costs and waste are a large share of €3.20. If ingredients are €2.50, this approach is dead. |
| **B. Make the €4 loaf clearly different** with long fermentation, local or organic flour, baked-this-morning timing, a visible baker and a story. Show price per kg if your loaf is bigger | "Similar bread competes on price" | Works only if customers can taste or see the difference. Test it, don't assume it. |
| **C. Change what you sell, not just the price** with a bread subscription or pre-paid weekly loaf (known volume, near-zero waste), bread plus coffee or butter bundles, or wholesale to cafés and restaurants at a lower margin but full ovens | "Bakeries sell single loaves over the counter" | Subscription: if 50 people pay for 2 loaves a week, that's 100 loaves of guaranteed demand. **Calculated** from an **assumed** 50 subscribers. |
| **D. Offer a smaller or simpler loaf at €3** next to your €4 loaf, only if its own cost is under €3 | "One size, one price" | Must pass the cost check on its own, or it just loses money faster. |

## 5. Comparison with conventional baseline
| Option | Cost | Risk | Time | Reversible | Reason behind the convention |
|---|---|---|---|---|---|
| **Baseline: match €3** | Lose €0.20 on every loaf (**calculated**) | High: cash drain, and the competitor may have deeper pockets | Immediate | Hard: customers resist price rises back up | Price matching exists because, for identical goods, buyers do pick the cheapest. That only holds if the bread really is identical. |
| A. Cost down | Low | Low–medium (sell-outs, less choice) | Weeks | Yes | Full ranges exist to avoid disappointing customers, so keep the bestsellers |
| B. Differentiate | Low (signage, sampling) | Medium (difference not valued) | Weeks | Yes | — |
| C. Subscription / wholesale | Low to set up | Medium (admin, wholesale margins) | 1–2 months | Yes | Counter sales stay flexible, so keep both |
| D. Second product at €3 | Low | Medium (cannibalises €4 sales) | Weeks | Yes | — |

These options aren't exclusive. A + B is the likely core, with C as the volume stabiliser.

## 6. Falsification test
- **Assumption that would kill A:** "Most of €3.20 is fixed cost and waste." **Cheapest test:** take one week of invoices, hours and waste counts and split the €3.20 into ingredients, labour, energy, overhead and waste. **Stop signal:** ingredients and other per-loaf variable costs are over about €2.50. Then cost-cutting can't close the gap, so put the effort into B and C.
- **Assumption that would kill B:** "Customers can tell the difference and value it." **Cheapest test:** buy the competitor's loaf. Compare weight (price per kg) and run a blind tasting with 10–20 regulars. **Stop signal:** they can't tell or don't care. Then don't build a premium story on it.
- **Competitor check:** is €3 their normal price or a promotion? Watch it for 2–3 weeks before reacting.

**Next action:** the cost split. Every other choice depends on it.

---

# systems-thinking-architect

**Bottom line:** This is normal and predictable, not a sign that your hiring is broken. Every new hire takes time from your experienced people (training, questions, reviews, more coordination) for months before they add net capacity. If you hire in batches, you pay that cost all at once. The levers that work are: hire in smaller, staggered waves; make knowledge self-serve so onboarding doesn't run through a few people's heads; protect your experienced people's time explicitly; and keep teams small enough that coordination doesn't explode. Measure ramp time and senior "interrupt load" so you can see it happening instead of feeling it.

I don't have your data (hiring dates, team structure, delivery metrics), so the causal links below are marked **assumed** where they are general patterns and not things I observed in your company. The first thing to do is check them against your own numbers.

# Systems Map: team capacity during hiring

**Boundary:** your 20-person company, mainly the people who build and deliver, plus hiring and onboarding. Customers and the market are outside. · **Horizon:** 0–12 months after a hiring wave · **Behavior over time to explain:** output per week dips for a few months after each hiring wave, then recovers, instead of rising right away.

## 1. Stocks and flows
| Stock | Inflows | Outflows |
|---|---|---|
| New (not yet productive) staff | hiring | ramp-up to productive (months), leaving early |
| Productive staff | ramp-up of new staff | attrition, burnout |
| Senior capacity available for core work | — | time spent onboarding, answering questions, reviews, interviewing |
| Shared knowledge (documented, findable) | writing docs and runbooks, recorded decisions | becoming outdated |
| Tacit knowledge (in people's heads) | experience | people leaving |
| Coordination overhead | more people, more teams and dependencies | clearer ownership, smaller teams |

## 2. Causal links
| From | To | Direction | Delay | Evidence |
|---|---|---|---|---|
| Hiring wave | New staff | + | immediate | definition |
| New staff | Senior time spent on onboarding, questions and reviews | + | immediate | assumed (common pattern). Check your seniors' calendars and PR review load. |
| Senior onboarding time | Senior core output | − | immediate | assumed |
| New staff | Productive staff | + | **3–6 months** (assumed, varies by role and onboarding quality) | assumed. Measure your own ramp time. |
| Headcount | Communication paths and coordination overhead | + | weeks | calculated: paths = n(n−1)/2, so 20 people have 190 and 30 have 435. Not everyone talks to everyone, so this is an upper bound. |
| Coordination overhead | Output per person | − | weeks | assumed |
| Interviewing load | Senior core output | − | during hiring | assumed |
| Shared knowledge | Senior onboarding time per hire | − | — | assumed |
| Slowdown and pressure | Pressure to hire more | + | 1–2 quarters | hypothesis. Check whether slowdowns triggered the next hiring round. |
| Sustained senior overload | Senior burnout and attrition | + | 6–12 months | assumed |
| Senior attrition | Tacit knowledge | − | immediate | definition |

## 3. Loops
| Loop | Type | Links | Pattern |
|---|---|---|---|
| **R1 Onboarding drag** | Reinforcing in the short term | more hires → more senior time spent teaching → less output → more pressure → more hiring | **Fixes that backfire** (hiring to fix slowness creates more slowness for a while). Close to **Brooks's law** ("adding people to a late project makes it later"). |
| **B1 Ramp-up** | Balancing | new staff ramp up → productive staff grows → capacity grows | Works, but only after the delay. That delay is why it feels like hiring "doesn't work". |
| **B2 Coordination ceiling** | Balancing | more people → more coordination → lower output per person | **Limits to growth**. At about 20 people, one team with everyone in every conversation starts to hit it. |
| **R2 Senior burnout** | Reinforcing (vicious) | seniors overloaded → burnout or leaving → less tacit knowledge → harder onboarding → more overload | Risk if waves come back-to-back |
| **Shifting the burden** | — | seniors answer the same questions in person (symptom fix) instead of writing it down once (real fix) → nothing gets written → the next wave costs just as much | Shifting the burden |

**Key delay:** 3–6 month ramp (**assumed**). Hiring the next wave before the last one has ramped stacks the dips.

## 4. Interventions
| Intervention | Leverage level | Short-term effect | Long-term effect | Who reacts, how |
|---|---|---|---|---|
| **Stagger hiring**: 1–2 people per team at a time, and wait until the last hire is productive before the next | Buffers / delays | Slower headcount growth | Smaller dips, faster total ramp | Leadership or investors may push for faster hiring, so show them the ramp data |
| **Write knowledge down once**: onboarding checklist, setup that works on day 1, architecture and decision docs, "first-week task" list | Information flows | Costs senior time up front | Cuts onboarding cost for every future hire (breaks the shifting-the-burden pattern) | Seniors may resist writing docs, so make it part of done |
| **Named onboarding buddy with protected time** (for example 20% for 6 weeks, planned into capacity) | Rules | Visible, planned dip instead of a hidden one | Predictable ramp | Buddies need their load reduced elsewhere |
| **Split into small teams with clear ownership** (for example 3–4 teams of 4–6 with clear boundaries) | Rules / structure | Some reorganisation churn | Caps coordination overhead (B2) | Some people lose visibility into everything, so set up a light sync |
| **Plan for the dip**: expect lower output for N months after hiring and don't add deadlines on top | Goals / information | Lower short-term commitments | Stops pressure-driven hiring (R1) and burnout (R2) | Customers or investors need expectations set |
| **Hire for the bottleneck, not headcount**: check whether the constraint is people, decisions, or one key person | Goals | Fewer hires | Capacity where it actually helps | — |
| Push harder, more overtime | Parameters | Short boost | Feeds R2 | **Not recommended** |

## 5. Indicators and limits
| Leading indicator | Expected movement | Review date |
|---|---|---|
| Time to first meaningful contribution per new hire (for example first shipped change or task) | Shorter with each wave | after each hire |
| Senior hours per week on onboarding, questions and interviews | Visible spike, then down within about 6 weeks | weekly during a wave |
| Team throughput (for example items shipped per week, cycle time) | Shallower dip, faster recovery | monthly |
| Repeat questions (same question asked twice) | Falling as docs improve | monthly |
| Senior satisfaction and attrition signals | Stable | quarterly |

**Model assumptions:** the ramp time, the onboarding cost per hire and the coordination effect are general patterns, **not measured** in your company. Before acting, look up your last 2–3 hiring waves: dates, number of hires, and throughput or cycle time before and after. Check whether the dip matches the ramp story or something else (a reorg, a big release, tech debt). **Simulation needed?** Only if you plan a large hiring wave (for example +10). Then a simple spreadsheet (new staff → productive after N months, minus X% of senior capacity per new hire) will show how big a wave you can absorb. For 2–5 hires, the indicators above are enough.

---

# complexity-management-architect

**Bottom line:** Go from 7 tools to 3: **Slack** (talk), **one work tracker** (Jira *or* Asana, not both, and drop Trello), and **one docs home** (Notion *or* Confluence + Google Docs, not all three). Most of your problem is accidental complexity (three tools doing the "task" job and three doing the "docs" job), not essential. Do it in small steps: freeze new content in the tools you're leaving, migrate what's still live, archive the rest read-only, and measure "time to find X" before and after. I can't choose between Jira and Asana, or Notion and Confluence, without two facts from you, listed below. I also haven't seen your actual setup, so the map below is **assumed** from typical use.

# Simplification Plan: team tool stack (15 people)

**Date:** 2026-12-24

## 1. Map
| Component | Typical purpose (assumed) | Interfaces | State owned | Owner | Burden |
|---|---|---|---|---|---|
| Jira | tasks / bugs / sprints | Slack, Confluence | tickets, history | unknown | seats, admin, config |
| Trello | lightweight boards | — | cards | unknown | seats |
| Asana | tasks / projects | Slack | tasks | unknown | seats, admin |
| Notion | docs / wiki / sometimes tasks | Slack | pages, databases | unknown | seats |
| Confluence | docs / wiki | Jira | pages | unknown | seats |
| Google Docs | docs, shared files, external sharing | Drive | files | unknown | Workspace licences |
| Slack | chat | all | messages, decisions buried in threads | unknown | seats |

**Typical change surface (assumed):** "Where is the spec for X?" means checking up to 3 docs tools and 3 trackers, which is 6+ places to search. Whether all 15 people use all 7 tools is **unknown**. Please fill in the Owner column and actual use. A tool nobody owns is a red flag.

## 2. Complexity sources
| Source | Essential or accidental | Evidence |
|---|---|---|
| Three task trackers (Jira, Trello, Asana) | **Accidental** | Same job, three places. Work and status get split. |
| Three docs tools (Notion, Confluence, Google Docs) | **Mostly accidental** | Same job. Exception: Google Docs may be essential for sharing with clients or real-time co-editing. |
| Decisions living only in Slack threads | Accidental | Chat isn't a record |
| Different teams preferring different tools | Accidental (preference) | Negotiable |
| Access control, client data, retention or legal records | **Essential**: keep | Permissions and any legally required records must survive the migration |
| Integrations with code repos (for example Jira ↔ GitHub/Bitbucket) | Possibly essential | Check before removing Jira |

## 3. Options
| Option | Removes / merges / contains | Risk | Effort |
|---|---|---|---|
| **A. Atlassian stack**: Slack + Jira + Confluence (Google Docs only for external sharing) | Removes Trello, Asana, Notion | Jira feels heavy to non-engineers | Medium |
| **B. Lighter stack**: Slack + Asana + Notion (Google Docs only for external sharing) | Removes Jira, Trello, Confluence | Engineering may lose dev integrations and sprint features | Medium |
| **C. Minimal**: Slack + Notion (docs *and* tasks) | Removes Jira, Trello, Asana, Confluence | Notion as a tracker is weaker for heavy engineering workflows | Medium–high |

**How to choose:**
1. Is most of the team software engineers using sprints and repo integration? Then **A**. Mixed or non-technical team? Then **B** (or **C** if your task tracking is simple).
2. Where does most of your *existing, still-used* content already live? Fewer migrations wins a close call.

I couldn't check current pricing or seat counts (no web access), so add licence cost from your invoices. Whatever you choose, don't buy a new "hub" or integration tool to connect the 7 tools. That adds an eighth.

## 4. Equivalence
- **Definition of equivalent:** every *active* project, task and document is reachable in the new home. Permissions are at least as strict as today, especially for private, HR, finance and client areas. Required integrations (repo links, notifications) still work. External shared links that clients use still work or have been replaced.
- **Guarantees list (check before cutting over each tool):** inventory of active boards and spaces with an owner each; permissions mapping; export of archived content kept read-only; list of integrations and automations; list of external shared links.

## 5. Steps
| # | Change | Verification | Rollback |
|---|---|---|---|
| 1 | Decide the 3 tools and write a one-page **"what goes where"** rule (chat → Slack, work → tracker, docs → wiki, client-facing files → Google Docs). Name an owner per tool. | Everyone has seen it. Owners named. | Nothing to roll back |
| 2 | Baseline metrics (section 6), including a quick survey: "how long to find the latest spec?" | Numbers recorded | — |
| 3 | **Freeze** the leaving tools: no new boards or pages. | Check new-item counts after 1 week | Unfreeze |
| 4 | Migrate *active* work only, one tool at a time (smallest first, for example Trello). Leave links behind ("moved to …"). | Owners confirm their items are there and permissions are right | Old tool still read-write until confirmed |
| 5 | Archive the leaving tool read-only and keep exports. Cancel the subscription only after about 30 days with no lookups. | No "where did X go" tickets for 2 weeks | Re-enable access |
| 6 | Repeat for the next tool. | Same | Same |

Cancelling subscriptions and deleting data are irreversible and cost-affecting. Do that last, with exports kept, and with a named person's sign-off.

## 6. Before / after
| Metric | Before | Target | After |
|---|---|---|---|
| Number of tools | 7 | 3 (+ Google Docs for external sharing, if needed) | — |
| Places to search for a doc / task | up to 6 (assumed) | 1 each | — |
| Monthly licence cost | from your invoices | lower | — |
| Survey: time to find the latest spec or task status | measure | down | — |
| "Where is X?" questions in Slack per week | count for 2 weeks | down | — |

**Not checked:** your actual usage, owners, integrations, licence costs and any client or legal requirements. All of the above is a plan, not a verified result.

---

# decision-intelligence-architect

**Bottom line:** Stay on Firebase for now, unless one of three specific problems is hurting you: (1) your Firebase bill is growing faster than revenue, (2) your data is really relational and Firestore queries are fighting you, or (3) you need SQL or reporting you can't get. With 300 users, no budget and only you, a migration is a one-way door. It costs weeks of solo time, means moving users and auth, and risks downtime and data loss, while doing nothing for your users. Take the cheap step first: write down your actual pain in one sentence and check your last 3 months of Firebase bills. If neither shows a real problem, stay. If one does, build *new* features on Supabase in a small trial before deciding anything bigger.

I couldn't look up current Firebase or Supabase pricing, limits or migration tooling (no web access), and I haven't seen your app or bill. Values below are marked **E** (estimate) or **M** (measured). The measured ones have to come from you.

# Decision: keep the SaaS backend on Firebase or migrate to Supabase

**Owner:** you · **Deadline:** none stated. Without a forcing event, there's no cost to deciding later, which favours waiting for evidence.

## 1. Options
| Option | Description |
|---|---|
| **Status quo** | Stay on Firebase, fix specific pain points inside it |
| Full migration | Move database, auth, storage and functions to Supabase |
| Partial / strangler | Keep Firebase Auth and existing data. Put new or relational features on Supabase (Postgres) and move parts gradually only if they prove better. |
| Stay but de-risk | Stay on Firebase and isolate data access behind your own functions so a later move is cheaper |

## 2. Hard constraints
| Constraint | Options removed (why) |
|---|---|
| No budget for migration help | None removed, but every option must be doable by you alone. A full migration is feasible only as solo work. |
| Solo developer | Any option that needs downtime coordination or parallel teams is out. Full migration stays in only if it can be done in stages with a rollback. |
| Must not lose user data or lock 300 users out | Any big-bang cut-over without a tested export, import and auth migration is **out**. Full migration must be staged. |

## 3. Criteria and scoring
Weights are **assumed**. Change them if your priorities differ. Scores 1–5, 5 = best.

| Criterion | Weight (source) | Status quo | Full migration | Partial | Stay + de-risk |
|---|---|---|---|---|---|
| Your time cost (lower = better) | 30% (assumed: solo founder, time is the scarcest thing) | 5 (E) | 1 (E: weeks) | 3 (E) | 4 (E) |
| Risk to existing users (data, auth, downtime) | 25% (assumed) | 5 (E) | 2 (E) | 4 (E) | 5 (E) |
| Fit with your data model and queries | 20% (assumed) | **? (M needed)** | 4 (E, if relational) | 4 (E) | ? |
| Running cost at your scale and growth | 15% (assumed) | **? (M: your bill)** | ? (E: no current pricing checked) | ? | ? |
| Future flexibility / lock-in | 10% (assumed) | 2 (E) | 4 (E: Postgres is portable) | 3 (E) | 3 (E) |

**Dominance:** "Stay + de-risk" is at least as good as the status quo on most criteria and better on lock-in, so it's a cheap upgrade to doing nothing. No option dominates on every criterion, because the "?" cells decide it.

I'm not giving totals. Two of the five criteria are unknown, so a weighted total would be made-up precision.

## 4. Robustness checks
- **Sensitivity / flip point:** the winner flips to migration (staged) if **data-model fit** or **cost** turns out clearly bad on Firebase. For example: you're writing workarounds for joins or reporting every week, or the bill is a meaningful share of revenue and growing faster than users. If both look fine, staying wins on time and risk by a wide margin.
- **Reversibility:** staying is a two-way door, because you can still migrate later. A full migration is close to a one-way door: auth migration (password hashes, sessions, OAuth providers) and data transformation from documents to tables are the hardest parts to undo. Partial is a two-way door if it's kept small.
- **Regret by scenario:**
  - *Firebase is fine and growth is modest*: migrating = high regret (weeks lost). Staying = none.
  - *Costs or query pain grow sharply*: staying = moderate regret, but you can migrate then, with better data. Migrating early = low regret.
  - *You get no time for features while migrating, and a competitor ships*: migrating = high regret.
  - Smallest worst-case regret: **stay (+ de-risk)**.
- **Information worth getting first (cheap, fast):** (1) last 3 months of the Firebase bill and the trend; (2) a list of concrete problems Firestore causes you, if any; (3) whether you use Firebase-specific services (FCM push, Analytics, Remote Config, Cloud Functions triggers) that would need replacing. That's about one evening of work, compared with weeks for a wrong migration.

## 5. Recommendation
- **Choice:** stay on Firebase and de-risk by keeping data access in one layer of your code. Main reason: for a solo founder with 300 users and no budget, your time spent on product beats a backend swap that users won't notice.
- **What would reverse it:** the Firebase bill growing faster than revenue for 2–3 months in a row; recurring query or reporting problems that a relational database would solve; or a feature you need that Firebase can't reasonably support.
- **First reversible step:** if one of those triggers fires, don't migrate everything. Build one new, self-contained feature (or a reporting copy of your data) on Supabase. See how it goes for a few weeks, including your own time, cost and auth integration. Then decide about the rest, and plan the auth migration separately with a tested rollback.
- **Not checked:** current pricing and free-tier limits for both platforms, migration tooling, and your actual bill and data model. Verify those before committing.
