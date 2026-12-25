# Performance Report: <system / endpoint / page>

**Baseline:** <commit> · **Environment:** <hardware, runtime, region, data size> · **Date:** <YYYY-MM-DD>

## 1. Workload and budgets
- Workload: <request mix, arrival rate or concurrency, duration, warm-up, data size>
- Budgets: p95 < <x> ms, p99 < <x> ms, throughput ≥ <x>/s, errors < <x>%, memory < <x>

## 2. Baseline
| Metric | Cold | Warm | Samples | Notes |
|---|---|---|---|---|
| p50 / p95 / p99 | | | | |
| Throughput | | | | |
| Error rate | | | | |
| CPU / memory | | | | |

Tool and method: <e.g. k6 constant-arrival-rate, percentile method>

## 3. Bottleneck evidence
- <trace, query plan, profile, waterfall excerpt>

## 4. Changes (one at a time)
| # | Change | p50 | p95 | p99 | Errors | Memory | Verdict |
|---|---|---|---|---|---|---|---|

## 5. Guard checks
- Correctness: <tests run>
- Cache safety: <what is cached, for whom, invalidation>
- Long-run memory: <result or not run>

## 6. Recommendation and rollback
