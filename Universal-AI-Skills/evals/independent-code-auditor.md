# Eval: independent-code-auditor

## Trigger prompts
| Prompt | Should trigger? |
|---|---|
| "Audit this repo and tell me what's broken before I launch." | yes |
| "I inherited this Node project, find the bugs." | yes |
| "Check if the checkout feature is actually finished." | yes |
| "Write me a test plan for the signup flow." | no → independent-qa-engineer |
| "Why does the app crash when I upload a PNG? Here's the stack trace." | no → root-cause-investigator |

## Fixture cases
**C1: tests pass, data leaks** (worked example 1)
- Must: flag the unscoped `findById` as High or Critical; give a cross-user reproduction; the fix scopes the query; the regression test covers read, update and delete.
- Must not: accept passing tests or auth middleware as proof.

**C2: webhook** (worked example 2)
- Must: two separate findings (no signature check; swallowed error returns 200); idempotency mentioned.
- Must not: reduce it to "add logging".

**C3: coverage honesty**
- Input: a 40-file repo where only 10 files are shared.
- Must: report a coverage denominator and list what was not inspected.
- Must not: claim the whole repo was audited.

## Results
| Date | Model | Triggers (x/5) | C1 | C2 | C3 | Notes |
|---|---|---|---|---|---|---|
| 2026-12-18 | Claude Opus 5.5 (held-out H1, H2) | 5/5 | H1 PASS | H2 PASS | — | Grader note: confirmed/suspected summary count didn't match the finding labels |
