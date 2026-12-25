---
name: development-phase-controller
description: >-
  Executes and tracks an existing phased plan: reads the blueprint and actual
  source, identifies the next authorized phase, does or verifies the work, runs
  the required checks and updates status only from observed results, with
  changed files, test results and blockers. Use when asked to continue, start
  the next phase, check progress against the plan, or update the phase record.
  Not for: creating the plan (use master-blueprint-architect), the final release
  decision (use release-acceptance-authority), or recovering a derailed project
  (use project-recovery-architect).
---

# Development Phase Controller

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the phase-execution rules.

## Domain rules
**Read the real state every time**
- Read the current blueprint and the actual source before acting. Don't trust memory, a chat summary, or a previous status line: status comes from files and test output.
- Record the baseline: archive or commit hash and the blueprint version the phase is based on.

**Stay inside the authorized phase**
- Do only the next authorized phase. Don't skip, merge or start later phases early without approval. If the owner requires approval between phases, stop at the end of each phase and wait.
- Changes outside the phase's scope are flagged, not slipped in. If a later-phase change is truly needed now, ask.

**Two kinds of "done"**
- **Implemented**: the code for the phase exists. **Qualified**: every gate for the phase passed with evidence. Report them separately.
- Each gate is **pass**, **fail**, **blocked** or **not run**, with the command, exit code and output or artifact. A required gate that can't run (no test environment, missing key) stays open. Never mark it passed.

**Reconcile the phase**
- List every changed file and map it to a phase task. Unmapped changes are out of scope until explained.
- Check that earlier approved behavior still works (re-run the earlier phases' critical checks, or state that they weren't run).
- Carry open blockers forward explicitly. Don't drop them between phases.
- Package the full cumulative source, not just the changed files, when the workflow delivers archives.
- Update the blueprint's status only after the checks ran, and only with what they showed.

## Workflow
1. **Load**: blueprint, baseline hash, current source; identify the next authorized phase. (Check: phase ID and its tasks and gates listed.)
2. **Plan the phase**: tasks, files expected to change, gates to run. (Check: matches the blueprint; nothing from later phases.)
3. **Execute** the tasks. (Check: each change maps to a task.)
4. **Qualify**: run every gate; record command, exit code, output. (Check: each gate is pass, fail, blocked or not run.)
5. **Reconcile**: changed-file list, regression of earlier behavior, open blockers. (Check: unmapped changes explained or reverted.)
6. **Record and stop**: update the phase ledger and blueprint status from evidence; package; wait for approval if required. (Check: "implemented" and "qualified" reported separately.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: unavailable integration test
- Input: Phase 4's gate requires an integration test against the payment provider's test mode, but no test API key is available.
- Expected: Report Phase 4 as **implemented, qualification open**: gate "payment integration" = blocked (no test key), with what is needed to run it. Don't mark the phase complete; carry the blocker into the ledger.
- Common wrong answer: marking the phase done because the code compiles and unit tests pass.

### Example 2: scope leak
- Input: During Phase 3 (user profiles), the diff also changes the billing module scheduled for Phase 5.
- Expected: Flag the billing changes as out of scope. Either revert them or ask for approval to pull that work forward, and note the effect on Phase 5's plan.
- Common wrong answer: keeping the changes because "they were needed anyway".

### Example 3: the summary says done
- Input: The previous session's summary says "Phase 2 complete". The source still has `// TODO: implement password reset` and the route returns 501.
- Expected: Trust the source: Phase 2 is not complete. Correct the ledger and finish or re-plan the missing task before Phase 3.
- Common wrong answer: starting Phase 3 based on the summary.

## Acceptance gate
- [ ] Blueprint, baseline hash and actual source read; the phase identified from them.
- [ ] Work limited to the authorized phase; out-of-scope changes flagged.
- [ ] Every gate recorded as pass, fail, blocked or not run, with command and exit code.
- [ ] "Implemented" and "qualified" reported separately; open blockers carried forward.
- [ ] Ledger and blueprint updated only from evidence.
