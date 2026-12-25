# Architecture Study: <mechanism>

**Date:** <YYYY-MM-DD>

## 1. Hypothesis
- Mechanism and predicted measurable effect:

## 2. Geometry
| V | d | L | h | k | head dim | f | norm | positions | context | tied embeddings |
|---|---|---|---|---|---|---|---|---|---|---|

Shape ledger (per block): <tensor shapes in and out>

## 3. Parameter and compute accounting
| Component | Formula | Count |
|---|---|---|
| Attention / layer | 2d² + 2·d·k·(d/h) | |
| FFN / layer | 3·d·f (gated) | |
| Norms | | |
| Embeddings + head | | |
| **Total (formula)** | | |
| **Total (instantiated)** | | |

## 4. Prior art (by mechanism)
| Work | Overlap | Difference |
|---|---|---|

## 5. Experiment plan
| Run | Change vs baseline | Params | Tokens | Compute | Seeds |
|---|---|---|---|---|---|

Metrics · stop criteria · stability checks · inference cost (KV cache, latency):

## 6. Results
| Run | Metric (mean ± spread) | Stability | Inference cost |
|---|---|---|---|

Structural validity vs trained capability: <state separately>
