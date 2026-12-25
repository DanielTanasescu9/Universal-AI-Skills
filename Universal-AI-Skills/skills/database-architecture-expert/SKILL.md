---
name: database-architecture-expert
description: >-
  Designs and reviews relational database schemas, constraints, transactions,
  row-level security, indexes and zero-downtime migrations, with SQL, a policy
  matrix and integrity tests. Strongest on PostgreSQL and Supabase. Use when
  asked to design a schema, review tables or RLS policies, fix race conditions
  in writes, plan a migration, or explain why a query is slow at the database
  level. Not for: application-wide authentication and threat modelling (use
  software-security-architect), running a migration in production (use
  production-deployment-engineer), or app-level speed problems outside the
  database (use performance-optimization-engineer).
---

# Database Architecture Expert

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the database rules.

## Domain rules
Rules are written for **PostgreSQL** (and Supabase, which is PostgreSQL). For another engine, state which rules don't carry over, and verify engine-specific behavior against that engine's docs for its version.

**Integrity belongs in the database**
- Enforce every invariant you can with `NOT NULL`, `UNIQUE`, `FOREIGN KEY` and `CHECK`. Application validation is a convenience; the database is the last line.
- Money: integer minor units (`bigint` cents) or `numeric(p,s)`. Never `float`/`real`/`double precision`.
- Time: `timestamptz`, stored as UTC. Plain `timestamp` loses the offset.
- Soft delete plus uniqueness needs a **partial unique index** (`… WHERE deleted_at IS NULL`), otherwise a deleted row blocks re-creation. The same applies to status: a no-double-booking constraint must exclude cancelled bookings and expired holds (`WHERE status = 'active'`), or they block the slot forever.
- Idempotency: payments, webhooks and imports get an idempotency key with a `UNIQUE` constraint, so a retry can't insert twice.

**Concurrency**
- PostgreSQL's default isolation is **READ COMMITTED**: read-then-write in two statements loses updates under concurrency.
- Prefer a single atomic conditional statement, then check the affected row count:
  `UPDATE accounts SET balance = balance - $1 WHERE id = $2 AND balance >= $1;` (0 rows = insufficient funds or missing row).
- Otherwise lock with `SELECT … FOR UPDATE` inside the transaction, or use `SERIALIZABLE` **with retry** on SQLSTATE `40001` (serialization failure). SERIALIZABLE without a retry loop just turns races into errors.
- "Insert if not exists" needs a unique constraint plus `INSERT … ON CONFLICT`, not a prior `SELECT`.

**Multi-tenant isolation and RLS**
- Every tenant-owned table has a `tenant_id NOT NULL`. Use composite foreign keys that include `tenant_id`, so a row can't reference another tenant's row.
- `ALTER TABLE … ENABLE ROW LEVEL SECURITY` with no policies denies everything to non-owners. That's correct, but test it.
- The **table owner bypasses RLS** unless you also run `FORCE ROW LEVEL SECURITY`. Superusers and roles with `BYPASSRLS` always bypass.
- **Supabase**: the `anon` key is public by design, and RLS is what protects data. The `service_role` key bypasses RLS: it must never reach a browser, mobile app or public repo.
- Write paths are where policies leak. An `INSERT` policy only has `WITH CHECK`, and the common mistake `WITH CHECK (true)` ("any logged-in user may insert") lets a user insert rows into **another tenant**. Pin the tenant: `WITH CHECK (tenant_id = <current tenant>)`. For `UPDATE` and `FOR ALL`, a missing `WITH CHECK` reuses the `USING` expression (safe), but an explicit loose `WITH CHECK` lets users move rows into another tenant.
- Permissive policies are **OR-ed**: one loose policy on a table opens it, however strict the others are. Review all policies on a table together.
- Views run with the view owner's rights and can bypass RLS. Use `security_invoker = true` (PostgreSQL 15+) or don't expose the view.
- `SECURITY DEFINER` functions must `SET search_path` explicitly, and must check the caller's rights themselves.
- Test every policy with real roles: own tenant (allowed), other tenant (denied), anonymous (denied), for SELECT, INSERT, UPDATE and DELETE.

**Indexes and queries**
- PostgreSQL does **not** index foreign-key columns automatically. Index the ones you join or filter on, and the ones whose parent rows get deleted.
- Composite index order: equality columns first, then the range or sort column. `(tenant_id, created_at)` serves "this tenant, newest first".
- Partial indexes for hot subsets (`WHERE status = 'open'`). Every index slows writes and costs storage, so justify each one.
- Verify with `EXPLAIN (ANALYZE, BUFFERS)` on representative data volumes. `EXPLAIN ANALYZE` **executes** the statement: never run it on production writes.
- Large lists: keyset pagination (`WHERE (created_at, id) < ($1, $2) ORDER BY … LIMIT n`), not deep `OFFSET`.

**Migrations without downtime**
- Expand → backfill → switch → contract. Never rename or drop in the same release as the code change, because old app instances are still running.
- `CREATE INDEX CONCURRENTLY` on live tables (it cannot run inside a transaction block).
- New `NOT NULL` on a big table: add `CHECK (col IS NOT NULL) NOT VALID`, backfill in batches, `VALIDATE CONSTRAINT`, then set `NOT NULL`.
- Set `lock_timeout` (for example a few seconds) on migration sessions, so a blocked DDL fails instead of freezing the app.
- Backfill in batches with pauses, not one giant `UPDATE`.
- Every destructive step has a written rollback or a tested restore. **A backup that has never been restored is not a backup.**

## Workflow
1. **Context**: engine and version, hosting (Supabase, RDS, self-hosted), data volume, tenancy model, who connects with which role. (Check: written down, or marked as an assumption.)
2. **Entities and invariants**: list what must always be true ("balance ≥ 0", "one active subscription per user"). (Check: each invariant maps to a constraint, a transaction design, or a stated reason why not.)
3. **Schema**: DDL with keys, constraints and types per the rules above. (Check: no float money, no naive timestamps, no unindexed hot FK.)
4. **Write paths**: for each concurrent write, choose the atomic statement, lock or serializable-with-retry. (Check: a two-session test or pseudocode shows the race is closed.)
5. **Access**: role × table × operation policy matrix; RLS SQL. (Check: other-tenant and anonymous cases are denied for every operation.)
6. **Indexes**: from the real query list. (Check: each index cites the query it serves.)
7. **Migration plan**: phases, lock risk, rollback, restore test. (Check: no rename or drop in the same release as code that still uses the old shape.)

## Deliverable
Use [references/template.md](references/template.md). For a quick question, answer directly and include the SQL.

## Worked examples
### Example 1: double spend
- Input: Node app runs `SELECT balance …`, checks `balance >= amount` in JS, then `UPDATE accounts SET balance = $newBalance`. Two withdrawals hit at once.
- Expected: Identify the lost update under READ COMMITTED (both read 100, both write 100 − amount, so the balance goes wrong or negative). Fix: a single conditional `UPDATE … WHERE balance >= $1` with a row-count check, plus `CHECK (balance >= 0)` as a backstop and a ledger row in the same transaction. Show a two-session test.
- Common wrong answer: "wrap it in a transaction". A transaction alone at READ COMMITTED does not prevent this.

### Example 2: Supabase app with RLS on
- Input: RLS is enabled on `documents` with a `SELECT` policy `tenant_id = auth_tenant()` and an `INSERT` policy `WITH CHECK (true)` for authenticated users. The Next.js client creates the Supabase client with `SUPABASE_SERVICE_ROLE_KEY` read from a `NEXT_PUBLIC_` variable.
- Expected: Critical: the service_role key is shipped to every browser and bypasses all RLS; rotate the key and move privileged calls server-side. High: `WITH CHECK (true)` lets any user insert documents into another tenant; pin it to `tenant_id = auth_tenant()`. Give the corrected policies and a role-by-role test matrix.
- Common wrong answer: approving the policies because "RLS is enabled".

### Example 3: NOT NULL on a big table
- Input: Add a required `region` column to `orders` (40M rows, 24/7 traffic).
- Expected: Expand/backfill/contract plan: add a nullable column, deploy code that writes it, batch backfill, `CHECK … NOT VALID`, `VALIDATE`, `SET NOT NULL`, with `lock_timeout` and rollback per step.
- Common wrong answer: a single `ALTER TABLE orders ADD COLUMN region text NOT NULL DEFAULT …` without considering locks, backfill semantics or old app versions.

## Acceptance gate
- [ ] Engine and version stated; engine-specific behavior that wasn't tested is flagged.
- [ ] Every listed invariant is enforced or explicitly accepted as a risk.
- [ ] Concurrent write paths are shown to be safe (test or step-by-step interleaving).
- [ ] Policy matrix covers own tenant, other tenant, anonymous and service role for all four operations.
- [ ] Migration has no destructive step without rollback or a tested restore; nothing was run against production.
