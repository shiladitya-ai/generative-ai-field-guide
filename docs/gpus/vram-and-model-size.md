# VRAM and Model Size — Will It Fit?

**[VRAM](../../GLOSSARY.md#vram-video-ram)** means **Video RAM** — the [GPU](../../GLOSSARY.md#gpu-graphics-processing-unit)'s own memory. Before you download any model, ask one question: *will it fit on the desk?*

## The desk analogy

Picture your desk.

- The **model** is a huge book that must lie open on the desk. Bigger model, bigger book.
- **VRAM** is the size of the desk. An 8 GB laptop GPU is a small desk. A 24 GB desktop GPU is a big table.
- The **[KV](../../GLOSSARY.md#kv-cache-key-value-cache) cache** (Key-Value cache) is your notebook of the conversation so far. The longer the chat or document, the more desk it eats.
- **Quantization** is printing the book in smaller type. Same words, less space, tiny loss of sharpness.

![VRAM as a desk: the model book plus conversation notes must fit](../../assets/gpu-vram-desk.svg)

## Simple sizing table

Model size is counted in **parameters** — the model's learned numbers. "4B" means 4 billion. Quantization decides how many bits each number uses: 16-bit is full size, 8-bit is half, 4-bit is a quarter.

| Model | 16-bit (full) | 8-bit | 4-bit |
|---|---|---|---|
| 1B | ~2 GB | ~1 GB | ~0.6 GB |
| 4B | ~8 GB | ~4 GB | ~2.5 GB |
| 8B | ~16 GB | ~8 GB | ~5 GB |
| 14B | ~28 GB | ~14 GB | ~8.5 GB |
| 32B | ~64 GB | ~32 GB | ~19 GB |
| 70B | ~140 GB | ~70 GB | ~40 GB |

These are the book only. Add desk space for the notebook: a long conversation can add 1–4 GB more. Always leave headroom.

## Will it fit? Three examples

**8 GB laptop GPU.** A 4B model at 4-bit (~2.5 GB) fits with room for long chats. An 8B model at 4-bit (~5 GB) fits, but keep conversations shorter. A 14B model does not fit — it spills into slow system memory and crawls.

**24 GB desktop GPU.** A 32B model at 4-bit (~19 GB) fits. This is the sweet spot many local-AI builders aim for.

**32 GB unified-memory Mac.** The desk is shared, so a 32B model at 4-bit fits too — just slower than the desktop GPU.

## What happens when it does not fit?

The model does not always refuse to run. Part of it spills to regular RAM, and every answer slows to a crawl — sometimes 10× slower. Fitting fully is worth more than a slightly bigger model that spills.

> **3 things to remember**
> 1. VRAM is desk size; the model book plus conversation notes must fit.
> 2. 4-bit quantization shrinks a model to about a quarter — the local-AI default.
> 3. A smaller model that fits beats a bigger model that spills.

**Go deeper:** [Hardware guide](../03-hardware.md) · [Choosing a GPU](choosing-a-gpu.md) · [Glossary](../../GLOSSARY.md)
