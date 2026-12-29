# SLMs On Device: Phones, Laptops, and the Edge

## Start with an analogy

Cloud AI is a power station: huge, shared, far away. [On-device AI](../../GLOSSARY.md#on-device-ai) is a battery in your pocket: smaller, but always there, private, and instant. [Edge AI](../../GLOSSARY.md#edge-ai) means computing near the user instead of in a distant data center.

## Where the model runs: CPU, GPU, NPU

- **[CPU](../../GLOSSARY.md#cpu-central-processing-unit)** — runs anything, slowly. Fine for tiny models and background tasks.
- **[GPU](../../GLOSSARY.md#gpu-graphics-processing-unit)** — the laptop workhorse. Our 8 GB example GPU runs a 4B model at reading-plus speed.
- **[NPU (Neural Processing Unit)](../../GLOSSARY.md#npu-neural-processing-unit)** — a chip built only for AI math, common in phones and new laptops. Very power-efficient, but each vendor's [NPU](../../GLOSSARY.md#npu-neural-processing-unit) speaks its own software dialect, so model support varies.

In practice, frameworks pick the best available chip and fall back gracefully. Your job is choosing a model size the device can feed.

## The real bottleneck: memory bandwidth

Generating a token means reading the model's weights. So speed ≈ [memory bandwidth](../../GLOSSARY.md#memory-bandwidth) ÷ model size. A phone with ~60 GB/s bandwidth running a 2.5 GB (4B Q4) model tops out around 20 tokens per second in theory, less in practice. A laptop GPU with several hundred GB/s feels instant with the same model. This is why quantization (see [Quantization Deep Dive](quantization-deep-dive.md)) is also a speed feature, not just a size feature.

## Unified memory changes the game

On Apple silicon, CPU and GPU share one pool of [unified memory](../../GLOSSARY.md#unified-memory). A 32 GB Mac can hold a model that needs 24 GB — no separate [VRAM](../../GLOSSARY.md#vram-video-ram) wall. The trade: that memory is shared with everything else, and bandwidth is lower than a big discrete GPU. Big models fit; they just read slower. On our Windows example (8 GB VRAM + 32 GB RAM), the wall is real: what does not fit in VRAM spills to slower RAM.

## Why bother? Four wins

1. **Privacy.** Health notes, private code, family photos — processed locally, nothing uploaded. [PII](../../GLOSSARY.md#pii-personally-identifiable-information) never leaves the device.
2. **Offline.** Planes, tunnels, rural sites, disaster zones. The model works with zero signal.
3. **Latency.** No network round trip. First token in milliseconds, which matters for voice and autocomplete.
4. **Cost.** No per-token bill. A million local tokens cost electricity, not [API](../../GLOSSARY.md#api-application-programming-interface) fees.

## The costs: battery and heat

AI math is hungry. Sustained generation warms phones and triggers [thermal throttling](../../GLOSSARY.md#thermal-throttling) — the chip slows itself to cool down. Design for bursts: short answers, small models, and idle sleep. A model that answers in 2 seconds and sleeps beats one that thinks for 30 and cooks the battery.

## The hybrid pattern: local first, cloud when needed

The winning architecture is usually both. A [model router](../../GLOSSARY.md#model-router) sends easy, private, urgent work to the local [SLM](../../GLOSSARY.md#slm-small-language-model) and hard reasoning to the cloud:

```mermaid
flowchart LR
    U["User request"] --> R{"Router:<br/>private? easy? urgent?"}
    R -->|"yes"| L["Local SLM<br/>instant, private, free"]
    R -->|"no"| C["Cloud LLM<br/>deep reasoning"]
    L --> A["Answer"]
    C --> A
```

Practical examples: a notes app summarizes and tags locally, escalating only "rewrite this whole report" to the cloud. A code assistant completes lines locally, sending architecture questions up. A support bot answers known questions on-device and hands off the rest.

## Sizing guide

| Device | Comfortable model | Good for |
|---|---|---|
| Phone (8–12 GB RAM) | 1–3B Q4 | Summaries, rewrite, smart replies |
| Laptop, 8 GB GPU / 32 GB RAM | 4–9B Q4 | Chat, code help, local agents |
| Laptop, 32 GB unified memory | 14–27B Q4 | Serious local work, slower |
| Small home server | 27B+ | Shared family/team endpoint |

## Offline-first design details

On-device apps should treat the network as a bonus, not a requirement. Queue cloud escalations and sync when connectivity returns. Cache model updates like app updates: download on Wi-Fi, verify, swap atomically, keep the old version for rollback. And measure on the weakest device you support — a model that flies on a flagship phone and crawls on a budget one is two different products.

> **3 things to remember**
> 1. Memory bandwidth, not raw compute, sets on-device speed.
> 2. Privacy, offline, latency, and zero token cost are the four wins.
> 3. Hybrid routing — local first, cloud for hard cases — beats either alone.

Deeper: [02 Models: [LLM](../../GLOSSARY.md#llm-large-language-model), [SLM](../../GLOSSARY.md#slm-small-language-model), Local, Cloud](../02-models-llm-slm-local-cloud.md) · [03 Hardware](../03-hardware.md) · [Glossary](../../GLOSSARY.md)
