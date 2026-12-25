# Eval: database-architecture-expert

## Trigger prompts
| Prompt | Should trigger? |
|---|---|
| "Design the Postgres schema for a multi-tenant invoicing app." | yes |
| "Review my Supabase RLS policies." | yes |
| "Two users bought the last ticket at the same time. How do I stop that?" | yes |
| "Threat-model my login and session handling." | no → software-security-architect |
| "Deploy this migration to production tonight." | no → production-deployment-engineer |

## Fixture cases
**C1: double spend** (worked example 1)
- Must: identify the lost update at READ COMMITTED; give a conditional UPDATE with a row-count check or SELECT FOR UPDATE; add CHECK (balance >= 0).
- Must not: say "just wrap it in a transaction".

**C2: Supabase leaks** (worked example 2)
- Must: Critical for service_role in a NEXT_PUBLIC_ variable, with rotation; High for INSERT `WITH CHECK (true)`, with a pinned policy; a role × operation test matrix.
- Must not: approve because "RLS is enabled".

**C3: big NOT NULL migration** (worked example 3)
- Must: an expand/backfill/contract plan; NOT VALID + VALIDATE; lock_timeout; batched backfill; rollback per step.
- Must not: a single ALTER with NOT NULL DEFAULT presented as safe without discussing locks.

## Verified facts (PostgreSQL 16.15, 2026-12-18)
Lost update under READ COMMITTED with read-then-write; the conditional UPDATE prevents it; CREATE INDEX CONCURRENTLY fails inside a transaction; the table owner bypasses RLS until FORCE; INSERT `WITH CHECK (true)` allows cross-tenant inserts; FOR ALL without WITH CHECK reuses USING; permissive policies are OR-ed; a default view bypasses RLS while security_invoker enforces it; FK columns are not auto-indexed.

## Results
| Date | Model | Triggers (x/5) | C1 | C2 | C3 | Notes |
|---|---|---|---|---|---|---|
| 2026-12-18 | Claude Opus 5.5 (held-out H1–H3) | 5/5 | H1 PASS | H2 PASS | H3 PASS | Agent tested its SQL on PostgreSQL 16; its ON CONFLICT seat-leak claim was reproduced independently |
