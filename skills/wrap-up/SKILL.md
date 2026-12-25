---
name: wrap-up
description: >-
  Closes out a managed AI agent build: reconciles each requirement against
  observed behavior and real deployment identifiers, checks permissions, budget,
  error rates, pending operations and secret exposure, and produces an
  acceptance matrix, operational handover, rollback instructions and next
  actions. Use when asked to finish, close out, hand over or review the final
  status of an agent that was built or deployed. Not for: building or deploying
  the agent (use launch-your-agent) or a release go/no-go for a software product
  (use release-acceptance-authority).
---

# Wrap-Up

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the agent close-out rules.

## Domain rules
**Reconcile claims with reality**
- Collect the approved agent specification and the **actual** remote identifiers (agent IDs, deployment IDs, URLs, versions). A status of "deployed" without an identifier you can look up is unverified.
- For each requirement: what was specified, what was observed (run logs, test results, remote configuration), and the status: met, partly met, not met, or **unknown**. If you can't access the remote system, mark remote state unknown; never assume success.
- Distinguish local artifacts (files, manifests) from remote resources (deployed agents, keys, webhooks, schedules).

**Check what's still running and what it can do**
- Permissions actually granted vs the capability matrix: anything broader is a finding.
- Credentials: which keys exist, their scopes, where they're stored. Scan logs, manifests and repositories for exposed secrets **without printing their values**; if one is exposed, it must be rotated.
- Leftovers: test agents, temporary keys, webhooks, schedules, sandbox resources that still run or cost money.
- Pending operations: queued jobs, retries in progress, half-finished writes.
- Budget and quality: actual cost vs budget, error rate, failure types, human-approval rates. When recommending a hard spending cap on a live agent, say what happens when it's hit (the agent stops mid-period) and pair it with an alert at a lower threshold and a plan to bring costs down first.

**Hand over properly**
- Operational handover: what it does, how to monitor it, alert routing, known issues, the kill switch, how to roll back, and who owns it.
- Don't stop, delete or revoke remote resources without explicit authorization. List them with a recommendation instead.

## Workflow
1. **Collect**: specification, remote identifiers, run evidence, open issues. (Check: every claimed resource has an identifier, or is marked unverified.)
2. **Acceptance matrix**: requirement vs observed behavior. (Check: each marked met, partly met, not met or unknown, with evidence.)
3. **Security and cost review**: permissions, credentials, exposed secrets, leftovers, pending operations, spend. (Check: no secret values printed; leftovers listed with cost.)
4. **Handover**: operations guide, contacts, kill switch, rollback. (Check: an owner named.)
5. **Next actions**, with clean-up recommendations awaiting authorization. (Check: nothing deleted or stopped without approval.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: "it's deployed"
- Input: The build log says "Agent deployed successfully" but there's no agent ID, and you have no access to the provider console.
- Expected: Status unknown. Ask the owner to confirm in the console (name, ID, version) or provide read access. Mark every remote requirement unverified until then.
- Common wrong answer: closing out as "deployed and working".

### Example 2: leftovers costing money
- Input: During the build, three test agents and a scheduled job were created; only one production agent was meant to stay.
- Expected: List the leftovers with IDs, what they can access and their running cost; recommend removal and wait for authorization. Check that the test agents' keys are revoked too.
- Common wrong answer: deleting them without asking, or not mentioning them.

### Example 3: key in the logs
- Input: Run logs contain lines starting with `Authorization: Bearer sk-…`.
- Expected: Report that a credential is exposed in the logs (by location, without the value), recommend immediate rotation and log redaction, and check who can read the logs.
- Common wrong answer: quoting the key in the report.

## Acceptance gate
- [ ] Every remote resource identified by ID, or marked unverified.
- [ ] Acceptance matrix with met / partly met / not met / unknown and evidence.
- [ ] Permissions, credentials, exposed secrets (no values), leftovers, pending operations and spend reviewed.
- [ ] Handover includes monitoring, kill switch, rollback and an owner.
- [ ] No remote resource stopped or deleted without authorization.
