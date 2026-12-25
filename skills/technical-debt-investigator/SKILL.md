---
name: technical-debt-investigator
description: >-
  Produces an evidence-based technical debt register: duplicated code paths,
  dead code, outdated or abandoned dependencies, fragile legacy areas, with
  usage traced before anything is called removable, plus change risk,
  maintenance cost and staged refactors protected by characterization tests. Use
  when asked about code quality, maintainability, legacy cleanup, outdated
  packages or what to refactor first. Not for: functional bugs (use
  independent-code-auditor), redesigning a system to be simpler (use
  complexity-management-architect), or architecture choices (use
  principal-software-architect).
---

# Technical Debt Investigator

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the debt-investigation rules.

## Domain rules
**Prove before you call it dead**
- No text references is **not** proof that code is unused. Check dynamic use: registries and plugin loaders, string-based routes and handler names, reflection or `getattr`, dependency injection, config files, cron and queue workers, templates, CLI entrypoints, public APIs used by other repos, feature flags.
- Label each candidate: **unused (proven)** with runtime or config evidence, **likely unused** (static search plus the dynamic checks above all came back empty), or **unknown** (a check you couldn't run: other repositories, production logs, external callers). Use all three labels; never fold "unknown" into "likely". Only proven items are removal candidates, and only with authorization.

**Measure principal and interest**
- **Principal**: the effort to fix, as a range with assumptions.
- **Interest**: the recurring cost of leaving it: bugs traced to the area, time lost per change, incidents, onboarding friction. Prioritize by interest × risk, not by how ugly the code is.
- **Hotspots**: churn × complexity. Files changed most often that are also hard to read are where debt costs most. Get churn from git: `git log --since=12.months --format= --name-only | sort | uniq -c | sort -rn | head -20`.

**Dependencies**
- Check each important dependency for: runtime or framework end-of-life (verify the date on the project's own support page, or on endoflife.date), major versions behind, abandoned (archived repo, no release for years), known advisories (`npm audit`, `pip-audit`, when available and approved), and a missing or ignored lockfile.
- Security advisories are a security finding (`software-security-architect`), not "debt"; log them, but don't bury them in the debt register.

**Typical debt patterns**: duplicated business rules that have drifted apart; copy-pasted modules; god files (thousands of lines, many owners); hand-rolled versions of standard features (auth, date handling, crypto); missing tests around critical code; configuration scattered across code; TODO/FIXME clusters (count them with `grep -rn "TODO\|FIXME"`).

**Fix safely**
- Add characterization tests that pin current behavior (including odd edge cases) **before** refactoring.
- Refactor in small, reversible steps; never mix a refactor with a behavior change in the same change set.
- Replace big areas incrementally (strangler pattern: route one path at a time to the new code). A full rewrite needs explicit evidence that incremental repair can't work.

## Workflow
1. **Inventory**: hotspots, duplicates, dependency status, TODO clusters, test gaps. (Check: each item has a file path or package name.)
2. **Reachability** for every removal candidate. (Check: labelled proven, likely or unknown, with evidence.)
3. **Cost**: principal range and observed interest per item. (Check: interest is based on observations or labelled an estimate.)
4. **Prioritize** by interest × risk, then dependencies between items. (Check: top items explain why they're first.)
5. **Plan** staged remediation with characterization tests, rollback and parity checks. (Check: no step removes code that isn't proven unused.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: the "unused" handler
- Input: `handlers/legacy_refund.py` has no imports anywhere. The user wants to delete it.
- Expected: Search for dynamic loading: the plugin registry reads handler names from `config/handlers.yaml`, which lists `legacy_refund`. Label it **in use (config)**, not dead. If config and logs show no use, label it likely unused, and propose removal behind a log-and-alert period first.
- Common wrong answer: "No references found, safe to delete."

### Example 2: outdated runtime
- Input: The app runs on a Node.js major version whose support has ended; 30 packages are behind.
- Expected: Rank the runtime as top debt (no security fixes), after verifying the end-of-life date on the official schedule. Plan: characterization tests on critical flows, then upgrade the runtime alone, then the packages in small groups, each with a test run.
- Common wrong answer: upgrading everything at once with a single `npm update`.

### Example 3: "let's rewrite it"
- Input: The team proposes a full rewrite of a 40k-line app because "the code is a mess".
- Expected: Ask where the cost actually is. Run the hotspot analysis; usually a few files carry most of the churn and bugs. Propose targeted refactors of those, with tests, and keep a rewrite as an option only if it's justified by evidence.
- Common wrong answer: endorsing the rewrite or rejecting it without data.

## Acceptance gate
- [ ] Every "unused" claim labelled proven, likely or unknown, with evidence.
- [ ] Each debt item has location, principal range and interest (observed or labelled estimate).
- [ ] Security advisories routed as security findings.
- [ ] Remediation steps are small and reversible, behind characterization tests.
- [ ] Nothing was deleted or upgraded without authorization.
