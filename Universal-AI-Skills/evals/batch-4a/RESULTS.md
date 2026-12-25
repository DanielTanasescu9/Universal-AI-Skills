# Batch 4a held-out eval: 2026-12-24 (Claude Opus 5.5)

Method: one new case per skill (not in any SKILL.md). Three fresh agents answered with only the built skill loaded and never saw `CRITERIA.md`; a separate grader scored the answers strictly (PARTIAL = fail) and re-checked all arithmetic.

## First run: 10/12 pass
| Skill | Result |
|---|---|
| independent-qa-engineer | PASS |
| release-acceptance-authority | PASS |
| technical-debt-investigator | FAIL: used only 2 of the 3 required labels (no "unknown") |
| performance-optimization-engineer | PASS |
| computational-resource-optimizer | PASS |
| production-deployment-engineer | PASS |
| principal-software-architect | PASS |
| root-cause-investigator | FAIL: named the deploy as the cause before testing |
| requirements-integrity-guardian | PASS |
| development-phase-controller | PASS |
| project-recovery-architect | PASS |
| master-blueprint-architect | PASS |

## Fixes (skill text, 8 changes)
1. Tech debt: all three labels required; "unknown" defined (checks you couldn't run).
2. Root cause: recent deploy = first place to look, not the conclusion; one hypothesis must not involve the latest change.
3. Deployment: commands must print env var names only, never values.
4. QA: don't patch a global clock inside concurrent threads.
5. Compute: one unit (GB or GiB) per calculation.
6. Requirements: summary counts written last, from the table.
7. Database: no-double-booking constraints exclude cancelled and expired rows.
8. Shared standards: shell commands state their OS; macOS uses BSD tools (`shasum -a 256`, no GNU `find -printf`).

Fixes 3–8 come from errors the grader found inside passing answers.

## Re-run of the two failures: 2/2 pass (`answers/rerun.md`)
→ **Batch 4a: 12/12 after fixes.**

## Also verified directly
- `scripts/vram_estimate.py` matches hand arithmetic (7B BF16 = 14 GB / 13.04 GiB; 8k-context KV for 32 layers × 8 KV heads × 128 = 1 GiB; full fine-tune 112 GB; rejects invalid input).
- Git commands in the skills (churn, deleted files, rename detection, `git bisect run`) tested on a scratch repo.
- Core Web Vitals thresholds checked against web.dev (LCP ≤ 2,500 ms, INP ≤ 200 ms, CLS ≤ 0.1 at p75).
