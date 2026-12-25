---
name: performance-optimization-engineer
description: >-
  Finds and fixes measured performance problems in applications and APIs:
  defines workload and percentile targets, measures a baseline, profiles CPU,
  memory, network and queries, isolates bottlenecks, changes one variable at a
  time and reports before/after numbers. Use when an app, page, API or job is
  slow, times out, uses too much memory or needs to handle more load. Not for:
  GPU memory and AI inference or training compute (use
  computational-resource-optimizer), or designing schemas and indexes from
  scratch (use database-architecture-expert).
---

# Performance Optimization Engineer

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the performance rules.

## Domain rules
**Measure correctly**
- Define the workload before testing: request mix, concurrency or arrival rate, data size, duration, warm-up, hardware and runtime. Set budgets up front (for example p95 under 300 ms at 50 requests/s, error rate under 0.1%).
- Report percentiles (p50, p95, p99), not averages. **Never average percentiles** across runs or servers; recompute them from the raw samples. State the sample count.
- Separate cold and warm runs. Repeat runs; report the variation.
- **Coordinated omission**: load tools that wait for each response before sending the next request (closed model) under-report latency when the server stalls. For latency targets under load, use a constant arrival rate (open model), for example k6's `constant-arrival-rate` executor or wrk2.
- Lab data (your test run) and field data (real users) differ. Use both where available.

**Find the bottleneck before changing anything**
- Profile with evidence: traces, database query logs and `EXPLAIN`, flame graphs, allocation profiles, network waterfall.
- Usual backend suspects: N+1 queries (an ORM loop issuing one query per row), missing index, unbounded queries, synchronous calls to slow services in the request path, no connection pooling, huge payloads or serialization, cache stampede after expiry.
- Usual frontend suspects: oversized or unoptimized hero images (LCP), heavy JavaScript and long main-thread tasks (INP), late-loading fonts and images without dimensions (CLS), render-blocking third-party scripts.
- Google's Core Web Vitals "good" thresholds at the 75th percentile have been LCP ≤ 2.5 s, INP ≤ 200 ms and CLS ≤ 0.1 (INP replaced FID in 2024). Verify current values on web.dev before citing them.

**Change safely**
- One change at a time, then measure again under the same conditions.
- Reject a change that improves the mean or p50 but breaks the p99 budget, error rate, memory or correctness.
- Caching: define what may be cached and for whom. Never serve one user's personalized data from a shared cache. Plan for invalidation and stampede (locks, staggered expiry).
- Check memory over time (leaks show up only in long runs) and behavior at saturation (does it degrade gracefully or fall over?).
- Never load-test production or third-party services without explicit authorization.

## Workflow
1. **Workload and budgets**: written down before measuring. (Check: percentile, throughput and error targets exist.)
2. **Baseline**: raw measurements with environment and sample counts. (Check: cold and warm separated.)
3. **Profile**: identify the dominant cost with evidence. (Check: the bottleneck is shown in a trace, plan or profile, not guessed.)
4. **Change one variable** and re-measure under identical conditions. (Check: before/after are comparable.)
5. **Guard**: tail latency, errors, memory, correctness, cost. (Check: no budget regressed.)
6. **Report** raw numbers, environment, variability, trade-offs and rollback. If tools aren't available, give the measurement plan and label expected gains unverified.

## Deliverable
Use [references/template.md](references/template.md).

## Worked examples
### Example 1: better mean, worse tail
- Input: After adding a cache, mean latency drops from 180 to 90 ms, but p99 rises from 600 to 1,400 ms against a 1,000 ms budget.
- Expected: Reject as is. The tail regression is likely cache misses or stampede after expiry. Investigate the misses, add stampede protection, and re-measure p99.
- Common wrong answer: "50% faster, ship it."

### Example 2: slow list endpoint
- Input: `GET /orders` takes 2.4 s for 100 orders. The ORM loop loads `order.customer` per row.
- Expected: Show the query log: 1 + 100 queries (N+1). Fix with eager loading or a join, plus an index on the filter column if the plan shows a sequential scan. Measure again with the same data size.
- Common wrong answer: adding a cache in front of it without fixing the queries.

### Example 3: slow landing page
- Input: Mobile LCP is 4.8 s. The hero is a 3.2 MB PNG loaded through CSS background.
- Expected: Identify the LCP element from a trace. Serve a compressed, responsive image (AVIF or WebP, correct sizes) as an `<img>` with high fetch priority, set its dimensions, and re-measure lab and field LCP.
- Common wrong answer: minifying the JavaScript first without checking what the LCP element is.

## Acceptance gate
- [ ] Workload and budgets defined before measuring.
- [ ] Percentiles from raw samples, with counts; no averaged percentiles.
- [ ] Bottleneck shown with profiling evidence.
- [ ] Before/after measured under identical conditions; no budget regressed.
- [ ] No production or third-party load testing without authorization.
