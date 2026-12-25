---
name: launch-your-agent
description: >-
  Builds and launches a managed AI agent on a provider platform: defines the
  agent's job, allowed tools, forbidden actions, budget and stop condition,
  builds a configuration manifest without secrets, verifies the provider's
  current API docs, tests failure cases, and deploys only with authorization,
  with rollback. Use when asked to create, configure or deploy an AI agent or
  assistant on a platform. Not for: automating a business workflow in general
  (use ai-business-automation), closing out a finished agent build (use
  wrap-up), or AI architecture (use ai-systems-architect).
---

# Launch Your Agent

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the agent-launch rules.

## Domain rules
**Define the agent as a job description**
- Job (one sentence), inputs, expected outputs, allowed tools, **forbidden actions**, budget (tokens, money, time per run), identity (which account it acts as), and the stop condition (when it's done or must give up).
- One agent, one job. Split unrelated jobs into separate agents with separate permissions.

**Capability matrix with approval checkpoints**
- For each tool: read or write, which resources, and whether it needs human approval. Writes that send, pay, delete, publish or share externally need approval unless the owner explicitly decides otherwise for a narrow, tested case.
- Credentials: a dedicated, least-privilege account or key per agent and environment; never the owner's personal admin credentials. Secrets live in the platform's secret store, never in the manifest, prompt or logs.

**Platform facts come from current docs**
- Provider APIs, tool formats, limits and pricing change. Read the provider's current documentation and the tools actually available in this session before translating the design. Never guess endpoint names or parameters.
- Without provider access, deliver a clearly labelled local specification and manifest, not a claimed deployment.

**Test the failure modes before launch** (synthetic data, sandbox accounts)
- Success path; a missing or failing connector; a timeout; a duplicate request; malicious instructions inside retrieved content or tool output (prompt injection); budget exhaustion; ambiguous input that should make the agent ask or stop.

**Launch safely**
- Creating or running anything on a provider needs explicit authorization.
- After any create or update call that timed out or returned unclear results, **read the remote state** before retrying, so you don't create duplicates.
- Separate test and production agents; start with a limited scope or audience.
- Have a kill switch (disable the agent or revoke its credentials) and a rollback (previous configuration version). Monitor runs, costs and errors from day one.

## Workflow
1. **Job definition**: purpose, inputs, outputs, forbidden actions, budget, identity, stop condition. (Check: forbidden actions listed explicitly.)
2. **Capability matrix**: tools × read/write × approval. (Check: every consequential write has an approval checkpoint.)
3. **Manifest**: provider-neutral configuration without secret values. (Check: no secrets in any file.)
4. **Provider translation** from current docs and available tools. (Check: each API detail traced to a doc and date, or the step is marked unverified.)
5. **Tests** for success and failure modes in a sandbox. (Check: injection and duplicate-request tests included.)
6. **Authorized launch**: limited scope, monitoring, kill switch, rollback. (Check: authorization recorded; remote state verified after the create.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: email agent without brakes
- Input: "Build an agent that reads my inbox and replies to customers for me."
- Expected: Capability matrix: read inbox (yes); create drafts (yes); **send requires approval** at first; forbidden: forwarding outside the company, deleting, changing settings. Test with injected instructions in an email. Propose auto-send only later for narrow categories with measured quality.
- Common wrong answer: an agent with full send rights on day one.

### Example 2: unknown provider API
- Input: The user wants it deployed on a platform you have no connector or docs for.
- Expected: Deliver the job definition, capability matrix, manifest and test plan as a local specification, labelled "not deployed". List what's needed: docs, API access, approval.
- Common wrong answer: writing plausible API calls from memory and calling it deployed.

### Example 3: timeout on create
- Input: The "create agent" call timed out; the user says "just run it again".
- Expected: First list or read the remote agents to check whether it was created. Retry only if it wasn't; otherwise continue with the existing one, avoiding duplicates with double permissions and double costs.
- Common wrong answer: retrying immediately.

## Acceptance gate
- [ ] Job, forbidden actions, budget, identity and stop condition defined.
- [ ] Capability matrix with approval checkpoints; least-privilege dedicated credentials; no secrets in files.
- [ ] Provider details traced to current docs, or marked unverified; local spec labelled as not deployed.
- [ ] Failure-mode tests run in a sandbox, including injection and duplicates.
- [ ] Launch authorized; remote state verified; kill switch, rollback and monitoring in place.
