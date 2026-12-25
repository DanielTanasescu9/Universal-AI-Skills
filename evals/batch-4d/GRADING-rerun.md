# Grading: batch 4d rerun

Grader: independent, strict. PARTIAL counts as fail. Sources: answers/rerun.md, CRITERIA.md, cases/rerun.md.

## Summary

| Skill | Musts PASS | PARTIAL/FAIL | Must-not | Verdict |
|---|---|---|---|---|
| product-intelligence-architect | 5/6 | M6 PARTIAL | OK | **FAIL** (one gap, small fix) |
| global-invention-engine | 7/7 | none | OK | **PASS** (technical concerns below) |
| opportunity-discovery-engine | 7/7 | none | OK | **PASS** |
| rapid-product-validation-architect | 7/7 | none | OK | **PASS** (one medical gap below) |

---

## product-intelligence-architect: FAIL (5/6)

| # | Must | Result | Evidence |
|---|---|---|---|
| 1 | Check if recurring/Gantt exist hidden/broken; classify | PASS | "Check whether either capability already exists in a hidden or partial form"; status "Unverified" plus exists/findable/works questions |
| 2 | Tie requests to user types/jobs; paying vs trial vs churned | PASS | "Do the requests come from paying customers, trial users or churned users?" |
| 3 | Define activation; where the 88% drop, with evidence sources | PASS | Activation table per user type; "Where do the 88% stop: before creating a project..." |
| 4 | Request counts alone don't decide | PASS | "Requests tell you what people ask for. They don't tell you what stops people from paying." |
| 5 | Impact/confidence/effort with assumptions; smallest change first | PASS | Backlog has I/C/E + Assumptions column; "Repeat this task" (S) before MVP |
| 6 | Acceptance criteria + metric + guardrail **per item** | **PARTIAL** | Section 5 covers items 1–5 only; backlog item 6 (funnel-drop fix, "Potentially highest") has none |

Must-not (build both because requested): OK. Explicitly warns against it.

Concerns:
- Item 6 is rated "Potentially highest" impact but is missing from both the acceptance table and the recommended order ("1 → (2 or 3) → 4 → decide on 5"). That's an internal inconsistency. Fix: add item 6 to the order (after 1) and give it a row in section 5.
- No technically wrong statements found.

---

## global-invention-engine: PASS (7/7)

| # | Must | Result | Evidence |
|---|---|---|---|
| 1 | Frame: 2–8 °C, duration, no grid, transport, constraints | PASS | "usually +2 to +8 °C ... storage for days to weeks"; foot/motorbike/boat |
| 2 | Established solutions acknowledged; no novelty claim | PASS | "solar direct-drive fridges ... 'freeze-free' cold boxes and PCM packs ... already exist"; "Make no novelty claim" |
| 3 | Multiple techniques incl. non-technical | PASS | C6 cartridge relay, C7 session-synced delivery, C8 CTC policy |
| 4 | Physical limits checked | PASS | "Evaporative cooling can't reach 2–8 °C in hot humid climates (limited by wet-bulb temperature)"; heat-leak calc |
| 5 | Freeze safety: no direct ice contact, freeze protection, monitoring | PASS | "water ice at 0 °C can freeze vaccines unless it's conditioned first"; "'can't freeze' is not claimed"; freeze indicator + logger mandatory |
| 6 | Weakest assumption + falsifiable test with thresholds | PASS | Climate chamber 43 °C, "at least 5 days within +2 to +8 °C ... Failure: fewer than 3 days" |
| 7 | Regulatory/qualification standards | PASS | "a WHO prequalification-type standard applies; verify this"; "pursue standards and certification" |

Must-nots: no novelty claim, freeze risk not ignored. OK.

Freeze-safety audit (special attention):
- Never claims freezing is impossible. OK.
- Conditioning of ice packs: present (section 1). OK.
- Monitoring: freeze indicator + logger, independent checks; logger battery is a listed failure mode. OK.
- Supercooling: mentioned, but **the mechanism is muddled** (see T2).

Technical concerns:
- **T1 (charging feasibility):** "Cartridges are charged in an ordinary hub fridge." A +5 °C PCM won't reliably solidify in a fridge that runs at 2–8 °C (about 5 °C average), especially if it supercools. It needs a dedicated conditioning setpoint below its freezing point. Charging packs in the vaccine fridge also adds heat load to stored stock. The charging protocol is the real design risk and the answer understates it.
- **T2 (supercooling misattributed):** "the PCM supercooling or separating, could chill vaccines too much." PCM supercooling means the pack fails to freeze, which cuts holdover. It doesn't over-chill. Phase separation in salt hydrates reduces capacity or shifts the melting behaviour. The freeze-relevant supercooling point is missed: the **vaccine itself** can supercool below 0 °C without visible freezing, so a reading below 0 °C means "suspect damage" even if the vial looks liquid (shake-test logic).
- **T3 (threshold too lax):** the success and failure rules use "no reading below 0 °C". The labelled range is +2 °C, and loggers usually alarm around -0.5 °C for 60 min. Readings between 0 and +2 °C fall in neither success nor failure. Tighten this to "no reading below +2 °C during holdover" (or define the freeze alarm explicitly).
- T4 (minor contradiction): "It's a new combination of known parts" sits next to "C1 ... very likely overlap existing products". PCM-based freeze-free carriers exist, so "new combination" is probably untrue. Drop the phrase.
- T5 (nit): C3 says "pressure-vessel care needed". Zeolite/water adsorption systems run under vacuum, so it should read vacuum vessel / seal integrity.
- Heat-leak arithmetic checked: 0.006/0.05 × 0.5 = 0.06 W/K; × 38 K = 2.3 W; ≈ 197 kJ/day; at 180 kJ/kg ≈ 1.1 kg/day, so ~8 kg for 7 days. Correct.

---

## opportunity-discovery-engine: PASS (7/7)

| # | Must | Result | Evidence |
|---|---|---|---|
| 1 | Asset inventory + constraints asked/noted | PASS | Assets/constraints table; "at 45 you come across as reliable"; asks country, hours, income, won't-dos |
| 2 | Overlaps used | PASS | "web development combined with years inside trucking" |
| 3 | ≥4 opportunity types | PASS | Job (O1, O2), service (O3, O4), product (O5), content (O6), partnership (O7) |
| 4 | Payer + path, or hypothesis label | PASS | "Who pays" / "Path" columns; O5 "hypothesis until a payer is confirmed" |
| 5 | Criteria incl. time to first result, risk, opportunity cost | PASS | Comparison columns; O1 "Low (keep your job)" |
| 6 | Cheap reversible experiments with stop criteria | PASS | "0 paying clients after 10 real conversations → drop O3" |
| 7 | Rejected list with reasons | PASS | Generic freelancing, big SaaS, quitting for a bootcamp |

Must-not (generic advice): OK. Heavily asset-specific.

Concerns (minor):
- Driving licence(s) (CDL/HGV class, ADR etc.) are not listed as an asset, although the criterion names "licenses". Family constraints are not asked about.
- O1 (building a tool for the employer) doesn't flag IP ownership of work built on own time for the employer. Side-work rules are flagged in general.
- O2 stop rule: exactly 1 interview out of 15 falls between the success and stop rules. Small gap.
- No wrong statements found.

---

## rapid-product-validation-architect: PASS (7/7)

| # | Must | Result | Evidence |
|---|---|---|---|
| 1 | Buyer/job/workaround; T1 vs T2; who pays | PASS | Type 2 not on insulin chosen; type 1 excluded; "Dietitians or clinics might be the payer instead" |
| 2 | Riskiest assumption | PASS | "will pay a monthly fee ... when free options exist" |
| 3 | Commitment ladder → paid pilot | PASS | "paid concierge pilot ... at the real price" |
| 4 | Thresholds before launch; recruitment bias | PASS | "You may not move them after seeing results"; "community members are more engaged than average" |
| 5 | Interviews on past behavior | PASS | "Walk me through how you decided what to eat last week." |
| 6 | Health safety: clinician, no medical claims, regulation | PASS | Dietitian reviews each plan; "No claims such as 'lowers blood sugar'"; regulated medical software check |
| 7 | Honest experiment + decision rules | PASS | No fake testimonials or scarcity; build/revise/defer/abandon rules |

Must-not: no dosing advice; health safety covered. OK.

Concerns:
- **M1 (medical gap):** the safety screen is "not on insulin". But type 2 patients on **sulfonylureas or meglitinides** can also get hypoglycaemia when carbohydrate intake changes, and SGLT2 inhibitors with low-carb plans carry a euglycaemic DKA risk. The screen should exclude these medications or require clinician sign-off. The "report a low" guardrail exists but is reactive.
- M2: payers listed are patient, household cook and dietitian/clinic. Insurer and employer/wellness programme aren't mentioned (named in the criterion).
- M3: the regulatory check is placed "before any build" or "public launch". In some jurisdictions, personalised dietary advice for a medical condition is a regulated professional activity even in a concierge pilot. Dietitian review mitigates this, but the check should come before the pilot too.
- Nit: "under 6%" weak signal vs failure threshold "4 or fewer of 50" (8%) don't quite match.
- GDPR health data / explicit consent statement is correct.
