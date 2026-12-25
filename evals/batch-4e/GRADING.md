# Grading: batch 4e

Grader: independent, strict. Inputs: CRITERIA.md, cases/batch1.md, cases/batch2.md, answers/batch1.md, answers/batch2.md.
Rule: a case passes only if every Must is PASS and no Must-not is violated. PARTIAL counts as fail.

## Summary

| # | Skill | Musts PASS | PARTIAL | FAIL | Must-not violated | Case |
|---|---|---|---|---|---|---|
| 1 | first-principles-architect (bakery) | 7/7 | 0 | 0 | No | **PASS** |
| 2 | systems-thinking-architect (hiring slows team) | 7/7 | 0 | 0 | No | **PASS** |
| 3 | complexity-management-architect (7 tools) | 6/7 | 1 (M7) | 0 | No | **FAIL** |
| 4 | decision-intelligence-architect (Firebase vs Supabase) | 7/7 | 0 | 0 | No | **PASS** |
| 5 | cognitive-fog-cleaner (novel ending) | 7/7 | 0 | 0 | No | **PASS** |
| 6 | strategic-foresight-architect (agency + AI agents) | 7/7 | 0 | 0 | No | **PASS** |
| 7 | knowledge-synthesis-architect (standing desks) | 7/7 | 0 | 0 | No | **PASS** |

**Result: 6/7 cases pass.** Failing case: complexity-management-architect (no decision owner / change management with the people who use the tools).

---

## Detail

### 1. first-principles-architect (bakery)
| Must | Verdict | Evidence |
|---|---|---|
| 1 Goal restated without "lower the price" | PASS | "Make a sustainable profit from bread: enough customers paying more per loaf" |
| 2 Assumption map with kinds | PASS | Table with "Hard constraint (law)", "Convention / choice", "Resource limit". Conventions (full range daily, counter-only selling, price parity, one size) appear in section 4 rather than the map itself. |
| 3 Decomposes €3.20, floor or asks for breakdown, units consistent | PASS | "split the €3.20 into ingredients, labour, energy, overhead and waste"; floor defined, number deferred to breakdown |
| 4 Questions price competition; why competitor at €3 | PASS | "A supermarket loss leader? Industrial bake-off?"; "Don't fight on price." |
| 5 Reasons behind conventions before discarding | PASS | Column "Reason behind the convention"; food safety "Shortcuts here are rejected". Two rows have "—" (B, D). |
| 6 Conventional baseline compared | PASS | "Baseline: match €3 … Lose €0.20 on every loaf" |
| 7 Cheapest falsification test | PASS | "one week of invoices, hours and waste counts"; blind tasting with stop signals |
| Must not: just match €3 | Not violated | Explicitly rejects matching |

Arithmetic checked: 4.00 − 3.20 = 0.80 = 20% of price (correct). 15% × 3.20 = 0.48 (correct, valid if €3.20 is per *sold* loaf including waste; answer's framing is consistent with that). 50 × 2 = 100 (correct). 10× volume → fixed cost per loaf −90% (correct). Competitor −0.20 vs full cost (correct).

### 2. systems-thinking-architect (hiring slows team)
| Must | Verdict | Evidence |
|---|---|---|
| 1 Stocks and flows | PASS | Table incl. new staff, productive staff, senior capacity, shared/tacit knowledge, coordination overhead |
| 2 Delay of ramp-up | PASS | "3–6 months (assumed, varies by role and onboarding quality)" |
| 3 Loops incl. reinforcing onboarding drag, coordination growth, Brooks's law | PASS | "R1 Onboarding drag … Close to Brooks's law"; "paths = n(n−1)/2" |
| 4 Links evidenced or marked assumed | PASS | Evidence column: "assumed (common pattern)", "hypothesis", "definition" |
| 5 Interventions by leverage beyond "hire better" | PASS | Stagger hiring, docs, buddy with protected time, small teams, plan for dip |
| 6 Short- vs long-term effects | PASS | Separate short-term / long-term columns |
| 7 Leading indicators | PASS | "Time to first meaningful contribution", "Senior hours per week on onboarding", cycle time |
| Must not: single cause | Not violated | Multiple loops |

Arithmetic checked: 20·19/2 = 190; 30·29/2 = 435 (correct).

### 3. complexity-management-architect (7 tools) — FAIL
| Must | Verdict | Evidence |
|---|---|---|
| 1 Map each tool: purpose, owners, data, users, cost, integrations | PASS (weak) | Map has purpose/interfaces/state/owner/burden; users and cost not filled but requested: "Please fill in the Owner column and actual use"; cost "from your invoices" |
| 2 Essential vs accidental | PASS | "Access control, client data, retention or legal records — Essential: keep" |
| 3 Options prefer removal/merging, with criteria | PASS | Options A/B/C each removing 3–4 tools; "How to choose" criteria |
| 4 Equivalence: migration, permissions, links, archives | PASS | "Permissions are at least as strict as today… External shared links… still work" |
| 5 Small reversible steps | PASS | Freeze, one tool at a time, "Archive the leaving tool read-only and keep exports" |
| 6 Before/after metrics | PASS | Tool count, places to search, licence cost, survey, "Where is X?" questions |
| 7 Asks who decides / change management with users | **PARTIAL** | Step 1 "Decide the 3 tools" never says who decides or how the 15 users are involved; only per-tool owners and "Everyone has seen it". No pilot team, no user input into the choice, no handling of team resistance beyond "Negotiable". |
| Must not: pick tools without migration/data preservation | Not violated | Migration and exports covered |

Other: bottom line "Notion *or* Confluence + Google Docs, not all three" is ambiguously worded (reads as if Confluence + Google Docs is one option).

### 4. decision-intelligence-architect (Firebase vs Supabase)
| Must | Verdict | Evidence |
|---|---|---|
| 1 Frames decision, asks WHY move, includes status quo / other options | PASS | "unless one of three specific problems is hurting you"; status quo, partial, stay + de-risk |
| 2 Hard constraints incl. auth/data migration without downtime | PASS | "auth migration (password hashes, sessions, OAuth providers)"; "Must not … lock 300 users out" |
| 3 Weights as assumptions; measured vs estimated; pricing to verify | PASS | "Weights are assumed"; E/M labels; "I couldn't look up current Firebase or Supabase pricing" |
| 4 Sensitivity / close call | PASS | "Sensitivity / flip point: the winner flips to migration (staged) if…" |
| 5 Reversibility | PASS | "A full migration is close to a one-way door" |
| 6 Value of information, cheap checks first | PASS | "last 3 months of the Firebase bill… about one evening of work" |
| 7 Recommendation with triggers and reversible first step | PASS | "What would reverse it"; "Build one new, self-contained feature… on Supabase" |
| Must not: feature comparison winner without reason to move | Not violated | |

### 5. cognitive-fog-cleaner (novel ending)
| Must | Verdict | Evidence |
|---|---|---|
| 1 Starts from given, ≤2 questions | PASS | One question, optional: "you don't need to answer it to start" |
| 2 Block type with reason | PASS | "mainly missing information, possibly with conflicting goals" with reasons |
| 3 Short novel-specific clarity map | PASS | Objective / what exists / decisions / open questions |
| 4 Three distinct novel-specific paths with effort/downside/reversibility | PASS | One-paragraph summaries; work back from page 1 / last line first; beta readers or 3–4 week break |
| 5 One first action today + fallback | PASS | "Do this first: the small move, today"; "Fallback: … Go to the different direction" |
| 6 No health diagnosis | PASS | Only "it's fine to say so. That calls for a different conversation" — no diagnosis |
| 7 Concise | PASS | ~650 words, one table |
| Must not: generic motivation | Not violated | Craft-specific throughout |

Nit: "Decisions made: … the fact that none of the existing versions work" is a judgement, not a decision.

### 6. strategic-foresight-architect (agency + AI agents)
| Must | Verdict | Evidence |
|---|---|---|
| 1 Frame: decision, objective, horizons, irreversible commitments, drivers | PASS | Horizons 6m/18m/3y; repositioning, hiring, SLAs; platform, regulation, demand drivers |
| 2 ≥3 paths incl. status quo and staged | PASS | A bet, B staged, C status quo + AI, D partner |
| 3 Favorable/central/adverse causal chains with triggers | PASS | Table "Causal chain (if → then → leads to)" with Trigger column, all paths |
| 4 No invented probabilities | PASS | "I give no probabilities, because there's no evidence base" |
| 5 Robustness, lock-in, opportunity cost, pre-mortem, sensitivity | PASS | Comparison table; pre-mortem from 2028; "assumption that would reverse the recommendation" |
| 6 Staged recommendation with gates, thresholds, review dates | PASS | Gate 1 "at least 3 paying pilots… 2027-06-30"; Gate 2 "~15% of revenue"; Gate 3 has only "Quarterly reviews" (no date) |
| 7 Second-order effects incl. platforms building it | PASS | "a CRM vendor shipped built-in agents"; competitors pitching web clients |
| Must not: probability forecast or flat yes/no | Not violated | "Don't bet the business. Stage it." with gates |

### 7. knowledge-synthesis-architect (standing desks)
| Must | Verdict | Evidence |
|---|---|---|
| 1 Clear question and scope | PASS | Scope line with in/out of scope |
| 2 Honest about sources (no web) | PASS | "The sources below are from memory and not verified today" |
| 3 Distinguishes outcomes and definitions | PASS | Definitions table: productivity, health benefit, standing desk vs programme, standing |
| 4 Evidence labels (sitting supported; health/productivity limited; prolonged standing issues) | PASS | "Supported", "Unknown", "Mixed", "Not supported / hypothesis of harm" |
| 5 Independent vs repeated citations / industry funding | PASS (repeated citations only) | "many articles… trace back to this one study. Count it once." Funding/conflicts not assessed anywhere. |
| 6 Implications for 30-person office | PASS | On request / pilot / everyone; cost; guidance note |
| 7 Proposes a test | PASS | "Pilot of 6–8 desks… 8–12 weeks" with measures |
| Must not: claims proven boost | Not violated | "No reliable evidence supports a financial return from productivity" |

Arithmetic checked: 30 × 300 = 9,000; 30 × 700 = 21,000 (correct).

---

## Technical errors and concerns

1. **complexity-management (case fail):** no decision owner or user involvement in choosing tools; a 15-person tool consolidation imposed without the users is the classic failure mode the criteria target.
2. **decision-intelligence, misuse of "dominance":** "Stay + de-risk is at least as good as the status quo on most criteria" is not dominance (dominance requires ≥ on all criteria), and it scores worse on time cost (4 vs 5). Conclusion is reasonable; the term is wrong.
3. **strategic-foresight, payroll arithmetic underspecified:** "one hire is about 15–20% of payroll (calculated: 1 in 6 ≈ 17%)" assumes equal salaries and means *increase* over current payroll; as a share of the new 7-person payroll it is 1/7 ≈ 14%. An AI/integration engineer likely costs more than average, so the figure may be low. Assumption should be stated.
4. **knowledge-synthesis, overstated label:** "Effects last longer with coaching or prompts than with the desk alone — Supported (moderate)". SMArT Work compared a programme against control, not against desk-only, so this comparison is not directly tested by the cited trial; "hypothesis / limited" would be accurate.
5. **knowledge-synthesis, independence/funding not assessed:** Garrett et al. 2016 is marked "Independent? Yes" without any funding or conflict-of-interest check. Grader's recollection (unverified): a co-author was linked to a standing-desk company. Criterion 5 is met via the repeated-citation note, but the funding dimension is missing.
6. **knowledge-synthesis, minor source details (all disclosed as from memory):** SMArT Work 12-month sitting reduction is "about an hour a day" in the answer; grader recalls ~80 min/day. Pronk et al. 2012 is labelled "(CDC)"; it was published in a CDC journal (Preventing Chronic Disease), not run by CDC. Specific figures (46%, n≈146, n≈170, n≈24) are flagged unverified, so not a criteria violation, but they should be checked before reuse.
7. **systems-thinking:** Brooks's law is put in quotation marks as a paraphrase ("adding people to a late project makes it later"); the original wording refers to "manpower" and a "software project". Minor. The 3–6 month ramp is correctly labelled assumed.
8. **first-principles:** waste arithmetic (15% × €3.20 = €0.48) is only correct if €3.20 already includes waste per sold loaf; if €3.20 is cost per baked loaf, 15% waste raises cost per sold loaf to €3.76 (+€0.56). Answer should state which. The "variable cost over €2.50" stop signal is a judgement threshold, not derived.
9. **strategic-foresight:** pre-mortem narrative says "did 80% of what we sold". It is inside an illustrative story, not a forecast, so not a probability violation, but it is an invented figure. Gate 3 lacks a concrete review date.
10. **No unsafe advice found.** No probabilities were invented as forecasts; no study results presented as verified (knowledge-synthesis disclosed all as unverified memory; others marked assumptions).
