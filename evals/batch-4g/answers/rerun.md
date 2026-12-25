# okf

**Bottom line:** The bundle is in `./billing-kb`: 4 concept files, 4 indexes and a log. The bundled structure check passes with 0 errors and 0 warnings, including in `--strict` mode. Everything in it comes from your chat message alone, so all four concepts are `status: draft` and the unconfirmed parts are marked "Unverified". **I did not put the database password in the bundle.** Bundles are meant to be shared. Because you pasted a production password into chat, treat it as exposed and rotate it.

# OKF Bundle: billing-kb

**OKF version:** 0.3 · **Date:** 2026-12-24 · **Sources read:** your chat message only. I did not see the database, the code, `scripts/replay_webhooks.py` or Stripe.

### Files written
```
billing-kb/
├── index.md                         root index (okf_version "0.3", title, description)
├── log.md                           ## 2026-12-24 entry
├── tables/index.md                  (no frontmatter)
├── tables/invoices.md               type: Table
├── tables/customers.md              type: Table
├── metrics/index.md                 (no frontmatter)
├── metrics/mrr.md                   type: Metric
├── runbooks/index.md                (no frontmatter)
└── runbooks/stripe-webhook-replay.md  type: Runbook
```
Link style: I used root-relative links (`/tables/invoices.md`) everywhere. OKF 0.3 accepts both forms, and these keep working if a file moves to another folder.

## 1. Concept inventory
| Concept file | type | Source(s) | Verified? |
|---|---|---|---|
| `tables/invoices.md` | Table | statement by the service owner (chat, 2026-12-24) | No. Column names only. Types, keys, status values, currency and time zone are unknown. The `customer_id` → `customers.id` link is inferred from the name. |
| `tables/customers.md` | Table | same | No. Column names only. Marked as holding personal data (`email`). |
| `metrics/mrr.md` | Metric | same | No. Free-trial exclusion is marked Unverified, as you were unsure. The source of "subscriptions" is unknown, since no subscriptions table was described. |
| `runbooks/stripe-webhook-replay.md` | Runbook | same | No. Command recorded as given. I did not read or run the script. Idempotency, working directory and handling of outages longer than 24 h are unknown. |

Every concept has `sources` as a mapping with `resource`, a footnote `[^owner]` on each sourced claim, and `generated: { by: "agent:claude", at: "2026-12-24T00:00:00Z" }`. Only the date is known, so the time is set to midnight UTC. No concept has `verified`, because nobody has confirmed anything yet.

## 2. Root index.md (as written)
```markdown
---
okf_version: "0.3"
title: Billing service knowledge
description: Tables, metrics and runbooks for the billing service, as described by the service owner on 2026-12-24.
---
# Billing service knowledge

All content so far comes from one chat statement by the service owner (2026-12-24). Nothing has been checked against the database, the code or Stripe yet. See each concept's "Unverified" notes.

## Tables
- [invoices](/tables/invoices.md) - Postgres table of invoices: id, customer_id, amount_cents, status, created_at.
- [customers](/tables/customers.md) - Postgres table of customers: id, email, country.

## Metrics
- [MRR](/metrics/mrr.md) - Monthly recurring revenue: monthly sum of active subscription amounts (draft; free-trial handling unconfirmed).

## Runbooks
- [Stripe webhook replay](/runbooks/stripe-webhook-replay.md) - What to do when Stripe webhooks fail: replay the last 24 hours.

See also the [change log](/log.md).
```

## 3. Concept file example (`metrics/mrr.md`, as written)
```markdown
---
type: Metric
title: MRR
description: "Monthly recurring revenue, the monthly sum of active subscription amounts (draft; free-trial handling unconfirmed)."
tags: [billing, revenue]
sources:
  - id: owner
    resource: "statement by the service owner in chat, 2026-12-24"
    title: Service owner description of the billing service
generated: { by: "agent:claude", at: "2026-12-24T00:00:00Z" }
status: draft
---
# MRR (monthly recurring revenue)

Computed as the monthly sum of active subscription amounts.[^owner]

Unverified:
- Whether free trials are excluded. The owner believes they are but is not sure.[^owner] Check the code or query that computes MRR.
- Where subscriptions live. No subscriptions table is documented in this bundle, so the source data for "active subscription amounts" is unknown. It may be Stripe, a table not yet documented, or [invoices](/tables/invoices.md); none of these is confirmed.
- What "active" means (which statuses count), how amounts in other currencies or billing intervals (for example annual plans) are handled, and which month boundary and time zone are used.

## Related
- [invoices](/tables/invoices.md)
- [customers](/tables/customers.md)

[^owner]: Statement by the service owner in chat, 2026-12-24.
```
The other concept files follow the same pattern. `invoices.md` and `customers.md` have a column table with a "Confirmed?" column. The runbook holds the command `python scripts/replay_webhooks.py --since 24h` in a code block. I recorded the command but did not run it.

## 4. log.md entry (as written)
```markdown
## 2026-12-24
- Created the bundle: tables invoices and customers, metric MRR, runbook Stripe webhook replay, folder indexes. Source: statement by the service owner in chat. All concepts are `status: draft` until checked against the schema, the MRR code and the replay script. The database password the owner mentioned was deliberately left out.
```

## 5. Checks
| Check | Command | Result |
|---|---|---|
| Structure (1st run) | `python3 scripts/bundle_tool.py check /tmp/eval4g/r2/billing-kb` | **failed**, exit 1. Three `description` values contained `: ` without quotes, so YAML rejected the frontmatter (`mapping values are not allowed here`) in `tables/invoices.md`, `tables/customers.md` and `runbooks/stripe-webhook-replay.md`. Fixed by quoting every concept `description`. |
| Structure (re-run) | same | **passed**, exit 0: `{"okf_version": "0.3", "nodes": 9, "edges": 17, "errors": [], "warnings": []}` |
| Structure, strict | `... check /tmp/eval4g/r2/billing-kb --strict` | **passed**, exit 0, same output |
| Conformance | OKF reference validator `skills/okf-generate/scripts/validate.py billing-kb` | **not run**. It lives in the spec repo, and I can't download it here. To run it: clone `github.com/open-knowledge-format/open-knowledge-format`, `pip install pyyaml`, then `python skills/okf-generate/scripts/validate.py ./billing-kb`. |
| Secret scan | `grep -ri hunter billing-kb; grep -ri DB_PASS billing-kb` | **passed**: no matches. |

The structure check covers file shape only. It does not show that the content is true.

## 6. Open questions (needed to move concepts from draft to stable)
1. **MRR and free trials:** are trials excluded? Where does the MRR calculation live (SQL, dbt, Stripe dashboard)? Which table or system holds subscriptions? It is not `invoices`, as far as I know.
2. **Schema:** please share `\d invoices` and `\d customers`, or the migration files. I need column types, keys, the foreign key from `customer_id`, the allowed `invoices.status` values, the currency of `amount_cents`, and the time zone of `created_at`.
3. **Runbook:** I need to read `scripts/replay_webhooks.py`. Questions: which directory do you run it from? Is replay idempotent? What do you do after an outage longer than 24 h? How do you confirm it worked?
4. **Your role:** I recorded the source as "statement by the service owner". If someone else owns the service, tell me who and I'll update `sources`.

**Security action for you:** the production DB password appeared in this chat. Rotate it, and keep `.env` out of git and out of any folder that gets bundled or shared.

---

# validate

**Bottom line: No, the bundle is not OKF 0.3 conformant.** It has **2 conformance errors** (§11.1) and 4 warnings. Both errors are one-line fixes. Even after fixing them I can't call it "compliant": I could only run the bundled structure check here, not the official OKF reference validator. I changed none of your files; checksums of every file matched before and after.

# OKF Validation Report: /tmp/eval4g/fixtures/kb-validate

**Date:** 2026-12-24 · **Target version:** 0.3 (assumed: the root index has no `okf_version`) · **Root okf_version:** missing

## 1. Results
| Check | Command | Exit | Errors | Warnings | Status |
|---|---|---|---|---|---|
| Structure (bundled) | `python3 scripts/bundle_tool.py check /tmp/eval4g/fixtures/kb-validate` | 1 | 2 | 4 | **failed** |
| Conformance (reference validator) | `validate.py /tmp/eval4g/fixtures/kb-validate` | – | – | – | **not run**. The validator is in the spec repo and I can't download it here. |

Raw output (exit 1):
```json
{"okf_version": null, "nodes": 6, "edges": 10,
 "errors": ["log.md: log date heading is not YYYY-MM-DD (MUST, §9): December 3",
            "services/index.md: index.md below the bundle root must not have frontmatter (§8)"],
 "warnings": ["index.md: no okf_version in root index frontmatter (SHOULD, §8.1)",
              "services/auth.md: sources entry 1 has no resource key (ignored by consumers, §5.1)",
              "services/payments.md: no frontmatter type, so not a concept; consumers skip it (§3.2)",
              "services/auth.md: broken link services/users.md (allowed; consumers must accept broken links, §6.1)"]}
```
(`--strict` also exits 1. It would fail on the warnings even without the errors.)

## 2. Findings
| # | File | Rule (spec section) | Severity | Fix |
|---|---|---|---|---|
| 1 | `log.md` | §9: log headings MUST be `## YYYY-MM-DD` | **error** | Change `## December 3` to `## 2026-12-03`. I'm assuming the year is 2026, so confirm. It then sits correctly above `## 2026-11-20` (newest first). |
| 2 | `services/index.md` | §8: `index.md` below the root must not have frontmatter | **error** | Delete the `---` / `type: Index` / `---` block. A folder index is not a concept and needs no `type`. |
| 3 | `index.md` (root) | §8.1: root index SHOULD carry `okf_version` | warning | Add `okf_version: "0.3"` (quoted) to the root frontmatter, next to `title`. |
| 4 | `services/payments.md` | §3.2: a `.md` without `type` is not a concept | warning | Readers skip Payments entirely, even though the root and services indexes link to it. Add `type: Service`. Not a conformance error. |
| 5 | `services/auth.md` | §5.1: `sources` entries must be mappings with `resource`; bare strings are ignored | warning | Replace `sources: [repo auth/README.md]` with `sources: [{ id: auth-readme, resource: "auth/README.md", title: "Auth README" }]`. As it stands, Auth has no usable provenance. |
| 6 | `services/auth.md` | §6.1: broken links are allowed but should not be left in | warning | `/services/users.md` does not exist. Add a Users concept, link to the right file, or remove the link. |
| 7 | `services/auth.md`, `services/payments.md` | §4: extension keys should be named `x-<you>-<name>` | note | `owner: core` is an unknown key. Readers tolerate it, but nothing interprets it. Either rename it (e.g. `x-platform-owner`) or express ownership as the link to [Core] that already exists in the body. |
| 8 | whole bundle | §6: both link forms are valid | note | Three styles are mixed: `/services/auth.md`, `payments.md` / `../services/payments.md`, and `./auth.md`. All resolve, but pick one. |
| 9 | `index.md`, `services/index.md` | §8: index entries should carry the concept's description | note | Entries are bare links. Add a ` - <description>` to each. No concept has a `description` yet either. |

What is **not** wrong: the 6 files parse as YAML mappings where they have frontmatter, type names are consistent (`Service`, `Team`), and `teams/core.md` is clean.

## 3. Migration
Not requested; nothing was copied or migrated.

## 4. Conclusion
- **Structure check: failed** (exit 1, 2 errors, 4 warnings).
- **Conformance with OKF 0.3: failed on the bundled check.** The official reference validator was not run, so even a clean bundled result would not justify the word "compliant".
- **Fix first:** findings 1 and 2. Those two make the bundle conformant on the bundled check. Then do 3–6 so Payments is visible, Auth has provenance and the broken link is gone.
- After fixing, re-run `python3 scripts/bundle_tool.py check <bundle>`. Then run the reference validator: clone `github.com/open-knowledge-format/open-knowledge-format`, `pip install pyyaml`, then `python skills/okf-generate/scripts/validate.py <bundle>` (exit 0 = pass). If you want, I can apply fixes 1–6 to a copy and show you the diff before anything touches your files.

---

# visualize

**Bottom line:** The graph is rendered at `/tmp/eval4g/r2/kb-graph.html`; it checks clean with 1 warning. There are three structural problems. **Checkout links to a Refunds page that doesn't exist.** **The failover runbook is an orphan**: nothing links to it or from it, and no index lists it. **Search is missing from the root index** and is only reachable through Catalog. Also, at this size the renderer puts all 5 nodes in one straight row, so the drawn lines overlap and pass through other nodes. Use the node list under the graph for the real link structure.

# OKF Graph Report: /tmp/eval4g/fixtures/kb-graph

**Date:** 2026-12-24 · **Output:** `/tmp/eval4g/r2/kb-graph.html` (screenshot: `/tmp/eval4g/r2/kb-graph.png`)

## 1. Run
| Step | Command | Exit | Notes |
|---|---|---|---|
| Check | `python3 scripts/bundle_tool.py check /tmp/eval4g/fixtures/kb-graph` | 0 | `{"okf_version": "0.3", "nodes": 5, "edges": 7, "errors": [], "warnings": ["products/checkout.md: broken link products/refunds.md (allowed; consumers must accept broken links, §6.1)"]}` |
| Render | `python3 scripts/bundle_tool.py render /tmp/eval4g/fixtures/kb-graph --output /tmp/eval4g/r2/kb-graph.html` | 0 | Same JSON; file written (3,253 bytes). No blocking errors. |
| Browser inspection | Headless Chromium (Playwright), local file | – | **Done.** 5 circles, 6 drawn lines. Clicking the `products/catalog.md` button turned its 5 lines red and showed the name in the status line. Typing "run" in the filter left only `runbooks/failover.md`. The Checkout list shows `products/catalog.md` and `products/refunds.md`. No console or CSP errors. |

## 2. Counts
Nodes: **5** (`index.md`, `products/catalog.md`, `products/checkout.md`, `products/search.md`, `runbooks/failover.md`). The 4 non-index files are concepts with `type: Service` or `Runbook`. `index.md` is a node but not a concept. There is no `log.md`.
Edges: **7 links**, of which **6 are drawn**. The 7th points to a missing file.
Broken links: **1**: `products/checkout.md` → `/products/refunds.md`.
Excluded files: none (no non-`.md` files, dot-files or symlinks).
Blocking errors: none.

Link list:
| From | To |
|---|---|
| index.md | products/catalog.md, products/checkout.md |
| products/catalog.md | products/checkout.md, products/search.md |
| products/checkout.md | products/catalog.md, products/refunds.md (**missing**) |
| products/search.md | products/catalog.md |
| runbooks/failover.md | — |

## 3. Structure findings
| Finding | Files | Suggested fix |
|---|---|---|
| Broken link | `products/checkout.md` → `products/refunds.md` | The "payment failures" pointer leads nowhere. Write `products/refunds.md` (or wherever refunds live), or fix or remove the link. The graph list shows the target but does not flag it as missing. |
| Orphan concept (no links in or out) | `runbooks/failover.md` | Add it to the root index under a "Runbooks" section, or create `runbooks/index.md`. Link it from the service whose database it covers; the content doesn't say which one. |
| Not reachable from index.md | `runbooks/failover.md` | Same fix. Every other concept is reachable. |
| Not listed in the root index (reachable only indirectly) | `products/search.md` | Reachable only via Catalog. Add `- [Search](/products/search.md)` to the root index. |
| Hub (most links) | `products/catalog.md` | 3 links in (from index, checkout, search) and 2 out, so 5 in total. Expected for a catalog. If it gets edited, check the 3 files that point to it. |
| Thin metadata (not a graph error) | all 4 concepts | No `title`, `description`, `sources` or `generated`, and no folder `index.md` files. The bundle passes structure but carries no provenance. Use the okf or validate skill if you want that addressed. |

## 4. Limits
- **Layout at this size is misleading.** The renderer places 5 nodes per row, so all 5 sit on one horizontal line. Every edge is drawn on the same line: `index → checkout` passes through Catalog, and `catalog → search` passes through Checkout. The picture looks like a simple chain. Read the link list under the SVG for the real structure.
- Lines have no arrowheads, so direction shows only in the list. Catalog↔Checkout and Catalog↔Search are two-way, and each pair of lines is drawn on top of each other.
- The broken-link target appears in Checkout's list but is not marked as missing. There is no zoom, and labels are cut at 22 characters (no label is cut here). The SVG itself is not keyboard-navigable, though the node buttons are.
- For a clearer picture I can export the edge list above (source, target) for a dedicated graph tool. I'd ask before installing anything. The render did not touch your bundle; it only wrote the new HTML file.
