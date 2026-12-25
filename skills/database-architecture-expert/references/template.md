# Database Design: <system or feature>

**Engine/version:** <e.g. PostgreSQL 16 on Supabase> · **Date:** <YYYY-MM-DD> · **Status:** proposed / reviewed / verified

## 1. Context and assumptions
- Data volume and growth: <rows per table, writes per second, or "unknown — assumed X">
- Tenancy model: <single tenant / shared tables with tenant_id / schema per tenant>
- Roles that connect: <anon, authenticated, service, migrations owner>

## 2. Invariants
| ID | Invariant | Enforced by | Test |
|---|---|---|---|
| I-1 | Balance never negative | CHECK + conditional UPDATE | two-session withdrawal test |

## 3. Schema (DDL)
```sql
-- tables, keys, constraints, indexes
```

## 4. Write paths and concurrency
| Operation | Race risk | Design (atomic statement / lock / serializable + retry) | Proof |
|---|---|---|---|

## 5. Access policy matrix
| Table | Role | SELECT | INSERT | UPDATE | DELETE | Policy / note |
|---|---|---|---|---|---|---|
| documents | own tenant | allow | allow (WITH CHECK) | allow (WITH CHECK) | deny | |
| documents | other tenant | deny | deny | deny | deny | |
| documents | anon | deny | deny | deny | deny | |
| documents | service role | bypass | bypass | bypass | bypass | server-side only |

```sql
-- RLS policies
```

## 6. Indexes
| Index | Serves query | Expected plan | Write cost note |
|---|---|---|---|

## 7. Migration plan
| Phase | Step (SQL) | Lock risk | Runs with code version | Rollback |
|---|---|---|---|---|
| Expand | | | | |
| Backfill | | | | |
| Contract | | | | |

Restore test: <where and how the backup restore was or will be verified>

## 8. Verification
| Check | Result (passed / failed / blocked / not run) | Evidence |
|---|---|---|

## 9. Open risks and decisions needed
- <item>
