# Choosing a GPU — A Simple Checklist

[GPU](../../GLOSSARY.md#gpu-graphics-processing-unit) names change every year, and prices change every month. So this page will not rank models. Instead, it teaches the four specs that actually decide your experience. Compare any two [GPUs](../../GLOSSARY.md#gpu-graphics-processing-unit) with these, and you will choose well.

## The road analogy

Generating text is like delivering packages from a warehouse, one truckload per word-piece.

- **[VRAM](../../GLOSSARY.md#vram-video-ram) size** is the warehouse size — which models fit at all.
- **Memory bandwidth** is the road width — how fast data flows out. Wider road, faster answers. For chat, this matters more than raw computing power.
- **[Compute](../../GLOSSARY.md#compute-flop)** is how fast the workers pack boxes. It matters most for reading long prompts and for training.
- **Power and cooling** decide whether the road stays wide, or traffic slows when things heat up (**thermal throttling**).

```mermaid
flowchart LR
    W["Warehouse<br/>(VRAM size: what fits)"] --> R["Road<br/>(memory bandwidth: answer speed)"]
    R --> Y["You<br/>(tokens per second)"]
    P["Power + cooling<br/>(stays fast, or throttles)"] -.-> R
```

## Choose by your goal

| Your goal | What matters most | Simple guidance |
|---|---|---|
| Learn and experiment | Any GPU you already own | Start with small 1B–4B models at 4-bit. Spend nothing yet. |
| Build a local [SLM](../../GLOSSARY.md#slm-small-language-model) (Small Language Model) | 8–16 GB VRAM, good bandwidth | Fits 4B–14B models; enough to fine-tune small models with [QLoRA](../../GLOSSARY.md#qlora-quantized-low-rank-adaptation). |
| Serve a team | 24 GB+ VRAM, high bandwidth | Bigger models, several users at once. Consider renting cloud GPUs first. |
| Train models | Lots of VRAM + compute + fast links between GPUs | Usually cloud territory unless training is your daily job. |

## Example spec table — fill in your candidates

| Spec to compare | GPU A | GPU B | Why it matters |
|---|---|---|---|
| VRAM (GB) | | | Biggest model that fits |
| Memory bandwidth (GB/s) | | | Answer speed for chat |
| Compute (TFLOPS) | | | Prompt reading, training |
| Power draw (watts) | | | Heat, noise, electricity |
| Software support | | | [CUDA](../../GLOSSARY.md#cuda), [ROCm](../../GLOSSARY.md#rocm), or Metal — check your tools run |

**Software support** deserves a check before buying: NVIDIA GPUs use **CUDA**, AMD uses **ROCm**, Apple uses **Metal**. Most AI tools support CUDA first. Whatever you pick, confirm your favorite tool (Ollama, llama.cpp, PyTorch) runs well on it.

## A tiny example

Two GPUs both have 16 GB of VRAM. One has double the memory bandwidth. For chatting with a local model, the wider-road GPU will feel roughly twice as fast — even if its compute number looks similar on the box. For AI chat, buy road width first.

> **3 things to remember**
> 1. VRAM size decides what fits; bandwidth decides how fast it feels.
> 2. Match the GPU to your goal — learning needs far less than serving.
> 3. Check software support (CUDA / ROCm / Metal) before you buy.

**Go deeper:** [Hardware guide](../03-hardware.md) · [VRAM and model size](vram-and-model-size.md) · [Glossary](../../GLOSSARY.md)
