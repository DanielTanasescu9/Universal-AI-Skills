# Routing test: 2026-12-18 (Claude Opus 5.5)

**Method.** A separate agent wrote 3 prompts per skill (typical, indirect, boundary) for the 59 non-pilot skills from the skills' original purpose text. It never saw the new descriptions. The 25 pilot prompts were added, and all 202 were shuffled. Two fresh agents saw only the 64 names and descriptions and picked one skill per prompt. Expected skills: `key.json`.

## First run (202 prompts)
| Kind | Correct |
|---|---|
| typical | 58/59 |
| indirect | 59/59 |
| boundary | 59/59 |
| pilot | 23/25 |
| **total** | **199/202 (98.5%)** (target ≥ 90%) |

Misroutes (`misroutes.json`):
- Q33 "subscription or one-time?" went to business-model-architect (expected pricing)
- Q168 "per-seat, usage or one-time license?" went to pricing (expected business-model). Both descriptions claimed billing structure: an ambiguity in the descriptions.
- Q200 "check if the checkout feature is actually finished" went to QA (expected code auditor)

## Fix
Billing structure now belongs to pricing; business model covers how the company makes money overall. Auditor = check from code; QA = check by running. See `docs/OVERLAP_MAP.md` change log. **Note:** under the new boundary, Q168's correct answer is pricing, not its original label.

## Re-test (24 prompts: the edited skills plus their closest neighbors)
**24/24.** Q33, Q168 and Q200 now route as intended, with no regressions (`retest_prompts.md`, `retest_answers.md`).

## Limits
Routing on descriptions only, with one model. Real hosts also weigh conversation context. Re-run after Phase 4 changes any description.
