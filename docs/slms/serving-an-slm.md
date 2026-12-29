# Serving an SLM: From Model File to Answering API

## Start with an analogy

A model file on disk is a recipe book. **Serving** is the kitchen that cooks from it: loading ingredients, taking orders, plating answers. The same book in different kitchens gives different speed, different menus, different reliability.

![The serving stack: app, [API](../../GLOSSARY.md#api-application-programming-interface), runtime, model, hardware](../../assets/slm-serving-stack.svg)

## The runtimes, in one breath each

- **[Ollama](../../GLOSSARY.md#ollama)** — the friendly installer. One command pulls a model and serves it. Best first step on our 8 GB laptop.
- **[llama.cpp](../../GLOSSARY.md#llamacpp)** — the engine under Ollama and many others. Runs [GGUF](../../GLOSSARY.md#gguf) files on [GPU](../../GLOSSARY.md#gpu-graphics-processing-unit), [CPU](../../GLOSSARY.md#cpu-central-processing-unit), or both. Maximum control, more flags.
- **[LM Studio](../../GLOSSARY.md#lm-studio)** — a desktop app with sliders instead of flags. Great for trying models and quants visually.
- **[vLLM](../../GLOSSARY.md#vllm)** — the throughput machine for servers. [Continuous batching](../../GLOSSARY.md#continuous-batching) serves many users at once. Overkill for one laptop user, perfect for a team endpoint.
- **[MLX](../../GLOSSARY.md#mlx)** — Apple's framework for Apple silicon, using [unified memory](../../GLOSSARY.md#unified-memory) well.

## The API everyone speaks

Almost every runtime exposes an **[OpenAI-compatible API](../../GLOSSARY.md#openai-compatible-api)**: the same `/v1/chat/completions` shape as the cloud. That is a superpower. Your app code barely changes between a local 4B model and a cloud giant — you swap the base URL and model name. It also means tools built for cloud models usually work locally unchanged.

## Loading: layers, offload, and the 8 GB puzzle

A model is a stack of layers. Each layer can live on GPU or CPU. **Offload** means putting as many layers as fit into [VRAM](../../GLOSSARY.md#vram-video-ram) and the rest in system RAM.

On our example machine (8 GB VRAM, 32 GB RAM):

| Model | Setup | Feel |
|---|---|---|
| 4B Q4 (~2.5 GB) | All layers on GPU, 16K context | ~70–90 tok/s, instant |
| 9B Q4 (~5.6 GB) | All layers on GPU, 8–16K context | ~35–50 tok/s, comfortable |
| 27B Q4 (~16.5 GB) | Part GPU, part CPU | ~5–10 tok/s, usable for slow tasks |

Every CPU layer is a toll booth: data crosses to RAM and back each token. Prefer a smaller model fully on GPU over a bigger model half on CPU, unless quality truly demands it.

## Context size is a memory dial

The [context window](../../GLOSSARY.md#context-window) you configure reserves KV-cache memory up front. Setting 128K "just in case" on an 8 GB card can crowd out the model itself. Set context to what the task needs — 8K for chat, 16K for code help — and quantize the [KV](../../GLOSSARY.md#kv-cache-key-value-cache) cache if you need more (see [Quantization Deep Dive](quantization-deep-dive.md)).

## Batching and concurrency

One user typing is one request at a time; any runtime handles it. Many users at once is [batching](../../GLOSSARY.md#batching) territory: the GPU processes several prompts together, sharing the cost of reading weights. vLLM's continuous batching shines here. Ollama queues requests simply. For a personal tool, simple queuing is fine. For a shared endpoint, measure queue wait, not just tokens per second.

## Structured output and tool calling with small models

Small models are shakier at emitting perfect JSON or [tool calls](../../GLOSSARY.md#tool-calling-function-calling). Serving features fix much of this:

- **[Structured output](../../GLOSSARY.md#structured-output)** / constrained decoding forces replies to match a schema, token by token. The model literally cannot emit invalid JSON.
- **Tool calling** support varies by model and runtime. Test your exact model + runtime pair; a model fine-tuned for tools behaves far better than a general one.
- **Low temperature** (0–0.3) for extraction and routing tasks. Save creativity for prose.

## Keeping the model warm

First request after idle pays a [cold start](../../GLOSSARY.md#cold-start): loading gigabytes from disk. Runtimes can keep the model resident (Ollama's `keep_alive`, llama.cpp server mode). For an always-on assistant on 32 GB RAM, pinning a 4B model warm costs little and makes every reply feel instant.

## A practical config

| Knob | Personal assistant | Code helper | Batch extraction |
|---|---|---|---|
| Model | 4B Q4_K_M | 9B Q4_K_M | 4B Q5_K_M |
| Context | 8K | 16K | 4K |
| Temperature | 0.7 | 0.2 | 0 |
| Keep warm | Yes | On demand | During job |
| Structured output | Off | Tool calls on | JSON schema on |

## When it feels slow: a 60-second diagnosis

Check four things in order. **Is it fully on GPU?** Runtime logs show how many layers offloaded; any CPU layers cost dearly. **Is context oversized?** A 128K setting reserves memory and slows attention. **Is something else eating VRAM?** A browser with many tabs or a second loaded model can force swapping. **Is the model reloading every request?** Set keep-alive. Most "my [SLM](../../GLOSSARY.md#slm-small-language-model) is slow" reports are one of these four, not the model.

> **3 things to remember**
> 1. Runtime choice is about audience: Ollama/LM Studio for you, vLLM for many users.
> 2. Fully on GPU beats bigger-but-offloaded. Context size is memory — spend it deliberately.
> 3. Schema-constrained decoding makes small models reliable at JSON and tools.

Deeper: [04 Inference and Serving](../04-inference-and-serving.md) · [08 Architecture and Design Patterns](../08-architecture-and-design-patterns.md) · [Glossary](../../GLOSSARY.md)
