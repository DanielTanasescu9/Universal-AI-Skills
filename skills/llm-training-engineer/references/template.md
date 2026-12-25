# Training Run: <model / purpose>

**Date:** <YYYY-MM-DD> · **Status:** planned / smoke-tested / running / evaluated

## 1. Why train
- Problem; prompting/retrieval alternatives tried and results:

## 2. Data manifest
| Dataset | Rights / license | Size (examples, tokens) | Dedup done | Contamination check | Split | Hash |
|---|---|---|---|---|---|---|

## 3. Configuration
- Base model + revision · tokenizer (unchanged) · chat template:
- Method (full / LoRA / QLoRA) and settings (rank, alpha, dropout, target modules):
- Loss masking:
- Optimizer, LR, schedule (warm-up, decay), clipping, precision, seed:
- Effective batch tokens = micro × accumulation × GPUs × seq len = <...> · total tokens · steps:
- Memory estimate:

## 4. Smoke run
| Check | Result |
|---|---|
| Finite loss | |
| Gradient norm sane | |
| Throughput (tokens/s) | |

## 5. Checkpoints
| Step | Contents (weights, optimizer, scheduler, scaler, RNG, sampler, step) | Checksum | Complete marker |
|---|---|---|---|
Resume test: <result within tolerance, or not run>

## 6. Evaluation
| Set | Base model | Fine-tuned | Notes |
|---|---|---|---|
| Task test set | | | |
| General / safety regression | | | |

## 7. Limits and next steps
