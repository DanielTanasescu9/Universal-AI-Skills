# computational-resource-optimizer

**Short answer: no, not as you describe it.** A 13B model at 32k context does not fit on a 16 GB M2. The model weights would fit if quantized to 4-bit. The KV cache for 32k tokens is what breaks it. Below is the arithmetic, then the setups that do work.

Nothing ran on your Mac. The numbers below come from the skill's estimator script (`scripts/vram_estimate.py`), which I ran here. They are lower-bound **estimates**, not measurements.

## 1. Hardware and model (inputs)
| Item | Value | Source |
|---|---|---|
| Device | MacBook, M2, 16 GB unified memory | you |
| Memory the GPU can actually use | ~10.7 GB (about two-thirds of 16 GB, the usual macOS default; the rest is for the OS and apps) | **assumption**: check `recommendedMaxWorkingSetSize` or what your runtime reports |
| Memory bandwidth | ~100 GB/s (base M2) | **assumption** from Apple's spec; check your exact chip |
| Model | "13B" with no name given. I assumed a Llama-2-13B-style config: 40 layers, 40 KV heads (no grouped-query attention), head dim 128 | **assumption**: confirm from the model's `config.json` (`num_hidden_layers`, `num_key_value_heads`, `head_dim`) |
| Context / batch | 32,768 tokens / 1 | you |

## 2. Memory estimate (calculated)
| Component | Formula | Result |
|---|---|---|
| Weights, BF16 | 13B × 2 bytes | 26.0 GB (24.2 GiB): no chance |
| Weights, 4-bit (incl. ~0.5 bit/weight metadata) | 13B × 0.5625 bytes | 7.3 GB (6.8 GiB) |
| KV cache, FP16, 32k | 2 × 40 layers × 32,768 × 40 KV heads × 128 × 2 bytes | **26.8 GB (25.0 GiB)** |
| Runtime reserve | flat assumption | 1.0 GB |
| **Total, 4-bit weights + FP16 KV** | | **35.2 GB (32.7 GiB): about 3.3× what the GPU can use** |

Even with every saving applied to this model, it still doesn't fit:
| Variant (same 13B, 32k) | Total (lower bound) | vs ~10.7 GB |
|---|---|---|
| 8-bit KV cache | 21.7 GB | does not fit (203%) |
| A 13B **with** grouped-query attention (8 KV heads), FP16 KV | 13.7 GB | does not fit (128%) |
| Same, 8-bit KV | 11.0 GB | does not fit (103%) |
| Original config, context cut to 4k, FP16 KV | 11.7 GB | does not fit (109%) |

Two more problems besides memory:
- **Context support:** Llama-2-13B-class models were trained for 4k context. Forcing 32k with RoPE scaling degrades answers. You need a model actually trained for at least 32k context.
- **Speed (hypothesis, measure it):** the upper bound for generating tokens is about bandwidth ÷ weight size, so 100 GB/s ÷ 7.3 GB ≈ 13 tokens/s at best, and lower once the KV cache is large. Reading in a 32k-token prompt on a base M2 GPU is compute-bound and will likely take minutes per question. Time this before committing to the workflow.

## 3. Measurements
Not run. Nothing has been executed on your hardware. Measure with your runtime, such as llama.cpp (`llama-bench`, or the timings it prints) or LM Studio's stats, and watch "Memory Used" in Activity Monitor.

## 4. Options that keep your goal (Q&A over long documents)
| Option | Fits? (estimate) | Quality impact | Speed impact | Cost |
|---|---|---|---|---|
| **A. 7–8B model trained for 32k+ with GQA** (e.g. 32 layers, 8 KV heads), 4-bit weights + 8-bit KV, 32k | 4.5 + 2.15 + 1.0 = **7.7 GB → likely fits (71%)**. With FP16 KV it's 9.8 GB, borderline (92%) | Weaker reasoning than a good 13B. Modern 8B long-context models are often competitive; test on your own documents | ~20 tok/s upper bound for generation; 32k prefill still slow | free |
| **B. Keep a 13B, use retrieval (RAG)** to send only the relevant ~4k–8k tokens per question | Only with a GQA 13B and 8-bit KV at ~8k; otherwise no | Depends on retrieval quality; misses questions that need the whole document at once | Much faster prefill | free, more engineering |
| C. 13B at 32k, raise the macOS GPU memory limit (`sysctl iogpu.wired_limit_mb`) | Only for a GQA 13B with 8-bit KV, and with almost no room left | none | Risk of swapping, which is much slower, or the system freezing | free, risky |
| D. Mac with 32 GB+ (or a cloud GPU) | 13B 4-bit, GQA, 32k fits comfortably | full | better | money |

**Recommendation:** Option A. Run a 7–8B model trained for 32k+ context at Q4 with an 8-bit KV cache. Add retrieval (B) if prefill time hurts. If the task truly needs a 13B at full 32k context, the hardware has to change (D).

## 5. Budget and stop thresholds
- Configuration to test: 8B, Q4 weights, Q8 KV cache, 32k context, batch 1. Estimated 7.7 GB.
- Stop if: peak memory goes over ~90% of what the GPU can use (~9.6 GB), the system starts swapping (Memory Pressure turns yellow or red), or a full 32k question takes longer than you can tolerate.
- To recompute with your exact model, read the values from its `config.json` and run: `python scripts/vram_estimate.py --params <B> --precision q4 --layers <L> --kv-heads <KV> --head-dim <D> --context 32768 --kv-precision int8 --vram-gb 10.7`

Which 13B model did you have in mind? If it uses grouped-query attention, the gap narrows (row "Same, 8-bit KV" above) but does not close on 16 GB.

# production-deployment-engineer

**Short answer:** before anything goes to Vercel, make sure the service role key and the Stripe live secret key can never reach the browser or a preview deployment. Then set the variables per environment in Vercel, configure Supabase Auth and Stripe webhooks for your production URL, and smoke-test the whole flow in Stripe test mode before switching to live.

I haven't deployed or checked anything. I have no access to your repo, Vercel or Supabase. Don't paste any key values here. Variable names are enough.

## 1. Target state: answer this first
Does your production Supabase project already have tables or data?
- **Fresh:** run your schema bootstrap and seed only the data the app needs (plans, lookup rows). Don't run any "reset" or legacy migration chain.
- **Existing:** take a backup, test that it restores, and check which migrations are already applied (`supabase migration list`) before running anything.
- **Unknown:** no destructive SQL until you've looked.

## 2. Configuration inventory (names only)
| Variable | Build-time or runtime | Exposed to browser? | Production | Preview |
|---|---|---|---|---|
| `NEXT_PUBLIC_SUPABASE_URL` | build-time (inlined) | yes: fine | prod project | ideally a separate staging project |
| `NEXT_PUBLIC_SUPABASE_ANON_KEY` | build-time (inlined) | yes: fine **only if RLS is on for every table** | prod | staging |
| `SUPABASE_SERVICE_ROLE_KEY` | runtime, server only | **must never be**: it bypasses RLS | prod | staging only, never the prod key |
| `STRIPE_SECRET_KEY` (live) | runtime, server only | **must never be** | live key | **test key** (`sk_test_…`) |
| `STRIPE_WEBHOOK_SECRET` | runtime, server only | no | from the live webhook endpoint | from a test webhook endpoint |
| `NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY` (if you use Stripe.js) | build-time | yes: fine | live | test |
| `NEXT_PUBLIC_SITE_URL` (if used) | build-time | yes | prod domain | preview URL |

Your `.env.local` has no `STRIPE_WEBHOOK_SECRET` and no publishable key. If the app takes payments through webhooks, the webhook secret is missing.

Checks to run locally (they print only file names, not values):
- The secret names must not start with `NEXT_PUBLIC_`: `grep -n "NEXT_PUBLIC_.*\(SERVICE\|SECRET\)" .env.local`
- `.env.local` must never have been committed: `git log --all --oneline -- .env.local` should print nothing. **If it prints anything, rotate the service role key and the Stripe live key before deploying.** Deleting the file doesn't remove it from git history.
- Nothing secret in the client bundle after `npm run build`: `grep -rl "sk_live_" .next/static` should print nothing. Also make sure no client component imports the module that creates the service-role client (add `import "server-only"` to that module).
- In Supabase, check that RLS is enabled on every table in `public`. With the anon key public, any table without RLS can be read and written by anyone.

In Vercel (Project → Settings → Environment Variables, or `vercel env add <NAME> production`), add each variable **separately for Production and Preview**. Mark the secrets as sensitive if your plan offers it; check Vercel's current docs. Never give Preview the live Stripe key or the prod service role key. Every branch push creates a preview deployment, and anyone with the link could then trigger live charges or reach the prod database with admin rights.

Remember that `NEXT_PUBLIC_*` values are baked in at build time. If you change one, you must **redeploy (rebuild)**. Restarting doesn't pick it up.

## 3. External settings that break silently
- **Supabase Auth** → URL Configuration: set Site URL to your production domain and add the Vercel domains to Redirect URLs. Otherwise magic links, OAuth and password resets send users to `localhost`.
- **OAuth providers** (Google, GitHub, …): add the production callback URL.
- **Stripe:** create a webhook endpoint for `https://<prod-domain>/api/...`, separately in **live** mode and in test mode, each with its own signing secret.
- **Email:** if Supabase sends auth emails from your domain through custom SMTP, set up SPF and DKIM.
- **Build:** set the Node version in Vercel to match the one you develop on. Commit the lockfile so Vercel installs from it.

## 4. Steps
| # | Step | Expected |
|---|---|---|
| 1 | Run the local checks above; `npm ci && npm run build` | build passes; no secrets in `.next/static` |
| 2 | Import the repo into Vercel and set Preview variables (test Stripe, staging Supabase) | preview build succeeds |
| 3 | Smoke-test the preview: sign up / log in, one write, one read, a full checkout with Stripe test card `4242 4242 4242 4242`, the webhook arriving (Stripe → Webhooks → delivery log) | all pass |
| 4 | Apply the schema to the prod database according to §1 | migrations listed as applied |
| 5 | Set Production variables; deploy production | deployment ID + URL |
| 6 | Smoke-test production: auth, a read and a write; check the live webhook endpoint with Stripe's test event; do **one** small real payment only if you choose to, then refund it | pass |

## 5. Go/no-go
| Check | Status |
|---|---|
| Secrets not `NEXT_PUBLIC_`, not in git history, not in the bundle | not run |
| RLS on every public table | not run |
| Preview uses test keys only | not run |
| Staging smoke tests incl. webhook | not run |
| Database state classified | not run (need your answer) |
| Your go-ahead for the production deploy and the live payment | pending |

## 6. Rollback
- Triggers: a failed smoke test, auth redirect errors, webhook delivery failures, 5xx errors on the payment route.
- Method: on a first deploy there's no previous version to promote. Remove the production domain, or switch Stripe Checkout off by disabling the live webhook and key, while you fix it. For later deploys, use Vercel's "Instant Rollback" to the previous deployment. That works only if your database changes stay compatible with the older version.

## 7. Production verification
Nothing to report yet. Success means a real Vercel deployment ID and URL, plus passing production smoke results. A local build doesn't count.

**What I need from you:** (1) whether the prod Supabase project already has data, (2) whether you use Stripe webhooks, (3) whether you have a separate Supabase project for staging or previews.

# principal-software-architect

**Short answer:** build a **modular monolith**: one app and one Postgres database. Microservices are out: you are one person, and none of your requirements needs them. Of the other two, I'd pick **Next.js + Supabase with a proper background-jobs setup**, mainly because you'd run far less infrastructure yourself. Django + Postgres on a VPS is equally capable at your scale. It's the better choice only if you're clearly stronger in Python and willing to handle backups, patching, TLS and uptime yourself. The stack matters less than four design points that are easy to get wrong in booking software: preventing double bookings, timezones, the deposit flow, and scheduled SMS.

## 1. Context
- **Hard constraints:** one developer; Stripe for deposits; SMS reminders sent at a set time before each appointment, which needs a scheduler or background worker; personal data of EU and other customers (GDPR: consent for SMS, where data is stored).
- **Preferences (negotiable):** the three stacks you listed.
- **Open question that changes the design:** who receives the deposit? If the money goes to each salon, you need **Stripe Connect** (onboarding each salon, payouts, refunds, disputes). That's a bigger piece of work than the choice of framework. If you collect it yourself and pay salons out, you take on money-handling obligations. Please confirm.

## 2. Quality scenarios and capacity
Capacity (**assumptions**: 200 salons, ~4 staff each, ~30 bookings per salon per day, ~20 requests per booking including browsing, peak at 10× average):
- Bookings: 200 × 30 = 6,000/day ≈ 2.2M rows/year (calculated).
- Requests: 6,000 × 20 = 120,000/day ≈ 1.4 req/s average, ~15 req/s at peak (calculated). Any of the three options handles this easily. **Scale isn't the deciding factor.**
- SMS: ~6,000/day, about 180,000/month. At these volumes the SMS bill will probably be your biggest running cost, more than hosting. Check per-country prices with your SMS provider.

| ID | Stimulus | Environment | Response | Measure |
|---|---|---|---|---|
| Q1 | Two clients book the same stylist and slot at the same time | normal | one succeeds, the other gets "slot taken" | 0 double bookings, enforced in the database |
| Q2 | Stripe payment times out or the webhook arrives twice | normal / degraded | booking confirmed exactly once | 0 double charges, 0 orphaned paid bookings |
| Q3 | Appointment is 24 h away | the job runner was down for 10 min | the reminder still goes out, once | ≥ 99.5% of reminders sent within 15 min of the due time, 0 duplicates |
| Q4 | A client books in the evening at peak | 15 req/s | slot list and booking confirmed | p95 < 500 ms |
| Q5 | A salon's staff member queries data | multi-tenant | sees only their own salon's data | 0 cross-tenant reads (tested) |

## 3. Options
| Option | Violates a hard constraint? | Cost | Ops burden (solo) | Failure isolation | Team fit | Reversibility |
|---|---|---|---|---|---|---|
| Microservices | **Rejected before scoring.** Not a hard constraint, but no reason applies: no independent scaling need, no different runtime, no separate teams. It adds ~N deployments, network failure modes and consistency problems, for one developer | high | very high | in theory | poor | poor |
| A. Next.js + Supabase (managed Postgres, Auth, RLS) | no, provided you add a scheduler for SMS: Supabase `pg_cron` + Edge Functions, or an external queue/cron. Serverless functions have execution time limits, so don't run reminders in a request | low at the start, rising with usage | **lowest**: backups, TLS and patching are managed | good: the database is managed | good if you know TS/React | data is plain Postgres (portable); Auth, RLS policies and Edge Functions are the lock-in |
| B. Django + Postgres on a VPS | no; Celery/RQ + Redis, or django-q, handles reminders well | low, predictable | **highest**: you own backups (and testing restores), OS patches, TLS, monitoring and failover | single box = single point of failure unless you add a managed database | good if you know Python; Django admin gives you a back office for free | very portable |
| Baseline | none: greenfield | | | | | |

**Outcomes:**
- **Favorable:** with A you ship faster and spend almost no time on ops. With B you get the cheapest hosting and a free admin panel.
- **Baseline:** both serve 200 salons without trouble.
- **Adverse:** with A, complex RLS policies become hard to debug and logic scatters across the database, Edge Functions and Next.js. With B, a VPS disk failure or a missed backup is fatal for a payments business. Mitigation for B: a managed Postgres, not Postgres on the same VPS.

## 4. Chosen design (A, as a modular monolith)
- **Modules:** `tenants` (salons, staff, services, opening hours), `scheduling` (availability, bookings), `payments` (deposits, refunds, Stripe webhooks), `notifications` (SMS queue), `auth`. Each module is the only writer of its own tables.
- **Double bookings:** enforce them in Postgres, not app code. Use a `tstzrange` column plus an exclusion constraint on `(staff_id, time_range)` with `btree_gist`, so overlapping bookings for the same staff member fail.
- **Time:** store `timestamptz` (UTC), keep an IANA timezone per salon, and test the DST transitions.
- **Deposits:** create a booking as `pending_payment` with a 10–15 minute hold, then use Stripe Checkout or a PaymentIntent with an **idempotency key** tied to the booking. The **webhook** confirms the booking, not the browser redirect. Webhook handlers must be idempotent (store processed event IDs). A scheduled job releases expired holds. Reconcile once a day against Stripe.
- **SMS:** a `scheduled_notifications` table (booking_id, send_at, status, attempts). A worker polls rows that are due, sends them with an idempotency marker, and retries with backoff. After N failures a row goes to a dead-letter status. Cancelling or rescheduling a booking updates its rows. Include opt-out handling.
- **Multi-tenancy:** `salon_id` on every tenant table, with RLS policies by salon membership, and tests that try to read across tenants.
- **Failure behavior:** timeouts on calls to Stripe and the SMS provider. Retry only idempotent operations. Without SMS, bookings keep working and only the reminders queue up.

## 5. Requirement mapping
| Requirement | Component | Acceptance test |
|---|---|---|
| Online booking | scheduling | concurrent booking test → exactly 1 success |
| Staff calendars | tenants + scheduling | availability respects hours, breaks and DST |
| SMS reminders | notifications + worker | worker killed for 10 min → reminders still sent once |
| Deposits | payments | duplicate webhook replay → 1 confirmation; timeout → no double charge |
| Tenant isolation | RLS | cross-salon query returns 0 rows |

## 6. Rollout
Start with one pilot salon, then 10, then open sign-up. Fresh install, so nothing to migrate. Validate the riskiest parts first and cheaply: build the deposit webhook flow and the SMS worker as a thin end-to-end slice in Stripe test mode before building the UI.

## 7. ADRs
**ADR-001 Modular monolith on Next.js + Supabase**
- Context: solo developer; ~200 tenants; low traffic; payments and scheduled jobs.
- Decision: one deployable with internal modules and one Postgres database.
- Consequences: fast delivery and little ops. Supabase-specific pieces (Auth, RLS, Edge Functions) are the lock-in.
- Rejected: microservices (no named need); Django on a VPS (equal capability, more ops for one person).
- **Reconsider when:** you're more fluent in Python/Django than in TS; Supabase costs pass a threshold you set; RLS complexity is slowing you down; or one component (for example SMS sending) needs to scale or be isolated independently. Only then extract it as a single service.

**ADR-002 Enforce booking integrity in Postgres:** exclusion constraint plus webhook-confirmed payments. Hard to undo later, so decide now.

The most important question back to you: **does the deposit go to the salon (Stripe Connect) or to you?** Also, which of TypeScript and Python are you faster in?

# root-cause-investigator

**Short answer:** this is almost certainly the new release treating a successful payment as a failure for one group of customers. The charge succeeds, and then something on your side (status handling, a follow-up call, or webhook processing) fails or misreads the result. The cause isn't proven yet. Below are the competing hypotheses and the cheapest tests to tell them apart. **Two urgent risks first:** customers who saw "failed" may have paid again (double charges), and their orders may not have been fulfilled.

I haven't looked at your code, logs or Stripe account. Everything below is a hypothesis until the tests are run.

## 1. Symptom
- Expected: the charge succeeds in Stripe → your site shows success and records the order as paid.
- Actual: the charge succeeds in Stripe → your site shows "payment failed", for **some** customers.
- First seen: Monday. Frequency: unknown. Needed: the share of checkouts affected since Monday vs before Sunday.

## 2. Timeline
| Time | Event | Source |
|---|---|---|
| before Sunday | no reports (presumed last known good) | to confirm |
| Sunday | new version deployed | you |
| Monday | first reports | you |

To fill in: the exact deploy time and commit; whether the Stripe SDK, API version or `package-lock` changed; any Stripe settings changed (Radar rules, 3D Secure, webhook endpoints); traffic (was Sunday quiet, so the first failures only showed up Monday?).

## 3. Hypotheses
| # | Hypothesis | Discriminating test (prediction) |
|---|---|---|
| H1 | **New status handling:** the new code treats a non-final or redirect status (`requires_action` → 3D Secure, `processing`) as failed, or mishandles the return from 3D Secure. "Some customers" = those whose card asked for 3DS | Compare affected vs unaffected PaymentIntents. If H1 holds, affected ones had a `next_action` or 3DS authentication and unaffected ones didn't |
| H2 | **Step after the charge fails:** after Stripe confirms, the frontend calls your backend (create order, send email, update stock), which errors or times out, and the UI shows the generic "payment failed" | Server logs at the affected timestamps show errors or timeouts on the post-payment route; the affected orders are missing in the DB or stuck in `pending` |
| H3 | **Webhook path broken:** the endpoint URL, signing secret or event parsing changed in the release (e.g. a Stripe API version bump changed the payload shape, such as code reading the removed `charges` list instead of `latest_charge`), so the order is never marked paid and a polling page eventually shows failed | Stripe Dashboard → Developers → Webhooks: failed or 4xx/5xx deliveries since Sunday. Failures would line up with customers whose page waits on the webhook |
| H4 | **Old client, new API:** browsers or tabs holding a cached pre-Sunday JS bundle call a changed API contract | Affected requests come from the old build ID or asset hash; the problem fades over days without a fix |
| H5 | **Double submission / idempotency:** a double click or retry sends a second confirm, which errors ("already succeeded" or an idempotency conflict), and the UI reports that error | Logs show two confirm calls per affected session; Stripe request log shows an error on the second request for the same PaymentIntent |

Run the cheapest discriminating test first. Export the affected customers' PaymentIntent IDs (from support tickets or your DB) and compare them in Stripe with a sample of unaffected ones: 3DS or not, payment method, number of confirm requests, webhook delivery status. Then check your server logs at those exact timestamps. One afternoon should rule out most of H1–H5.

## 4. Reproduction
- In Stripe test mode on the new version, pay with `4000 0025 0000 3155` (always requires 3DS) and with `4242 4242 4242 4242` (no 3DS). If only the 3DS card shows "failed", H1 is confirmed.
- To find the change: `git diff <last-good-tag> <sunday-release> -- <payment/checkout paths> package-lock.json`. If several commits went out together, `git bisect run <the 3DS checkout test>` against a test-mode environment.

## 5. Causes (to be filled once tests run)
- Trigger: probably the Sunday deploy (still a hypothesis: the deploy and the first reports coinciding doesn't prove the deploy caused it).
- Contributing conditions (likely candidates): no end-to-end payment test covering 3DS/redirect cases; UI shows "failed" for any unexpected error after payment; no alert on "Stripe succeeded but order not paid".
- Root cause: **open.**

## 6. Fix and proof
- No fix until a hypothesis is confirmed. If the diff shows the payment code changed and the release has no database changes that break the old version, **rolling back to the pre-Sunday version** is a reasonable stopgap while you investigate. It's a workaround, not the root cause.
- Proof: an automated checkout test for the confirmed case (e.g. the 3DS card) that fails on the Sunday build and passes with the fix.

## 7. Immediate damage control and prevention
| Item | Action |
|---|---|
| Customers charged but shown "failed" | List succeeded PaymentIntents since Sunday that have no paid order in your DB. Fulfil those orders or contact the customers. |
| Possible double charges | Find customers with 2+ succeeded charges for the same cart or amount within minutes. Decide on refunds yourself: refunds move money, so I won't initiate any. |
| No reconciliation | Run a daily job that matches Stripe succeeded payments to paid orders and alerts on any mismatch. |
| No payment regression tests | Add test-mode checkout tests (3DS, no 3DS, slow webhook, double click) to CI before deploys. |
| Webhooks as the source of truth | Order state is set from the idempotent `payment_intent.succeeded` webhook, never only from the browser. |
| UI wording | Show "We're confirming your payment" for unknown or pending states, not "failed". |

**Please send:** a few affected and unaffected PaymentIntent IDs (`pi_…`, no card data), the files changed in Sunday's release, server error logs for the post-payment route since Sunday, and the webhook delivery log. With those I can narrow this to one hypothesis.
