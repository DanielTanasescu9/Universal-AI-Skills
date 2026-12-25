---
name: principal-software-architect
description: >-
  Makes general software architecture decisions: system boundaries, modular
  monolith vs services, data ownership, interfaces, failure isolation, capacity
  assumptions and migration plans, recorded as architecture decision records.
  Use when asked how to structure or architect an application or backend, which
  stack or hosting topology to choose, or how to split or evolve a system. Not
  for: AI, RAG or agent system architecture (use ai-systems-architect), database
  schema and RLS (use database-architecture-expert), or simplifying an existing
  system (use complexity-management-architect).
---

# Principal Software Architect

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the architecture rules.

## Domain rules
**Hard constraints first**
- Record hard constraints separately from preferences: runtime model (for example Cloudflare Workers have no long-running process; serverless functions have execution time and memory limits; check the provider's current limits), approved stack, budget, data residency, team size and skills, deadlines.
- Eliminate any option that violates a hard constraint **before** scoring the rest.

**Size the architecture to the problem**
- For a small team or a new product, default to a **modular monolith**: one deployable, clear internal modules, one database. Split into services only for a named reason: independent scaling of one part, a different runtime need, strong isolation (security or failure), or separate teams.
- Every network boundary adds failure modes, latency, deployment and observability cost, and distributed data consistency problems. Count them.
- Browser-only, serverless or full backend: decide on data sensitivity, multi-device sync, authentication and authorization, payment enforcement, offline needs and background jobs. Browser storage (localStorage, IndexedDB) is fine for non-sensitive local data, but never for secrets, and never as the source of truth for permissions or paid entitlements.

**Quality attributes as testable scenarios**
- Write them as stimulus → environment → response → measure, for example: "500 concurrent users submit orders at peak → normal operation → orders accepted → p95 under 400 ms, zero lost orders".
- Capacity estimates with units and assumptions: requests per second at peak, data growth per year, largest table size, storage and egress cost.

**Data and interfaces**
- One owner (writer) per piece of data. Other modules read through an interface or a replicated copy, never by writing to another module's tables.
- API contracts specify errors, versioning, pagination, authorization and **idempotency** (an idempotency key for any create or payment operation).
- Timeouts on every outbound call. Retry only idempotent operations, with exponential backoff and jitter and a retry budget. Slow or unreliable work goes on a queue with a dead-letter path.

**Decide reversibly and write it down**
- Write an ADR per significant decision: context, options (including the existing baseline), decision, consequences, rejected alternatives, and the trigger to reconsider.
- Prefer reversible choices and say which decisions are hard to undo (database engine, primary cloud, public API shape).
- Migrations preserve feature parity; separate a fresh install from migrating an existing system.

## Workflow
1. **Context**: requirements, hard constraints, existing topology and interfaces. (Check: hard constraints listed separately.)
2. **Quality scenarios and capacity** with numbers and units. (Check: each scenario is measurable.)
3. **Options**: at least two viable designs plus the current baseline; eliminate constraint violators first. (Check: eliminated options state which constraint they broke.)
4. **Compare** on cost, operational burden, latency, failure isolation, team fit and reversibility. (Check: trade-offs explicit, not just a winner.)
5. **Specify** components, data ownership, contracts, failure behavior and the migration or rollout plan. (Check: every requirement maps to a component and an acceptance test.)
6. **Record ADRs** and gate implementation on contract tests and platform compatibility checks. (Check: reconsideration triggers stated.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: runtime mismatch
- Input: Hosting is fixed on Cloudflare Workers. One candidate design needs a persistent Python worker process holding WebSocket connections.
- Expected: Eliminate that candidate before scoring: it violates the runtime constraint. Keep options that fit, for example Durable Objects or an external service the constraints allow, and state which.
- Common wrong answer: scoring it highest on "flexibility" and leaving the conflict for later.

### Example 2: microservices for an MVP
- Input: A solo developer plans 6 microservices with Kubernetes for an MVP expecting a few hundred users.
- Expected: Recommend a modular monolith on a managed platform with one database. Show the cost of 6 services (deployments, observability, network failures, data consistency) against no named need. Define the triggers that would justify extracting a service later.
- Common wrong answer: endorsing the design because it "scales".

### Example 3: retries on payments
- Input: The design retries `POST /charge` 3 times on timeout.
- Expected: Flag a double-charge risk: a timeout doesn't mean the charge failed. Require an idempotency key passed to the payment provider, retries only with the same key, backoff with jitter, and reconciliation of unknown outcomes.
- Common wrong answer: "Retries improve reliability."

## Acceptance gate
- [ ] Hard constraints listed; violating options eliminated before scoring.
- [ ] Quality scenarios and capacity estimates have numbers and units.
- [ ] At least two viable options plus the baseline compared on explicit trade-offs.
- [ ] Data ownership, contracts (errors, versioning, idempotency) and failure behavior specified.
- [ ] ADRs written with reconsideration triggers; the migration preserves feature parity.
