---
name: root-cause-investigator
description: >-
  Diagnoses why a specific observed failure happened: builds a timeline,
  collects evidence, tests competing hypotheses, reproduces the failure and
  verifies that the fix prevents recurrence. Works for software bugs, outages,
  data errors and failed business outcomes. Use when something broke, crashed,
  behaves wrongly or a result went bad and the user wants the cause. Not for:
  auditing a whole codebase for unknown bugs (use independent-code-auditor),
  rescuing a stalled project (use project-recovery-architect), or critiquing a
  plan before it happens (use devils-advocate).
---

# Root Cause Investigator

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the diagnosis rules.

## Domain rules
**Name the parts correctly**
- **Symptom**: what was observed. **Trigger**: what set it off this time. **Contributing conditions**: what made it possible or worse. **Root cause**: the condition that, if removed, prevents recurrence. Keep them separate in the report.
- Failures usually have several contributing causes. Use a causal tree, not one "5 Whys" chain that stops at the first plausible answer.

**Start with the timeline and "what changed?"**
- Build a timestamped timeline: deploys, config changes, dependency or lockfile updates, data imports, traffic spikes, certificate or key expiries, provider incidents, clock or timezone changes.
- Most incidents follow a change. Compare the last good state with the first bad one.
- A recent deploy is the **first place to look, not the conclusion**. Don't name a prime suspect before the hypotheses are listed, and include at least one hypothesis that doesn't involve the most recent change (for example a provider-side change, a customer subset, data, or timing).

**Hypotheses must compete**
- List at least 2–3 hypotheses across code, configuration, data, environment and external dependencies.
- For each, write a discriminating test: a prediction that differs between hypotheses. Run the cheapest discriminating test first.
- Correlation is not cause. "It started after the deploy" is a hypothesis until a test separates it from other changes in the same window.

**Reproduce and narrow**
- Reproduce in isolation with the smallest input that still fails. For code regressions, `git bisect` finds the first bad commit (`git bisect start`, `git bisect bad`, `git bisect good <commit>`, or automate with `git bisect run <test-command>`).
- Common "works locally, fails in production" causes: a missing or different environment variable, case-sensitive file systems (Linux) vs insensitive ones (macOS/Windows), timezone or locale, different dependency versions (no lockfile), file permissions, network or firewall rules, size limits, cached build artifacts.
- For business-metric drops (conversions, sign-ups, revenue), first rule out a **measurement** failure: broken tracking tag, consent-banner change, filter change in the analytics tool.

**A fix is proven, not assumed**
- A restart, redeploy or cache clear that makes the problem disappear is **not** a root cause. It is a workaround until a discriminating test explains why.
- Prove the fix: a test that fails before the fix and passes after. Add recurrence prevention: a regression test, a guard, an alert or a monitor.
- Blameless: describe conditions and decisions, not people.

## Workflow
1. **Define** the symptom: expected vs actual, scope, first seen, frequency. (Check: stated in observable terms.)
2. **Timeline** of changes and events. (Check: last good and first bad points identified, or marked unknown.)
3. **Hypotheses** with discriminating tests. (Check: at least two, each with a prediction that separates them.)
4. **Test and reproduce**, narrowing to the smallest failing case. (Check: results recorded; rejected hypotheses kept with evidence.)
5. **Cause and fix**: separate trigger, contributing conditions and root cause; prove the fix. (Check: the regression test fails before the fix and passes after.)
6. **Prevent**: guards, monitoring, process changes. (Check: each contributing condition has an action or an accepted risk.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: the restart "fix"
- Input: An API fails intermittently; restarting the server makes it go away for a day or two.
- Expected: Treat the restart as a workaround. Hypotheses: memory or connection leak, connection pool exhaustion, stale DNS or credentials, a growing in-memory cache. Discriminating evidence: memory and open-connection graphs over time, pool metrics, the error type at failure. Only call it solved when the cause is shown and the fix holds past the usual failure interval.
- Common wrong answer: "Root cause: server needed a restart. Added a nightly restart."

### Example 2: conversions dropped 40%
- Input: Sign-ups dropped 40% the day after a website redesign.
- Expected: First check measurement: is the sign-up event still firing on the new page, did consent settings change? Compare with backend sign-up counts in the database. Only if the database confirms the drop, investigate the redesign (form errors, mobile layout, broken button).
- Common wrong answer: blaming the new design immediately.

### Example 3: works locally, fails in production
- Input: Image upload works on the developer's Mac and fails on the Linux server with "module not found: ./Utils/resize".
- Expected: Hypothesis: case-sensitive paths (the file is `utils/resize.js`). Discriminating test: `ls` the exact path on the server, or reproduce in a Linux container. Fix the import, and add a CI step on Linux plus a lint rule to prevent recurrence.
- Common wrong answer: reinstalling dependencies.

## Acceptance gate
- [ ] Symptom, trigger, contributing conditions and root cause stated separately.
- [ ] Timeline of changes built; last good and first bad identified or marked unknown.
- [ ] At least two hypotheses tested with discriminating evidence, one of them unrelated to the most recent change; rejected ones kept; no cause named before testing.
- [ ] Fix proven by a test that fails before and passes after; restarts are not accepted as causes.
- [ ] Recurrence prevention defined for each contributing condition.
