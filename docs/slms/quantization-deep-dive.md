# Quantization Deep Dive: Shrinking the Brain Without Losing the Mind

## Start with an analogy

A model is billions of numbers, called [parameters](../../GLOSSARY.md#parameter) or weights. [Quantization](../../GLOSSARY.md#quantization) is like saving a photo as a smaller file. You keep fewer details per pixel. The picture still looks almost the same — but the file is a quarter of the size.

![Weights shrink from 16 bits to 4 bits per number](../../assets/quantization-bits.svg)

![Animation: bits per weight dropping while quality holds, then falls](../../assets/quantization.gif)

## Why shrink weights at all?

Two reasons, and both are about memory:

1. **Fitting.** Our running example machine has an **8 GB laptop [GPU](../../GLOSSARY.md#gpu-graphics-processing-unit)** and 32 GB RAM. A 9B model at full precision needs about 18 GB. It simply does not fit. At 4-bit, it needs about 5.6 GB. Now it fits, with room to spare.
2. **Speed.** Generating each token means reading almost every weight from memory once. Smaller weights mean fewer bytes to move. On a laptop GPU, memory speed — [memory bandwidth](../../GLOSSARY.md#memory-bandwidth) — is usually the bottleneck, not math. Halve the bytes, roughly double the speed.

## Bits per weight: the one number that matters

[Bits per weight (bpw)](../../GLOSSARY.md#bits-per-weight-bpw) tells you the average storage per parameter, including small overheads like scales.

| Format | Bits per weight | 4B model | 9B model | 27B model |
|---|---|---|---|---|
| [FP16](../../GLOSSARY.md#fp16-16-bit-floating-point) / [BF16](../../GLOSSARY.md#bf16-brain-floating-point-16) | 16 | ~8 GB | ~18 GB | ~54 GB |
| [INT8](../../GLOSSARY.md#int8) / Q8 | ~8.5 | ~4.3 GB | ~9.6 GB | ~29 GB |
| Q5 | ~5.7 | ~2.9 GB | ~6.4 GB | ~19 GB |
| Q4 | ~4.8 | ~2.5 GB | ~5.6 GB | ~16.5 GB |

These are weights only. Add runtime overhead plus the [KV cache](../../GLOSSARY.md#kv-cache-key-value-cache) — the model's memory of your conversation so far. On 8 GB [VRAM](../../GLOSSARY.md#vram-video-ram), a 9B at Q4 is comfortable. A 9B at Q8 does not fit. A 27B at Q4 needs [CPU](../../GLOSSARY.md#cpu-central-processing-unit) offload (see [Serving an SLM](serving-an-slm.md)) and will be much slower.

## Decoding GGUF names: Q4_K_M

[GGUF](../../GLOSSARY.md#gguf) is the file format used by [llama.cpp](../../GLOSSARY.md#llamacpp) and [Ollama](../../GLOSSARY.md#ollama). Its names look like license plates. Decode `Q4_K_M`:

- **Q4** — about 4 bits per weight.
- **K** — "K-quant": weights are stored in blocks, and more important layers (attention, output) get extra bits automatically.
- **S / M / L** — small, medium, large: how generous those extra bits are. `Q4_K_M` is the classic sweet spot. `Q4_K_S` is a bit smaller and a bit dumber.

Other names you will meet: `Q5_K_M` (a step up in quality), `Q8_0` (near-lossless, double the size), `IQ4_XS` ("importance" quants that squeeze harder), and `F16` (full precision).

## The other families: AWQ, GPTQ, EXL2

GGUF rules on laptops. On [GPUs](../../GLOSSARY.md#gpu-graphics-processing-unit) with proper [CUDA](../../GLOSSARY.md#cuda) support, three other families appear:

- **[AWQ](../../GLOSSARY.md#awq-activation-aware-weight-quantization)** protects the small fraction of weights that matter most, found by watching real activations. Fast, good quality at 4-bit.
- **[GPTQ](../../GLOSSARY.md#gptq)** quantizes layer by layer, correcting errors as it goes. Older, widely supported.
- **[EXL2](../../GLOSSARY.md#exl2)** mixes bit-widths per layer to hit an exact average, like 4.25 bpw. Popular for squeezing big models onto one card.

Rule of thumb: laptop or CPU involved → GGUF. Pure NVIDIA GPU serving → AWQ or GPTQ with [vLLM](../../GLOSSARY.md#vllm). Exact size target → EXL2.

## Imatrix: teaching the quantizer what matters

An [imatrix (importance matrix)](../../GLOSSARY.md#imatrix-importance-matrix) is built by running sample text through the model and recording which weights actually fire. The quantizer then spends its bits where they matter. Same file size, visibly better quality — especially for small models and low bit-widths. If two GGUF files have the same name and one says "imatrix", take that one.

## The quality curve: a cliff, not a slope

Quality loss is not linear. Going FP16 → Q8 is nearly invisible. Q8 → Q5 costs a little. Q5 → Q4_K_M costs a little more. Below Q4, quality falls off a cliff — repetition, broken formatting, nonsense. The practical sweet spot for most people is **Q4_K_M to Q5_K_M**, or the largest quant that still leaves room for context.

## The KV cache can be quantized too

Weights are not the only memory. At 16K context, a 9B model's [KV](../../GLOSSARY.md#kv-cache-key-value-cache) cache can take 1–2 GB. [KV cache quantization](../../GLOSSARY.md#kv-cache-quantization) (for example, 8-bit cache) halves that, buying longer context on the same card. Quality impact is usually small. It is a great trade on an 8 GB GPU.

## When quantization hurts

- **Math and exact code.** Small numeric errors compound. A model that barely does arithmetic at FP16 may fail at Q3.
- **Already-small models.** A 1B model has no spare capacity. Quantizing it hard hurts more than quantizing a 9B.
- **Long-context recall.** Aggressive quants can blur details far back in the prompt.

Test on your own tasks, not vibes — see [Evaluating an SLM](evaluating-an-slm.md).

## Worked example: choosing on the 8 GB laptop

You want a 9B model for code help with 16K context. Q8 needs ~9.6 GB of weights alone — dead on arrival. Q5_K_M (~6.4 GB) fits, but leaves little room for the KV cache and runtime; expect pressure at long context. Q4_K_M (~5.6 GB) leaves roughly 2 GB of headroom: comfortable. Add 8-bit KV cache and 16K context fits easily. Verdict: Q4_K_M + quantized cache, and spend the saved memory on context, where code help actually feels it.

> **3 things to remember**
> 1. Bits per weight × parameters ≈ file size. Q4_K_M is the default sweet spot.
> 2. Smaller weights fit better *and* run faster, because memory speed is the bottleneck.
> 3. Quality falls off a cliff below 4-bit — and math/code feel the loss first.

Deeper: [02 Models: [LLM](../../GLOSSARY.md#llm-large-language-model), [SLM](../../GLOSSARY.md#slm-small-language-model), Local, Cloud](../02-models-llm-slm-local-cloud.md) · [04 Inference and Serving](../04-inference-and-serving.md) · [Glossary](../../GLOSSARY.md)
