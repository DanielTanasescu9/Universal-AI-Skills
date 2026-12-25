# independent-qa-engineer

Nothing below has been run. I don't have your codebase, so this is the test plan and test code written against the rules you gave. The tests show passed/failed only once you run them. I wrote the code as pytest against an assumed service API (`apply_coupon`, `place_order`, `Coupon`). Rename these to match your code.

## Questions that change expected results (answer these before trusting the oracles)
1. **Expiry boundary:** is a code valid *on* its expiry date (through 23:59:59) or only *before* it? Which timezone: UTC, the store's, or the customer's?
2. **When does a use count?** When the coupon is applied to the cart, when the order is placed, or when payment succeeds?
3. **Does a use come back?** If an order is cancelled, refunded, or payment fails, is the use released?
4. **Code matching:** is `SAVE10` the same code as `save10` and `" SAVE10 "`?
5. **Re-checking at payment:** is the coupon checked again at payment time? A code can expire, or hit its limit, between "apply" and "pay".

Where you haven't answered, the tests below assume: valid through the end of the expiry date in UTC; a use counts when the order is placed; a use is released on cancellation; codes are case-insensitive and trimmed; the coupon is checked again at placement. Each assumption is marked `ASSUMPTION` in the code so you can flip it.

## Requirement → test matrix
| Req | Requirement | Risk | Tests | Kinds |
|---|---|---|---|---|
| R1 | Max total uses across all customers | High (money, abuse) | T01–T08 | positive, boundary, negative, concurrency, recovery |
| R2 | Code expires at expiry date | High | T09–T14 | positive, boundary, negative, time |
| R3 | One coupon per order | High (stacking = money loss) | T15–T19 | negative, duplicate, concurrency |
| R4 | Invalid input handled | Medium | T20–T24 | negative, boundary |
| R5 | No unintended side effects | High | asserted in every test | side effects |

## Test cases
| ID | Req | Setup | Action | Expected (oracle) | Side effects asserted |
|---|---|---|---|---|---|
| T01 | R1 | max_uses=3, used=0 | customer A places order with code | accepted, discount applied | used=1, one redemption row |
| T02 | R1 | max_uses=3, used=2 | place order | accepted (last allowed use) | used=3 |
| T03 | R1 | max_uses=3, used=3 | place order | rejected "limit reached" | used stays 3, no redemption row, order not discounted |
| T04 | R1 | max_uses=1 | customers A and B, **different** accounts | A accepted, B rejected | limit is global, not per customer |
| T05 | R1 | max_uses=1, used=0 | **2 concurrent** orders (separate DB connections, released together) | exactly 1 accepted | used=1, exactly 1 redemption row |
| T06 | R1 | max_uses=5, used=0 | 20 concurrent orders | exactly 5 accepted | used=5, 5 rows |
| T07 | R1 | max_uses=1, order placed with code | order cancelled (ASSUMPTION: use released) | the use is available again | used=0 |
| T08 | R1 | max_uses=1 | order placement fails after the coupon is reserved (payment/DB error injected) | the use is not consumed | used=0, no orphan redemption |
| T09 | R2 | expires 2026-03-10, clock 2026-03-10 23:59:59 UTC | apply | accepted (ASSUMPTION: inclusive) | — |
| T10 | R2 | clock 2026-03-11 00:00:00 UTC | apply | rejected "expired" | no redemption |
| T11 | R2 | clock one day before expiry | apply | accepted | — |
| T12 | R2 | applied to cart at 23:59:50; order placed at 00:00:05 | place order | rejected at placement (ASSUMPTION: re-checked) | no discount on the order |
| T13 | R2 | customer timezone UTC+13; local date is already the 11th | apply at 2026-03-10 12:00 UTC | follows the timezone rule you choose | — |
| T14 | R2 | expiry 29 Feb / during a DST change | apply around the boundary | boundary holds | — |
| T15 | R3 | cart has coupon A | apply coupon B | rejected, or B replaces A (spec?); never both | order has exactly one coupon |
| T16 | R3 | cart has coupon A | apply A again | no double discount | one redemption, used +1 only |
| T17 | R3 | — | API request with `coupons: ["A","B"]` (bypassing the UI) | rejected | no discount, used unchanged on both |
| T18 | R3 | — | 2 concurrent "apply" calls on one cart with A and B | at most one coupon attached | — |
| T19 | R3 | — | submit the order twice (double-click / retry) | one order, one use | used +1, not +2 |
| T20 | R4 | — | unknown code | rejected "invalid" | no state change |
| T21 | R4 | — | `""`, null, 10,000-char string, emoji, SQL-like `' OR 1=1--` | rejected cleanly (4xx, no 500) | no state change |
| T22 | R4 | code SAVE10 | `save10`, `" SAVE10 "` | per Q4 (ASSUMPTION: accepted) | — |
| T23 | R4 | max_uses=0 or negative (admin data) | apply | rejected | — |
| T24 | R1/R2 | code is both expired and at its limit | apply | rejected; the message gives one clear reason | — |

## Test code (pytest; adapt the imports and fixtures)
```python
# tests/test_coupons.py
import threading
from datetime import datetime, timezone
import pytest
from freezegun import freeze_time  # fixed clock, no real waiting

from shop.coupons import apply_coupon, CouponError        # adapt
from shop.orders import place_order, cancel_order          # adapt
from shop.models import Coupon, Redemption, Order          # adapt

EXPIRY = datetime(2026, 3, 10, tzinfo=timezone.utc).date()

@pytest.fixture
def coupon(db):
    return Coupon.objects.create(code="SAVE10", percent_off=10, max_uses=3, expires_on=EXPIRY)

def redemptions(c):
    return Redemption.objects.filter(coupon=c).count()

# R1 ---------------------------------------------------------------
@freeze_time("2026-03-01 12:00:00")
def test_R1_last_allowed_use_is_accepted(coupon, cart_factory):
    coupon.uses = 2; coupon.save()
    order = place_order(cart_factory(code="SAVE10"))
    coupon.refresh_from_db()
    assert order.discount_cents > 0
    assert coupon.uses == 3 and redemptions(coupon) == 1

@freeze_time("2026-03-01 12:00:00")
def test_R1_use_beyond_max_is_rejected_without_side_effects(coupon, cart_factory):
    coupon.uses = 3; coupon.save()
    with pytest.raises(CouponError, match="limit"):
        place_order(cart_factory(code="SAVE10"))
    coupon.refresh_from_db()
    assert coupon.uses == 3
    assert redemptions(coupon) == 0
    assert Order.objects.count() == 0  # or: order exists without discount, per your design

@freeze_time("2026-03-01 12:00:00")
def test_R1_limit_is_global_across_customers(coupon, cart_factory, user_factory):
    coupon.max_uses = 1; coupon.save()
    place_order(cart_factory(user=user_factory(), code="SAVE10"))
    with pytest.raises(CouponError):
        place_order(cart_factory(user=user_factory(), code="SAVE10"))

@pytest.mark.django_db(transaction=True)  # real transactions so that the race is real
@pytest.mark.parametrize("max_uses,attempts", [(1, 2), (5, 20)])
def test_R1_concurrent_orders_never_exceed_max(max_uses, attempts, cart_factory):
    c = Coupon.objects.create(code="RACE", percent_off=10, max_uses=max_uses, expires_on=EXPIRY)
    carts = [cart_factory(code="RACE") for _ in range(attempts)]
    barrier, ok, lock = threading.Barrier(attempts), [], threading.Lock()
    def worker(cart):
        barrier.wait()
        try:
            with freeze_time("2026-03-01 12:00:00"):
                place_order(cart)
            with lock: ok.append(1)
        except CouponError:
            pass
    ts = [threading.Thread(target=worker, args=(cart,)) for cart in carts]
    [t.start() for t in ts]; [t.join(timeout=30) for t in ts]
    c.refresh_from_db()
    assert len(ok) == max_uses
    assert c.uses == max_uses and redemptions(c) == max_uses

@freeze_time("2026-03-01 12:00:00")
def test_R1_failed_placement_does_not_consume_a_use(coupon, cart_factory, monkeypatch):
    monkeypatch.setattr("shop.orders.charge_payment", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("down")))
    with pytest.raises(RuntimeError):
        place_order(cart_factory(code="SAVE10"))
    coupon.refresh_from_db()
    assert coupon.uses == 0 and redemptions(coupon) == 0

@freeze_time("2026-03-01 12:00:00")
def test_R1_cancellation_releases_the_use(coupon, cart_factory):  # ASSUMPTION Q3
    order = place_order(cart_factory(code="SAVE10"))
    cancel_order(order)
    coupon.refresh_from_db()
    assert coupon.uses == 0

# R2 ---------------------------------------------------------------
@pytest.mark.parametrize("now,valid", [
    ("2026-03-09 12:00:00", True),
    ("2026-03-10 23:59:59", True),   # ASSUMPTION Q1: inclusive
    ("2026-03-11 00:00:00", False),
])
def test_R2_expiry_boundary(coupon, cart_factory, now, valid):
    with freeze_time(now):
        if valid:
            assert apply_coupon(cart_factory(), "SAVE10").coupon == coupon
        else:
            with pytest.raises(CouponError, match="expired"):
                apply_coupon(cart_factory(), "SAVE10")
            assert redemptions(coupon) == 0

def test_R2_expiry_rechecked_at_placement(coupon, cart_factory):  # ASSUMPTION Q5
    with freeze_time("2026-03-10 23:59:50"):
        cart = apply_coupon(cart_factory(), "SAVE10")
    with freeze_time("2026-03-11 00:00:05"):
        with pytest.raises(CouponError, match="expired"):
            place_order(cart)
    assert redemptions(coupon) == 0

# R3 ---------------------------------------------------------------
@freeze_time("2026-03-01 12:00:00")
def test_R3_second_coupon_cannot_stack(coupon, cart_factory):
    Coupon.objects.create(code="OTHER", percent_off=20, max_uses=10, expires_on=EXPIRY)
    cart = apply_coupon(cart_factory(), "SAVE10")
    try:
        cart = apply_coupon(cart, "OTHER")
    except CouponError:
        pass
    order = place_order(cart)
    assert order.coupons.count() == 1
    assert order.discount_cents in (order.subtotal_cents * 10 // 100, order.subtotal_cents * 20 // 100)

@freeze_time("2026-03-01 12:00:00")
def test_R3_api_rejects_multiple_coupons(api_client, coupon):
    Coupon.objects.create(code="OTHER", percent_off=20, max_uses=10, expires_on=EXPIRY)
    r = api_client.post("/api/orders", {"coupons": ["SAVE10", "OTHER"]}, format="json")
    assert r.status_code == 400
    assert Redemption.objects.count() == 0

@freeze_time("2026-03-01 12:00:00")
def test_R3_double_submit_consumes_one_use(coupon, api_client, cart_factory):
    cart = cart_factory(code="SAVE10")
    key = {"HTTP_IDEMPOTENCY_KEY": "abc"}
    api_client.post(f"/api/carts/{cart.id}/checkout", **key)
    api_client.post(f"/api/carts/{cart.id}/checkout", **key)
    coupon.refresh_from_db()
    assert Order.objects.count() == 1 and coupon.uses == 1

# R4 ---------------------------------------------------------------
@pytest.mark.parametrize("code", ["", None, "X" * 10_000, "🎉SAVE", "' OR 1=1--", "NOPE"])
@freeze_time("2026-03-01 12:00:00")
def test_R4_invalid_codes_rejected_cleanly(cart_factory, code):
    with pytest.raises(CouponError):
        apply_coupon(cart_factory(), code)
    assert Redemption.objects.count() == 0
```

## Mutation check (do this before you trust the suite)
| Invariant | Break this in a throwaway copy | Must fail |
|---|---|---|
| Max uses | change `uses < max_uses` to `<=` | T02/T03 |
| Max uses under concurrency | remove the row lock / atomic `UPDATE ... WHERE uses < max_uses` | T05/T06 (run 20 times; a single pass proves nothing) |
| Expiry | change `>` to `>=` on the date comparison | T09/T10 |
| One coupon per order | drop the check in the API serializer | T17 |

Record any mutation that survives. A surviving mutation means that test does not protect the rule.

## Execution record
Not run. When you run it, record: `pytest tests/test_coupons.py -p no:randomly -v`, the Python/Django/DB versions, the exit code, and passed/failed/flaky/skipped counts. Run the concurrency tests against the same DB engine as production (Postgres, not SQLite). SQLite serializes writes and hides the race.

## Not tested
| Area | Why | What's needed |
|---|---|---|
| UI end-to-end (error messages, discount shown) | no access to your frontend | 1–2 Playwright tests on the main checkout journey with a coupon |
| Interaction with refunds / partial refunds | the rules don't cover it | your rule on the refund amount when a coupon was used |
| Coupon + tax/shipping calculation | not in the rules given | spec for what the discount applies to |
| Defects | none can be reported, nothing was run | — |

# release-acceptance-authority

## Decision: NO-GO, as the evidence stands now. It can become GO today if four items are cleared.

**Candidate:** v2.3, commit `a1b2c3` · **Target:** production · **Date:** 2026-12-24 (assumed today). I did not re-run anything; everything below is judged from the evidence you described.

Bottom line: only one piece of evidence actually belongs to `a1b2c3` (the staging e2e). The unit tests ran on a different commit, the backup is unproven, and nobody has checked the rollback path. None of this looks dangerous. It's just unproven, and most of it can be cleared in a few hours.

## Gate evidence
| Gate | Required? | Status | Evidence for THIS candidate | Notes |
|---|---|---|---|---|
| Unit / regression tests | Yes | **not run** | 410/410 on `9f8e7d`, not on `a1b2c3` | Stale: different commit. Re-run on `a1b2c3`. Compare the count with the last release; if it's lower, find out why. |
| Critical journeys (checkout) | Yes | **pass** (reported) | e2e checkout on staging, `a1b2c3`, today | Right commit and environment. This is the builder's report; see the spot-check below. |
| Security: dependency advisories | Yes | **not yet judged** | 2 high advisories, said to be in a dev-only dependency | Pass only if it's proven the package isn't in the production artifact. Otherwise a waiver with owner/expiry. Security only covered advisories; no authz/isolation or secret-scan evidence was mentioned. |
| Data integrity: migration | Yes | **not run** | "adds one nullable column", a description only | Low risk by nature (additive). Still needs a rehearsal on a prod-like copy: duration, any table lock on a large table, success. |
| Data integrity: backup | Yes | **not run** | backup taken, never restored | A backup that has never been restored is not proven to work. |
| Deployment and rollback | Yes | **not run** | none stated | An additive nullable column is compatible with the previous version, so "redeploy v2.2" should work. Confirm v2.2 doesn't break on the extra column (e.g. `SELECT *` into a strict model) and run it once on staging. |
| Observability | Yes | **not run** | none stated | Confirm errors/health for checkout are visible and alerts reach someone during the release window. |
| Payments | If checkout takes payment | partly covered | staging e2e checkout | Confirm the e2e used the provider's test mode end to end. |

## Blockers (each with the evidence that clears it)
| # | Blocker | Evidence that clears it |
|---|---|---|
| B1 | Unit tests not run on `a1b2c3` | CI run on `a1b2c3`: all pass, count ≥ last release (or the difference explained), no new skips/xfail |
| B2 | Backup restore never tested | Restore this morning's backup to a scratch instance, row counts / smoke query match. Record the time it took. |
| B3 | Migration and rollback unproven | Apply the migration on a prod-sized copy (record duration and locks), then deploy v2.2 against the migrated schema and run the checkout smoke test |
| B4 | Advisories not classified | Show the package is absent from the production build (`npm ls --omit=dev` / `pip` prod lockfile / image SBOM). If it's present, it's a security fail and stays a blocker. If it's absent: pass, and log a ticket to upgrade it. |

Observability is a condition, not a blocker: a named person watching errors and checkout for the first hour after deploy.

## Independent checks I would run (none performed)
| Check | Command or steps | Result |
|---|---|---|
| Re-run e2e checkout on staging `a1b2c3` | your e2e command against staging, confirm the deployed SHA first (`/version` or the deploy log) | not run |
| Dev-dependency check | `npm ls <pkg> --omit=dev` or inspect the production image | not run |
| Rollback | deploy v2.2 on migrated staging + checkout smoke | not run |

## Residual risk if B1–B4 clear
- Low. The change is additive, and checkout is proven on the candidate. The remaining risk is untested paths outside checkout (we don't know what the 410 unit tests and the single e2e leave out) and any load-related lock time from the migration on large production tables.

If you clear B1–B4 and send me the outputs, I'll re-issue this as GO or GO with conditions.

# technical-debt-investigator

**No, not yet.** In a Django app, "grep finds no reference" puts those 22 in the **likely unused** bucket, not proven unused. Django calls a lot of code by string path, by decorator registration or from outside `.py` files. Grep for the function name misses most of these. Some of them break **migrations**, which can fail long after the deploy (on a fresh DB, in CI, or for a new developer).

I haven't seen your code, so I can't label any of the 22 yet. Here is how to get each one to "proven".

## Where Django hides references grep usually misses
| Check | Why it's missed | How to check |
|---|---|---|
| **Migrations** | `RunPython(utils.foo)`, `default=utils.foo`, `upload_to=utils.foo`, validators are stored by **dotted path** | `grep -rn "utils" */migrations/`; after removal, `python manage.py migrate` on an empty DB plus `makemigrations --check` |
| Settings strings | `MIDDLEWARE`, `AUTHENTICATION_BACKENDS`, `TEMPLATES` context processors, `LOGGING` filters/handlers, `REST_FRAMEWORK` defaults, `CELERY_BEAT_SCHEDULE`, `STORAGES` | `grep -rn "utils\." settings*/ *.py *.yaml *.json *.toml` (dotted path, not just the function name) |
| Template tags/filters | `@register.filter(name="money")`: the template uses `money`, not the Python name | grep `templates/` for the registered name; check `templatetags/` |
| Signal receivers | `@receiver(post_save)` is never called by name, only registered on import | check for decorators on the function |
| Celery / RQ tasks, cron | called by task name string from beat, crontab, other services | `grep -rn` in crontabs, `Procfile`, k8s/compose files, beat schedule |
| Dynamic lookups | `getattr(utils, name)`, `import_string(...)`, `importlib` | `grep -rn "getattr\|import_string\|import_module"` and read each hit |
| Admin actions, DRF serializer `source=`, `SerializerMethodField` | string or convention-based | grep the admin and serializers |
| Outside this repo | management scripts, notebooks, other repos/services importing `yourapp.utils`, `manage.py shell` runbooks | ask the team, search the org's other repos |
| Re-exports | `from .utils import *` in `__init__.py` makes it public API | check `__init__.py` and `__all__` |

## Removal candidates (fill one row per function)
| Function | Static refs | Dynamic checks done | Runtime evidence | Label |
|---|---|---|---|---|
| e.g. `utils.format_x` | 0 | migrations ✓ settings ✓ templates ✓ tasks ✓ getattr ✓ other repos ? | — | likely unused |

**Unused (proven)** needs runtime evidence, not just a clean grep.

## Safe way to remove them
1. **Run the checks above** for all 22. Anything found in a migration stays: either keep the function, or squash/edit the migration first. That is a separate change.
2. **Instrument, don't delete.** Add a one-line call to each of the 22 that logs a warning (or increments a metric) with the function name, and deploy it. Leave it for a period that covers your monthly jobs and rare admin paths, e.g. 2–4 weeks. Note: the signal/registration cases will log on import, so put the log inside the function body, not at module level.
3. **Delete in small batches**, a few at a time, in their own commits with no other changes. Before each batch: full test suite, `python manage.py check`, `makemigrations --check --dry-run`, `migrate` on an empty DB, and a template render smoke test (template errors only show at render).
4. **Rollback** is a `git revert` of the batch commit, which is cheap because each batch is isolated.

## What the 22 functions cost you vs the risk
Dead helpers cost little each month (reading noise, a few stale tests). An unproven deletion can break a migration, a cron job or a template only in production. So the low-risk path pays off. It's slower but costs almost nothing.

If you paste the list of 22 (or the `utils/` folder plus your settings, `templatetags/`, migrations and task config), I'll fill in the table and label each one.

# performance-optimization-engineer

**Bottom line:** a p95 that grew 6× while the average "looks okay" means a minority of requests got very slow. That is almost always data-dependent: the bigger accounts, or the code paths whose cost grows with the number of accounts. Don't add caching or bigger servers yet. First find *which* requests are in the slow tail and *where* their time goes. Nothing below has been measured; the causes listed are hypotheses until a trace or query log shows them.

## 1. Set the target first
- Budget, e.g. **p95 < 400 ms, p99 < 1 s, errors < 0.1%** for the dashboard API, at current peak traffic and at a projected size (say 2,000 accounts) so the fix holds up for the next round of growth.
- Stop judging by the average. Track p50/p95/p99 per endpoint, computed from raw request samples, never by averaging per-server percentiles.

## 2. Find out who's in the tail (from data you probably already have)
Split the slow requests by:
- **Endpoint:** is it one dashboard endpoint or all of them?
- **Account size:** rows/users/events per account. If p95 tracks account size, it's an O(n) query or loop.
- **Time of day:** if the tail clusters at peak, suspect contention (DB connection pool, locks, CPU) rather than one slow query.
- **Cold vs warm:** first load after a cache expiry vs later loads.

Sources: APM traces (Datadog/New Relic/Sentry/OpenTelemetry), or the access log with response time plus account ID.

## 3. Profile the slow requests (likely suspects, in order)
| Hypothesis | Typical sign | How to confirm |
|---|---|---|
| **N+1 queries** (a loop issuing one query per row/widget) | query count per request grows with data size | count queries per request (Django: `django-debug-toolbar`/`nplusone`; Rails: `bullet`; generic: APM span list) |
| **Missing index / full scan** on `account_id`, date range, status | one slow query whose time grows with table size | slow-query log or `pg_stat_statements`, then `EXPLAIN (ANALYZE, BUFFERS)` on the top statements, looking for a Seq Scan on large tables |
| **Unbounded queries / no pagination** | big accounts return thousands of rows; large JSON payload | response size by account; rows returned |
| **Aggregations computed live** (counts/sums on every load) | CPU-heavy query, slower for large accounts | `EXPLAIN ANALYZE`; candidate for pre-aggregation or a materialized summary |
| **Pool or lock contention** | tail only at peak, queries themselves fast | pool wait time, `pg_stat_activity` waiting sessions, DB CPU |
| **Synchronous external calls** in the request | spans waiting on HTTP | trace spans |

## 4. Fix one thing at a time, then re-measure
- Reproduce on **staging with a 500-account dataset of realistic size** (not production, unless you explicitly decide to). Use an open-model load test so stalls aren't hidden, e.g. k6 `constant-arrival-rate` at your real peak request rate, 10 min after a 2 min warm-up, repeated 3×.
- Apply one change (e.g. eager-load the related objects, add a composite index such as `(account_id, created_at)`, or paginate), and re-run under identical conditions. Keep it only if p95/p99 improve and errors, memory and correctness don't regress.
- **Caching comes after that, if at all.** Dashboard data is per-account, so cache keys must include the account (and user, if permissions differ). Never serve one customer's data from a shared key. Plan invalidation and stampede protection, or the tail moves to cache-miss moments.

## 5. Report back
Before/after p50/p95/p99 with sample counts, the trace or `EXPLAIN` that proved the bottleneck, and how to roll back each change. Until that's measured, any expected gain is unverified.

If you send me one slow trace (or the query log for one slow dashboard request) plus the `EXPLAIN ANALYZE` of its slowest query, I can tell you which of these it is.
