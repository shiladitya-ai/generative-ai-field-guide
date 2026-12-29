# GPUs for AI — The Simple Guide

**[GPU](../../GLOSSARY.md#gpu-graphics-processing-unit)** means **Graphics Processing Unit**. It was built to draw game graphics. Today it is also the engine that runs most AI models.

## The one-picture idea

Think of a restaurant kitchen.

- A **[CPU](../../GLOSSARY.md#cpu-central-processing-unit)** (Central Processing Unit) is one brilliant head chef. Fast, flexible, great at tricky one-off jobs.
- A **GPU** is 10,000 cooks. Each cook is simple. But they all chop at the same time.

AI math is mostly the same small calculation repeated billions of times. That is perfect work for 10,000 cooks, and slow work for one chef — no matter how brilliant.

```mermaid
flowchart LR
    Q["Your question<br/>(prompt)"] --> M["AI model<br/>(billions of small numbers)"]
    M --> G["GPU: thousands of<br/>small cores working at once"]
    G --> A["Answer, token by token<br/>(a token is a word-piece)"]
```

## Why the GPU matters to you

Three things decide your AI experience, and the GPU controls all three:

1. **Will the model fit?** The model must sit in the GPU's memory, called **[VRAM](../../GLOSSARY.md#vram-video-ram)** (Video RAM). Too big, and it will not run well — or at all.
2. **How fast is the answer?** Speed is measured in **tokens per second**. More GPU memory speed usually means faster answers.
3. **How much can it remember at once?** Long documents and long chats need extra memory on top of the model.

## Map of this folder

| Page | Question it answers |
|---|---|
| [CPU vs GPU vs NPU](cpu-vs-gpu-vs-npu.md) | Which chip does what — and when does each one win? |
| [VRAM and model size](vram-and-model-size.md) | Will this model fit on my machine? |
| [Choosing a GPU](choosing-a-gpu.md) | What should I look at before I buy or rent one? |
| [How a GPU chip is made](how-a-gpu-chip-is-made.md) | Sand to rack: wafer, die, [HBM](../../GLOSSARY.md#hbm-high-bandwidth-memory), [CoWoS](../../GLOSSARY.md#cowos-chip-on-wafer-on-substrate) packaging — the visual story |
| [Inside a GPU](inside-a-gpu.md) | [SM](../../GLOSSARY.md#streaming-multiprocessor-sm) tiles, tensor cores, caches, memory controllers — the components picture |
| [Racks and switches](racks-and-switches.md) | Scale-up vs scale-out, [NVLink](../../GLOSSARY.md#nvlink) switches, liquid cooling, rack anatomy |
| [NVIDIA Rubin vs AMD](nvidia-rubin-vs-amd.md) | Vera Rubin NVL72 vs Helios MI455X, [CUDA](../../GLOSSARY.md#cuda) vs [ROCm](../../GLOSSARY.md#rocm) (Dec 2026 snapshot) |
| [CUDA: how it works](cuda-how-it-works.md) | Kernels, threads, warps, streams — the process, with code |

## A tiny example

A small 4-billion-parameter model, squeezed with 4-bit quantization, takes about 2.5 GB. It fits easily on an 8 GB laptop [GPU](../../GLOSSARY.md#gpu-graphics-processing-unit) and answers faster than you can read. The same model on a [CPU](../../GLOSSARY.md#cpu-central-processing-unit) alone might crawl at a few words per second. Same brain — very different kitchen.

> **3 things to remember**
> 1. A GPU is thousands of simple workers; AI math loves that.
> 2. VRAM size decides which models fit.
> 3. Memory speed decides how fast answers come out.

**Go deeper:** [Hardware guide](../03-hardware.md) · [Inference and serving](../04-inference-and-serving.md) · [Glossary](../../GLOSSARY.md)
