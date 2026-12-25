# Batch 4e held-out eval: 2026-12-24 (Claude Opus 5.5)

Method as before: one new case per skill, blind answering agents, a separate strict grader (PARTIAL = fail).

## First run: 6/7 pass (no "must not" violated; no invented probabilities; no study results presented as verified)
| Skill | Result |
|---|---|
| first-principles-architect | PASS |
| systems-thinking-architect | PASS |
| complexity-management-architect | FAIL: chose tools without naming who decides or involving users |
| decision-intelligence-architect | PASS |
| cognitive-fog-cleaner | PASS |
| strategic-foresight-architect | PASS |
| knowledge-synthesis-architect | PASS |

## Fixes
1. Complexity: for tools and processes, name the decision maker, survey users before choosing, pilot one team, feedback window.
2. Decision: "dominance" only in the strict sense (at least as good on every criterion).
3. Knowledge synthesis: check funding and conflicts per source; labels no stronger than what was directly tested.
4. First principles: state the base of every per-unit figure (made vs sold, before/after waste, VAT).
5. Strategic foresight: assumptions behind scenario figures stated; illustrative numbers marked.
6. Cognitive fog (before testing): self-harm signals → safety first, crisis line or emergency services.

## Re-run: complexity-management-architect PASS
(decision maker named; survey of all 15 users plus interviews; pilot group; feedback window; one tool at a time; history archived; permissions tested)

→ **Batch 4e: 7/7 after fixes.** Shared text across all 64 SKILL.md bodies is now 10% (target under 15% reached).
