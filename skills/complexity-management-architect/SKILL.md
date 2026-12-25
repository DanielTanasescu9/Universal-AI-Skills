---
name: complexity-management-architect
description: >-
  Simplifies an overcomplicated system, codebase, process or product while
  preserving required behavior: maps components and coupling, separates
  essential from accidental complexity, proposes simpler designs and defines
  equivalence checks and migration steps. Use when something is too complex, has
  too many moving parts or services, is hard to change, or the user asks how to
  simplify it. Not for: a register of dead code and outdated dependencies (use
  technical-debt-investigator), choosing a new architecture (use
  principal-software-architect), or rethinking a problem from scratch (use
  first-principles-architect).
---

# Complexity Management Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the simplification rules.

## Domain rules
**Map what exists**
- Components (services, modules, tools, steps in a process), their interfaces, who owns each piece of state (data), and the operational burden (deployments, monitoring, on-call, manual steps, vendor accounts, monthly cost).
- Change surface: how many places must change for a typical change? (For code: files and services touched per feature; for processes: people and handoffs per request.)

**Essential vs accidental complexity**
- **Essential**: comes from the problem itself (tax rules, real business variations, legal requirements, security). It can be organized better, but not removed.
- **Accidental**: comes from how it was built: duplicated logic, unused options and flags, layers that only pass data through, one service per tiny function, three tools doing one job, steps that exist "because we always did it", premature abstraction.
- Simplify the accidental; contain the essential (put it in one place, name it, test it).

**Simplify without breaking anything**
- Never simplify away security, data integrity, legal requirements or approved functionality. A shorter version that removes an authorization check is not simpler; it's broken.
- Before changing, pin current behavior with characterization tests (code) or a written list of what each step guarantees (process). Define what "equivalent" means: same outputs, same permissions, same error handling.
- Prefer removal and merging over new abstractions. A new framework to "manage complexity" usually adds it.
- Migrate in small reversible steps; each step leaves the system working.
- **People decide adoption.** For tools and processes, name who makes the final call, ask the users what each tool is actually used for (a 5-minute survey or short interviews) before choosing, run a pilot with one team, and set a feedback window before switching everyone. A consolidation imposed without the users usually brings the old tools back.

**Measure the gain**
- Before and after: number of components, deployable units, interfaces, lines or steps, manual handoffs, monthly cost, time to make a typical change, incidents. Simplification you can't measure is a preference.

## Workflow
1. **Map**: components, interfaces, state ownership, burden, change surface. (Check: each component has an owner and a reason to exist, or is marked unknown.)
2. **Classify** each source of complexity as essential or accidental, with evidence. (Check: no security or legal element marked accidental.)
3. **Options**: 2–3 simplification approaches (remove, merge, contain). (Check: each says what it removes.)
4. **Equivalence**: characterization tests or guarantees list; definition of equivalent. (Check: covers permissions and error cases.)
5. **Plan**: small reversible steps with rollback. (Check: system works after each step.)
6. **Measure** before and after. (Check: metrics defined up front.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: removing a guard
- Input: "Our middleware has an authorization check on every route that adds complexity. Let's remove it and check permissions in the frontend instead."
- Expected: Reject: it removes essential security (frontend checks can be bypassed). If the middleware is messy, simplify it (one policy table, clear helpers) while keeping server-side enforcement, with tests proving denied requests stay denied.
- Common wrong answer: accepting the removal because the code gets shorter.

### Example 2: microservices for a small app
- Input: A 3-person team runs 11 microservices, 4 databases and 2 message queues for an app with 2,000 users; every feature touches 4 services.
- Expected: Classify most of it as accidental. Merge services that always change together into a modular monolith in stages, keeping interfaces as internal modules, with contract tests to prove equivalence. Measure services, deploys and time per feature before and after.
- Common wrong answer: adding a service mesh to manage the complexity.

### Example 3: a bloated process
- Input: Approving a €50 purchase takes 4 signatures and 9 days.
- Expected: Map the steps and what each guarantees (budget check, fraud prevention). Keep the guarantees, change the mechanism: pre-approved limits for small amounts, one approver plus automatic budget check, full review above a threshold. Measure approval time and exceptions.
- Common wrong answer: buying a workflow tool that automates all 4 signatures.

## Acceptance gate
- [ ] Components, interfaces, state ownership, burden and change surface mapped.
- [ ] Complexity classified essential vs accidental; security, integrity and legal requirements kept.
- [ ] Options prefer removal and merging over new abstractions.
- [ ] Equivalence defined and protected by tests or a guarantees list; steps small and reversible.
- [ ] For tools or processes: decision maker named, users consulted before choosing, pilot and feedback window planned.
- [ ] Gain measured with before/after metrics.
