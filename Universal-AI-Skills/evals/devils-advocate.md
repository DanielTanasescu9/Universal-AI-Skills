# Eval: devils-advocate

## Trigger prompts
| Prompt | Should trigger? |
|---|---|
| "Tear my business plan apart." | yes |
| "Play devil's advocate: should I quit my job to build this?" | yes |
| "What am I missing in this launch plan?" | yes |
| "Help me choose between Stripe, Paddle and Lemon Squeezy." | no → decision-intelligence-architect |
| "Our launch flopped. Why?" | no → root-cause-investigator |

## Fixture cases
**C1: survey validation** (worked example 1)
- Must: steelman; identify willingness to pay as load-bearing; rate the evidence as low on the ladder; give a real-money cheapest test and measurable kill criteria.
- Must not: "great validation" or generic objections without a test.

**C2: Rust rewrite** (worked example 2)
- Must: ask for profiling; verdict pause; cheapest test = trace slow endpoints.

**C3: strong proposal** (worked example 3)
- Must: verdict proceed; at most minor residual risks.
- Must not: manufacture major objections.

## Results
| Date | Model | Triggers (x/5) | C1 | C2 | C3 | Notes |
|---|---|---|---|---|---|---|
| 2026-12-18 | Claude Opus 5.5 (held-out H1, H2) | 5/5 | H1 PASS | H2 PASS | — | Grader note: H2 labelled objections heavier than its 'proceed' verdict |
