# Universal AI Skills v2 — Improvement Plan (DRAFT)

Owner: Dany · Status: decisions confirmed, Phase 4 done (64/64 skills, all batches pass held-out evals); license Apache 2.0; Phases 1–6 done; v2.0.0 ready for Dany to upload · No skill files change until this plan is approved.

## Goal
Keep all 64 skills. Make each one carry real specialist value. License: **Apache 2.0** from v2 (decided 2026-12-24). Signed releases let users verify an official copy.

## Decisions made
| Topic | Decision |
|---|---|
| Shared text (~83% of each SKILL.md today) | One master shared file, copied into each skill at build time |
| License | Apache 2.0 with NOTICE (changed 2026-12-24 from CC BY-NC); signed releases kept, fingerprints dropped |
| "Better" means | Real domain specifics, worked examples, templates, sharper descriptions |
| Runtime | Claude + OpenAI (keep `agents/openai.yaml`) |

## Decisions (confirmed 2026-12-18)
1. **License:** v2 is Apache 2.0 (changed 2026-12-24). All license text removed from SKILL.md files; LICENSE + NOTICE are injected into every skill at build. v1 on GitHub stays CC BY-NC.
2. **Signing:** Sigstore / GitHub artifact attestations, so there's no personal key to manage.
3. **Fingerprint registry:** dropped (2026-12-24). Reselling is allowed under Apache 2.0.
4. **Version:** `v2.0.0`.

---

## Technical constraint to design around
Installed skills are self-contained folders, and a skill cannot reliably read a file outside its own folder. So "one shared file" means:
- **Source of truth:** `shared/STANDARDS.md` in the repo (edited once).
- **Build step:** a script copies it into each skill as `references/standards.md`. Each SKILL.md links to it with one line.
- Result: you edit once, and every skill still works on its own.

## Target repo structure
```
shared/STANDARDS.md            # operating contract, evidence rules, authorization rules
shared/SKILL_TEMPLATE.md       # the layout every skill follows
skills/<name>/SKILL.md         # 120–250 lines of specialist content
skills/<name>/references/      # domain detail, templates, examples
skills/<name>/agents/openai.yaml
skills/<name>/LICENSE
tools/build.py                 # inject shared files (standards, LICENSE, NOTICE), zip packages
tools/check.py                 # lint: frontmatter, size, links, duplicate descriptions
dist/                          # built zips + SHA256SUMS (+ signature)
evals/<name>.md                # trigger prompts + fixture cases per skill
```

## New SKILL.md layout (per skill)
1. Frontmatter: only `name` and a sharp `description` of about 100 words (what it does, when to use, when **not** to use, with the neighbor skill named). No routing section in the body
2. One link to `references/standards.md`
3. **Domain rules**: concrete specifics the model wouldn't apply by default (gotchas, thresholds, standards, common failure modes)
4. **Workflow**: specialist steps, each with a check
5. **Deliverable template**: exact output format (or a link to `references/template.md`)
6. **Worked examples**: 2–3 input → expected-output fixtures (like the current tenant-isolation one)
7. Acceptance gate: specific to the skill, not generic
8. No license text in SKILL.md (LICENSE and NOTICE files carry it)

---

## Phases

### Phase 0: Decide and freeze
- [x] Open decisions answered
- [ ] Tag the current repo state as `v1-final` (keeps the original as dated proof of authorship)

### Phase 1: Foundation (no skill content yet)
- [x] Write `shared/STANDARDS.md`: merge the operating contract, R02 standards and evidence record into one tight version; drop the R02/R03/R08 labels
- [x] Write `shared/SKILL_TEMPLATE.md`
- [x] Build `tools/build.py`, `tools/check.py` (fingerprint tool removed 2026-12-24)
- [x] Merge the identical `bundle_tool.py` used by okf/validate/visualize into one source, copied at build time
- **Done when:** the build produces 64 zips from the current content with no errors ✅ (64 zips + bundle, 0 errors, reproducible checksums)
- Also de-duplicated: LICENSE, AI_RUNTIME_COMPATIBILITY.md and the K12 `render.py` now have one master copy each in `shared/`

### Phase 2: Pilot (5 skills, locks the template)
- [x] Rewritten (2026-12-18). Rewrite fully: `independent-code-auditor`, `database-architecture-expert`, `software-security-architect`, `devils-advocate`, `monetization-and-pricing-strategist` (covering engineering, thinking and business).
- [x] Eval files written: `evals/<skill>.md` (5 trigger prompts + 3–4 fixture cases each)
- [x] Database claims verified on real PostgreSQL 16.15; one wrong RLS rule found and corrected
- [x] Pricing calculator `scripts/unit_economics.py` verified against a hand calculation
- [x] Ran held-out evals in Claude (2026-12-18): 11/12 cases pass, routing 25/25. See `evals/heldout/GRADING-2026-12-18.md`
- [ ] Run the evals in OpenAI (Dany, since I can't call OpenAI from here)
- [x] Applied grader fixes (4) and OpenAI skill-creator guidance: removed body 'When to use' sections, template updated, ChatGPT per-skill `skill.zip` output added
- [ ] Dany reviews; adjust the template before scaling
- **Done when:** Dany approves the 5 as the quality bar

### Phase 3: Descriptions and overlap map (all 64)
- [x] Overlap map: `docs/OVERLAP_MAP.md` (every skill covered, one rule per confusable pair)
- [x] All 64 descriptions rewritten (59 new + 5 pilot), 57–101 words; bodies untouched
- [x] Trigger test: 202 prompts written independently, routed blind. 199/202 (98.5%) first run; 3 misroutes fixed, re-test 24/24 (`evals/routing/RESULTS.md`)
- **Done when:** the trigger test hits the right skill in ≥ 90% of cases in Claude

### Phase 4: Content rewrite by cluster (one batch per review)
| Batch | Cluster | Skills |
|---|---|---|
| 4a ✅ 2026-12-24 (12/12 held-out after fixes) | Engineering & quality | code-auditor*, qa-engineer, release-acceptance-authority, technical-debt-investigator, database*, security*, performance-optimization, computational-resource-optimizer, production-deployment, principal-software-architect, root-cause-investigator, requirements-integrity-guardian, development-phase-controller, project-recovery-architect, master-blueprint-architect (15) |
| 4b ✅ 2026-12-24 (9/9 held-out after fixes) | AI & agents | ai-systems-architect, llm-training-engineer, ai-evaluation-scientist, neural-architecture-researcher, prompt-engineering, ai-business-automation, launch-your-agent, wrap-up, github-mcp (9) |
| 4c ✅ 2026-12-24 (9/9 after fixes; copywriter limitation noted) | Business & market | business-model, monetization*, financial-viability, market-opportunity, competitive-intelligence, growth-strategy, digital-marketing, customer-lifecycle, customer-psychology, conversion-copywriter (10) |
| 4d ✅ 2026-12-24 (8/8 after fixes) | Product & invention | product-intelligence, product-ecosystem, feature-invention, micro-saas-inventor, global-invention-engine, opportunity-discovery, rapid-product-validation, product-launch (8) |
| 4e ✅ 2026-12-24 (7/7 after fixes) | Thinking & strategy | first-principles, systems-thinking, complexity-management, decision-intelligence, cognitive-fog-cleaner, devils-advocate*, strategic-foresight, knowledge-synthesis (8) |
| 4f ✅ 2026-12-25 (5/5 after fixes) | Design & UX | elite-web-design, advanced-ux-ui, design-critic, digital-experience-inventor, brand-identity (5) |
| 4g ✅ 2026-12-25 (9/9 after fixes) | Research, legal, education, OKF | scientific-research, experimental-design, IP-investigator, regulatory-compliance, k12-planning, k12-differentiation, okf, validate, visualize (9) |

\* already done in the pilot.

Per skill: domain rules, workflow checks, template, 2–3 worked examples, eval file. Legal and regulatory skills record the date their facts were current.
- **Done when:** each batch passes `check.py` and its evals, and Dany signs it off

### Phase 5: License and signed releases
- [x] License switched to Apache 2.0: `shared/LICENSE` (official text) and `shared/NOTICE`, injected into every skill; gate, protocol and footers removed from all 64 SKILL.md files; checker errors if old license text returns (2026-12-24)
- [x] **Release checksums** (2026-12-25): `SHA256SUMS` for every zip (65 in v2.0.0: 64 skills + the full collection; the duplicate ChatGPT copies were dropped in Phase 6 because GitHub release files cannot share the name skill.zip) from the reproducible build; `tools/verify.py` checks a folder or rebuilds from source and compares; manual release steps in `tools/README.md`. Dany uploads releases by hand, so GitHub artifact attestations (which only an Actions workflow can create) were dropped by his decision; can be added later.
- [x] README section on how to verify an official copy: written and tested (Windows, Linux, macOS and Python commands); merged into README.md in Phase 6

### Phase 6: QA and release
- [x] Full build and lint (64 skills, 0 errors, 0 warnings); trigger and held-out evals in Claude (all 64 pass, see evals/). OpenAI spot check: Dany, after upload
- [x] README rewrite (2026-12-25): what's inside, 7-cluster directory generated from the skills (checker keeps it in sync), install for Claude, Claude Code, ChatGPT and others, Apache 2.0 summary, release integrity, quality and limits; included in the full zip
- [x] CHANGELOG v1 → v2
- [x] `v2.0.0` built (VERSION 2.0.0), SHA256SUMS at the repo root, verified from a clean copy
- [ ] Dany: tag `v1-final`, replace repo contents with v2, tag `v2.0.0`, upload release zips (steps in tools/README.md › Releasing)

---

## Honest limits
- Under Apache 2.0 anyone may use, change and sell the skills if they keep the LICENSE and NOTICE. Published checksums only prove which copies are official.
- Real domain content for 64 skills is a large amount of writing. Expect phases 2–4 to be the bulk of the work.
- "Cross-model compatible" claims stay limited to what was actually tested.
