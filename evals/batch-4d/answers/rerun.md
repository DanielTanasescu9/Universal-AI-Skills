# product-intelligence-architect

**Short answer:** Don't pick between recurring tasks and Gantt charts yet. Two things come first. Check whether either capability already exists in a hidden or partial form. Then find out which user segment is asking and whether that segment converts or churns. Requests tell you what people ask for. They don't tell you what stops people from paying. Your 12% conversion number is the place to look first.

Below is the assessment I can make from what you gave me. I couldn't see the product, analytics or tickets, so every capability status is **unverified** until you check it.

# Product Assessment: Project-management SaaS

**Date:** 2026-12-24 · **Version assessed:** not seen (assessment based on the numbers you gave me only)

## Baseline
- **Observed (from you):** about 2,000 sign-ups a month; 12% become paying; recurring tasks and Gantt charts are the features users request most.
- **Calculated:** 2,000 × 12% = about **240 new paying customers a month**, and about **1,760 sign-ups a month who don't pay**.
- **Unknown:** what "requests" means (tickets, votes, sales calls, churn reasons?), who is asking (free or paid, team size), time to first value, retention, and churn reasons.

**Questions that would change the answer:**
1. Do the requests come from paying customers, trial users or churned users? How many distinct accounts asked?
2. Is there any way today to repeat a task (duplicate, templates, automation) or to see work on a timeline (a calendar view, a due-date view, a timeline view)?
3. Where do the 88% stop: before creating a project, before inviting a teammate, or at the paywall?

## 1. Users and jobs (assumed, so validate them against tickets and interviews)
| User type | Job | Activation event (definition, group, window) | Repeat-value event |
|---|---|---|---|
| Small-team lead (2–10 people) | "Get my team's work out of my head and see who is doing what" | First project with at least 5 tasks **and** at least 1 invited teammate who completes a task, among new workspaces, within 7 days of sign-up | A task completed by someone other than the creator in each of weeks 2–4 |
| Operations / admin role | "Make sure routine work (weekly reports, monthly invoicing, checks) never gets forgotten" | First repeating piece of work set up (by any method) and completed once, within 14 days | The repeated task is completed on schedule for 3 cycles |
| Project / delivery manager | "Plan a project with dependencies and show stakeholders when it will finish" | First project with dates on at least 70% of tasks, viewed in a timeline-style view or exported, within 14 days | The plan is updated (dates moved) and viewed again in weeks 2–4 |

These are hypotheses. The mapping of the two requests to jobs is deliberate. Recurring tasks belong to the "routine work" job. Gantt charts belong to the "plan and communicate a schedule" job. They are different users with different jobs, not one roadmap choice.

## 2. Capability matrix
| Job | Capability | Status | Evidence (where to check) |
|---|---|---|---|
| Routine work | Recurring tasks | **Unverified.** Check the three questions in order: (1) Is there anything like it, such as duplicating a task, a template, an automation or an API? (2) Can users find it? (3) Does it work for their case (daily, weekly, monthly, "every 2nd Tuesday", repeat after completion)? | The product itself; tickets that mention "repeat", "recurring", "every week", "template"; search for workarounds in support threads |
| Plan a schedule | Gantt / timeline | **Unverified.** Same three questions: is there any calendar view, timeline, due-date sort or board-by-date? Can users find it? Does it show dependencies and the critical path, which is often what "Gantt" really means? | The product itself; tickets that mention "Gantt", "timeline", "dependencies", "roadmap"; sales-call notes from lost deals |
| Team coordination | Invite teammates / assign | Unverified | Funnel: % of new workspaces that invite at least 1 person |
| All | Paywall / upgrade | Unverified | Funnel: where the 88% drop |

**Why this matters:** if a task-duplicate or template feature already exists, "recurring tasks" may be partly a **hidden** problem. In that case a "Repeat" option on the task's own screen costs days, not weeks. If a calendar view exists, some "Gantt" requests may really be "show me dates visually", which is also hidden. Building a full Gantt engine when users wanted a date view is the expensive mistake to avoid.

## 3. Metrics by segment (fill these in; don't decide without them)
| Segment | Activation rate | Time to value (median / p90) | 30-day retention | Support tickets per active user |
|---|---|---|---|---|
| Requesters of recurring tasks (accounts) | ? | ? | ? | ? |
| Requesters of Gantt (accounts) | ? | ? | ? | ? |
| Non-requesters | ? | ? | ? | ? |
| Solo vs team workspaces | ? | ? | ? | ? |

Each row needs a denominator: the number of accounts in the segment and the sign-up cohort month. The key comparison is this: **do requesters convert and retain worse than non-requesters?** If Gantt requesters are mostly free users who never invite a team, building Gantt won't move your 12%.

## 4. Backlog (impact × confidence ÷ effort; all scores are assumptions)
| Item | Fixes job | Type | Impact | Confidence | Effort | Assumptions |
|---|---|---|---|---|---|---|
| 1. Instrument the activation funnel and tag request tickets by account, plan and segment | All | measurement | High (it unlocks every other decision) | High | S (days) | You have event tracking or can add it |
| 2. If duplicate or template exists: add a "Repeat this task" option in the task detail, built on top of it | Routine work | discoverability / default | Med–High | Low (unverified) | S | Something repeat-like already exists |
| 3. Recurring tasks MVP: daily, weekly, monthly and "after completion", creating the next instance when the current one is done | Routine work | new feature | Med–High | Medium (strong request signal, but revenue impact is a hypothesis) | M | Most requests are simple patterns, not complex rules. Check this in tickets |
| 4. Timeline view (read-only bars by start and due date, no dependencies) | Plan a schedule | new feature (smallest version) | Medium | Low | M | Most "Gantt" requests want a visual schedule, not dependency management |
| 5. Full Gantt (dependencies, drag to reschedule, critical path, baseline) | Plan a schedule | new feature | Possibly high for a PM/agency segment | Low | L | A paying segment needs it. Check lost-deal notes |
| 6. Fix the biggest funnel drop for the 88% (for example an invite-teammate prompt or a sample project clearly marked as sample) | Team coordination | guided setup | Potentially highest | Low until the funnel is measured | S–M | The drop is before value, not at the paywall |

**My recommended order:** 1 → (2 or 3) → 4 → decide on 5 only from data.
- Recurring tasks ranks above Gantt **on the information we have**. It's a smaller build, it serves a job that drives **repeat use**, and it tends to be expected in this category. That last point is an assumption.
- A Gantt chart is big. It can also be an enterprise or agency requirement that wins deals, so don't dismiss it. Test the cheap timeline view first.

**Scenarios:**
- *Favorable:* requesters are paying team accounts. Recurring tasks raise weekly active use and reduce churn, and the timeline view satisfies most Gantt askers.
- *Baseline:* the features satisfy existing customers but conversion stays near 12%, because the real drop is earlier in onboarding.
- *Adverse:* you spend a quarter building full Gantt for a vocal free-tier minority. Conversion doesn't move and the product gets harder for small teams.
- *Second-order effect:* recurring tasks can flood task lists and notifications, so you need sensible defaults. Gantt raises the bar for date accuracy and adds a feature everyone has to maintain.
- *Reversible validation:* ship recurring tasks and the timeline view behind a feature flag to a share of accounts and compare cohorts.

## 5. Acceptance and measurement
| Item | Acceptance criteria | Metric | Guardrail |
|---|---|---|---|
| 1. Funnel instrumentation | Activation event fires per the definitions in section 1. Every request ticket is tagged with account ID, plan and segment. A dashboard shows conversion by segment for each monthly cohort | Data completeness: at least 95% of new workspaces have events; 100% of new request tickets are tagged | No PII is added to analytics events |
| 2. "Repeat this task" | Users can set a repeat from the task detail in 3 clicks or fewer. The next instance appears on schedule. Existing duplicate behavior is unchanged | % of active workspaces using repeat within 30 days; recurring-request tickets per 1,000 active users | No increase in duplicate-task tickets or in unwanted-notification complaints |
| 3. Recurring tasks MVP | Daily, weekly, monthly and after-completion patterns work across time zones and DST. Editing "this one" vs "all future" works. Deleting stops future instances | Feature-flag cohort vs control: share of workspaces active in week 4; paid conversion of new workspaces at 30 days | Task-list load time does not regress by more than 10%; notification opt-out rate does not rise |
| 4. Timeline view | Tasks with dates render as bars. Missing dates are shown clearly. Works on projects with 500 or more tasks | % of Gantt-requesting accounts that use the timeline 2 or more times in 30 days; fewer new Gantt requests from those accounts | No performance regression on large projects |
| 5. Full Gantt (only if data supports it) | Dependencies (finish-to-start at minimum), drag to reschedule with dependents moving too, and an undo function. Use exportable formats only if the requests ask for them | Win rate on deals where Gantt was raised; retention of the PM/agency segment | Onboarding activation for small teams does not drop, because the feature stays out of their way by default |

**Next actions this week:** pull and tag the last 90 days of feature-request tickets by account and plan. Check the product for repeat or template features and for timeline or calendar features. Measure where the 1,760 non-converting sign-ups a month stop.

---

# global-invention-engine

**Bottom line:** The best near-term concept is a **sealed, highly insulated vaccine carrier whose cold store is a phase-change material that melts at about +5 °C instead of water ice**. You recharge it at a powered district hub and it holds 2–8 °C for days in the village. This doesn't need new physics. It's a new combination of known parts, and parts of it already exist in established products, so don't treat it as "new" without a prior-art search. The weakest assumption is how long it holds temperature in real village use. A climate-chamber test can check that within weeks.

I had no web access for this, so the **prior-art search was not run**. The related products and approaches named below come from general knowledge and need checking.

# Invention Dossier: Keep vaccines at 2–8 °C in villages without electricity

**Date:** 2026-12-24

## 1. Frame
- **Desired outcome:** vaccines stay within their labelled range (usually +2 to +8 °C) from the last powered point to the point of use. That covers storage for days to weeks between deliveries, with **no freezing** and **no overheating**.
- **People affected:** health workers and community health volunteers (who carry it, record readings and maintain it), patients (especially children in routine immunization), and district logistics staff.
- **Hard constraints:**
  - No grid power or generator in the village. Whether small solar is allowed is unclear; see the unknowns.
  - Ambient temperatures can reach about 43 °C (hot zones) or fall below 0 °C (high altitude or cold nights).
  - Freezing destroys several vaccines, such as aluminium-adjuvanted ones (assumed from general knowledge, to be verified), so the design must not freeze the vaccines.
  - Low cost and repairable locally; carried on foot, motorbike or boat.
  - Health-authority rules on vaccine storage equipment (in many countries a WHO prequalification-type standard applies; verify this).
- **Known mechanisms:** insulation (vacuum panels, foam), latent heat storage (ice, PCMs), evaporative cooling, absorption and adsorption refrigeration driven by heat, radiative sky cooling, and logistics such as delivery timing.
- **Unknowns:** typical delivery interval and distance; daily volume of vaccines; ambient profile; how often the box is opened; whether a small solar panel counts as "without electricity"; whether a powered hub exists within reach.
- **First solution that came to mind (kept separate):** "a better cool box with more ice." The ice part is risky because water ice at 0 °C can freeze vaccines unless it's conditioned first.

## 2. Concepts
| # | Mechanism (inputs → transformation → outputs) | Technique | Path |
|---|---|---|---|
| C1 | **+5 °C PCM carrier.** PCM packs are frozen or charged at the hub fridge → super-insulated (vacuum-panel) chamber → the PCM absorbs heat leak while melting at about +5 °C → vaccine chamber stays near +5 °C until the PCM is fully melted | First principles (hold a fixed temperature = latent heat at the right melting point) + constraint inversion ("ice is the problem, not the solution") | Incremental |
| C2 | **Ice store with a thermal buffer.** Ordinary water ice in an outer ring → heat flows through a designed conductive or air gap → inner chamber at 2–8 °C. Long holdover comes from a large ice mass | Function decomposition (cold storage separate from temperature regulation) | Incremental |
| C3 | **Solar-thermal adsorption cooler.** Sun heats a sealed zeolite or silica-gel bed by day → it releases water vapour, which condenses → at night the bed cools and re-adsorbs, evaporating water in the cold chamber → cooling with no electricity. Cold is stored in a PCM or ice bank | Cross-industry analogy (solar adsorption ice makers, adsorption chillers) | Radical / low-resource |
| C4 | **Heat-driven absorption fridge.** Kerosene, biogas or a wood-heat burner drives an ammonia-water absorption cycle | Known technology, new fuel supply | Incremental |
| C5 | **Evaporative + night-sky radiative pre-cooling.** A clay or wet-cloth chamber plus a roof radiator lowers the ambient around a C1 carrier → extends its holdover | Analogy (zeer pot, radiative cooling) | Low-resource (helper only) |
| C6 | **Pre-charged cartridge relay.** Charged PCM cartridges ride existing transport such as buses, motorbike couriers or market days → a swap-and-return loop with the hub | Morphological (cold supply via logistics, not via a device) | Non-technical / service |
| C7 | **Session-synced delivery.** Vaccines arrive on the morning of a scheduled immunization day and leftovers return the same day. Cold storage only needs hours | Removing the assumption ("vaccines must be *stored* in the village") | Non-technical / process |
| C8 | **Controlled-temperature-chain use.** Where a vaccine is licensed for a short excursion outside 2–8 °C (some are, per regulator labelling — verify per product), use that approved window for the final leg | Removing the assumption (not invention; using existing approvals) | Non-technical / policy |

## 3. Limits and evaluation
**Heat-leak check for C1** (calculated; every input is an assumption):
- Vacuum-insulated panels: effective conductivity about 0.006 W/m·K, thickness 0.05 m, internal surface area 0.5 m².
  - U·A = 0.006 ÷ 0.05 × 0.5 = **0.06 W/K**.
- Temperature difference at 43 °C ambient vs 5 °C inside: 38 K.
  - Heat leak = 0.06 × 38 ≈ **2.3 W** ≈ 2.3 × 86,400 s ≈ **197 kJ/day**.
- PCM latent heat is assumed at about 180 kJ/kg (typical range for paraffins and salt hydrates; check the exact product). That gives about **1.1 kg of PCM per day**, so **7 days needs about 8 kg**, before allowing for openings, edge losses through lid seals and imperfect panels.
- Conclusion: the physics is plausible for a portable box. Lid seals and openings will dominate in practice, which is why they are in the experiment below.

| # | Physical / cost limits OK? | Resources | Safety | Adoption | Maintenance | Keep / reject (reason) |
|---|---|---|---|---|---|---|
| C1 | Yes (calculation above) | Vacuum panels (moderate cost, punctures degrade them), PCM, needs a hub with power | Lower freeze risk than ice, but **not zero**: a PCM charged far below 0 °C at the hub, or the PCM supercooling or separating, could chill vaccines too much. Still requires a freeze indicator and a logger | High: works like the cool boxes already in use | Vacuum panels may degrade; PCM packs may leak | **Keep: selected** |
| C2 | Yes | Cheap: ice and foam | Freeze risk if the buffer is built or packed wrong. Needs a freeze indicator | High | Low | Keep as low-cost fallback |
| C3 | Yes, but low cooling power per m² of collector; works best with large daily sun swings | Collector, sealed vacuum system, skilled fabrication | Low (water/zeolite); pressure-vessel care needed | Medium: bulky and fixed | Seal leaks are the main failure | Keep for fixed health posts; longer R&D |
| C4 | Yes | Fuel supply and cost | Fire and fumes; fuel quality affects temperature control | Mixed: fuel logistics are a known weak point | Burner servicing | Reject as primary (fuel dependency); fallback where fuel is reliable |
| C5 | **Evaporative cooling can't reach 2–8 °C in hot humid climates** (limited by wet-bulb temperature); radiative cooling gives tens of W/m² at night at best | Very cheap | None directly | High | Water supply | Reject as a standalone cold store; keep as a helper to extend C1 |
| C6 | Yes | Courier agreements, spare cartridges | Chain-of-custody risk | Depends on local transport | Cartridge tracking | **Keep**, paired with C1 |
| C7 | Yes | Planning only | Leftover vaccines must come back the same day | Depends on scheduling discipline | None | **Keep:** cheapest, try it first where routes allow |
| C8 | Yes, within the label | None | Only for approved products and windows | Requires regulator and programme approval | None | Keep as a policy option, not an invention |

## 4. Prior art
| Query | Date | Sources | Closest matches | Novelty label |
|---|---|---|---|---|
| Planned: "passive vaccine storage device long holdover", "phase change material +5 °C vaccine carrier", "ice-free vaccine cold box", "solar adsorption refrigerator vaccine", plus patent searches with synonyms (latent heat, thermal energy storage, 2–8 °C container) | 2026-12-24 | **Not run (no web access in this session)** | Known from general knowledge, **unverified**: long-holdover passive vaccine devices, "freeze-free" cold boxes and PCM packs, solar direct-drive fridges, and kerosene absorption fridges already exist | **Not searched.** C1, C2 and C4 very likely overlap existing products; C3 likely overlaps solar adsorption research. Make no novelty claim. For patentability or freedom to operate, use an IP specialist and a patent attorney |

## 5. Selected concept: C1 (+5 °C PCM carrier), paired with C6 and C7
- **Mechanism detail:**
  - Vacuum-panel walls and a double-sealed lid surround the vaccine chamber.
  - Removable PCM cartridges (melting point about +5 °C) line all six faces.
  - Cartridges are charged in an ordinary hub fridge. They must **not** go in a freezer far below 0 °C; the cartridges should carry a "charged" indicator.
  - The carrier includes a freeze indicator and a low-cost temperature logger, as independent checks.
- **Failure modes:** cartridges put in a deep freezer at the hub; PCM supercooling or phase separation after many cycles; vacuum-panel puncture; the lid left open; holdover running out before resupply; the logger battery dying unnoticed.
- **Measurable benefit:** days held within 2–8 °C at a given ambient, compared with the current cool box; number of freeze events, which should be zero; doses wasted per month.
- **Safety:** "can't freeze" is **not** claimed. Wrong charging, supercooling or extreme cold ambient can still push the inside below +2 °C. So the freeze indicator and logger stay mandatory, and the training covers charging.
- **Weakest assumption:** in real use (hot ambient, daily lid openings, rough transport), the carrier keeps 2–8 °C long enough to bridge the real resupply interval, with **no readings below 0 °C**.
- **Experiment:** build 3 prototypes using a commercially available +5 °C PCM. Test them in a climate chamber at a constant +43 °C, then at a hot-day/cold-night cycle down to 0 °C. Open each for 30 s twice a day. Log the inside temperature every 5 min.
  - **Success:** at least 5 days within +2 to +8 °C, and no reading below 0 °C, on all 3 units.
  - **Failure:** fewer than 3 days on any unit, or any reading below 0 °C.
  - The thresholds are my proposal. Set them to your real resupply interval **before** testing.
- **Decision after each result:**
  - *Success:* field pilot in 2–3 villages with health-worker logs and cartridge relay (C6), then pursue standards and certification.
  - *Between thresholds:* add PCM mass, improve the lid seal or add evaporative pre-cooling (C5), and retest with new pre-set thresholds.
  - *Failure on freezing:* redesign the charging protocol or the PCM.
  - *Failure on holdover:* move effort to C7 (session-synced delivery) plus C2, and continue C3 as longer-term R&D for fixed posts.

**Next actions:** confirm the resupply interval and ambient profile for the target region. Run the prior-art and standards search. Source PCM samples and vacuum panels for the prototypes.

---

# opportunity-discovery-engine

**Bottom line:** Your rarest asset isn't web development on its own. Lots of people have that. It's **web development combined with years inside trucking**: you know how drivers, dispatchers, small carriers and shippers really work, what annoys them, and how they talk. Self-taught developers usually compete with everyone. Here you compete with almost no one. The opportunities you're most likely missing are the ones that sit in that overlap.

To tailor this, I need a few things that would change the ranking:
1. **Country.** Regulations and tools differ, for example hours-of-service rules, fuel-tax reporting and driver-card rules.
2. **Hours a week you can give this, and on what schedule.** Long-haul and local driving are very different.
3. **Income you need to keep.** Can you take a pay cut to switch, or must this run alongside driving?
4. **What you've built so far** (portfolio, stack).
5. **Anything you won't do**, such as sales calls, being on camera or relocating.

Until you tell me, I've **assumed**: you drive full-time; you have about 8–10 hours a week, mostly evenings and weekends; you can't take a big income drop; and you build websites with HTML, CSS, JavaScript and maybe a framework.

# Opportunity Portfolio: Truck driver (45) with 2 years of self-taught web development

**Date:** 2026-12-24

## 1. Assets and constraints
| Assets | Constraints |
|---|---|
| Years of trucking experience: routes, docks, dispatch, paperwork, compliance, broker and shipper relationships (assumed detail; confirm) | Full-time driving job (assumed); irregular schedule; limited energy after shifts |
| Self-taught web development, 2 years, which shows persistence and self-direction | Need to keep income (assumed); possibly an employer rule on side work (check your contract) |
| Network: drivers, dispatchers, owner-operators, small fleet owners, mechanics, driving-school contacts | No formal CS degree; ageism in some tech hiring (real, but less in industry companies) |
| Credibility: in trucking you're "one of us"; at 45 you come across as reliable and serious to small-business owners | Can't take calls or code while driving; time windows are on the road or in the evening |
| A story: "trucker who taught himself to code" stands out | Unknown: country, portfolio quality, budget |

## 2. Openings scanned
| Opening | Type | Evidence |
|---|---|---|
| Small carriers and owner-operators often have no website or an outdated one, yet brokers and shippers check them | Known group | **Assumption** based on how small trucking firms typically run; check by looking up 20 local carriers' sites |
| Logistics software companies (fleet management, TMS, telematics, load boards) need developers who understand users who are drivers and dispatchers | Adjacent domain | **Hypothesis**: domain knowledge is commonly valued in vertical software; check job ads that mention "logistics experience" |
| Drivers handle paperwork, expenses and trip records manually or in clunky apps | Shared frustration | Your own experience. You'll know whether this is real better than I do |
| Carriers themselves need internal tools: dispatch boards, document upload, driver onboarding forms | Adjacent domain | Hypothesis; ask your own employer |
| Driving schools and truck-related small businesses (repair shops, truck washes, parking) need websites and online booking | Known group | Hypothesis; check their current sites |
| Digitalisation and regulation changes in transport (digital documents, electronic logs and tachographs, varying by country) | Recent change | **Not checked** (no research tool here). Look up what's changing in your country in 2026–2027 |

## 3. Opportunities
| # | Opportunity | Type | Who benefits | Who pays | Path to them | Why now |
|---|---|---|---|---|---|---|
| O1 | **Internal move at your current employer:** build a small tool that fixes a real pain there, such as document upload, a driver check-in form or a dispatch board, and use it to move into an IT, ops-tech or dispatch-systems role | Job / improve existing | Your company, the drivers | Your employer (a salary for a new role, or a paid project) | You already know who to talk to | You're inside; nobody else there has both skills (assumed) |
| O2 | **Developer job at a logistics or fleet software company,** junior or support-to-dev | Job | Their product and users | The employer | Apply with a portfolio of trucking-related projects; reach out on LinkedIn mentioning your driving years; meet them at transport trade events | Vertical software firms value people who get the user (hypothesis) |
| O3 | **Websites + online quote/contact forms for small carriers and owner-operators** | Service | Small carriers wanting to look credible to shippers and brokers | The carrier owners | Your network; truck stops and driver groups; referrals from dispatchers | Many of them still look offline (to verify) |
| O4 | **Websites and online booking for truck-related local businesses** (repair shops, driving schools, truck washes) | Service | Those businesses | The owners | Walk in; the people you already use on the road | Booking online is now expected (assumption) |
| O5 | **Small tool for drivers or owner-operators** (expense and trip log, document scanner to email, a load-profit calculator) | Product | Drivers / owner-operators | Owner-operators (drivers employed by fleets rarely pay; label as hypothesis) | Driver Facebook groups and forums, YouTube | Depends on local rules; **hypothesis until a payer is confirmed** |
| O6 | **Content: "trucker learning to code"** on YouTube, TikTok or a blog. It builds an audience that later supports O2–O5 | Content | Other career-changers, drivers curious about tech | Indirect: sponsors or ads later, mainly job and client leads | Shoot short videos at rest stops (legally, while parked) | Career-change stories are popular (assumption) |
| O7 | **Partnership with a dispatcher or freight broker** who has clients and needs tech: you build their portals and forms, they bring the customers | Partnership | Broker + their carriers | The broker | Someone in your network | Brokers compete on service and visibility (assumption) |

## 4. Comparison
Scale: High / Med / Low. All ratings are judgement calls based on the assumptions above.

| # | Asset fit | Demand evidence | Time to first result | Cost | Risk | Opportunity cost | Downside |
|---|---|---|---|---|---|---|---|
| O1 | **High** | Unknown until you ask, but cheap to find out | Weeks | ~0 | Low (keep your job) | Low | Employer says no; you still gain a portfolio piece |
| O2 | **High** | Medium (hypothesis: domain knowledge helps) | 2–6 months | ~0 | Low–Med (rejections) | Evenings spent on applications | Slow; ageism in some firms |
| O3 | High | Low (unverified) | Weeks | Low (hosting, domain) | Low | Evenings | Small budgets; lots of price pressure from cheap site builders |
| O4 | Medium | Low (unverified) | Weeks | Low | Low | Evenings | Low prices; you compete with every local web designer |
| O5 | High (you know the pain) | **None yet, so a hypothesis** | Months | Time; possible app-store fees | Med–High | Many evenings | You build something nobody pays for (most common failure) |
| O6 | Medium | Low | Months to see traction | ~0 | Low | Evenings and consistency | No audience; but it still documents your portfolio |
| O7 | High | Unknown | Weeks to months | ~0 | Medium (dependency on one partner) | Evenings | Partner disputes; unclear revenue split |

## 5. Next experiments (top 3)
| # | Experiment | Cost / time | Success signal | Stop criterion |
|---|---|---|---|---|
| O1 | Pick one pain at work you see every week. Write a one-page proposal ("I can build X, here's a 1-page demo") and show it to your manager or the ops lead | 1–2 weekends to build a demo | A meeting, a paid small project, or an offer of time to build it | A clear "no" from the two people who would decide. Then use the demo as a portfolio piece for O2 |
| O2 | Build **1 portfolio project with real-world trucking logic** (for example a dispatch board or a trip-cost calculator using public data, with no employer data). Apply to 15 logistics or fleet-software jobs with a cover letter that opens with your driving years | 4–6 weeks + applications | 2 or more interviews from 15 tailored applications | Fewer than 1 interview after 15 applications → get your portfolio and CV reviewed before sending more |
| O3 | Message 10 small carriers or owner-operators you know: "I'm a driver who builds websites — can I take a look at your online presence?" Offer **one** paid site at a modest fixed price | 2 weeks of evenings | At least 1 paying client from 10 conversations | 0 paying clients after 10 real conversations → drop O3 and focus on O1 and O2 |

## 6. Rejected (for now) and why
- **Generic freelancing on global marketplaces:** you'd compete on price with experienced developers worldwide and your trucking edge would count for nothing.
- **Building a big trucking SaaS app first (O5 at scale):** there's no payer evidence, you'd spend months of evenings, and the market already has established tools. Revisit if O3 or O1 conversations keep surfacing the same pain and someone offers to pay.
- **Quitting driving to do a bootcamp now:** high income risk with your constraints. Revisit if O2 interviews show which specific skill gaps block you.
- **O4 and O6 as main tracks:** low leverage of your rarest asset. Keep O6 as a light side habit if you enjoy it.

**What I'd do first:** O1 this month, because it costs nothing and builds on where you already are. Start O2's portfolio project at the same time. Run O3 only if you want side income soon.

---

# rapid-product-validation-architect

**Bottom line:** Don't build the app first. A meal-planning app is easy to build. The question that kills most of these products is **will a specific buyer pay, given that free recipe apps, dietitian handouts and diabetes apps already exist?** Test that first:
1. 10–15 interviews about past behavior.
2. A **paid concierge pilot**: you deliver meal plans by hand, reviewed by a registered dietitian, at the real price.
3. Pass/fail thresholds written down before you start.

Because this touches health, a qualified dietitian or diabetes educator has to shape what you test, and your materials must make no health claims.

# Validation Plan: Meal-planning app for people with diabetes

**Date:** 2026-12-24

## 1. Buyer, job, workaround, pain
"People with diabetes" is too broad to recruit or test. Pick **one** starting segment. My suggestion, which is an assumption for you to confirm:
- **Buyer:** adults recently diagnosed with **type 2 diabetes** (within the last 2 years) who are **not on insulin**, cook at home, and pay for it themselves. An alternative buyer to test later is the person in the household who cooks for them.
- **Job:** "Decide what to cook this week so that I eat in a way my care team recommends, without thinking about it every day."
- **Current workaround (hypothesis, to confirm in interviews):** a printed handout from the clinic, Googling recipes, free apps, cooking the same few meals, or ignoring it.
- **Frequency:** weekly planning, daily cooking.
- **Pain cost (to measure, not assume):** time spent planning, food waste, stress, and whether they feel off track with their care plan.

**Groups not to start with, and why:**
- **Type 1 or insulin users:** meal choices interact with insulin dosing, and errors can cause dangerous lows.
- **People with kidney disease:** they have extra restrictions on protein, potassium and phosphorus.
- **Pregnant women with gestational diabetes:** their needs are specific and the stakes are high.
- **Children.**

Each needs clinical input well beyond a first test.

## 2. Assumptions
| Assumption | Type | Risk if wrong | Tested now? |
|---|---|---|---|
| This segment feels planning is a real, recurring pain (not solved by the clinic handout or free apps) | Desirability | High | **Yes** (interviews) |
| They will **pay** (for example a monthly subscription) despite free alternatives | Viability | **Highest** | **Yes** (paid pilot) |
| They follow the plans for more than 2 weeks (repeat use) | Desirability | High | **Yes** (pilot weeks 2–4) |
| You can reach them cheaply (patient communities, clinics, dietitians) | Viability | High | Yes (recruitment cost tracked) |
| Plans can be personalised safely without becoming medical advice or regulated software | Feasibility / regulatory | High | Partly: dietitian review now; **regulatory check needed before any build**, since rules differ by country |
| You can build the app | Feasibility | Low | No (not the risk) |
| Dietitians or clinics might be the payer instead of patients | Viability | Medium | Noted for a later test |

**Riskiest assumption:** *newly diagnosed type 2 adults will pay a monthly fee for personalised weekly meal plans when free options exist.*

## 3. Experiment (fixed before launch)
**Step A: discovery interviews (week 1–2).** 10–15 people from the segment, **not** friends or family.
- Ask about past behavior: "Walk me through how you decided what to eat last week." "What have you tried since diagnosis? What did you pay for? Why did you stop?" "What did your care team give you?"
- Don't pitch during these interviews.
- **Gate:** at least 6 of 12 describe actively trying to solve planning in the past 3 months, by spending time or money on it. If fewer, revise the segment before Step B.

**Step B: paid concierge pilot (weeks 3–7).**
- **Commitment rung:** paid pilot, with repeat use measured.
- **Hypothesis:** at least 10 of 50 qualified contacts pay for a 4-week pilot at the intended real price, and at least 6 of the paying users are still using the plans in week 4.
- **Population and recruitment (bias):** recruit via diabetes patient communities and forums (with moderator permission), and through 2–3 dietitians or diabetes educators.
  - *Bias:* community members are more engaged than average.
  - *Bias:* dietitian referrals may be more motivated, so record the source of each participant.
- **Sample size reasoning · denominator:** 50 **qualified** contacts. Qualified means in the segment, has seen the offer and the price, and had the chance to pay. That's enough to tell a strong signal (20%) from a weak one (under 6%); it's not enough for precision. Denominator = qualified contacts who saw the offer, not page visits.
- **Budget cap · duration:** for example €500 on ads and tools plus the dietitian's review fee; 5 weeks total. Set your own cap.
- **Success threshold:** at least 10 paid out of 50 qualified **and** at least 6 active in week 4. "Active" means they report using at least 3 planned meals a week.
- **Failure threshold:** 4 or fewer paid out of 50, **or** 2 or fewer active in week 4.
- The thresholds above are my proposal. **You set the final numbers before launch and write them down.** You may not move them after seeing results.
- **Decision rules, written now:**
  - **Build:** both success thresholds are met. Build a minimal app around what the concierge work showed.
  - **Revise:** results fall between the thresholds, or one segment or recruitment source clearly outperforms the others. Change the segment, offer or price and run a new test with new thresholds.
  - **Defer:** results are invalid (for example recruitment failed and there were fewer than 30 qualified contacts) or there's an external blocker (regulatory advice says you need a different approach).
  - **Abandon:** at or below the failure threshold. Also consider the alternative payer, dietitians or clinics, as a separate new test.
- **Guardrails:**
  - A registered dietitian or certified diabetes educator designs the plan template and reviews each plan.
  - Participants must confirm they're not on insulin and don't have kidney disease, and are told to keep following their care team's advice.
  - There's a clear way to report problems, and any participant who reports a low, illness or confusion is referred back to their care team.
  - Collect only the health data you need, store it securely, get explicit consent, and follow GDPR or your local equivalent, since this is health data.
- **Stop rule:** stop immediately on any reported safety incident linked to a plan, or when the budget cap is reached.
- **Honesty check:**
  - Materials say "pilot" and describe the plans as reviewed by a dietitian.
  - No claims such as "lowers blood sugar" or "reverses diabetes".
  - No fake testimonials, no fake "only 3 spots left".
  - Full refund on request during the pilot, and automatically if you can't deliver.

## 4. Results (not run yet: fill in after the pilot)
| Signal | Count | Denominator | Notes (bias, missing data) |
|---|---|---|---|
| Interest (replies, sign-ups) | | | Does not count as demand |
| Qualified intent (in segment, saw price, asked to join) | | | |
| Payment / commitment | | qualified contacts | Real price, no hidden discounts |
| Repeat use (week 4 active) | | paying users | Self-reported, so note that bias |

Alternative explanations to check:
- Did people pay for **the dietitian**, not the plans? This matters, because the app wouldn't have the dietitian.
- Did the novelty of personal attention drive the week-4 numbers?
- Did a single community or referrer drive most payments?

## 5. Decision
Decide from the pre-set thresholds only: build, revise, defer or abandon.
- **Opportunity cost:** about 5–7 weeks and your budget cap, compared with months of building an app that may not sell.
- **If it passes:** the next experiment is a minimal app for the paying pilot users, to test whether retention holds **without** the human touch.
- **Before any public launch:** get advice on whether your planned features count as regulated medical software in your market. Personalised dietary recommendations for a medical condition can fall under such rules depending on the claims you make.

**This week:**
- Pick the segment.
- Find a dietitian or diabetes educator willing to advise for a fee.
- Write down your thresholds.
- Line up the first 5 interviews.
