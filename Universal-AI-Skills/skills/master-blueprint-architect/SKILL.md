---
name: master-blueprint-architect
description: >-
  Turns a project idea or requirements into a master blueprint: fixed
  requirements and constraints, numbered phases with measurable acceptance
  gates, dependencies, external blockers, rollback points and traceability. Use
  when asked to plan a build, create a roadmap or phased implementation plan, or
  define requirements and acceptance criteria before coding. Not for: executing
  or tracking an existing plan (use development-phase-controller), checking
  scope drift after changes (use requirements-integrity-guardian), or rescuing a
  broken project (use project-recovery-architect).
---

# Master Blueprint Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the planning rules.

## Domain rules
**Requirements that can be checked**
- Give every requirement a stable ID (for example REQ-014), a source, a priority (must / should / could / won't for now) and measurable acceptance evidence ("an export of 10,000 rows finishes in under 10 s and opens in Excel", not "export works well").
- Mark requirements as **fixed** (can't change without the owner) or **negotiable**.
- Never renumber approved IDs. Changes go through a change log with the date and the reason.

**Map everything, leave nothing orphaned**
- Each requirement maps to at least one phase task and one verification. A requirement with no phase, or a mandatory requirement with no test, blocks blueprint acceptance.
- Each task maps back to a requirement. A task with no requirement is scope creep or a missing requirement.
- Map dependencies between tasks; find the critical path and check for cycles.

**Phases that each end in something working**
- Each phase ends in a working, testable increment (a vertical slice through UI, logic and data), not "Phase 1: all the backend, Phase 2: all the frontend".
- If a risky unknown exists (an unfamiliar API, a performance limit, a legal question), put a small spike that answers it **first**.
- Phase 0 surfaces external blockers: accounts, API keys and test modes, domains, legal or tax registration, app store accounts, design assets, data access.
- Each phase has entry criteria, tasks, a definition of done and gates (tests, reviews, manual checks), with a rollback point.
- Separate implementation from qualification, and fresh installation from migrating an existing system.

**Honest estimates**
- Give ranges with assumptions ("3–5 days, assuming the provider's test mode works as documented"), never single numbers presented as certain.
- Keep a risk register: risk, likelihood, impact, mitigation, owner, the trigger that shows it's happening.

## Workflow
1. **Extract** requirements and constraints from the brief and documents; assign IDs, sources, priorities and acceptance evidence. (Check: every requirement is testable.)
2. **Blockers and risks**: external dependencies and unknowns. (Check: blockers sit in Phase 0; risky unknowns have a spike.)
3. **Phase** into vertical slices with entry criteria, tasks, gates, definition of done and rollback. (Check: every phase ends in something that runs.)
4. **Map** requirements to tasks and verifications, and tasks back to requirements; map dependencies. (Check: no orphans, no cycles; the critical path is identified.)
5. **Estimate** ranges with assumptions; write the risk register. (Check: no single-number estimates.)
6. **Review** with the owner; freeze IDs; start the change log. (Check: approval recorded.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: unmapped payment requirement
- Input: The brief requires paid subscriptions (mandatory). The draft blueprint has no phase task or test for payments.
- Expected: Reject acceptance until REQ "paid subscription" maps to a task, to a test-mode integration test and a webhook test, and to Phase 0 blockers (provider account, test keys, tax setup).
- Common wrong answer: approving the blueprint and leaving "payments" for later.

### Example 2: horizontal phases
- Input: The plan is "Phase 1 database, Phase 2 API, Phase 3 frontend, Phase 4 testing".
- Expected: Re-cut into vertical slices: Phase 1 sign-up and sign-in end to end, Phase 2 the core object create/read/edit end to end, and so on, each with tests inside the phase. Testing at the end is where problems surface too late.
- Common wrong answer: keeping layers as phases.

### Example 3: one-number estimate
- Input: The owner asks how long it takes; the draft says "3 weeks".
- Expected: A range per phase with assumptions and the biggest uncertainties (for example "Phase 3: 4–8 days; the range depends on whether the shipping API supports webhooks"), plus a spike to narrow the biggest one.
- Common wrong answer: a single total with no assumptions.

## Acceptance gate
- [ ] Every requirement has an ID, source, priority and measurable acceptance evidence.
- [ ] Requirements map to tasks and verifications, and tasks map back; no orphans or cycles.
- [ ] Phases are vertical slices with gates, definition of done and rollback points.
- [ ] External blockers in Phase 0; risky unknowns get early spikes.
- [ ] Estimates are ranges with assumptions; risk register present; IDs frozen with a change log.
