# Compute Budget: <model / workload>

**Date:** <YYYY-MM-DD> · **Status:** estimated / measured

## 1. Hardware and model
| Item | Value | Source |
|---|---|---|
| Device / VRAM / bandwidth | | |
| Model parameters / layers / KV heads / head dim | | config.json / assumption |
| Precision / context / batch | | |

## 2. Memory estimate (show arithmetic)
| Component | Formula | Result (GB / GiB) |
|---|---|---|
| Weights | | |
| KV cache | | |
| Training state (if training) | | |
| Runtime reserve | | |
| **Total (lower bound)** | | |

## 3. Measurements
| Run | Peak memory | Prefill tok/s | Decode tok/s | Command |
|---|---|---|---|---|

## 4. Options
| Option | Fits? | Quality impact | Speed impact | Cost |
|---|---|---|---|---|

## 5. Budget and stop thresholds
- Chosen configuration:
- Cost per 1M tokens / per run: <with throughput source>
- Abort if: <e.g. peak > 90% VRAM, loss NaN, cost > X>
