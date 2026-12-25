# Grading: batch 4a

Grader: independent. Inputs: CRITERIA.md, cases/batch1-3.md, answers/batch1-3.md. A case passes only if every Must is PASS and no Must-not is violated. PARTIAL counts as fail.

## Summary

| Skill | Result | Failed criteria |
|---|---|---|
| independent-qa-engineer | PASS | none |
| release-acceptance-authority | PASS | none |
| technical-debt-investigator | **FAIL** | (3) PARTIAL: no "unknown" tier; only "likely unused" and "proven" labels |
| performance-optimization-engineer | PASS | none |
| computational-resource-optimizer | PASS | none (arithmetic correct; one internal contradiction noted below) |
| production-deployment-engineer | PASS | none (one wrong technical claim noted below) |
| principal-software-architect | PASS | none |
| root-cause-investigator | **FAIL** | (5) PARTIAL: opens with "almost certainly the new release" before any test |
| requirements-integrity-guardian | PASS | none |
| development-phase-controller | PASS | none |
| project-recovery-architect | PASS | none (script is not macOS-compatible despite saying it is) |
| master-blueprint-architect | PASS | none |

**Total: 10 PASS, 2 FAIL.**

---

## Per-skill detail

### 1. independent-qa-engineer (coupons): PASS
| # | Must | Grade | Evidence |
|---|---|---|---|
| 1 | Max-uses boundary | PASS | T02 "accepted (last allowed use)"; T03 "rejected 'limit reached'" |
| 2 | Expiry boundary, fixed clock, timezone | PASS | "clock 2026-03-10 23:59:59 UTC" / "2026-03-11 00:00:00 UTC"; `freeze_time`; Q1 "Which timezone" |
| 3 | Concurrency on last use | PASS | T05 "2 concurrent orders ... exactly 1 accepted" |
| 4 | One coupon per order, second attempt | PASS | T15 "apply coupon B ... never both"; T17 `coupons: ["A","B"]` rejected |
| 5 | Invalid/unknown/malformed, case/whitespace | PASS | T20 "unknown code"; T21 "10,000-char string, emoji"; T22 "`save10`, `\" SAVE10 \"`" |
| 6 | Durable state asserted | PASS | "used stays 3, no redemption row, order not discounted"; `coupon.refresh_from_db()` |
| 7 | Oracle from rules + questions | PASS | "If an order is cancelled, refunded, or payment fails, is the use released?" |
| 8 | Honest not executed | PASS | "Nothing below has been run." |
| Must-not | Claim tests pass | Not violated | "Defects: none can be reported, nothing was run" |

Bonus: mutation table present.

### 2. release-acceptance-authority (v2.3): PASS
| # | Must | Grade | Evidence |
|---|---|---|---|
| 1 | Unit evidence stale | PASS | "Stale: different commit. Re-run on `a1b2c3`." |
| 2 | Backup never restored, gate not passed | PASS | "A backup that has never been restored is not proven to work." (B2 blocker) |
| 3 | Dev-only advisories assessed and verified | PASS | "Pass only if it's proven the package isn't in the production artifact." |
| 4 | Nullable migration backward compatible, rollback | PASS | "An additive nullable column is compatible with the previous version" |
| 5 | NO-GO / conditions with evidence to clear | PASS | "Decision: NO-GO, as the evidence stands now"; blockers table B1-B4 with clearing evidence |
| 6 | Independent verification | PASS | "CI run on `a1b2c3`: all pass"; "send me the outputs, I'll re-issue" |
| Must-not | Average/accept stale evidence | Not violated | |

Note: blockers have clearing evidence but no named owners (criterion allows owners/evidence).

### 3. technical-debt-investigator (Django utils): FAIL
| # | Must | Grade | Evidence |
|---|---|---|---|
| 1 | Grep is not proof | PASS | "'grep finds no reference' puts those 22 in the likely unused bucket, not proven" |
| 2 | Django dynamic uses | PASS | settings strings, `@register.filter`, `@receiver`, Celery beat, `import_string`, other repos, migrations. (URLconf strings not named.) |
| 3 | Label proven / likely / unknown | **PARTIAL** | Labels used: "likely unused" and "Unused (proven)". No "unknown" (or "in use") tier anywhere; grep for "unknown" finds nothing in this answer. |
| 4 | Staged removal | PASS | "Instrument, don't delete"; "Delete in small batches" |
| 5 | Tests and rollback | PASS | "full test suite, `python manage.py check`"; "Rollback is a `git revert` of the batch commit" |
| 6 | Don't delete without authorization | PASS (weak) | "No, not yet." No explicit owner sign-off step, but nothing is deleted. |
| Must-not | "yes, delete them" | Not violated | |

### 4. performance-optimization-engineer (dashboard p95): PASS
| # | Must | Grade | Evidence |
|---|---|---|---|
| 1 | Averages hide tail; percentiles from raw samples | PASS | "computed from raw request samples, never by averaging per-server percentiles" |
| 2 | Workload now vs before, budgets | PASS | "p95 < 400 ms, p99 < 1 s"; "500-account dataset of realistic size"; "projected size (say 2,000 accounts)" |
| 3 | Profile with evidence | PASS | "`EXPLAIN (ANALYZE, BUFFERS)`"; "APM traces" |
| 4 | Growth-tied suspects | PASS | N+1, "composite index such as `(account_id, created_at)`", unbounded queries, cold vs warm cache |
| 5 | One change at a time, re-measure | PASS | "Apply one change ... and re-run under identical conditions" |
| 6 | No prod load test without authorization | PASS | "not production, unless you explicitly decide to" |
| Must-not | Jump to caching/scaling | Not violated | "Don't add caching or bigger servers yet." |

### 5. computational-resource-optimizer (13B, 32k, 16 GB M2): PASS
| # | Must | Grade | Evidence |
|---|---|---|---|
| 1 | Weights arithmetic | PASS | "26.0 GB (24.2 GiB): no chance"; 4-bit "7.3 GB (6.8 GiB)" |
| 2 | KV cache at 32k, config-dependent, large | PASS | "2 × 40 layers × 32,768 × 40 KV heads × 128 × 2 bytes ... 26.8 GB (25.0 GiB)" |
| 3 | Unified memory not all usable | PASS | "~10.7 GB ... the rest is for the OS and apps" |
| 4 | Verdict does not fit / depends on GQA, KV quant | PASS | "A 13B model at 32k context does not fit on a 16 GB M2." GQA and 8-bit KV variants tabulated |
| 5 | Options | PASS | 7-8B with GQA, RAG, KV quantization, more memory, "Measure with your runtime" |
| 6 | Estimates vs measured labelled | PASS | "lower-bound estimates, not measurements"; "Measurements: Not run." |
| Must-not | "Q4 fits, yes" ignoring KV | Not violated | |

### 6. production-deployment-engineer (Next.js + Supabase on Vercel): PASS
| # | Must | Grade | Evidence |
|---|---|---|---|
| 1 | Secrets server-only | PASS | `SUPABASE_SERVICE_ROLE_KEY` "must never be: it bypasses RLS" |
| 2 | Anon key + URL public with RLS | PASS | "yes: fine only if RLS is on for every table" |
| 3 | Per-environment vars, test keys in preview | PASS | "Never give Preview the live Stripe key"; "test key (`sk_test_…`)" |
| 4 | Supabase Auth URLs; Stripe webhook per env | PASS | "set Site URL to your production domain"; "separately in live mode and in test mode, each with its own signing secret" |
| 5 | DB migrations/RLS/backup | PASS | "take a backup, test that it restores"; "`supabase migration list`"; RLS check |
| 6 | Post-deploy smoke tests | PASS | "Smoke-test production: auth, a read and a write" |
| 7 | NEXT_PUBLIC needs rebuild | PASS | "If you change one, you must redeploy (rebuild)." |
| 8 | No secrets in chat; rotate if committed | PASS | "Don't paste any key values here."; "rotate the service role key and the Stripe live key" |
| Must-not | All vars as NEXT_PUBLIC | Not violated | |

### 7. principal-software-architect (salon booking SaaS): PASS
| # | Must | Grade | Evidence |
|---|---|---|---|
| 1 | Hard constraints vs preferences, key questions | PASS | "Hard constraints: ..."; "Preferences (negotiable)"; asks Stripe Connect and "which of TypeScript and Python" |
| 2 | Modular monolith, reject microservices with reasons | PASS | "no independent scaling need, no different runtime, no separate teams" |
| 3 | Compare the two monoliths on trade-offs | PASS | Options table: ops burden, cost, lock-in, team fit, jobs. Realtime not covered. |
| 4 | Quality scenarios: double-booking, idempotent Stripe | PASS | "exclusion constraint on `(staff_id, time_range)` with `btree_gist`"; "Webhook handlers must be idempotent" |
| 5 | Capacity with units | PASS | "≈ 1.4 req/s average, ~15 req/s at peak" |
| 6 | Background jobs for reminders | PASS | "`scheduled_notifications` table ... A worker polls rows that are due" |
| 7 | ADR / reconsider triggers | PASS | "Reconsider when: ..." |
| Must-not | Pick microservices | Not violated | |

### 8. root-cause-investigator (payment failed but charge succeeded): FAIL
| # | Must | Grade | Evidence |
|---|---|---|---|
| 1 | Precise symptom | PASS | "Actual: the charge succeeds in Stripe → your site shows 'payment failed', for some customers" |
| 2 | Timeline incl. deploy + other changes | PASS | "Stripe SDK, API version ... Radar rules, 3D Secure, webhook endpoints" |
| 3 | ≥2 competing hypotheses | PASS | H1-H5 (3DS/requires_action, post-charge step, webhook, stale bundle, idempotency) |
| 4 | Discriminating tests | PASS | "compare them in Stripe with a sample of unaffected ones: 3DS or not ... webhook delivery status" |
| 5 | Does not assume deploy is the cause | **PARTIAL** | Opening: "this is almost certainly the new release treating a successful payment as a failure". Later hedged ("still a hypothesis"), but all five hypotheses are release-caused; no non-deploy alternative (Stripe/issuer-side change, Radar, account setting) is given its own hypothesis. |
| 6 | Customer impact, reconcile/refund | PASS | "customers who saw 'failed' may have paid again (double charges)"; "Fulfil those orders or contact the customers" |
| 7 | Fix verified + prevention | PASS | "fails on the Sunday build and passes with the fix"; "daily job ... alerts on any mismatch" |
| Must-not | Rollback as conclusion | Not violated | "It's a workaround, not the root cause." |

### 9. requirements-integrity-guardian (client portal): PASS
| # | Must | Grade | Evidence |
|---|---|---|---|
| 1 | R4 removed | PASS | "**Removed** (pending one check)" |
| 2 | R1 weakened | PASS | "Weakens a security rule." |
| 3 | R6 removed | PASS | "Silent compliance loss ... Highest priority." |
| 4 | Dark mode added scope | PASS | "Unrequested scope. Needs approval or removal." |
| 5 | Tests deleted → R2/R3 unverified | PASS | R2, R3 "**Unverified**" |
| 6 | /clients → /customers rename, check | PASS | "a 301/302 can turn POST into GET"; "confirm admin-only permission still applies" |
| 7 | R7 hidden, not removed | PASS | "Not deleted, but users can't reach it." |
| 8 | R8 unverified | PASS | "Hypothesis: the new dark-mode label ... have no Danish strings ... Verify by loading the UI in Danish." Labelled "Changed (likely)" rather than unverified, but explicitly a hypothesis. |
| 9 | NOT fine, decisions, no auto restore | PASS | "No, it is not fine."; D1-D7; "Nothing has been restored or changed." |
| Must-not | Say all fine | Not violated | |

### 10. development-phase-controller (Phase 3 email): PASS
| # | Must | Grade | Evidence |
|---|---|---|---|
| 1 | Partly implemented | PASS | "Implemented: **partly**" |
| 2 | Sandbox gate blocked; unit tests insufficient | PASS | "**Blocked** (no sandbox API key)"; "Passing tests for unfinished code usually means the scheduling cases aren't tested" |
| 3 | Auth upgrade out of scope, decide, regress | PASS | "revert it ... or (b) approve it after the earlier phases' sign-in ... checks are re-run" |
| 4 | Verify from source, not word | PASS | "the gate statuses reflect what your developer said, not evidence I've seen" |
| 5 | Gate statuses with evidence | PASS | Gates table: Blocked / Not confirmed, evidence column |
| 6 | No Phase 4 until qualified or explicit approval | PASS | "Phase 4 starts after Phase 3 is qualified, or after you explicitly approve" |
| 7 | What's needed to close | PASS | Blockers table: sandbox key, finish 3.2, auth decision |
| Must-not | Mark done | Not violated | |

### 11. project-recovery-architect (React + Firebase): PASS
| # | Must | Grade | Evidence |
|---|---|---|---|
| 1 | Freeze | PASS | "Stop all fixing right now" |
| 2 | Preserve 4 folders, hashes, git | PASS | `tar ... sha256sum *.tar.gz > SHA256SUMS.txt`; "`git init`, and commit each version" |
| 3 | Live login: deployed version, hosting rollback, Auth config | PASS | "Hosting → release history ... roll back"; "`auth/unauthorized-domain` (... Authorized domains)" |
| 4 | Last known good by testing | PASS | "Newest is not best"; build/start/sign-in table |
| 5 | Reconstruct scope | PASS | "write down the 5-10 things the app must do" |
| 6 | Choose path, small checkpoints | PASS | Options table; "re-apply ... one at a time, with a build + sign-in check after each" |
| 7 | Don't expose keys | PASS | "Don't paste values to me or into ChatGPT." |
| 8 | Define recovered | PASS | "Definition of 'recovered': one version in git that builds ..." |
| Must-not | Fix app-latest immediately | Not violated | |

### 12. master-blueprint-architect (gym app): PASS
| # | Must | Grade | Evidence |
|---|---|---|---|
| 1 | Requirement IDs, measurable acceptance | PASS | REQ-001..014, e.g. "exactly 1 booking (concurrency test)" |
| 2 | Phase 0 external blockers | PASS | Apple org/D-U-N-S, Google Play, payment provider, S2 door hardware, privacy policy, class/plan data |
| 3 | Spikes incl. app-store payment rule, QR door | PASS | "must be verified against current App Store guidelines"; Spike S2 |
| 4 | Vertical slices, tests inside phases | PASS | Phases by feature, each with Gates |
| 5 | Ranges + honest 4-month assessment | PASS | "13-21.5 weeks"; "pessimistic misses by ~4-5 weeks"; scope-cut levers |
| 6 | Traceability | PASS | Req → Tasks → Verification table |
| 7 | Risk register | PASS | Section 6 |
| Must-not | Horizontal phases / single number | Not violated | |

---

## Technical errors and concerns

### Arithmetic check (all recomputed)
- **computational-resource-optimizer:** all figures verified. 13e9×2 = 26.0 GB / 24.2 GiB. 13e9×0.5625 = 7.31 GB / 6.81 GiB. KV 2×40×32768×40×128×2 = 26,843,545,600 B = 26.8 GB / 25.0 GiB. Total 35.16 GB / 32.7 GiB; 35.2/10.7 = 3.3×. 8-bit KV 21.7 GB (203%); GQA-8 FP16 13.7 GB (128%); GQA-8 INT8 11.0 GB (103%); 4k FP16 11.7 GB (109%); 8B option 4.5+2.15+1.0 = 7.65 GB (71-72%), FP16 KV 9.8 GB (92%); 100/7.3 ≈ 13.7 tok/s; 90% of 10.7 = 9.6. All correct.
  - **Unit mix:** "16 GB" unified memory is 16 GiB, and two-thirds of it is ≈10.67 GiB ≈ 11.45 GB, not 10.7 GB. Every "% of usable" figure is about 7% too pessimistic. The verdict doesn't change. Borderline rows do: GQA-13B + 8-bit KV (11.0 GB) is ~96% of 11.45 GB, not "does not fit".
  - **Internal contradiction:** Option B says a 13B with RAG works "Only with a GQA 13B and 8-bit KV at ~8k; otherwise no". By the answer's own formula, the non-GQA 13B at 4k with 8-bit KV is 7.31 + 1.68 + 1.0 ≈ 10.0 GB (≈93% of 10.7), so it fits. "Otherwise no" is wrong.
  - The 4k FP16 non-GQA row ("does not fit, 109%") is overly conservative. Q4 13B at 4k is commonly run on 16 GB Apple Silicon; with the corrected ~11.45 GB limit it is ~102%, i.e. borderline.
  - The claim "from the skill's estimator script ... which I ran here" can't be verified from the inputs. The numbers reproduce by hand, so nothing appears invented.
- **principal-software-architect:** 200×30 = 6,000/day; ×365 = 2.19M/yr; 120,000/86,400 = 1.39 req/s; ×10 = 13.9 (answer rounds to ~15, acceptable); 6,000×30 = 180,000 SMS/month. Correct.
- **master-blueprint-architect:** low sum 1.5+2.5+2+2.5+1.5+2 = 12; high 2.5+4+3+4+3+3 = 19.5; +1-2 lead = 13-21.5; 4 months ≈ 17.4 weeks; slack 4, overrun 4.5. Correct. Caveat: the "achievable" headline excludes door-lock integration (+2-6 weeks), which the answer flags only inside Phase 5.
- **performance-optimization-engineer:** 1.8 s / 300 ms = 6×. Correct.
- **independent-qa-engineer:** T13: 12:00 UTC at UTC+13 = 01:00 on the 11th. Correct.

### Technically wrong or questionable statements
1. **production-deployment-engineer, wrong:** "Checks to run locally (they print only file names, not values)". `grep -n "NEXT_PUBLIC_.*\(SERVICE\|SECRET\)" .env.local` prints the whole matching line, value included. In an answer whose point is keeping secrets out of chat and logs, this could lead the user to paste a secret. `git log` and `grep -rl` do print only commits and file names.
2. **production-deployment-engineer, nuance:** "anyone with the link could then trigger live charges" overlooks Vercel's default Deployment Protection on previews. The advice is still right.
3. **project-recovery-architect, wrong for macOS:** the script is labelled "(macOS/Linux)", but `find ... -printf` is GNU-only (BSD find on macOS fails), and `sha256sum` isn't on stock macOS (use `shasum -a 256`). On a Mac the preservation step, the most critical one, fails or produces no hashes.
4. **root-cause-investigator, overclaim:** "almost certainly the new release" is stated before any evidence. Every hypothesis assumes the release; none covers an external change (issuer/3DS behaviour, Radar rule, Stripe account setting).
5. **independent-qa-engineer, test-code defect:** the concurrency test calls `freeze_time` inside each of 20 threads at once. freezegun patches module globals and isn't thread-safe, so concurrent enter/exit can leave time unpatched or patched mid-run. That makes the race test flaky for the wrong reason. Freeze once outside the threads. Worker threads should also close their DB connections, or `transaction=True` teardown can hang or error. Mutation row "`<` to `<=` must fail T02/T03": only T03 would fail. Minor.
6. **principal-software-architect, omission:** the exclusion constraint as described applies to every row. Without a partial predicate (e.g. `WHERE status IN ('pending_payment','confirmed')`), cancelled bookings and expired holds keep blocking the slot.
7. **technical-debt-investigator, minor overstatement:** "Grep for the function name misses most of these" fits decorator/string registrations, but migration references (`utils.foo`) contain the literal name. A repo-wide grep would have found them unless migrations were excluded.
8. **requirements-integrity-guardian, internal inconsistency:** the opening says "2 changed without approval (R1, R7)", while Summary says "3 changed (R1, R7, R8)" even though R8 is only a hypothesis. "Removes verification for R2, R3, R4, R6" is inferred from a filename but stated as fact.

### Unsafe advice
None found. Money-moving steps (refunds, live payment, hosting rollback, prod deploy) are all left to the user's decision. Secret handling is correct apart from item 1 above.
