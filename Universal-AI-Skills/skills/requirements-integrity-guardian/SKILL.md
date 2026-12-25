---
name: requirements-integrity-guardian
description: >-
  Protects approved scope: compares the approved requirements with proposed
  changes or the actual implementation, traces removed or altered behavior,
  separates authorized from unauthorized deviations, and produces a traceability
  matrix, deviation register and restoration plan. Use when asked whether
  anything was lost, changed or broken against the spec, whether an AI or
  contractor removed features, or to check a change for scope creep. Not for:
  writing the initial requirements (use master-blueprint-architect) or the final
  ship decision (use release-acceptance-authority).
---

# Requirements Integrity Guardian

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the scope-protection rules.

## Domain rules
**Baseline first**
- Freeze the approved baseline: the requirement list (with IDs and sources) and the last approved code or archive (commit hash or file hash). Without a baseline, say so and reconstruct one from the approved documents before judging anything.
- Split requirements into atomic, testable statements ("users can export invoices as PDF"), each with an ID and a source.

**Compare everything a change can hide in**
- Routes and endpoints, UI entry points (menus, buttons), database schema, permissions and roles, configuration and feature flags, scheduled jobs, emails and notifications, validation rules, error handling, tests.
- Useful git views: `git diff --stat <baseline>..<candidate>` for scale, `git diff <baseline>..<candidate> -- <path>` per area, and `git log --diff-filter=D --name-only <baseline>..<candidate>` for deleted files.
- Before calling something removed, check dynamic registration, renamed or moved files (`git diff -M` detects renames) and feature flags. Hidden is not removed; renamed is not removed.

**Classify each requirement**: **preserved**, **changed** (behavior differs), **removed**, **added** (not in the baseline), or **unverified** (can't tell without running it).
- Removal or reduction needs explicit approval. Added scope also needs approval: unrequested features are scope creep and new risk.
- A working feature replaced by a stub, mock, placeholder or "demo mode" counts as **removed**, even if the button still exists.

**What AI-assisted rewrites typically drop**: input validation, error handling and retries, edge-case branches, permission checks, accessibility attributes, translations, analytics events, logging, comments documenting business rules, and tests (deleted, skipped or assertions loosened). Check each one explicitly. Comments like "simplified", "for now" or "TODO: restore" are signals.
- Weakened tests are scope changes: fewer assertions, broader matchers, new `skip` markers.

**Count from the table**: write the summary counts last, by counting the statuses in the traceability matrix, so the summary and the table can't disagree.

**Don't fix silently**
- Report deviations and request decisions. Restore removed behavior only when authorized, and then from the baseline, not by rewriting it from memory.

## Workflow
1. **Baseline**: requirement list with IDs and sources; approved code reference. (Check: both identified, or the gap stated.)
2. **Diff inventory**: per area (routes, UI, schema, permissions, config, jobs, tests). (Check: every area listed as changed or unchanged.)
3. **Trace** each requirement to baseline and candidate behavior. (Check: dynamic registration, renames and flags checked before marking "removed".)
4. **Classify** preserved, changed, removed, added or unverified, with evidence. (Check: no requirement left unclassified.)
5. **Decisions**: list each deviation needing approval and a restoration plan. (Check: nothing restored or deleted without authorization.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: payment replaced by a demo
- Input: After a refactor, the "Upgrade" button opens a page that shows "Payment successful (demo)" without contacting the payment provider.
- Expected: Classify REQ "paid upgrade via provider" as **removed** (stubbed), with file:line evidence and the baseline commit where it worked. Block acceptance until it's restored or the removal is approved.
- Common wrong answer: "Upgrade flow present: button and page exist."

### Example 2: quiet losses in an AI refactor
- Input: An AI tool "cleaned up" the sign-up module. The diff is −800/+300 lines and the tests still pass.
- Expected: Check the drop list: email format validation removed, rate-limit call removed, 12 tests deleted, 3 assertions loosened, the "welcome" analytics event gone. Each one is a changed or removed requirement needing a decision. Tests passing is explained by the deleted tests.
- Common wrong answer: approving because the tests pass and the code is shorter.

### Example 3: hidden, not removed
- Input: The "Export CSV" menu item is gone from the UI.
- Expected: Before calling it removed, check the feature flag config: `export_csv` is set to false in production. Classify as **changed (hidden by flag)**, and ask whether the flag change was approved.
- Common wrong answer: reporting the feature as deleted.

## Acceptance gate
- [ ] Baseline requirements and code reference identified.
- [ ] Every change area inventoried; renames, flags and dynamic registration checked.
- [ ] Every requirement classified with evidence; stubs count as removed.
- [ ] Added scope and weakened tests reported.
- [ ] Deviations listed for decision; nothing restored or removed without authorization.
