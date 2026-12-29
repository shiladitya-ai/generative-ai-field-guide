# 03 · Hardware for AI


> **In simple words:** The [GPU](../GLOSSARY.md#gpu-graphics-processing-unit) is the kitchen, [VRAM](../GLOSSARY.md#vram-video-ram) is the desk. If the model and its notes fit on the desk, answers are fast. If not, everything slows down.

> Terms in **bold** are defined in the [Glossary](../GLOSSARY.md).

```mermaid
flowchart LR
    M["Model weights<br/>(parameters × bits per weight)"] --> V{"Fits in VRAM<br/>(Video RAM)?"}
    KV["KV cache<br/>(Key-Value cache, grows with context)"] --> V
    V -->|Yes, with headroom| GPU["GPU (Graphics Processing Unit)<br/>bandwidth-bound decode, fast tok/s"]
    V -->|No| OFF["Offload layers to RAM<br/>(Random Access Memory) — slower"]
    V -->|No, unified memory| UNI["Apple Silicon unified memory<br/>one shared pool"]
    GPU --> TOK["Tokens per second ≈<br/>memory bandwidth ÷ bytes read per token"]
```

![Hardware anatomy: GPU compute tiles, VRAM, memory bandwidth, and interconnects](../assets/guide-hardware.svg)

## The processors

| Processor | Full form | Strength | Example |
|-----------|-----------|----------|---------|
| **[CPU](../GLOSSARY.md#cpu-central-processing-unit)** | Central Processing Unit | General purpose, huge RAM (Random Access Memory), slow per-token | Running a 4B model at a few tok/s for testing |
| **GPU** | Graphics Processing Unit | Massive parallelism; the default for [LLMs](../GLOSSARY.md#llm-large-language-model) | Laptop/desktop discrete GPU, cloud GPU |
| **[NPU](../GLOSSARY.md#npu-neural-processing-unit)** | Neural Processing Unit | Efficient small-model inference on laptops/phones | On-device embeddings, small [SLMs](../GLOSSARY.md#slm-small-language-model) |
| **[TPU](../GLOSSARY.md#tpu-tensor-processing-unit)** | Tensor Processing Unit | Google's accelerator for training/serving at scale | Cloud training runs |
| **Unified memory** | CPU+GPU share one pool (Apple Silicon) | Run models larger than typical VRAM (Video RAM) | 32GB Mac running a 14B–32B quantized model |

## Why memory — specifically bandwidth — decides token speed

Generating one token requires reading (almost) all the model's weights once.
So generation speed ≈ **memory bandwidth ÷ model size in bytes**.

Example: a 4B model at 4-bit quantization ≈ 2.5 GB of weights. A laptop GPU
with ~400 GB/s bandwidth has a theoretical ceiling near 160 tok/s; real
systems achieve a good fraction of that (~80 tok/s is a realistic measured
figure). Double the model size and you roughly halve tok/s — no matter how
many compute cores (TFLOPS, tera floating-point operations per second) you have.
**Prefill** (processing the prompt) is compute-bound and parallel;
**decode** (generating tokens) is bandwidth-bound and serial. That asymmetry
explains Time To First Token ([TTFT](../GLOSSARY.md#ttft-time-to-first-token)) vs tok/s behavior in
[04 Inference](04-inference-and-serving.md).

## Sizing math

```text
weights_bytes  ≈ parameters × bits_per_weight ÷ 8
KV cache bytes ≈ 2 × layers × kv_heads × head_dim × context_tokens × bytes_per_value
total          ≈ weights + KV cache + runtime overhead (~0.5–1.5 GB)
```

**[KV](../GLOSSARY.md#kv-cache-key-value-cache) cache** (Key-Value cache) stores attention state for tokens already
processed so they aren't recomputed. It grows linearly with context length —
the hidden reason "16K context" can blow a memory budget that "8K" fit.

Worked examples (weights only; add KV cache + overhead):

| Model | [FP16](../GLOSSARY.md#fp16-16-bit-floating-point) (16-bit) | Q8 (8-bit) | Q4 (4-bit) | Fits where |
|-------|--------------|-----------|-----------|------------|
| 4B [SLM](../GLOSSARY.md#slm-small-language-model) | 8 GB | 4 GB | ~2.5 GB | 8GB laptop GPU at Q4/Q8 |
| 8B–9B | 16–18 GB | 8–9 GB | ~5 GB | 8GB at Q4 (tight with KV); 12–16GB comfortably |
| 14B | 28 GB | 14 GB | ~8.5 GB | 16GB GPU at Q4; 32GB unified memory |
| 32B | 64 GB | 32 GB | ~19 GB | 24GB desktop GPU at Q4; 64GB unified |
| 70B | 140 GB | 70 GB | ~40 GB | Multi-GPU or large unified memory |

Concrete setups:

- **8GB laptop GPU + 32GB RAM** (e.g. RTX 5060 Laptop class): 4B Q4_K_M at 16K
  context is the sweet spot (~5 GB VRAM measured in practice); 9B Q4 fits but
  leaves little KV headroom. Fine-tuning via [QLoRA](../GLOSSARY.md#qlora-quantized-low-rank-adaptation) (Quantized Low-Rank
  Adaptation) is feasible — see [05](05-training-and-fine-tuning.md).
- **24GB desktop GPU:** 32B Q4 or 14B Q8 with generous context; comfortable
  [LoRA](../GLOSSARY.md#lora-low-rank-adaptation) training of 8B–14B models.
- **Apple Silicon 32–64GB unified memory:** bandwidth is lower than discrete
  [GPUs](../GLOSSARY.md#gpu-graphics-processing-unit) but capacity is huge for the price; great for large quantized models
  at moderate tok/s via [MLX](../GLOSSARY.md#mlx) or llama.cpp Metal.
- **Cloud GPU:** rent by the hour for training bursts or serving; watch
  egress, idle time, and data-residency, not just the hourly rate.

If a model doesn't fit in VRAM, runtimes can **offload** some layers to CPU
RAM — it works, but tok/s drops sharply because system RAM bandwidth is far
lower. Partial offload is a compatibility trick, not a performance plan.

## Software stacks per vendor

| Stack | Vendor | Notes |
|-------|--------|-------|
| **[CUDA](../GLOSSARY.md#cuda)** ([Compute](../GLOSSARY.md#compute-flop) Unified Device Architecture) | NVIDIA | The default; widest tool support (PyTorch, Unsloth, [vLLM](../GLOSSARY.md#vllm)) |
| **[ROCm](../GLOSSARY.md#rocm)** | AMD | Improving; check your exact GPU + library versions |
| **Metal / MLX** | Apple | MLX is Apple's ML framework for Apple Silicon |
| **Vulkan / SYCL / oneAPI** | Cross-vendor / Intel | llama.cpp Vulkan backend runs almost anywhere |

> Version discipline matters: GPU architecture, driver, CUDA toolkit, and
> PyTorch build must agree. Example failure: a brand-new GPU architecture
> needs a recent CUDA build; an old PyTorch wheel reports "no kernel image
> available" even though the GPU is detected. Verify with a 10-line smoke
> test (`torch.cuda.is_available()` + a tiny matmul) before a long run.

## Choosing guide

| Your goal | Sensible starting point |
|-----------|------------------------|
| Learn local AI, chat, small agents | Existing laptop; 4B–8B Q4 model via Ollama |
| Fine-tune SLMs, build agent stations | 8–16GB NVIDIA laptop/desktop GPU |
| Serious local dev, 32B models | 24GB desktop GPU or 64GB unified memory |
| Train from scratch / serve many users | Cloud GPUs; local only for prototyping |
| Privacy-critical document work | Local, whatever size fits; [RAG](../GLOSSARY.md#rag-retrieval-augmented-generation) over a bigger cloud model |

## Worked example and failure modes

An 8GB laptop GPU runs a 9B model at Q4_K_M: weights ~5.5GB, KV cache at 16k context ~1–2GB, activations and runtime overhead ~0.5GB — total ~7.5GB, just fitting. Decode speed is bandwidth-bound: reading 5.5GB of weights per token at ~200GB/s effective gives a theoretical ~36 tok/s before overheads. Raise context to 64k and the KV cache alone can exceed the desk; layers spill to system RAM over [PCIe](../GLOSSARY.md#pcie-peripheral-component-interconnect-express) and speed collapses to single digits.

Interconnect is the second wall. One GPU is a desk; two GPUs over PCIe share notes slowly, while NVLink-class links make a rack behave like one machine — which is why frontier training buys racks, not cards. For local work the rule is simpler: buy memory capacity and bandwidth first, compute second, and treat any benchmark that hides context length or quantization as marketing, not measurement.

| Symptom | Cause | Fix |
|---|---|---|
| Sudden 5× slowdown at long context | KV cache spilling out of [VRAM](../GLOSSARY.md#vram-video-ram) | Cap context; KV quantization; smaller model |
| Model loads, first token very slow | Prefill over huge prompt / cold load | Prompt caching; keep model warm; trim prompt |
| Thermal throttling mid-run | Sustained power beyond cooling | Cap power/context; batch shorter jobs |
| "24GB card" still OOM | Weights + KV + optimizer states ignored | Budget all three; QLoRA for training |

**Next:** [04 Inference and Serving](04-inference-and-serving.md)
