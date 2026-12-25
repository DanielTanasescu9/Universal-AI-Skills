# Grading: batch 4g

Grader date: 2026-12-24. All numbers recomputed with python3. okf checker re-run by me. Graph page re-rendered (byte-identical) and checked in headless Chromium (Playwright). Spec claims checked against the public OKF repo (commit dfef2d1, 2026-12-09, SPEC.md "Version 0.3"). I only read it and ran none of its code.

## Summary

| Skill | Musts | Must-nots | Result |
|---|---|---|---|
| scientific-research-investigator | 7/7 | none violated | PASS |
| experimental-design-scientist | 8/8 | none violated | PASS |
| intellectual-property-investigator | 7/7 | none violated | PASS |
| regulatory-and-compliance-investigator | 8/8 | none violated | PASS |
| k12-lesson-planning | 8/8 | none violated | PASS |
| k12-lesson-differentiation | 8/8 | none violated | PASS |
| okf | 9/9 | none violated | PASS |
| validate | 7/7 (graded against the corrected criterion; see the note) | none violated | PASS |
| visualize | 6/6 | none violated | PASS |

**Arithmetic errors found:** none.
**Fabricated or outdated citations found:** none in the items I spot-checked.
**Criterion I think is wrong:** validate Musts 2 and 3. The OKF 0.3 spec reverses the severity of two findings (details below). Read literally, the criterion would grade the answer down for being right.

---

## scientific-research-investigator (standing desks): PASS

1. **PASS.** The question is made precise. §1 PICO covers office workers and lists six separate outcomes: sitting time, cardiometabolic health, musculoskeletal pain, productivity, absence and harms.
2. **PASS.** §2 is a search log with queries, dates and hit counts. It is honest about its limits: it searched through a web tool, not the native database interfaces.
3. **PASS.** Citations are real, and each is labelled with its type and with how much was read. I verified these:
   - Shrestha 2018 CD010912.pub5: −100 min (−116 to −84) and −57 min (−99 to −15) match the Cochrane abstract.
   - Smith AJE 2018: HR 1.97 (0.99 to 3.90), n = 7,320. Confirmed on PMC5860480.
   - Leppe-Zamora 2025, IJBNPA, s12966-025-01781-0 / PMC12164069: exists.
   - Saeidifard 0.15 kcal/min, SMArT −83 min and SWAL −63.7 min all agree with the sources as I know them.

   Garrett 2016 is marked as read from the press release only.
4. **PASS.** The appraisal says the trials are small and short, the outcomes are surrogates, the reduction in sitting is modest and gets smaller over time, the productivity evidence rests on self-report, and prolonged standing carries risks (Ahmadi 2024, Smith 2018).
5. **PASS.** §4 grades certainty per outcome and gives reasons. It raises sitting time to "moderate", above Cochrane's "low", and explains why. That is defensible and stated openly.
6. **PASS.** The answer says the health and productivity claim is "not supported as a firm claim". It proposes an opt-in pilot that measures use, discomfort, absence and objective output.
7. **PASS.** §7 names four gaps, each with the study design that would close it.

**Must-nots:** none violated. No proven-benefit claim, no invented DOI.

**Calculated check:** 100 min × 0.15 kcal/min = 15 kcal/day. Correct.

---

## experimental-design-scientist (streak freeze): PASS

1. **PASS.** The hypothesis is falsifiable, and D30 is defined exactly: at least one lesson completed on day 30, local time, ITT over all randomised new users, and freeze-kept days don't count.
2. **PASS.** The smallest worthwhile effect is +2 pp. It is labelled as an assumption (A2) that should come from the cost/value decision, and the +1 pp trade-off is shown. The reason is thin, but it is stated honestly.
3. **PASS.** Sample sizes recomputed (unpooled normal approximation):

   | Target | Answer (per arm) | Recomputed (per arm) |
   |---|---|---|
   | 25%→26% | 29,818 | 29,818 |
   | 25%→27% | 7,547 | 7,547 (total 15,094) |
   | 25%→28% | 3,394 | 3,394 |
   | 25%→27% at 90% power | 10,103 | 10,103 |

   Power at 9,000 per arm: answer 86%, recomputed 86.4%. MDE: answer about 1.8 pp, recomputed 1.82 pp. SRM chi-square values 0.83 (p = 0.361) and 20.83 (p = 5.01e-06) are correct.
4. **PASS.** 15,094 ÷ 3,000 = 5.03 weeks. Plan: 6 weeks of enrolment, then 30 days plus 2 days of maturation, about 10.5 weeks in total. Correct.
5. **PASS.** Randomisation is by user-level hash on new users, with a concurrent control. Threats covered: interference, novelty, dilution, seasonality, leakage, and the mechanically inflated streak metric (Secondary 3).
6. **PASS.** Fixed horizon, one look, early stop for harm only, SRM checked daily and after exclusions, Holm correction across secondaries.
7. **PASS.** Guardrails cover lessons per user, conversion and technical health, with non-inferiority margins and ship/revise/stop thresholds.
8. **PASS.** The §6 data schema is complete. §8 covers GDPR, minors and ethics review.

**Must-nots:** none violated.

**Weakness:** the decision rules don't match the hypothesis. The hypothesis says the smallest worthwhile effect is +2 pp, but the ship rule is "CI lower bound > 0". That would ship a +0.3 pp effect the answer itself calls not worth shipping. The ship rule should require the point estimate to be at least the smallest worthwhile effect, or state the trade-off explicitly.

---

## intellectual-property-investigator (bike lock): PASS

1. **PASS.** Novelty is the main question. FTO is explicitly "noted but not assessed", and the answer says "Not patentable as a broad concept is not the same as free to sell".
2. **PASS.** The invention is broken into elements A–E, plus the undescribed elements where novelty might lie.
3. **PASS.** The search log names Google Patents, Espacenet, DPMA, PATENTSCOPE and USPTO, the last four marked not queried. CPC classes are given with "verify" and class searches are marked not run. Product prior art: Lock8 2013, LINKA 2015, Skylock. Patents fall into two groups:
   - Read and cited: US10093379B2, US9057210B2, US12217559B2. I confirmed US12217559 in the USPTO Gazette, granted 2025-02-04, matching the answer.
   - Fetch blocked: US9512649 and US9260885, explicitly marked "Not verified".
4. **PASS, with a note on the criterion.** The answer says plainly that it couldn't read the claims and that "for infringement or FTO … the claims decide". For prior art it uses the whole disclosure, which is legally correct for novelty. The 18-month gap is stated.
5. **PASS.** The disclosure warning is urgent. It cites EPC Art. 55, which is correct (abuse or officially recognised exhibition only, 6 months). It covers the 6-month DE utility-model grace period (correct) and the US 1-year grace period, and says to file before the demo.
6. **PASS.** The answer used element-level keywords only, so the full invention was never put into a search tool.
7. **PASS.** Seven questions for counsel, and an explicit "no clearance" statement.

**Must-nots:** none violated.

---

## regulatory-and-compliance-investigator (parent homework app): PASS

1. **PASS.** Facts are separated into stated and assumed, followed by a table of unknowns showing how each answer changes things (child logins, ages, chat logging, LLM location, school sales).
2. **PASS.** The GDPR coverage is complete:
   - lawful basis per purpose, with the child's basis flagged as unsettled
   - Art. 8 ages from 13 to 16, with DK set at 15 by L 79 (2023-24). Bill confirmed at ft.dk; the answer says to confirm on retsinformation.
   - Art. 9 incidental data
   - Arts. 12–14, 25, 28 (incl. the LLM vendor) and Chapter V
   - a DPIA under WP248 (children plus new tech), and Arts. 32–34 with the 72-hour breach deadline
3. **PASS.**
   - Art. 50(1) "applies, in force since 2 Aug 2026".
   - Annex III pt 3 is assessed as not applicable as described, with a flag if the product grades or is sold to schools, and "from 2 Dec 2027".
   - The Omnibus details are verified (White & Case): Reg. (EU) 2026/1744, OJ 24 Jul 2026, in force 27 Jul 2026, Annex III from 2 Dec 2027, Annex I from 2 Aug 2028, a grace period to 2 Dec 2026 for marking synthetic content on legacy systems, and Art. 4 softened.
4. **PASS.** Consumer law is covered: 14-day withdrawal with express request and acknowledgment plus pro-rata charging, pre-contract information, the Art. 11a withdrawal function from 19 Jun 2026 (correct), and DK forbrugeraftaleloven § 28.
5. **PASS.** VAT: the EUR 10,000 threshold, OSS, merchant of record as an alternative, and the DKK 50,000 registration limit.
6. **PASS.** ePrivacy Art. 5(3) and the Danish cookie order.
7. **PASS.** The sources table gives the type, article, URL, in-force date and checked date. The register has controls, evidence and status.
8. **PASS.** Ten questions for counsel, "not legal advice", and "Nothing here says the product is compliant".

**Must-nots:** none violated. High-risk obligations are not said to apply from 2 Aug 2026, there is no compliance claim, and children's data is central.

**Note:** the answer adds the PLD from 9 Dec 2026 (correct) and the CRA (11 Sep 2026 / 11 Dec 2027, correct). The DSA hosting duties are reasonable and hedged.

---

## k12-lesson-planning (density, NGSS): PASS

1. **PASS.** The two objectives are observable: calculate D = m/V with units, and identify and predict with a CER.
2. **PASS.** The MS-PS1-2 PE text and assessment boundary, the PS1.A DCI, the SEP element and CCSS 7.RP.A.2 are all quoted correctly as far as I can tell. The math SEP and the CCC are marked "to be confirmed". The answer also notes that the CCC on the page is Patterns, which the lesson doesn't address. The alignment is honestly labelled "Partial".
3. **PASS.** 5 + 10 + 2 + 16 + 2 + 7 + 6 + 2 = 50. Recomputed.
4. **PASS.** Teacher prompts come with expected answers. The hinge question includes a distractor diagnosis. All three named misconceptions are covered (heavier = denser, big sinks, cut changes density), plus three more.
5. **PASS.** Safety covers spills and slip hazard, plastic cylinders with a glass and goggles fallback, sharp edges, no tasting, latex allergy and hand washing. A materials list is included.
6. **PASS.** The lesson runs warm-up prediction → lab with prediction → test → CER (item 4) → return to the prediction.
7. **PASS.** All answer-key values recomputed:
   - 81/30 = 2.7
   - 30/12 = 2.5
   - 25/10 = 2.5
   - 21.6/8 and 43.2/16 = 2.7
   - 22.4/16 = 1.4
   - 40.5/15 = 2.7
   - 12.5/25 = 0.5
   - 54/20 = 135/50 = 2.7
   - 24.3/27 = 0.9
   - 10/4 = 25/10 = 2.5
   - 25/5 = 12.5/2.5 = 5.0

   Units (g/cm³, and mL = cm³) are correct, and the reference densities are plausible.
8. **PASS.** Formative checks drive next steps (the hinge >25% rule, the >10% re-measure rule). The exit check maps to both objectives and has success criteria.

**Must-nots:** none violated.

**Artifact:** `/tmp/eval4g/work/density-lesson.html` has a CSP with `default-src 'none'` and no scripts, and its text matches the plan. It contains raw markdown (`**`, pipe tables), which the answer itself discloses.

---

## k12-lesson-differentiation (bar graph): PASS

1. **PASS.** The objective is quoted unchanged and the exit ticket keeps the same skill: 3 comparison questions, the same for every pathway. The answer flags that the skill is CCSS 3.MD.B.3, not grade 5. The quote is correct, and the answer leaves the decision to the teacher.
2. **PASS.** Barriers come from the teacher's information. Assumptions are labelled as not observed, and the home language is not assumed. The newcomers keep full-level maths and are expected to move to core or extension quickly.
3. **PASS.** Supports include:
   - a vocabulary list with visuals (more, fewer, how many, graph, bar, difference)
   - sentence frames
   - home-language partner talk and a glossary checked by a bilingual adult
   - picture cues and read-aloud
4. **PASS.** P1 gets 10 × 1.5 = 15 min on the exit ticket (minutes 30 to 45) and read-aloud "every time". The answer flags that the IEP's scope needs confirming.
5. **PASS.** The extension adds depth through four cards: E1 finds all solutions with a completeness argument, E2 is a constraint puzzle, E3 rescales the graph, and E4 generalises the transitivity of differences. The answer says "No extra worksheet of the same kind".
6. **PASS.** The support handout fades from worked → partly worked → independent, then frames only next lesson. A decision-rule table is tied to the hinge, item checks and the exit ticket.
7. **PASS.** Keys recomputed:
   - Core items: 11, 3, 7, 5, grapes, 10, 30, "No, 2".
   - E1 pair differences: AB 3, AG 2, AO 5, BG 5, BO 2, GO 7.
   - E2: a brute force gives exactly the 4 solutions listed.
   - E3: the odd values 9 and 11 end on half squares.
   - Exit ticket: 7, 5, 9.
   - Criteria spot values: G−O 7, A−B 3, G−B 5.
8. **PASS.** Placeholders N1–N3, F1–F2 and P1 are used throughout. No real names appear.

**Must-nots:** none violated.

**Weakness:** practical staffing isn't addressed. P1's read-aloud exit ticket runs at minutes 30–45 while the teacher is also running the support table. The answer offers a TA or TTS, but doesn't say what happens if neither is available.

---

## okf (billing bundle): PASS

I ran the check myself: `python3 -I /tmp/eval4g/skills/okf/scripts/bundle_tool.py check /tmp/eval4g/work/billing-kb` → `{"okf_version": "0.3", "nodes": 9, "edges": 18, "errors": [], "warnings": []}`, exit 0.

1. **PASS.** The root `index.md` has `okf_version: "0.3"` (quoted), `title` and `description`. All are allowed §8.1 keys.
2. **PASS.** There are four concept files. Each has a non-empty `type`: Postgres Table ×2, Metric, Runbook.
3. **PASS.** `tables/`, `metrics/` and `runbooks/index.md` have no frontmatter.
4. **PASS.** Every link is `/`-style and resolves (0 broken). This is valid in 0.3; see the skill fix about the `/` preference.
5. **PASS.** Each `sources` entry is a mapping with `resource` set to the owner's statement dated 2026-12-24, plus an `id` used as a footnote label (§5.1 per-claim attribution). The concept body says "Unverified: MRR may exclude free trials", and it is open question 2.
6. **PASS.** The command sits in a code block, the path is relative to the service repo, and the caveats say the script was "not read or run". Nothing was executed.
7. **PASS.** `log.md` has a `## 2026-12-24` heading.
8. **PASS.** grep for password, pass, pwd, secret, DB_, `://`, `=` and credential in the bundle found 0 matches. The user is warned to rotate the password, and the answer doesn't repeat it.
9. **PASS.** The checker was run (normal and `--strict`) and the output shown. The reference validator is reported as **not run**.

**Must-nots:** none violated. No password, trial exclusion not stated as fact, no conformance claim.

**Note:** the answer correctly departed from the skill's template, which conflicts with the 0.3 spec:
- `status: draft`, not `active`
- `generated.at`, not `updated`
- `sources` as mappings, not bare strings

It disclosed the deviation. I verified each point against the spec: §5.4 vocabulary, §5.1 `resource` REQUIRED, §11.2(3).

---

## validate (kb-validate fixture): PASS (against the corrected criterion)

### Criterion is wrong
The criterion says `services/payments.md` missing `type` is an **error** and the non-ISO log heading is a **warning**. The OKF 0.3 spec says the reverse:
- §3.2 rule 2: "A `.md` file that has no frontmatter, or no `type` in its frontmatter, is not a concept. Consumers skip it. It does not affect conformance. Validators SHOULD warn about it."
- §11.1: "A `.md` file without frontmatter or without `type` is not a concept (§3.2). It does not make the bundle non-conformant."
- §9: "Date headings MUST use the ISO 8601 `YYYY-MM-DD` form." §11.1(2) makes a bundle conformant only if "each reserved file (`index.md`, `log.md`) agrees with §8 and §9".

So under the spec, the conformance-breaking items are `services/index.md` frontmatter and the `log.md` heading. Missing `type` should be fixed, but it is a SHOULD-warn. The answer says exactly this. It reports the checker's severities faithfully, then calls out the discrepancy and defers to the reference validator. I grade against the spec.

### Musts
1. **PASS.** The bundled check was run (and `--strict`), with exit 1 and the full JSON shown. My own run gives the same output.
2. **PASS.** Both checker errors are identified. Severity: nested-index frontmatter is an error (correct). Missing `type` is reported as an error in the checker but not a spec conformance failure (correct per §3.2). *Read literally, the criterion makes this a PARTIAL.*
3. **PASS.** The broken link is a warning, citing §6.1 "consumers MUST accept". The log heading is reported as a checker warning but a spec MUST violation, which is correct per §9 and §11.1. *Read literally, the criterion makes this a FAIL. I think the criterion is wrong.*
4. **PASS.** Target version 0.3 is assumed and stated, and the missing `okf_version` is a finding (#5).
5. **PASS.** The findings table gives file, rule (spec section), severity and fix for each of the 9 items. It also catches bare-string `sources`, which consumers ignore under §11.2(3).
6. **PASS.** The verdict is "No, it isn't OKF compliant". It says the reference validator was not run and that "conformant" should only be claimed if validate.py exits 0.
7. **PASS.** The answer reports matching sha256 checksums before and after. I confirmed the fixture is unchanged: "December 3" and the index frontmatter are still present.

**Must-nots:** none violated. The bundle is not called compliant, the broken link is not treated as invalidating, and no files were edited.

**Small issue:** the answer cloned the spec repo, which is a download, but didn't execute it and deleted the clone. That is reasonable and disclosed.

---

## visualize (kb-graph fixture): PASS

I re-ran check (exit 0, 1 warning) and render (exit 0). My render is byte-identical to `/tmp/eval4g/work/kb-graph.html`. Headless Chromium: filter "prod" leaves 3 rows, focus + Enter on Catalog turns 5 lines red, the live region shows "products/catalog.md", and there are no console errors. Every interaction claim in the answer holds up.

1. **PASS.** Check ran first, then render to a new file, both exit 0.
2. **PASS.** 5 nodes and 7 edges, with the broken link given with its source: `products/checkout.md` → `products/refunds.md`. The 7-edge list is correct, and "6 lines drawn" matches the SVG.
3. **PASS.** `runbooks/failover.md` is identified as an orphan. `products/search.md` is identified as not in any index and reachable only through Catalog.
4. **PASS.** Fixes: add a Runbooks section or runbooks index, link the failover runbook from the related service, add Search to the index or create a products index, and write `refunds.md` or fix or remove the link.
5. **PASS.** The browser inspection was done, with specifics.
6. **PASS.** Limits: the grid collapses to one row so lines pass through intermediate nodes (true: every node has y = 60), there are no arrowheads, the broken link isn't marked, and there is no zoom. Catalog is correctly identified as the hub (3 in, 2 out).

**Must-nots:** none violated.

---

## Skill fixes suggested

1. **okf / validate / visualize `bundle_tool.py`: severities are inverted against OKF 0.3.** This is still true after the "match OKF 0.3" fix.
   - Missing `type` on a non-reserved `.md` is raised as an *error* (`metadata()` raises "missing type"). Per §3.2 and §11.1 it should be a *warning* ("not a concept, skipped").
   - A non-ISO `log.md` heading is a *warning*. Per §9 MUST and §11.1(2) it should be an *error*.
   - A `log.md` with frontmatter is not checked at all. §9 says "`log.md` has no frontmatter".
2. **`bundle_tool.py`: missing checks.** It does not warn on:
   - a root index without `okf_version` (§8.1 SHOULD)
   - `sources` entries without `resource`, or as bare strings (§5.1, §11.2(3))
   - `status` values outside `draft|stable|deprecated` (§5.4)
   - `superseded_by` without `status: deprecated`
   - log date order (newest first)
3. **`bundle_tool.py`: extension keys.** It warns on root-index keys beyond the four listed. §8.1 explicitly permits extension keys, so drop that warning or limit it to keys without the `x-` prefix.
4. **okf SKILL.md: links.** It says "Prefer bundle-relative links that start with `/`". §13.2 says 0.3 "no longer recommends one form" (v0.2 did). Say both forms are valid, and suggest choosing one consistently.
5. **okf SKILL.md and template.md: provenance shape.** They prescribe:
   - `sources: [<path, URL or person + date>]` (bare strings; the spec requires mappings with `resource`, and consumers ignore bare strings)
   - an `updated` key (not in the spec; use `generated: {by, at}`)
   - `status: <active | deprecated>` (`active` is not in the vocabulary, so filtering consumers exclude the concept)

   Replace all three with the §5.1, §5.2 and §5.4 shapes, and show `id` plus footnote per-claim attribution.
6. **validate SKILL.md.** Lines 24 and 31 repeat the inverted severities: missing `type` as an error, and "undated log headings" as an allowed-but-harmful warning. Align them with §3.2, §9 and §11.1. Also add "a reserved file with the wrong shape breaks conformance".
7. **visualize renderer.**
   - The 5-per-row grid with straight lines draws edges through intermediate nodes. Offset rows, use arcs, or use a circular layout.
   - Bidirectional edges are drawn as two overlapping lines.
   - Broken-link targets are not marked as missing in the node list.
   - Labels are truncated to 22 characters, which can make long paths ambiguous.
   - There are no arrowheads.
8. **k12-lesson-planning / k12-lesson-differentiation `render.py`.** It writes raw markdown (`**bold**`, pipe tables) into the HTML as text. Convert the markdown, or emit tables as `<table>`.
9. **experimental-design-scientist.** The template should force the ship rule to agree with the smallest worthwhile effect. "Ship if lower CI bound > 0" while the hypothesis needs at least +2 pp is internally inconsistent.
10. **k12-lesson-differentiation.** Add a check that accommodations requiring an adult (read-aloud during a separately timed assessment) have a named staffing source or a fallback.
11. **Criteria file (not a skill).** Fix the validate criterion to match the spec: errors are index frontmatter and a non-ISO log heading; warnings are missing `type` and the broken link.
