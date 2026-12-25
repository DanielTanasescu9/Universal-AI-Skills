#!/usr/bin/env python3
"""Lower-bound memory estimate for running or training a transformer model.

Examples
  python scripts/vram_estimate.py --params 7 --precision bf16
  python scripts/vram_estimate.py --params 8 --precision bf16 --layers 32 --kv-heads 8 --head-dim 128 --context 8192
  python scripts/vram_estimate.py --params 7 --mode full-finetune
  python scripts/vram_estimate.py --params 7 --mode qlora

Numbers are estimates from formulas, not measurements:
- weights = parameters x bytes per parameter (4-bit includes ~0.5 bits/weight of metadata by default)
- KV cache = 2 x layers x batch x context x kv_heads x head_dim x kv_bytes (only if layer details are given)
- full fine-tune uses the common mixed-precision Adam rule of thumb of 16 bytes/parameter, activations excluded
- overhead is a flat reserve you can change with --overhead-gb (default 1.0)
Always confirm with a measured run (nvidia-smi, torch.cuda.max_memory_allocated()).
"""
import argparse
import sys

BYTES = {"fp32": 4.0, "bf16": 2.0, "fp16": 2.0, "int8": 1.0, "q4": 0.5}


def gb(x):
    return f"{x / 1e9:,.2f} GB ({x / 2**30:,.2f} GiB)"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--params", type=float, required=True, help="parameters in billions, e.g. 7")
    ap.add_argument("--precision", choices=BYTES, default="bf16", help="weight precision for inference")
    ap.add_argument("--q4-overhead-bits", type=float, default=0.5, help="extra bits/weight for 4-bit metadata")
    ap.add_argument("--mode", choices=["inference", "full-finetune", "lora", "qlora"], default="inference")
    ap.add_argument("--layers", type=int)
    ap.add_argument("--kv-heads", type=int)
    ap.add_argument("--head-dim", type=int)
    ap.add_argument("--context", type=int, default=4096, help="tokens per sequence")
    ap.add_argument("--batch", type=int, default=1)
    ap.add_argument("--kv-precision", choices=BYTES, default="bf16")
    ap.add_argument("--overhead-gb", type=float, default=1.0, help="flat runtime reserve in GB")
    ap.add_argument("--vram-gb", type=float, help="your device memory in GB, to get a fit verdict")
    a = ap.parse_args()

    if a.params <= 0 or a.context <= 0 or a.batch <= 0 or a.overhead_gb < 0:
        print("input error: params, context and batch must be positive; overhead not negative", file=sys.stderr)
        return 2
    n = a.params * 1e9
    lines = []
    if a.mode == "inference":
        bpp = BYTES[a.precision] + (a.q4_overhead_bits / 8 if a.precision == "q4" else 0)
        weights = n * bpp
        lines.append(("weights", weights, f"{a.params:g}B x {bpp:g} bytes ({a.precision})"))
    elif a.mode == "full-finetune":
        weights = n * 16
        lines.append(("weights+grads+optimizer", weights, f"{a.params:g}B x 16 bytes (mixed-precision Adam rule of thumb; activations NOT included)"))
    elif a.mode == "lora":
        weights = n * 2
        lines.append(("frozen base (bf16)", weights, f"{a.params:g}B x 2 bytes; adapters + their optimizer state are small; activations NOT included"))
    else:
        weights = n * (0.5 + a.q4_overhead_bits / 8)
        lines.append(("frozen base (4-bit)", weights, f"{a.params:g}B x {0.5 + a.q4_overhead_bits / 8:g} bytes; adapters small; activations NOT included"))

    kv = 0.0
    if a.layers and a.kv_heads and a.head_dim:
        kv = 2 * a.layers * a.batch * a.context * a.kv_heads * a.head_dim * BYTES[a.kv_precision]
        lines.append(("KV cache", kv, f"2 x {a.layers} layers x {a.batch} batch x {a.context} tokens x {a.kv_heads} kv_heads x {a.head_dim} head_dim x {BYTES[a.kv_precision]:g} bytes"))
    else:
        lines.append(("KV cache", 0.0, "not computed: pass --layers, --kv-heads and --head-dim from the model's config.json"))
    overhead = a.overhead_gb * 1e9
    lines.append(("runtime reserve", overhead, "assumption; measure the real value"))
    total = weights + kv + overhead

    print(f"Estimate ({a.mode})")
    for label, val, how in lines:
        print(f"  {label:26} {gb(val):>28}   {how}")
    print(f"  {'TOTAL (lower bound)':26} {gb(total):>28}")
    if a.vram_gb:
        cap = a.vram_gb * 1e9
        ratio = total / cap
        verdict = "does NOT fit" if ratio > 1 else ("borderline (over 90%): measure first" if ratio > 0.9 else "likely fits: confirm with a measured run")
        print(f"\nDevice {a.vram_gb:g} GB: {verdict} ({ratio:.0%} of capacity)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
