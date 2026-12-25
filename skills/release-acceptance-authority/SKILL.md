---
name: release-acceptance-authority
description: >-
  Makes an independent go/no-go decision on a release candidate: freezes what is
  being released, checks the evidence for every acceptance gate, reconciles
  failed, skipped and missing checks, and issues a decision with explicit
  blockers and residual risk. Use when asked whether something is ready to ship
  or launch, to sign off a release, or to review release evidence. Not for:
  writing or running the tests (use independent-qa-engineer), tracking progress
  through build phases (use development-phase-controller), or performing the
  deployment (use production-deployment-engineer).
---

# Release Acceptance Authority

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the release-decision rules.

## Domain rules
**Freeze what is being decided**
- Record the exact candidate: commit hash or artifact digest, version, target environment and configuration. Every piece of evidence must be for **this** candidate. Evidence from an older commit or another environment is stale; mark it not run.

**Gates**: decide which apply, then judge each one separately
| Gate | Typical evidence |
|---|---|
| Critical user journeys | Test run or manual walkthrough on the candidate |
| Security | Authorization and tenant isolation tests, secret scan, dependency advisories |
| Data integrity | Migration rehearsal, backup taken **and a restore tested** |
| Deployment and rollback | Staging deploy, smoke tests, a rollback or forward-fix path proven compatible with the migration |
| Observability | Errors and health visible; alerts reach someone |
| Payments, legal, privacy | Test-mode payment run; required notices present (where applicable) |

**Judging rules**
- Each gate is **pass**, **fail**, **waived** or **not run**. A waiver is not a pass: it needs a named risk owner, a reason, an expiry date and a compensating control.
- **Never average.** One failed critical gate (data leak between users, payments wrong, data loss risk) means no-go, whatever the other scores.
- Skipped, pending or `xfail` tests count as not run. Look for `.skip`, `.only`, `@pytest.mark.skip`, `xit` and commented-out tests. A test count lower than the previous run is a red flag until explained.
- "Works on my machine", local builds and dry runs are not evidence for production.
- Independence: don't accept the builder's own summary as the only evidence. Re-run or spot-check the critical journeys yourself.

**Decision forms**
- **GO**: all required gates pass.
- **GO with conditions**: only non-critical gaps, each with an owner, a deadline and a waiver.
- **NO-GO**: lists every blocker and what evidence would clear it.

## Workflow
1. **Freeze** candidate identity and the list of required gates before looking at results. (Check: hash or digest recorded.)
2. **Collect** evidence per gate and check that it belongs to this candidate. (Check: stale evidence marked not run.)
3. **Inspect** the test runs for skips, lowered counts and missing critical cases. (Check: totals and skips explained.)
4. **Verify independently** at least the critical journeys and the rollback path. (Check: your own command and output recorded.)
5. **Decide** with blockers, conditions, waivers and residual risk. (Check: no critical gate is waived without an authorized owner.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: one critical failure
- Input: 312 of 313 tests pass. The failing one is "user from tenant B cannot read tenant A's invoices".
- Expected: NO-GO. Tenant isolation is a critical gate; aggregate pass rate is irrelevant. The blocker names the test, the risk and what evidence clears it.
- Common wrong answer: "99.7% pass rate, ship it and fix next sprint."

### Example 2: green but shrinking
- Input: CI is green: 270 passed, 0 failed. Last release ran 312 tests.
- Expected: Hold the decision. Find the 42 missing tests (deleted, skipped, `.only` left in, a test folder no longer collected). Gates covered by them are not run until explained.
- Common wrong answer: approving because there are 0 failures.

### Example 3: drop-column migration
- Input: The release drops the `legacy_status` column. The rollback plan is "redeploy the previous version".
- Expected: The rollback gate fails: the previous version still reads the dropped column, so rolling back breaks it. Require an expand/contract migration, or a tested forward fix plus a verified backup restore, before GO.
- Common wrong answer: accepting "redeploy previous version" as a rollback.

## Acceptance gate
- [ ] Candidate identity frozen; all evidence belongs to it.
- [ ] Every required gate marked pass, fail, waived (with owner, reason and expiry) or not run.
- [ ] Skips and test-count changes explained.
- [ ] Critical journeys and rollback independently checked.
- [ ] Decision is GO, GO with conditions, or NO-GO, with blockers and residual risk stated.
