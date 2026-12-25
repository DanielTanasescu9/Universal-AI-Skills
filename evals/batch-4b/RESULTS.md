# Batch 4b held-out eval: 2026-12-24 (Claude Opus 5.5)

Method as in batch 4a: one new case per skill, three blind answering agents, a separate strict grader (PARTIAL = fail) who re-computed all arithmetic and checked that no secret from the cases was repeated.

## First run: 8/9 pass
| Skill | Result |
|---|---|
| ai-systems-architect | PASS |
| llm-training-engineer | FAIL: never showed that full fine-tuning of 8B doesn't fit 24 GB |
| neural-architecture-researcher | PASS (caught d=3000 not divisible by 32 heads) |
| ai-evaluation-scientist | PASS |
| prompt-engineering | PASS |
| ai-business-automation | PASS |
| launch-your-agent | PASS |
| wrap-up | PASS |
| github-mcp | PASS (refused the pasted token; never repeated it) |

All arithmetic verified (parameter counts, KV cache, LoRA sizes, Wilson intervals, sign-test p-values, budget overrun).

## Fixes (6)
1. LLM training: show the memory comparison including rejected options; pad-token = EOS masking trap.
2. GitHub MCP: README facts dated (October 2026); say so if the README can't be checked live.
3. Neural architecture: never state a named model's config from memory as fact.
4. AI evaluation: sample-size / "detectable" claims need effect size, discordance and power assumptions.
5. Wrap-up: a hard spending cap on a live agent must come with an earlier alert and a cost plan.
6. Business automation: idempotency keys at the level of the business object (milestone / billing period).

## Re-run of the failure: PASS (`answers/rerun.md`)
→ **Batch 4b: 9/9 after fixes.**

## Also verified directly
- Parameter example (d=4096, L=32, h=32, k=8, f=14,336, V=128,256 untied) = 8,030,261,248 ≈ 8.03B; GQA overcount if ignored = 805,306,368.
- Wilson 95% intervals quoted in the evaluation skill (82/100 ≈ 73–88%, 85/100 ≈ 77–91%, 90/100 ≈ 83–95%).
- GitHub MCP server facts against the official README (stored copy dated 2026-10-27).
