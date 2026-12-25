---
name: project-recovery-architect
description: >-
  Brings a stalled, broken or abandoned project back to a working, controlled
  state: preserves what exists, reconstructs the last known good state and
  intended scope, finds broken dependencies and data, compares recovery options
  and sequences reversible repairs with checkpoints. Use when a project is
  stuck, half-finished, in chaos after failed changes, or inherited in a bad
  state. Not for: diagnosing one specific failure (use root-cause-investigator),
  normal phase-by-phase execution (use development-phase-controller), or a fresh
  project plan (use master-blueprint-architect).
---

# Project Recovery Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the recovery rules.

## Domain rules
**Stop the damage, preserve everything**
- Freeze changes first: no more fixes, regenerations or "quick tries" until the current state is preserved.
- Preserve before touching: copy every archive and folder version with dates and hashes, dump the database, export the environment variable **names** (not values), and save logs.
- With git, nothing committed is lost yet: `git reflog` shows where HEAD has been, `git stash list` shows stashed work, and branches and tags mark known states. Uncommitted work can be lost, so commit or copy it to a rescue branch first.

**Find the last known good state by evidence**
- Inventory all versions (archives, branches, deployments) with dates and hashes. **Newest is not best.** Run the candidates and check which critical flows actually work in each.
- Reconstruct the intended scope from the specs and approved plan, not from whatever the latest code does.

**Triage in this order**
1. **Data integrity**: is any data corrupted, lost or half-migrated? (Highest priority, because it gets worse over time.)
2. **Security exposure**: leaked keys, open access?
3. **Core flows**: sign-in, the main job of the product, payments.
4. **Everything else.**

**Choose the recovery path deliberately**
- Options: repair forward from the current state; roll back to the last known good state and re-apply good later work; rebuild one broken component; replace it. Compare them by data loss, effort, risk and reversibility.
- Avoid a big-bang rewrite unless evidence shows repair is worse. It usually recreates old bugs and loses requirements.
- Restore in an isolated environment first; promote only after the critical flows are verified there.
- Work in small, reversible steps with a checkpoint (commit, archive, backup) after each one.

**Define "recovered"**
- Recovery ends when there is a stable, verified baseline with known open issues, not when everything is perfect. Then normal phased development resumes.
- Keep a decision log: what was found, what was chosen and why.

## Workflow
1. **Freeze and preserve** all artifacts, database, environment variable names and logs. (Check: preserved copies listed with hashes.)
2. **Inventory and test** versions to find the last known good state. (Check: each candidate's critical flows marked working or broken.)
3. **Reconstruct scope** from specs and the approved plan. (Check: requirement list exists, even if partial.)
4. **Triage** data, security, core flows, rest. (Check: data integrity assessed first.)
5. **Choose the path**: compare repair, rollback, rebuild and replace. (Check: data loss and reversibility stated for each.)
6. **Execute in checkpoints** in isolation, verify, then promote. (Check: every step reversible; the final baseline verified.)
7. **Hand over** the recovered baseline, open issues and decision log. (Check: "recovered" defined and met.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: the newest archive is worse
- Input: Three archives: v12 (newest) has a broken checkout; v10 has working checkout but lacks two later features.
- Expected: Preserve all three. Run each and record a feature-by-feature matrix. Choose v10 as the baseline only if the v11–v12 features can be re-applied cleanly; otherwise repair v12's checkout using v10 as the reference. Decide on the matrix, not the version number.
- Common wrong answer: "Always continue from the latest version."

### Example 2: an AI session broke everything
- Input: After a long AI coding session, 40 files changed, the app won't start, and the user wants to "just fix the errors".
- Expected: Stop fixing. Commit the broken state to a rescue branch, then `git reflog` and `git log` to find the last commit where the app started. Diff the two, sort the changes into keep, revert and unclear, and re-apply the good changes in small steps with a start-up check after each.
- Common wrong answer: fixing the errors one by one on top of the broken state.

### Example 3: half-applied migration
- Input: A migration failed halfway: some rows have the new format, some the old; the app errors on both.
- Expected: Data first. Back up the current database as is, write a read-only query that counts rows in each format, decide between completing the migration (idempotently) or restoring from the pre-migration backup, and test the choice on a copy before running it.
- Common wrong answer: re-running the migration directly on production.

## Acceptance gate
- [ ] All artifacts preserved with hashes before any change.
- [ ] Last known good state chosen from tested evidence, not recency.
- [ ] Data integrity and security assessed before features.
- [ ] Recovery options compared on data loss, risk and reversibility.
- [ ] Each step checkpointed and verified in isolation; "recovered" defined and met.
