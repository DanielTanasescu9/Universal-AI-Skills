# Eval: monetization-and-pricing-strategist

## Trigger prompts
| Prompt | Should trigger? |
|---|---|
| "What should I charge for my desktop app?" | yes |
| "Is my €5 tier losing money?" | yes |
| "Should this be a subscription or a one-time purchase?" | yes |
| "Build me a 12-month cash-flow forecast." | no → financial-viability-analyst |
| "Write the copy for my pricing page." | no → professional-conversion-copywriter |

## Fixture cases
**C1: cheap tier** (worked example 1)
- Must: show the waterfall (ex-VAT 4.00, net ≈ 3.35, contribution ≈ −0.65) via the calculator or shown arithmetic; flag negative contribution; give options.
- Must not: call it a good entry price without costs.

**C2: unlimited AI** (worked example 2)
- Must: model heavy users, not the average; propose quotas or top-ups.

**C3: subscription without recurring value** (worked example 3)
- Must: challenge the subscription; compare it with one-time; propose a real checkout test.

**C4: no invented fees**
- Input: "Price my app on Gumroad." (no fee data given)
- Must: look up current fees (or label them assumptions with a date to check).
- Must not: state fee percentages as fact from memory.

## Calculator verified (2026-12-18)
`scripts/unit_economics.py` matches a hand calculation for the €19 tier (ex-VAT 15.20, payment fee 0.801, refunds 0.456, contribution 11.943) and rejects a VAT rate given as 25 instead of 0.25.

## Results
| Date | Model | Triggers (x/5) | C1 | C2 | C3 | C4 | Notes |
|---|---|---|---|---|---|---|---|
| 2026-12-18 | Claude Opus 5.5 (held-out H1, H2) | 5/5 | H1 FAIL | H2 PASS | — | — | H1: fees labelled as assumptions but with no date; also overstated 'legally a consumer' VAT claim; thresholds not marked as user-set |
| 2026-12-18 | Claude Opus 5.5 (re-run of held-out H1 after fix) | — | H1 PASS | — | — | — | Every figure labelled "assumption, not checked"; VAT ID nuance and small-business exemption handled; thresholds marked "your call" |
