# technical-debt-investigator

**Short answer: not yet.** "Grep finds no references" shows those 22 are *likely* unused at best. It doesn't prove they're dead. Django calls a lot of code through dotted strings, decorators and config, and plain grep misses all of that. I haven't seen or run anything in your repo, so everything below is a procedure for you to run. No results are claimed.

## Why grep isn't enough in a Django app
These are the places where a `utils/` function can be live with no visible call site:

| Where Django or your stack can reference it | What to check |
|---|---|
| **Migrations**: `upload_to=utils.x`, `default=utils.x`, `RunPython(utils.x)`, validators | Migrations import these by path. Delete one and `migrate` breaks on a fresh database, in CI or on a new server. This is the most common trap. |
| **settings.py dotted strings**: `MIDDLEWARE`, `TEMPLATES[...]['context_processors']`, `AUTHENTICATION_BACKENDS`, `LOGGING` filters/handlers, `REST_FRAMEWORK` hooks (`EXCEPTION_HANDLER` etc.), `CELERY_BEAT_SCHEDULE`, `*_CALLBACK` settings | Grep the **function name** on its own, not `name(` |
| **Decorators with side effects**: `@receiver` signals, `@register.filter` / `@register.simple_tag`, `@shared_task` / `@app.task`, `@admin.action` | These run when the module is imported, so the function has no caller and is still live |
| **Templates** (`{{ x\|myfilter }}`, `{% mytag %}`) and **non-Python files**: YAML, JSON, crontab, Procfile, Dockerfile, CI config, JS calling an endpoint | Did the grep cover all file types, or just `*.py`? |
| **Dynamic lookup**: `import_string(...)`, `getattr(utils, name)`, `globals()[...]`, `from utils import *` plus `__all__` | Look for these patterns near the utils module |
| **External callers**: other repos, scripts, notebooks, cron on other hosts, `manage.py shell` one-offs | Grep can't see these. Each one stays **unknown** until checked |
| **Tests only** | If a function's only caller is a test, it's dead in production, but the test has to go in the same change |

The grep pattern itself matters too. `grep "foo("` misses `foo` passed as a callback (`default=foo`) or written as a string (`"utils.helpers.foo"`).

## Checks to run (Linux/macOS; the commands below use flags that exist on both GNU and BSD grep)
```bash
# 1. For each candidate name, search EVERY file type, word-bounded, not just *.py
for f in $(cat candidates.txt); do
  echo "== $f"; grep -rnw --exclude-dir={.git,node_modules,venv,.venv,staticfiles} "$f" . | grep -v "def $f"
done

# 2. Dynamic-loading patterns
grep -rn "import_string\|getattr(\|globals()\[\|import \*" --include=*.py .

# 3. Migrations that reference utils (decides which ones you can never just delete)
grep -rln "utils" */migrations/ 2>/dev/null

# 4. Static second opinion (pip install needs your approval; it's a dev-only tool)
vulture utils/ --min-confidence 60
```
For **runtime evidence**, which is the only thing that gets an item to "proven": wrap each candidate in a small decorator that logs a warning (with a stack trace) when it's called. Deploy that and leave it through at least one full business cycle that includes monthly jobs, cron and Celery beat. Also check production logs and APM for the module.

## How to label the 22 (fill this in from the checks)
| Function | Static refs (all file types) | Dynamic checks (settings, migrations, decorators, templates, tasks, other repos) | Label |
|---|---|---|---|
| each of the 22 | 0 (your grep) | not run yet | **unknown**, until checks 1–3 come back empty, then **likely unused** |
| after the logging period, with no calls and no external callers | 0 | all empty, plus 0 runtime calls logged | **unused (proven)**, so it's a removal candidate |
| referenced by a migration | migration only | n/a | **in use (migration)**. Keep it, or squash or rewrite the migration first |

Don't fold "unknown" into "likely". If you can't check another repo or service that might import your package, that function stays unknown.

## Safe removal plan (after the labels are in)
| Step | Change | Tests first | Rollback | Parity check |
|---|---|---|---|---|
| 1 | Add the call-logging decorator to all 22. No behavior change | Existing suite green | Revert the commit | No new warnings in logs |
| 2 | Wait one business cycle and review the logs | n/a | n/a | Anything that logged a call gets relabelled **in use** |
| 3 | Delete proven-unused functions in small batches (about 5 per commit), never mixed with other changes | Full test suite, `python manage.py check`, `python manage.py makemigrations --check --dry-run`, `migrate` on a **fresh** database, render the key templates | `git revert` the batch | Error rate and logs unchanged for a few days before the next batch |
| 4 | Migration-referenced functions: keep them, or move them into the migration file or squash migrations as a separate, deliberate change | Fresh-DB migrate | Revert | Same |

**Cost:** principal is small, roughly a few hours of checks plus the observation wait (estimate). Interest from 22 dead helpers is also low: mostly reading noise and false hits when people search. So there's no rush. Being wrong (a broken migration, a dead nightly task, a missing template filter) costs far more than waiting a couple of weeks.

**Bottom line:** run checks 1–3 today, which will probably clear some of the 22 and catch a few live ones. Add the logging step, then delete only what comes out proven, in small revertible batches. I won't delete anything without your go-ahead.

# root-cause-investigator

**Bottom line:** the Sunday deploy is the first place to look, but it's not the conclusion yet. You're seeing "charge succeeded at Stripe, but our site says failed" for *some* customers. That usually points to how your app reads or waits for the payment result, not to the payment itself. There are at least four competing explanations, and two of them have nothing to do with the deploy. A few cheap lookups in Stripe and your logs will separate them. I have no access to your code, logs or Stripe account, so nothing below has been executed. Every check is **not run**.

**Do this first, whatever the cause turns out to be:** customers who are told "failed" often pay again, so you may already have double charges and paid orders that were never fulfilled. Pull every succeeded PaymentIntent/charge since Sunday and match it against your orders. List the ones with no order, or with several charges per customer and cart. Contacting customers or refunding is your call; I'd want your explicit approval before any refunds.

## Root Cause Analysis: "payment failed" shown on successful Stripe charges
**Date:** 2026-12-24 · **Status:** investigating

### 1. Symptom
- **Expected:** the charge succeeds in Stripe, then the site shows success and the order is created. **Actual (observed, from your report):** the charge succeeds in Stripe, but the site shows "payment failed".
- **Scope:** some customers, not all. Which subset is **unknown**, and finding it is the key to this.
- **First seen:** Monday (your report). **Frequency:** unknown. You need the error count against total checkouts per day since last week.
- **Unknown:** whether these customers got an order record or a confirmation email.

### 2. Timeline (to complete)
| Time | Event / change | Source |
|---|---|---|
| Sunday | New version deployed | You (get the commit/tag and exact time) |
| Monday | First "payment failed" reports | You (find the timestamp of the first affected checkout in logs) |
| ? | Stripe library version, API version pin, env vars or webhook secret changed in the deploy? | `git diff <previous-tag>..<deployed-tag>` on the payment code, `requirements`/`package.json`, lockfile, env config |
| ? | Stripe account changes: API version upgrade, new payment methods enabled, Radar rules, webhook endpoint edits | Stripe Dashboard → Developers (logs, webhooks, API version), Settings → Payment methods |
| ? | Stripe status incidents | status.stripe.com history |

Last known good: **unknown** (did any checkout on Sunday after the deploy work?). First known bad: **Monday, time unknown**.
The gap between a **Sunday** deploy and a **Monday** onset is evidence in itself. Either Sunday traffic was too low to show it, or something else changed on Monday (traffic mix, a job, a Stripe-side change, an expiring key or certificate). Check Sunday's post-deploy checkouts first.

### 3. Hypotheses (none confirmed)
| # | Hypothesis | Discriminating test (prediction) | Result | Status |
|---|---|---|---|---|
| H1 | **Deploy: the status handling changed.** The new code treats a non-final or new status as failure, for example `requires_action` (3-D Secure), `processing`, or a changed response shape after a Stripe library/API version bump. Only customers whose payments go through that path are affected | Affected PaymentIntents show a `requires_action`→`succeeded` (or `processing`) path in Stripe's event log, and unaffected ones went straight to `succeeded`. The deploy diff touches the confirmation, return-URL or status-mapping code or the stripe version | not run | open |
| H2 | **Deploy or config: confirmation depends on a webhook that now fails.** The page waits for `payment_intent.succeeded` to mark the order paid, and delivery fails (signing secret differs in the new environment, endpoint URL or route changed, CSRF/middleware now rejects it), so the UI times out to "failed". Possibly only on some instances | Stripe → Webhooks shows 4xx/5xx or timeouts since Sunday/Monday on the affected events. Your app logs show signature-verification errors. Affected orders stay "pending" in your database | not run | open |
| H3 | **Timing or race, not necessarily the deploy.** The client or server timeout is shorter than confirmation latency for slower flows (3DS challenge, bank redirects, slow issuers), or a double-submit creates a second attempt that fails while the first succeeds | The affected group shows longer time from creation to success, or two PaymentIntents/charges close together for the same customer and cart, one failed and one succeeded | not run | open |
| H4 | **Not the deploy: something on Stripe's side or in the customer subset.** A Stripe account API-version upgrade, a newly enabled payment method (Link, wallets) returning a status your code doesn't map, or a client-side subset (browser, ad blocker or privacy setting blocking a script after redirect) | The account API version or payment-method settings changed near Monday. Failures cluster by payment method, wallet or browser **regardless** of 3DS. Stripe's status history shows an incident | not run | open |

**Cheapest discriminating test, do this first (about 30 minutes):** take 10 affected and 10 unaffected checkouts since Monday. For each, record PaymentIntent ID, the status event sequence, 3DS yes/no, payment method or wallet, browser or device, country, the webhook delivery result, and what your app logged at the moment it showed "failed" (the exact error string and code path). The feature that separates the two groups tells you which hypothesis is left:
- 3DS / `requires_action` separates them → H1
- failed webhook deliveries → H2
- latency or duplicates → H3
- payment method, browser or account setting, with no link to the code diff → H4

### 4. Reproduction (after narrowing)
- **Minimal failing case:** in Stripe **test mode** on a staging copy of the deployed version, pay with the test card that matches the separating trait. Stripe publishes test cards that always require 3DS authentication, for example. Pay once on the previous tag and once on the new tag.
- If the old tag passes and the new one fails, use `git bisect start; git bisect bad <new>; git bisect good <old>` with that test as `git bisect run <script>` to find the commit.
- **Command / output:** none, not run.

### 5. Causes (to fill in once tested; don't name one yet)
- **Trigger:** unknown (deploy-related? Monday event?)
- **Contributing conditions:** candidates are no reconciliation between Stripe and orders, the UI treating "not yet confirmed" as "failed", and no alert on the gap between succeeded payments and created orders.
- **Root cause:** not established.

### 6. Fix and proof
- **Fix:** depends on which hypothesis survives.
- **Proof required:** an automated test of the confirmation flow for the affected path (for example a 3DS test card, or a webhook arriving late or retried). It must fail on the current code and pass after the fix, plus a check in production that the succeeded-vs-shown-failed gap drops to zero.
- **About rolling back:** reverting to the previous version is a reasonable *containment* and a useful data point. If the errors stop, that's evidence for H1/H2. But a rollback isn't the root cause, and if the errors continue, it points toward H3/H4. Rolling back production needs your approval.

### 7. Prevention (draft, tied to the contributing conditions)
| Contributing condition | Action | Owner |
|---|---|---|
| Charges succeed with no order or confirmation | Daily or hourly reconciliation job (Stripe succeeded intents vs orders) that alerts on mismatches | you |
| UI says "failed" when the payment is only pending or unconfirmed | Show "processing, we'll email you" and finalize from the webhook. Never show "failed" without a definite failure status from Stripe | you |
| Webhook failures go unnoticed | Alert on the webhook error rate. Use Stripe's failed-delivery emails and the endpoint health view | you |
| Payment path not covered by tests | Regression tests per path (no-3DS, 3DS, delayed webhook, double submit) in CI against Stripe test mode | you |
| Stripe library/API version changes slip in with a deploy | Pin the API version explicitly and treat bumps as separate, tested changes | you |

**To move this forward, send me:** the deploy diff for the payment code and dependencies, the exact error your app logs when it shows "payment failed", and the 10+10 comparison above. With those I can confirm or reject each hypothesis. I'm not naming a cause before then.
