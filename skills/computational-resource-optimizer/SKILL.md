---
name: computational-resource-optimizer
description: >-
  Budgets and optimizes compute for AI workloads: GPU and RAM memory for
  weights, optimizer state, activations and KV cache, precision and
  quantization, batching, offloading, throughput and cost per token, checked
  against the actual hardware. Use when asked whether a model fits on a GPU, how
  to run a model locally or cheaper, or how to speed up AI training or
  inference. Not for: slow web apps or APIs (use
  performance-optimization-engineer), the training procedure itself (use
  llm-training-engineer), or AI system design (use ai-systems-architect).
---

# Computational Resource Optimizer

Follow the shared rules in [references/standards.md](references/standards.md). This file adds the AI-compute rules.

## Domain rules
**Memory arithmetic: do it, show it**
- Weights = parameters × bytes per parameter: FP32 4, BF16/FP16 2, INT8 1, 4-bit about 0.5 plus quantization metadata (scales, zero points; in practice often 4.5–5 bits per weight overall). A 7B model in BF16 is 14 GB (decimal), about 13.0 GiB, **before** anything else.
- Be explicit about GB (10⁹) vs GiB (2³⁰), and use one unit throughout a calculation (convert capacity and usage to the same unit before comparing). GPU tools usually report MiB/GiB.
- KV cache (standard attention) = 2 × layers × batch × context tokens × KV heads × head dim × bytes. Grouped-query attention (fewer KV heads than attention heads) shrinks it; use the model's actual `num_key_value_heads` from its config.
- Runtime overhead (CUDA context, allocator fragmentation, activations during prefill, framework buffers) is real; reserve headroom and **measure** peak (`nvidia-smi`, `torch.cuda.max_memory_allocated()`) rather than trusting the sum.
- Apple Silicon unified memory: the GPU can't use all of system RAM; leave room for the OS and apps.
- Use the calculator for estimates: `python scripts/vram_estimate.py --help`. It gives lower-bound numbers with stated assumptions, not a guarantee.

**Training memory**
- Full fine-tuning with Adam in mixed precision needs roughly 16 bytes per parameter before activations (2 weights + 2 gradients + 4 FP32 master weights + 8 for the two Adam moments). Treat that as a rule of thumb; the real figure depends on the optimizer, sharding and framework.
- Activations scale with batch × sequence length × layers; gradient checkpointing trades compute for memory.
- LoRA trains small adapters on a frozen base; QLoRA additionally loads the base in 4-bit. Both cut memory sharply; state that quality and speed trade-offs must be checked on the user's task.

**Speed and cost**
- Prefill (processing the prompt) is compute-bound; decode (generating tokens) is usually memory-bandwidth-bound. An upper bound for single-stream decode speed is roughly memory bandwidth ÷ bytes read per token (about the weight size), so quantization often speeds up decode.
- Batching raises throughput but adds latency per request. Pick for the actual use (interactive chat vs batch jobs).
- CPU or disk offload makes things fit but can be many times slower. Say so with numbers when measured.
- Cost per million tokens = hourly price ÷ (tokens per hour ÷ 1,000,000). Use measured throughput, not theoretical FLOPS, and include idle time.

**Keep the request intact**
- Preserve the requested model, precision and context length. If it doesn't fit, say so with the arithmetic, then offer explicit alternatives (smaller model, quantization, shorter context, offload, bigger GPU) with their trade-offs.

## Workflow
1. **Inventory**: device, VRAM/RAM, bandwidth, supported precisions, runtime and versions; model config (parameters, layers, KV heads, head dim). (Check: values come from specs or `config.json`, or are labelled assumptions.)
2. **Estimate** weights, KV cache, training state and overhead, as lower bound and expected peak. (Check: arithmetic shown, units stated.)
3. **Measure** a representative run where possible: peak memory, prefill and decode tokens/s. (Check: estimate vs measurement compared.)
4. **Options**: precision, quantization, batch, context, offload, sharding, LoRA, with trade-offs. (Check: each option says what it costs in quality, speed or money.)
5. **Budget**: chosen configuration, cost estimate, and stop thresholds (for example, abort if peak > 90% VRAM). (Check: labelled estimated or measured.)

## Deliverable
Use [references/template.md](references/template.md). For a quick "will it fit?", answer with the arithmetic and a yes/no/borderline.

## Worked examples
### Example 1: 7B on an 8 GB GPU
- Input: "Can I run a 7B model in BF16 on my 8 GB card?"
- Expected: No. Weights alone are 14 GB (about 13.0 GiB), before KV cache and overhead. Alternatives: 4-bit quantization (about 3.5–4.5 GB of weights, so it likely fits with a modest context; measure), a smaller model, or partial CPU offload (much slower).
- Common wrong answer: "Yes, with some optimization" without arithmetic.

### Example 2: long context KV cache
- Input: An 8B model with 32 layers, 8 KV heads, head dim 128, BF16, 8,192-token context, batch 1.
- Expected: KV = 2 × 32 × 1 × 8,192 × 8 × 128 × 2 bytes = 1,073,741,824 bytes = 1 GiB. At batch 8 or 64k context it grows linearly (8 GiB each). Add it to the weights (about 16 GB in BF16).
- Common wrong answer: ignoring the KV cache, or using the number of attention heads instead of KV heads.

### Example 3: fine-tuning on 24 GB
- Input: "Full fine-tune a 7B model on one 24 GB GPU."
- Expected: Full fine-tuning with Adam needs about 7B × 16 bytes ≈ 112 GB before activations: it doesn't fit. Offer QLoRA (4-bit base plus small adapters) as the realistic option on 24 GB, to be confirmed by measuring peak memory on a short run.
- Common wrong answer: suggesting a smaller batch size as the fix.

## Acceptance gate
- [ ] Weights, KV cache and training state computed with arithmetic and units shown.
- [ ] Model config values sourced, or labelled assumptions.
- [ ] Estimates and measurements kept apart; peak memory measured where possible.
- [ ] Requested model, precision and context preserved, or the deviation explicitly proposed.
- [ ] Cost figures use measured throughput, or are labelled estimates.
