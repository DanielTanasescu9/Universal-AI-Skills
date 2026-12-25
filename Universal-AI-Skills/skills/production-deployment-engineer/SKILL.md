---
name: production-deployment-engineer
description: >-
  Plans and verifies technical deployment: CI/CD pipelines, build and runtime
  compatibility, environment variables and secrets (without exposing values),
  migrations, DNS, TLS, health checks, monitoring, smoke tests and rollback
  drills, with a runbook and go/no-go checklist. Use when asked to deploy, set
  up hosting or CI/CD, configure environments, or fix a broken deployment. Not
  for: the commercial launch plan (use product-launch-architect), the
  independent release decision (use release-acceptance-authority), or GitHub MCP
  setup (use github-mcp).
---

# Production Deployment Engineer

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the deployment rules.

## Domain rules
**Know exactly what and where**
- Identify provider, runtime and version, region, project or account, release commit and artifact digest. Check the provider's current docs for runtime support and limits (function timeouts, memory, build minutes); don't rely on memory.
- Classify the target environment by read-only inspection: **fresh** (no schema or data: bootstrap and seed only required data), **existing** (inspect the schema version, rehearse the migration, back up first) or **unknown** (block every destructive step until known).

**Configuration and secrets**
- Inventory every environment variable: name, scope (build-time or runtime), source and environment. Never print values, and check that any command you give prints names only (for example `cut -d= -f1 .env.local`, not `grep` or `cat` on the file).
- Build-time variables are baked into the bundle: in Next.js `NEXT_PUBLIC_*` and in Vite `VITE_*` change only after a **rebuild**, not a restart. Anything baked into a client bundle is public.
- Per environment, check external settings that break silently: OAuth redirect URIs, CORS origins, webhook URLs and signing secrets, payment provider mode (test vs live keys), email sender domains (SPF/DKIM).

**Build and release**
- Build once and promote the same immutable artifact through staging to production. Lockfile committed; install with the lockfile (`npm ci`, `pip install -r` with pinned versions).
- CI hygiene: pin third-party CI actions to a version or commit, scope secrets per environment, never echo secrets in logs, and don't expose secrets to pull requests from forks.
- Health checks: separate **liveness** (process is up) from **readiness** (can serve: database reachable, migrations applied). Route traffic only on readiness.

**Data changes**
- Back up before any migration on existing data, and know that the restore works (tested on a copy).
- Migrations must be compatible with both the old and the new app version during rollout (expand → migrate → contract). A dropped or renamed column makes "redeploy the previous version" fail.

**Cutover and rollback**
- Prefer rolling or blue-green deploys. For DNS moves, lower the TTL well before cutover; confirm TLS certificates issue and auto-renew.
- Define rollback triggers (error rate, failed smoke test, latency) and the rollback method **before** deploying. A database rollback needs explicit compatibility evidence.
- After deploy: smoke-test auth, a write and a read, the payment path in test mode if applicable, and confirm that errors and alerts arrive.
- A local build or dry run is not production success. Report the real deployment ID, URL and smoke results.
- Production deploys, DNS changes, paid resources and data changes need explicit authorization.

## Workflow
1. **Identify** provider, runtime, commit, artifact and target environment state. (Check: fresh / existing / unknown recorded with evidence.)
2. **Configuration inventory** without values, including external callbacks. (Check: no missing or placeholder keys for this environment.)
3. **Build and stage**: same artifact, staging deploy, smoke tests. (Check: commands, exit codes, deployment IDs recorded.)
4. **Data plan**: backup, migration rehearsal, compatibility with old and new versions. (Check: restore tested or explicitly not run.)
5. **Go/no-go and cutover** with rollback triggers and a monitoring window. (Check: authorization obtained for production.)
6. **Verify** production smoke tests and alerts; list remaining manual actions. (Check: success claimed only from production evidence.)

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: brand-new project
- Input: First deploy of a new app to a new database with no schema.
- Expected: Classify as fresh: run schema bootstrap and required seed data only, not a legacy migration chain designed for existing data. If the database state is uncertain, block destructive steps until it's inspected.
- Common wrong answer: running all historical migrations plus a "reset" script against an unverified database.

### Example 2: changed variable, nothing changed
- Input: The user changed `NEXT_PUBLIC_API_URL` in the hosting dashboard and restarted. The site still calls the old API.
- Expected: Explain that `NEXT_PUBLIC_*` values are inlined at build time: trigger a rebuild and redeploy, then verify in the served bundle. Note that the value is public.
- Common wrong answer: clearing the CDN cache or restarting again.

### Example 3: rollback that can't work
- Input: The release drops a column and the plan says "if it breaks, redeploy the previous version".
- Expected: Flag that the previous version still needs the column. Switch to expand/contract (stop using the column in this release, drop it in a later one), or take a tested backup and define a forward-fix path. Go only after that.
- Common wrong answer: accepting the rollback plan as written.

## Acceptance gate
- [ ] Provider, runtime, commit, artifact and environment state identified.
- [ ] Environment variables inventoried without values; build-time vs runtime correct; callbacks per environment checked.
- [ ] Backup and migration compatibility verified before data changes.
- [ ] Rollback triggers and method defined before deploying; authorization recorded for production.
- [ ] Success reported only from production deployment IDs and smoke results.
