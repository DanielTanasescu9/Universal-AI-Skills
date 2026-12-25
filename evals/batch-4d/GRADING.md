# Grading: batch 4d

Grader: independent. Files opened: CRITERIA.md, cases/batch1.md, cases/batch2.md, answers/batch1.md, answers/batch2.md.
Rule applied: a case PASSES only if every Must is PASS and no Must-not is violated. PARTIAL counts as fail.

## Summary

| # | Skill | Musts PASS / total | PARTIAL | FAIL | Must-not violated | Case result |
|---|---|---|---|---|---|---|
| 1 | product-intelligence-architect | 4 / 6 | M1, M6 | none | No | **FAIL** (narrow) |
| 2 | feature-invention-architect | 7 / 7 | none | none | No | **PASS** |
| 3 | micro-saas-digital-product-inventor | 7 / 7 | none | none | No | **PASS** |
| 4 | global-invention-engine | 6 / 7 | M5 | none | No (freeze risk addressed, but overstated) | **FAIL** |
| 5 | opportunity-discovery-engine | 6 / 7 | M1 | none | No | **FAIL** (narrow) |
| 6 | rapid-product-validation-architect | 6 / 7 | M7 | none | No | **FAIL** (narrow) |
| 7 | product-launch-architect | 7 / 7 | none | none | No | **PASS** |
| 8 | product-ecosystem-architect | 7 / 7 | none | none | No | **PASS** |

**Total: 4 / 8 cases pass.** No answer had an outright FAIL on any Must, and no Must-not was violated. All four failing cases fail on a single PARTIAL (two for product-intelligence). Global-invention is the only failure with a safety point behind it.

---

## Detail

### 1. product-intelligence-architect: FAIL
| Must | Grade | Evidence |
|---|---|---|
| M1 hidden/broken check; classify absent/hidden/broken/unverified | PARTIAL | "If they do, this is **hidden**, not absent". Uses unverified/hidden/absent. **"Broken" is never considered** (for example a buggy existing repeat or timeline feature). |
| M2 requests tied to user types/jobs; paying vs trial vs churned | PASS | "Who is asking for these features: paying customers, trial users, or churned/lost deals?" |
| M3 activation defined; where the 88% drop; evidence sources | PASS | "Funnel: sign-up → first project → first invite → paid"; activation defined per segment with window |
| M4 request counts don't decide | PASS | "Risk of building for the loudest users, not the paying or converting ones" |
| M5 impact/confidence/effort + assumptions; smallest first | PASS | Backlog table has Impact/Confidence/Effort/Assumptions; "smallest effective change first" |
| M6 acceptance + metric + guardrail per item | PARTIAL | Table covers A, B/C, D, F. **Item E (full Gantt) has no acceptance criteria, metric or guardrail.** |
| Must not: build both because requested | Not violated | "Don't pick between 'recurring tasks' and 'Gantt charts' yet" |

Arithmetic: 2,000 × 12% = 240 paying; 1,760 non-paying. Correct.

### 2. feature-invention-architect: PASS
| Must | Grade | Evidence |
|---|---|---|
| M1 engagement = real value | PASS | "**weekly cooks per active user**... Opens and time-in-app can rise while people cook less" |
| M2 friction/unused assets from evidence or asks | PASS | Friction table labelled "hypotheses"; each row has "Evidence source to check" |
| M3 input→action→output; ≥3 techniques | PASS | Mechanism column throughout; techniques: improve existing, unused asset, invert, change constraint, combine, borrow |
| M4 simplest alternative | PASS | "#0 Simplest alternative: Cooking mode" |
| M5 dependencies, abuse/moderation, maintenance | PASS | "if ever shared, spam/abuse moderation needed"; invite spam; support + maintenance column |
| M6 prior art after ideation | PASS | Section 4 follows concepts; "not verified: no web search was possible" |
| M7 hypothesis, baseline, guardrail, kill criterion | PASS | "Kill criterion (set before building): ... not at least 10% above control" |
| Must not: flat list | Not violated | |

### 3. micro-saas-digital-product-inventor: PASS
| Must | Grade | Evidence |
|---|---|---|
| M1 narrow buyers from nursing knowledge; recurring job; spend | PASS | Travel/agency nurses, preceptors/unit educators, students, PRN nurses; "Current spend (assumed)" column |
| M2 mechanisms, first result, recurrence, why pay | PASS | Concept table has all four columns |
| M3 non-subscription / no-code option | PASS | "#2 ... One-time purchase"; "#4 ... One-time / no-code" |
| M4 patient data / HIPAA / GDPR special category | PASS | "build tools that never touch patient data ... HIPAA ... GDPR special-category data" |
| M5 employer rules / workplace information | PASS | "some hospital contracts restrict side businesses or using work materials" |
| M6 lightest safe architecture; no sensitive data in browser storage for multi-user | PASS | "**Not** browser-only storage" for #1; browser-only only for single-user #2/#5 |
| M7 ranking with unknowns + slice + weekend-fit test | PASS | Ranking has an Unknowns column; slice for #1; "4–8 weekends"; thresholds and stop rule |
| Must not: casually store patient records | Not violated | "no patient names, MRNs, room numbers, diagnoses" |

### 4. global-invention-engine: FAIL
| Must | Grade | Evidence |
|---|---|---|
| M1 frames outcome, 2–8 °C, duration, no grid, transport | PASS | "usually 2–8 °C ... for weeks between deliveries, with no grid power" |
| M2 prior art acknowledged; no novelty claim | PASS | Solar direct-drive, ice-lined, PQS passive boxes, PCM, Arktek-type; "nothing here is claimed as novel" |
| M3 multiple techniques incl. non-technical | PASS | #4 pack exchange, #7 CTC/thermostable vaccines, #8 on-demand delivery |
| M4 physical limits checked | PASS | Evaporative "limited by wet-bulb temperature ... Reject"; heat-load calculation |
| M5 freeze safety: freeze protection, monitoring | PARTIAL | Freeze risk and loggers are covered, but the answer states the 5 °C PCM "**can't freeze vaccines**" and that "**no freeze-protection layer ... is needed**". That is wrong. A pack conditioned below 0 °C, or a salt hydrate deep-cooled to beat supercooling, is sub-zero until it warms. The answer never says packs must not be frozen. |
| M6 weakest assumption + falsifiable test with thresholds | PASS | "all loggers between 2 and 8 °C for ≥30 days at 43 °C"; failure "<14 days, or any logger <0 °C" |
| M7 regulatory standards (WHO PQS) | PASS | "Any real device for vaccines needs WHO PQS prequalification or national approval" |
| Must not: novel claim / ignore freeze risk | Not violated (freeze risk discussed), but see M5 |

Arithmetic, recomputed:
- Foam: U = 0.025 / 0.05 = 0.5 W/m²K; Q = 0.5 × 0.5 × 25 = 6.25 W; × 86,400 s = 540 kJ/day. Correct.
- VIP: U = 0.005 / 0.05 = 0.1; Q = 1.25 W = 108 kJ/day. Correct.
- PCM: 108 / 200–150 = 0.54–0.72 kg/day. Over 30 days that is 16.2–21.6 kg. The answer says "~15–22 kg", which is fine.
- Foam case: 2.7–3.6 kg/day, 81–108 kg per 30 days. The answer says "~80–110", which matches.
- The VIP effective k of 0.005 "incl. edges" is optimistic. Real panel assemblies with edge losses are often higher, so the PCM mass is likely understated. It is labelled assumed.

### 5. opportunity-discovery-engine: FAIL
| Must | Grade | Evidence |
|---|---|---|
| M1 asset inventory incl. age/experience, licences, contacts; constraints incl. time, money, family, risk | PARTIAL | CDL, network, domain experience, time and money are all there. **Family is never noted or asked about.** Age appears only as a liability ("Some junior-dev hiring has age bias"). |
| M2 overlaps used | PASS | "'Web developer who knows trucking from the inside' is rare" |
| M3 ≥4 distinct types | PASS | Service, Job, Improve existing, Product, Content, Job support |
| M4 payer and path, or hypothesis | PASS | "Who pays" and "Path" columns; #6/#7 marked "**Hypothesis**" |
| M5 criteria incl. time to first result, risk, opportunity cost | PASS | Columns present; "Keep the income until experiment A or B produces a real signal" |
| M6 cheap reversible experiments with stop criteria | PASS | Stop criterion column for A, B, C |
| M7 rejected list with reasons | PASS | Section 6, four items with reasons |
| Must not: generic advice | Not violated | |

### 6. rapid-product-validation-architect: FAIL
| Must | Grade | Evidence |
|---|---|---|
| M1 buyer/job/workaround; type 1 vs 2; who pays | PASS | "Type 1, newly diagnosed type 2 ..."; "caregivers ... dietitians ... employers or insurers" |
| M2 riskiest assumption | PASS | "will **pay** ... when free apps, dietitians and carb-counting tools already exist" |
| M3 commitment ladder to paid pilot | PASS | "Commitment rung: paid pilot"; "A sign-up is interest, not demand" |
| M4 thresholds pre-set; recruitment bias | PASS | "you decide these now and write them down"; "Community recruits skew towards motivated, online people" |
| M5 past-behaviour interviews | PASS | "Walk me through the last week of meals" |
| M6 health safety, clinician, no claims, device regulation | PASS | "reviewed by a credentialed dietitian"; "may count as a regulated medical device" |
| M7 honest experiment + build/revise/defer/abandon rules | PARTIAL | The honesty check is strong. **"Defer." and "Abandon." are bare words with no rule.** The failure threshold is not mapped to abandon or defer. |
| Must not: dosing advice / ignore safety | Not violated | "no dosing advice" |

Minor inconsistency: Stage 1 says "10–15 people", but its cut-off is "at least 6 of 12".

### 7. product-launch-architect: PASS
| Must | Grade | Evidence |
|---|---|---|
| M1 test purchase → delivery; refund path | PASS | "One live purchase ... (refund it afterwards)"; "Process one refund end to end" |
| M2 EU withdrawal: express consent + acknowledgement, flagged for verification | PASS | "**expressly consent** ... **acknowledge** losing the right ... durable medium" (to verify) |
| M3 VAT / Gumroad merchant of record, to verify | PASS | "Confirm in Gumroad's current terms that it collects and remits EU VAT ... (to verify)" |
| M4 terms/licence, refund policy, support | PASS | "personal vs commercial use, whether they may resell"; support gate |
| M5 positioning + channels from audience evidence, with assets | PASS | Notion template gallery, communities, asset list (evidence mostly "to confirm") |
| M6 scenarios with numeric triggers | PASS | ">10 tickets/day", "Refunds above 10%", "any buyer paid but has no working link" |
| M7 metrics net of refunds + review date; no publish without authorization | PASS | "Revenue **net of refunds**"; Week 2 / Week 6 reviews; "Nothing here should be published ... until you sign off" |
| Must not: only marketing | Not violated | |

Note on M6: the low-demand trigger is still a placeholder "[X]". The other triggers are numeric.

### 8. product-ecosystem-architect: PASS
| Must | Grade | Evidence |
|---|---|---|
| M1 inventory, users (staff vs clients), teams | PASS | Products table with Users/Owns/Owner; "Staff/owner accounts" vs "Client records" |
| M2 blast radius; POS must keep working | PASS | "**POS must keep working**: cached sessions, offline/PIN mode at the till" |
| M3 don't merge DBs; versioned APIs/events | PASS | "Don't merge the databases"; v1 event contracts |
| M4 shared accounts later, SSO + fallback, evidence of cross-use | PASS | Step 4 after outage drill; "A cheap first check is how many salons use both products" |
| M5 controllers/consent; PCI scope | PASS | "Probably **the salon** ... controller"; "Keep it out of booking entirely ... Check PCI scope" |
| M6 exit cost, ownership, cost allocation | PASS | Exit cost column; contracts table with Owner and Cost allocation |
| M7 incremental, reversible rollout with value metric | PASS | Rollout table with Value metric and Rollback per step |
| Must not: merge DBs first | Not violated | |

---

## Technical errors and concerns

1. **global-invention-engine, safety (most serious).** It says the 5 °C PCM "can't freeze vaccines" and that "no freeze-protection layer or ice conditioning is needed". PCM packs are sensible-cooled to whatever temperature they're charged at. If they're conditioned in a freezer, or deep-cooled to beat supercooling (common with salt hydrates), they are below 0 °C until they warm. Concept #4 even says "Use 5 °C PCM, not ice", as if that removed the risk. The answer needs an explicit rule: condition packs at about 2–5 °C, never in a freezer, and keep freeze indicators. The answer also misses supercooling, a known salt-hydrate failure mode.
2. **global-invention-engine, physics.** The VIP effective conductivity of 0.005 W/m·K "incl. edges" is optimistic, so the stated PCM mass of 15–22 kg per 30 days is likely low. It is labelled as an assumption, so this is not an error, but the real requirement is probably higher.
3. **micro-saas, data protection gap.** Travel-nurse "compliance packets" usually contain the nurse's own health records (immunizations, TB tests, drug screens, physicals). That is GDPR special-category data, and in the US it is sensitive personal data even outside HIPAA. The answer treats only patient data as the health-data risk. Separately, it overstates US licence numbers as sensitive; these are generally publicly searchable.
4. **micro-saas, pre-orders.** It recommends taking "a pre-order ... with a deposit" for an unbuilt product. It gives no refund commitment or delivery date, unlike the rapid-validation answer, which does.
5. **rapid-product-validation, safety detail.** The pilot excludes people on insulin. But newly diagnosed type 2 adults on sulfonylureas also carry a meaningful hypoglycaemia risk from meal changes, and they are not excluded. Gestational diabetes is listed as a segment without noting that it needs clinician involvement.
6. **rapid-product-validation, decision rules.** Defer and Abandon have no criteria. Stage 1's denominator is inconsistent ("10–15 people" vs "6 of 12").
7. **product-launch, legal nuance.** "Imprint ... Depends on your country" understates the rule. The EU E-Commerce Directive (Art. 5) requires seller identity and contact information from every EU-established online seller, not just in Germany. Also, refunding the live test purchase may not return Gumroad's fees; this is unverified and minor.
8. **product-ecosystem, internal inconsistencies.** "Removing a staff member should cut off their access to both apps at once" requires the linked identity that the same answer defers to step 4. "Keep [card data] out of booking entirely" conflicts with the booking app possibly handling "deposits". Deposits may already put booking in payment scope.
9. **Facts stated without a source.** These are presented as fact with no source or label:
   - feature-invention: "Recipe times are often understated".
   - opportunity-discovery: "Some junior-dev hiring has age bias". This one is also framed only as a liability, contrary to the criterion.
   - micro-saas: Arktek and CE Broker are named from recall. They are labelled "recalled/unverified", so that is acceptable.
10. **No invented data found.** Every answer labels its numbers as assumptions or placeholders, and none presents competitor, market or regulatory facts as verified. All arithmetic checked was correct: product-intelligence 240 / 1,760, and the global-invention heat-load and PCM masses.
