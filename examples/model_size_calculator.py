#!/usr/bin/env python3
"""Will this model fit on my GPU? Weights + KV-cache size calculator.

Concept taught: hardware sizing (docs/03-hardware.md, docs/04-inference-and-serving.md).
A model's memory footprint is mostly two things:

    weights  = parameters x bits-per-weight (bpw) / 8
    KV cache = 2 (K and V) x layers x kv_heads x head_dim x context x bytes/elem

Quantization shrinks the first term; context length grows the second.
This calculator estimates both, adds runtime overhead, and prints a
fits / tight / no verdict for common GPU and Apple unified-memory sizes.

Run:
    python3 examples/model_size_calculator.py                 # 4B Q4_K_M @ 16K demo
    python3 examples/model_size_calculator.py --params 7b --quant q5_k_m --context 8192
    python3 examples/model_size_calculator.py --params 32b --quant q4_k_m --context 32768
    python3 examples/model_size_calculator.py --params 4b --quant fp16 --layers 36 --hidden 2560 --kv-heads 8
    python3 examples/model_size_calculator.py --list-quants

Assumptions (stated, because estimates without assumptions are marketing):
  * bpw values are typical effective bits per weight including scales/zeros.
  * KV cache elements are FP16 (2 bytes) unless --kv-bytes says otherwise.
  * If layers/hidden are not given, they are estimated from parameter count
    using rough dense-transformer proportions; pass real values from the
    model card for a tighter estimate.
  * Runtime overhead (CUDA context, activations, fragmentation) is a flat
    allowance, default 0.7 GB; engines vary.
  * Sizes are decimal GB (10^9 bytes), matching how VRAM is marketed.
"""

import argparse
import math
import sys

# Effective bits per weight (bpw), typical values including quantization metadata.
QUANTS = {
    "q2_k": 2.63, "q3_k_s": 3.50, "q3_k_m": 3.91, "q3_k_l": 4.27,
    "q4_0": 4.50, "q4_k_s": 4.58, "q4_k_m": 4.85,
    "q5_0": 5.50, "q5_k_s": 5.54, "q5_k_m": 5.69,
    "q6_k": 6.56, "q8_0": 8.50,
    "int4": 4.25, "int8": 8.25, "fp8": 8.00,
    "fp16": 16.00, "bf16": 16.00, "fp32": 32.00,
}

GPU_SIZES_GB = [8, 12, 16, 24, 32, 48, 80]
APPLE_SIZES_GB = [16, 24, 32, 48, 64, 96, 128]


def parse_params(text: str) -> float:
    """Parse '4b', '7B', '0.5b', '350m', or a raw count into a float."""
    t = text.strip().lower().replace(",", "")
    mult = 1.0
    if t.endswith("b"):
        mult, t = 1e9, t[:-1]
    elif t.endswith("m"):
        mult, t = 1e6, t[:-1]
    return float(t) * mult


def estimate_architecture(params: float) -> tuple[int, int, int]:
    """Rough (layers, hidden, kv_heads) for a dense transformer of this size.

    Fitted loosely to common open-weight families; only a fallback when the
    caller does not pass real values. Grouped-query attention assumed:
    kv_heads is typically hidden/320-ish, far fewer than query heads.
    """
    p_b = params / 1e9
    if p_b <= 1:
        return 24, 1536, 4
    if p_b <= 2:
        return 28, 2048, 4
    if p_b <= 5:
        return 36, 2560, 8
    if p_b <= 9:
        return 32, 4096, 8
    if p_b <= 15:
        return 40, 5120, 8
    if p_b <= 35:
        return 64, 5120, 8
    if p_b <= 75:
        return 80, 8192, 8
    return 96, 12288, 8


def kv_cache_gb(layers: int, hidden: int, kv_heads: int, context: int,
                kv_bytes: float, head_dim: int | None) -> float:
    """KV cache = 2 * layers * kv_heads * head_dim * context * bytes/elem."""
    if head_dim is None:
        # Query heads are usually hidden/128; head_dim is conventionally 128.
        head_dim = 128
    elems = 2 * layers * kv_heads * head_dim * context
    return elems * kv_bytes / 1e9


def verdict(total_gb: float, capacity_gb: float) -> str:
    if total_gb <= capacity_gb * 0.85:
        return "fits   "
    if total_gb <= capacity_gb:
        return "tight  "
    return "NO     "


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Estimate LLM weights + KV-cache memory and check GPU fit.")
    ap.add_argument("--params", default="4b",
                    help="parameter count, e.g. 4b, 7b, 32b, 350m (default: 4b)")
    ap.add_argument("--quant", default="q4_k_m", choices=sorted(QUANTS),
                    help="quantization / precision (default: q4_k_m)")
    ap.add_argument("--context", type=int, default=16384,
                    help="context length in tokens (default: 16384)")
    ap.add_argument("--layers", type=int, default=None,
                    help="transformer layers (default: estimated from params)")
    ap.add_argument("--hidden", type=int, default=None,
                    help="hidden size (default: estimated from params)")
    ap.add_argument("--kv-heads", type=int, default=None,
                    help="key/value heads under grouped-query attention "
                         "(default: estimated)")
    ap.add_argument("--head-dim", type=int, default=None,
                    help="per-head dimension (default: 128)")
    ap.add_argument("--kv-bytes", type=float, default=2.0,
                    help="bytes per KV element: 2=FP16, 1=FP8/INT8, "
                         "0.5=INT4 (default: 2)")
    ap.add_argument("--overhead-gb", type=float, default=0.7,
                    help="runtime overhead allowance in GB (default: 0.7)")
    ap.add_argument("--list-quants", action="store_true",
                    help="print the bits-per-weight table and exit")
    args = ap.parse_args(argv)

    if args.list_quants:
        print("Quantization   effective bits/weight")
        for name in sorted(QUANTS, key=QUANTS.get):
            print(f"  {name:<10} {QUANTS[name]:.2f}")
        return 0

    params = parse_params(args.params)
    bpw = QUANTS[args.quant]
    weights_gb = params * bpw / 8 / 1e9

    est_layers, est_hidden, est_kv = estimate_architecture(params)
    layers = args.layers or est_layers
    hidden = args.hidden or est_hidden
    kv_heads = args.kv_heads or est_kv
    estimated = not (args.layers and args.hidden and args.kv_heads)
    kv_gb = kv_cache_gb(layers, hidden, kv_heads, args.context,
                        args.kv_bytes, args.head_dim)
    total = weights_gb + kv_gb + args.overhead_gb

    print(f"Model: {params/1e9:.2f}B params, {args.quant.upper()} "
          f"({bpw:.2f} bits/weight), context {args.context:,} tokens")
    print(f"Architecture for KV estimate: {layers} layers, hidden {hidden}, "
          f"{kv_heads} KV heads, head_dim {args.head_dim or 128}, "
          f"KV element {args.kv_bytes:g} bytes"
          + ("  [estimated — pass --layers/--hidden/--kv-heads for exact]"
             if estimated else ""))
    print()
    print(f"  Weights        {weights_gb:6.2f} GB")
    print(f"  KV cache       {kv_gb:6.2f} GB   "
          f"(grows linearly with context; halve context, halve this)")
    print(f"  Overhead       {args.overhead_gb:6.2f} GB   (runtime allowance)")
    print(f"  {'-'*32}")
    print(f"  Total          {total:6.2f} GB")
    print()
    print("Discrete GPU VRAM:")
    for cap in GPU_SIZES_GB:
        print(f"  {cap:>3} GB  {verdict(total, cap)}  "
              f"headroom {cap - total:+.2f} GB")
    print("Apple unified memory (shared with OS/apps — keep more headroom):")
    for cap in APPLE_SIZES_GB:
        print(f"  {cap:>3} GB  {verdict(total, cap)}  "
              f"headroom {cap - total:+.2f} GB")
    print()
    # Headroom advice: smallest comfortable tier + levers if nothing fits.
    comfy = [c for c in GPU_SIZES_GB if total <= c * 0.85]
    if comfy:
        print(f"Advice: comfortable on {comfy[0]} GB VRAM. The headroom is "
              f"not wasted — it buys longer context, larger batch, or a "
              f"second small model (embeddings/reranker) alongside.")
    else:
        print("Advice: no listed GPU holds this comfortably. Levers, in "
              "order: lower quantization (q4_k_m -> q3_k_m), shorter "
              "context, quantized KV cache (--kv-bytes 1), partial CPU "
              "offload (slower), or a smaller model.")
    if kv_gb > weights_gb:
        print("Note: KV cache exceeds weights here — context, not the "
              "model, is your memory problem. Consider sliding-window "
              "attention models or KV quantization.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
