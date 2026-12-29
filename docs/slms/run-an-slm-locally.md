# Run an SLM Locally

## Start with an analogy

Running a local model is like installing an app. You download it once. Then it lives on your machine and works offline. The easiest installer is called [Ollama](../../GLOSSARY.md#ollama).

![A small model on your laptop](../../assets/slm-on-laptop.svg)

## Three commands

Install Ollama from ollama.com. Then, in a terminal:

```bash
ollama pull qwen3:4b     # download the model (once)
ollama run qwen3:4b      # start chatting
```

That is it. Type a question. The answer streams in, word by word, computed on your own machine. Press Ctrl+D to stop. Your text went nowhere. There is no account and no bill.

Want your own program to call it? Ollama also serves a local [API](../../GLOSSARY.md#api-application-programming-interface) at `http://localhost:11434`. See the [examples](../../examples/README.md).

## What happens, step by step

```mermaid
flowchart LR
    A["You type a question"] --> B["Ollama loads the model<br/>into GPU memory"]
    B --> C["Model guesses tokens<br/>one at a time"]
    C --> D["Words stream back<br/>to your screen"]
    D --> E["Nothing leaves<br/>your machine"]
```

The model file sits on your disk. When you run it, it loads into [VRAM](../../GLOSSARY.md#vram-video-ram), the fast memory on your graphics card. Then it guesses tokens, just like a big cloud model, only smaller and at home.

## Will it fit?

Rule of thumb: a quantized model needs about 0.6 GB per billion parameters, plus room for context.

| Model size | Memory needed | Fits on 8 GB [GPU](../../GLOSSARY.md#gpu-graphics-processing-unit)? |
|---|---|---|
| 1B | ~1 GB | Easily |
| 4B | ~3 GB | Yes, comfortably |
| 8B | ~5-6 GB | Yes, with care |
| 14B | ~9-10 GB | No. Use [CPU](../../GLOSSARY.md#cpu-central-processing-unit) or a smaller quant. |

No graphics card? It still runs on the CPU, just slower. A small model on CPU is fine for learning.

## Tiny example

On an 8 GB laptop GPU, a 4B model answers at roughly 70-90 tokens per second. That is far faster than reading speed. Chat feels instant, and the fan barely notices.

> **3 things to remember**
> 1. Install Ollama, pull a model, run it. Three steps.
> 2. About 0.6 GB per billion parameters tells you if it fits.
> 3. Everything stays on your machine. No bill, no account.

Deeper: [04 Inference and Serving](../04-inference-and-serving.md) · [03 Hardware](../03-hardware.md) · [Glossary](../../GLOSSARY.md)
