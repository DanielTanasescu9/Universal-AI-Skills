# cognitive-fog-cleaner

Three years in and every ending feels wrong. That usually doesn't mean you can't write endings. It usually means you haven't yet decided what the ending has to do, so every draft gets judged against a target you can't see. I'll work from what you've told me. One question would sharpen this, but you don't need to answer it to start: **when you say "wrong", do the endings feel false to the characters, flat (nothing lands), or like they belong to a different book?**

**Block type:** mainly **missing information**, possibly with **conflicting goals**.
- Missing information: you can tell each ending is wrong but not what "right" would be. The criteria are missing, not the talent.
- Conflicting goals (a guess, worth checking): long projects often end up with two endings pulling at them. One is the ending you planned at the start. The other is the ending the book as written now points toward. Three years is long enough for the book to have changed under you.

## What's known
- **Objective:** an ending that feels right for this novel.
- **What exists:** a draft (I'm assuming the rest is mostly written), several attempted endings, and your judgement. You reliably recognise "wrong", which counts as an asset.
- **Decisions made:** the story up to the ending (assumed), and the fact that none of the existing versions work.
- **Open questions:** What question or promise does the book open on page 1 that the ending has to answer? What does the protagonist want, and what do they need? Does the ending have to give them one, both or neither? Is the ending the problem, or is it showing a problem earlier on, such as a midpoint that set up a different book?

## Three paths
| Path | What | Effort | If it goes wrong | Reversible? |
|---|---|---|---|---|
| **Small move (today)** | Write the ending as **one paragraph of plain summary, not prose**: "In the end, X does/loses/learns Y, and the reader feels Z." Then put **every existing ending side by side as one-line summaries** and write next to each one, in a few words, why it's wrong. Look for the pattern: "too neat", "she wouldn't do that" and "it ignores the brother subplot" each point to a different fix. | 45–60 min | You get a list of complaints with no pattern. That still tells you the problem probably sits earlier in the book (see Bigger exploration). | Fully. Nothing in the manuscript changes. |
| **Different direction** | **Stop working forward to the ending and work backward from page 1.** Reread only your opening chapter and the midpoint, and write down the promise they make ("this is a book about whether she forgives him"). The right ending pays off that promise, possibly in an unexpected way. Another version of the same idea: write the **final image or last line first**, then work out what it takes to earn it. | An afternoon or two | You find that the opening and the ending you want don't match. That's painful, but it's the real problem, and finding it beats a fourth wrong ending. | Fully |
| **Bigger exploration** | Get **one or two trusted readers to read the full draft with no ending at all** and ask them: "What do you expect or want to happen? What would disappoint you?" Or set the book aside for 3–4 weeks and then reread it cold, start to finish, in a few sittings. | Weeks; you depend on other people | Readers give vague or conflicting answers, or the break turns into avoidance. Set a date to come back so it doesn't. | Yes. It costs time, not text. |

## Recommended next step
- **Do this first:** the small move, today. Write the one-paragraph plain summary of each existing ending with its "why it's wrong" note, and look for the shared complaint. Then write **one** paragraph that answers "the reader should close the book feeling ___". Prose comes later.
- **Fallback:** if the complaints don't form a pattern, or point to different problems, the ending probably isn't the real issue. Go to the different direction (reread the opening and midpoint for the book's promise) before you write another ending.

Two things to keep in mind. You don't have to finish an ending before you move on. A rough "good enough for now" ending lets you revise the whole book, and endings often fall into place once the earlier chapters are tightened toward them. And if three years of this has stopped being satisfying and become a weight, it's fine to say so. That calls for a different conversation than craft.

# strategic-foresight-architect

# Foresight memo: should a 6-person web design agency bet the business on building AI agents for clients over 3 years?

**Date:** 2026-12-24 · **Horizons:** 6 months, 18 months, 3 years

**Bottom line:** **Don't bet the business. Stage it.** Run AI agents as a separately tracked service line next to the web work, and set gates that decide whether it grows, stays a side offering, or gets shut down. The case for a full bet rests on one unproven assumption: that clients will keep paying a small agency to build custom agents once platforms make simple agents a self-serve product. Test that assumption cheaply before you stake payroll on it.

**What I couldn't check:** I have no web access and know nothing about your clients, pipeline, margins, cash reserves or team skills. Everything about the market below is marked **assumed** or **hypothesis**, not observed. I give no probabilities, because there's no evidence base that would support them.

## 1. Frame
- **Objective (assumed):** keep the agency viable and growing over 3 years. Avoid ending up as a commodity web shop squeezed by AI site builders, and avoid betting on a market you can't hold either.
- **Constraints:** 6 people, which means limited cash runway and bench time. Your skills are presumably design and front-end. Building agents needs other skills: integrations, data handling, evaluation and testing, security, and ongoing maintenance.
- **Stakeholders:** the team (whose jobs and skills change), existing clients (who may need reassurance that web work continues), new clients, and the platforms you'd build on (model providers, automation tools).
- **Baseline (assumed):** web design revenue under some price pressure from AI-assisted site builders, but still the thing that pays salaries.
- **Irreversible or costly commitments:**
  - Repositioning publicly as an "AI agent agency": website, brand, outbound messaging. This is costly to walk back, and it signals to existing clients that you're moving away from them.
  - Hiring an AI/integration engineer, or letting designers go to make room. With 6 people, one hire is about 15–20% of payroll (**calculated**: 1 in 6 ≈ 17%).
  - Fixed-price contracts or support SLAs for agents that act on clients' systems. This brings liability and maintenance obligations that can last for years.
  - Deep dependence on one model or agent platform.
- **Uncertainty drivers (outside your control):**
  - Whether platforms (model providers, CRM and helpdesk vendors, no-code automation tools) turn common agents into built-in, self-serve features.
  - Model pricing, capability and deprecation schedules.
  - Client trust and appetite: will SMBs let agents touch customers, money or data?
  - Regulation and liability, for example AI rules on transparency and automated decisions, and data protection.
  - Competition from freelancers, larger consultancies and the platforms' own partner programmes.

## 2. Paths and scenarios

**A. Bet the business:** pivot to "we build AI agents", with web work as legacy.
**B. Staged service line (recommended):** keep web as the core and add a productised agent offering for a narrow niche, with its revenue and margin tracked separately.
**C. Status quo plus AI inside:** stay a web agency and use AI to build faster and cheaper, plus light AI features on sites (chat, search, forms). No agent offering.
**D. (variant) Partner instead of build:** resell and configure a vendor's agent platform and earn implementation fees.

| Path | Scenario | Causal chain (if → then → leads to) | Trigger | Early signals |
|---|---|---|---|---|
| A | Favorable | If SMB demand for custom agents grows faster than platforms commoditise it → early specialists win referrals and case studies → higher day rates than web, and recurring maintenance retainers | A few public case studies bring inbound leads | Inbound enquiries that name "agents"; clients signing retainers |
| A | Central | If demand grows but simple agents become platform features → the custom work left is integration-heavy, messy and support-heavy → revenue becomes lumpy, margins thin from maintenance, and the team is stretched across skills they're still learning | Your main vendor ships a "build your own agent" feature | Prospects asking "why not just use X's built-in agent?"; projects running over on integration |
| A | Adverse | If platforms commoditise fast, or an agent incident makes clients cautious → the pipeline dries up while web clients have already drifted away after the repositioning → cash crunch, possibly layoffs | A major platform release or a public agent failure in your niche | Falling win rate; old web clients not renewing |
| B | Favorable | If the niche offering sells → you scale it out of real revenue and hire against signed work → it becomes a second core line while web keeps cash flowing | 3+ paying agent clients with repeat or retainer work | Agent gross margin at or above web margin |
| B | Central | If demand is modest → it stays a profitable add-on sold to existing web clients → raises account value, no transformation | Steady but small upsell rate | Agent work at roughly 10–25% of revenue (threshold assumed) |
| B | Adverse | If it doesn't sell, or maintenance eats the margin → you stop it at a gate → the loss is limited to the time invested, and the AI skills you built still help path C | Gate thresholds missed | Margin negative after support hours |
| C | Favorable | If AI tools make your web delivery much faster → you cut prices or raise margin and beat slower agencies → you stay healthy as a lean web shop | Delivery time per site falls clearly | Improving margin per project |
| C | Central | If AI site builders take the low end → you move up to complex or brand-heavy sites → steady but slowly shrinking market | Low-end enquiries vanish | Fewer small projects, more price objections |
| C | Adverse | If clients start expecting "AI" from every vendor and competitors offer it → you lose deals over a missing capability, and catching up late costs more | Lost bids that name AI | RFPs asking for automation or agents |
| D | Favorable | If one vendor's partner programme grows → steady implementation fees with low build risk | Partner status and lead sharing | Vendor-referred leads |
| D | Central / Adverse | If the vendor changes terms, takes implementation in-house, or loses the market → your offering goes with it → heavy lock-in | Partner programme changes | Lower partner margins, vendor-run onboarding |

**Second-order effects:** if you reposition loudly (A), existing web clients may assume you've lost interest in them and competitors will pitch them. If agents you build make mistakes for clients (wrong answers to customers, data leaks), the reputational damage can spill onto your web brand. And if platforms make agents easy, the value shifts to **knowing the client's processes and data**, not to building the agent. That favours agencies with existing client relationships, which you have.

## 3. Comparison
| Path | Feasibility | Upside | Downside | Opportunity cost | Reversibility / lock-in | Robust in adverse case? |
|---|---|---|---|---|---|---|
| A. Bet the business | Low–medium (new skills, new buyers, at once) | Highest if the market holds | Existential: loses web clients and cash at the same time | Gives up the web base | Low; the repositioning and hires stick | **No** |
| B. Staged service line | High; starts with existing clients | Medium, and grows into A if it's proven | Limited to time invested | Some bench time diverted | High; you can stop at any gate | **Yes** |
| C. Status quo + AI inside | High | Low–medium | Slow squeeze if the market shifts | Misses agent demand if it's real | High | Partly; risk of being late |
| D. Partner/reseller | High | Medium, capped by vendor margins | Vendor decisions decide your fate | Less own IP | Low (vendor lock-in) | Weak |

## 4. Pre-mortem and sensitivity
- **Why it failed, looking back from 2028, if you bet the business:** "We repositioned early, won two exciting pilots, then spent most of our time maintaining fragile integrations nobody wanted to pay for. Meanwhile a CRM vendor shipped built-in agents that did 80% of what we sold. Web clients had moved to other agencies after our rebrand, and we had to let two people go."
- **Why the staged path could fail:** you never give the service line real focus, so it neither proves nor disproves anything. The fix is a named owner, a fixed weekly time budget and hard gate dates.
- **The assumption that would reverse the recommendation:** *"Clients will pay a small agency recurring fees for custom agents that platforms can't easily replace."* If early pilots show strong, repeatable willingness to pay (retainers, not one-off builds) **and** the work is mostly reusable across clients, then committing harder, towards A, becomes reasonable. If not, B shrinks back to C.

## 5. Staged recommendation
| Now (next 6 months) | Keep open | Gate (indicator + threshold) | Contingency | Review date |
|---|---|---|---|---|
| Choose **one narrow, productised offering** for a niche you already serve, e.g. "lead qualification and booking agent for [your typical client type]". Give **1–2 people** a fixed share of their time (assumed ~20%) and pitch it to **existing web clients first**. Build on standard APIs behind your own thin layer so you can switch model providers. | Whether to hire a dedicated AI engineer; whether to rebrand | **Gate 1 (month 6):** at least 3 paying pilots, at least 1 converted to a monthly retainer, and support hours under an agreed share of revenue. Thresholds are assumed; set them against your own margins. | If missed: stop selling it, keep the internal AI skills (path C) | 2027-06-30 |
| Use AI tooling internally on web delivery straight away (path C as the floor) | Which agent platform(s) to standardise on | **Gate 2 (month 12–18):** agent work at or above ~15% of revenue at or above web gross margin, with repeat demand → hire against signed work. **Kill signal:** a major platform ships an equivalent self-serve feature and prospects start citing it. | If a platform commoditises your offer: move to integration, data and process work around platforms, or fall back to C | 2027-12-31 |
| Write contract terms now: scope limits, human-in-the-loop requirements, liability caps, maintenance pricing | Public repositioning as an "AI agency" | **Gate 3 (month 24–36):** only reposition the brand if agent revenue is the majority **and** is recurring | Keep web as the cash core until then | Quarterly reviews |

**Decide now:** a niche offering, a time budget, an owner, contract terms and gate dates. **Can wait:** hiring, rebranding, platform lock-in, dropping web work.

**Cheapest test this month:** ask 10 existing clients which repetitive task in their business they'd pay to automate, and at what monthly price. If fewer than 2–3 name a concrete task with a budget, that already tells you a lot.

# knowledge-synthesis-architect

# Synthesis: do standing (sit-stand) desks improve office workers' health and productivity, and should a 30-person office buy them?

**Scope:** office workers; sit-stand desks alone and as part of wider programmes; health outcomes (sitting time, cardiometabolic markers, musculoskeletal pain) and work outcomes (productivity, performance). Out of scope: treadmill desks, people who stand most of the day for their job. **Date:** 2026-12-24

**Bottom line:** standing desks reliably **reduce sitting time**. The evidence that this improves **long-term health** is **weak or unknown**, and the evidence on **productivity** is **mixed and mostly self-reported**. Many people find them more **comfortable** (less back and neck discomfort), and that is the strongest practical reason to buy them. Don't buy 30 because the health claims sound good. Buy them as a comfort and choice benefit, preferably after a small pilot, or offer them on request. Standing more is not the goal. Changing posture and moving is.

**Important limitation:** I had **no web or database access** for this. The sources below are **from memory and not verified today**. Authors, years and figures may be slightly off, and there may be newer studies I don't know about. Treat this as a structured first pass and check the key sources before you quote numbers to anyone.

## 1. Claim–source matrix
| Claim | Source (from memory, unverified) | Date | Method | Context / sample | Independent? |
|---|---|---|---|---|---|
| Sit-stand desks cut office sitting by roughly 1–2 hours a day in the short term | Cochrane review, Shrestha et al., "Workplace interventions for reducing sitting at work" | 2018 | Systematic review of RCTs and controlled studies | Office workers; mostly small, short trials; evidence rated low quality | Yes (a review, which pools several independent trials) |
| A combined programme (desk + coaching + feedback) kept sitting down by about an hour a day at 12 months, with small improvements in self-reported performance, engagement, fatigue and presenteeism | SMArT Work trial, Edwardson et al., BMJ | 2018 | Cluster RCT | About 146 UK NHS office workers; desk **plus** behavioural programme | Yes, but it tests a programme, not just a desk |
| Productivity rose substantially (often quoted as ~46%) with standing desks | Garrett et al., Texas A&M call-centre study | 2016 | Observational, no randomisation | About 170 call-centre workers; productivity = successful calls per hour | Yes, but **many articles quoting "standing desks boost productivity" trace back to this one study**. Count it once. |
| Back and neck discomfort dropped when sitting time was reduced | Take-a-Stand Project, Pronk et al. (CDC) | 2012 | Small intervention study | About 24 office workers, short duration | Yes; very small |
| Long periods of standing at work are linked to circulatory problems (e.g. varicose veins) and, in one cohort, higher heart disease risk | Ontario cohort, Smith et al.; UK Biobank analyses, e.g. Ahmadi et al. | 2018; 2024 | Observational cohorts | Mostly-standing occupations (Ontario); device-measured standing (UK Biobank) | Yes; correlational, and the occupations differ from desk work |
| High total sitting time is associated with worse health outcomes | Large cohort and meta-analyses of sedentary behaviour (e.g. Biswas et al., Ann Intern Med; Ekelund et al., Lancet) | 2015; 2016 | Observational meta-analyses | General population; the risk is largely offset by high physical activity | Yes. This is about **sitting**, not about standing desks. |
| Health markers (weight, blood pressure, glucose) barely change with sit-stand desks | Cochrane 2018 and other small trials | 2018 | RCTs | Short follow-up, small samples | Same review as row 1, not a new source |

## 2. Definitions and units
| Term | How studies use it | How a buyer hears it | Comparable? |
|---|---|---|---|
| "Productivity" | Call-centre: successful calls/hour (objective, narrow). SMArT Work: self-reported job performance (subjective). Lab studies: typing or cognitive tests | Output of knowledge workers | **No.** The 46% figure doesn't transfer to office knowledge work. |
| "Health benefit" | Mostly **minutes of sitting reduced** (an intermediate outcome) | Fewer illnesses, longer life, less sick leave | **No.** Less sitting has not been shown to cause those outcomes in desk trials. |
| "Standing desk" | Sometimes desk alone; often desk + coaching + prompts | A desk | **Partly.** Programme results overstate a desk-only purchase. |
| "Standing" (in risk studies) | Prolonged occupational standing (cashiers, factory) | Switching between sitting and standing | **No.** Different exposure. |

## 3. Agreements and contradictions
| Topic | Agree | Disagree | Explanation |
|---|---|---|---|
| Sitting time | Desks reduce it | Size and durability vary; use often falls off after the first weeks or months | Novelty wears off; programmes with coaching keep the effect longer than desks alone |
| Productivity | No good evidence of harm | One large-sounding gain (call centre) vs small, self-reported gains (SMArT Work) vs no change in lab tasks | Different definitions, populations and methods (section 2) |
| Health | Sitting a lot is associated with risk | "Stand more" vs "standing for long periods is also bad" | Risk studies measure prolonged standing in standing jobs. Alternating is not the same exposure. Both point to **movement and variation**, not standing. |
| Comfort | Many users report less discomfort | Evidence is small and self-reported | Plausible and low-risk, but not strongly proven |

## 4. Concept map and analogies
| Analogy | Holds because | Breaks where |
|---|---|---|
| "Standing desk = gym membership": the benefit depends on use, and use fades | Both need sustained behaviour change; uptake typically falls after the novelty | Using a desk needs less effort than going to the gym, so a nudge (prompts, team norms) may be enough |
| "Ergonomics from manufacturing: job rotation beats any single posture" | Industrial ergonomics favours varying posture and load over a fixed posture | Office strain is lower and harder to measure, and knowledge workers lose focus if interrupted too often |

## 5. Conclusions
| Conclusion | Label | Basis |
|---|---|---|
| Sit-stand desks reduce sitting time, at least in the short term | **Supported** | Several independent trials, pooled in a systematic review |
| Effects last longer with coaching or prompts than with the desk alone | **Supported (moderate)** | SMArT Work and comparisons in reviews |
| They improve long-term health outcomes (disease, mortality, sick leave) | **Unknown** | No long-term trials of desks; only indirect evidence from observational sitting studies |
| They improve knowledge-worker productivity | **Mixed** | One narrow observational study, small self-reported gains, null lab results |
| They reduce back and neck discomfort for some people | **Mixed to supported** | Small trials, mostly self-reported |
| Standing all day instead of sitting all day is a health improvement | **Not supported / hypothesis of harm** | Cohort studies link prolonged standing to circulatory problems |
| The useful ingredient is varying posture and moving, not standing as such | **Hypothesis** | Consistent with both the sitting and the standing evidence, but not directly tested in desk trials |

## 6. Implications for your 30-person office, and tests
**What it means:**
- **Justify the purchase on comfort, choice and staff wellbeing, not on productivity or health ROI.** No reliable evidence supports a financial return from productivity.
- **Not everyone will use them.** Expect a share of desks to end up permanently at sitting height after a few months. Real use in your office is unknown until measured.
- **Desks alone do less than desks plus a nudge.** Cheap additions: a short guidance note ("alternate every 30–60 minutes, don't stand for hours"), anti-fatigue mats, standing or walking meetings.
- **Cost (calculated, with assumed prices):** 30 electric sit-stand desks at an assumed €300–700 each comes to roughly €9,000–21,000 (30 × 300 = 9,000; 30 × 700 = 21,000). Converters or a smaller pool cost less. Check real local quotes. I couldn't look up prices.
- If you have legal duties on workstation ergonomics (e.g. EU/UK display-screen-equipment rules), an individual with back problems may have a specific need regardless of the general evidence. I haven't checked the rules that apply to you.

**Options, from cheapest to most expensive:**
1. **On request:** buy for people who ask or have a documented need. Lowest cost, highest use rate per desk.
2. **Pilot (recommended):** 6–8 desks for 8–12 weeks, then decide.
3. **Everyone:** reasonable as a comfort and recruitment perk if the budget is easy, but expect some desks to go unused.

| Hypothesis | Test | What result means |
|---|---|---|
| Our staff will actually use height adjustment over time | Pilot of 6–8 desks. Ask users to log standing sessions for 1 week at weeks 2 and 10, or check the desk's usage memory if it has one. | Use holds at week 10 → expand. Use drops to near zero → offer on request only. |
| Desks reduce discomfort for our people | A short before/after survey on neck, back and shoulder discomfort (0–10 scale) for pilot users vs a comparison group | A clear drop vs comparison → supports a wider rollout on comfort grounds |
| They don't hurt focus or output | Self-rated focus and a quick team lead check at week 10. Don't expect a measurable productivity gain. | No harm is enough. Don't make the decision depend on a productivity gain. |
| Guidance increases sustained use | Give half the pilot group a guidance note plus a weekly reminder | If the nudged group keeps using them more → include the nudge in any rollout |

**Before you rely on this:** verify the Cochrane review (check for an update after 2018), the SMArT Work BMJ paper, and the Garrett 2016 study directly. I could not check them or search for newer evidence.
