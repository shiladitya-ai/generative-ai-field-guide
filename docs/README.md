# Documentation — Generative AI Field Guide

An open, vendor-neutral field guide to generative AI: concepts, hardware, models,
agents, architecture, and design — every concept with a concrete example.
New to a term? Check the [Glossary](../GLOSSARY.md). Want code? See
[Examples](../examples/README.md). Want to contribute? See
[CONTRIBUTING.md](../CONTRIBUTING.md).

Sister projects by the same author: [SpindleHarness](https://github.com/shiladitya-ai/slm-agent-harness)
(a local Small Language Model ([SLM](../GLOSSARY.md#slm-small-language-model)) agent harness) and
[ai-software-factory](https://github.com/shiladitya-ai/ai-software-factory)
(a vendor-neutral AI Software Factory reference architecture). This field guide
explains the concepts those projects apply.

## Start simple — dedicated folders

Short, visual, analogy-first pages. Read these first, then dive into the numbered guides.

- [LLMs](llms/README.md) — inside a transformer, training journey, [KV](../GLOSSARY.md#kv-cache-key-value-cache) cache, decoding, open vs closed
- [SLMs](slms/README.md) — quantization, serving, distillation, on-device, evaluation
- [GPUs](gpus/README.md) — [VRAM](../GLOSSARY.md#vram-video-ram) as desk size, how chips are made, inside a [GPU](../GLOSSARY.md#gpu-graphics-processing-unit), racks & switches, Rubin vs AMD, [CUDA](../GLOSSARY.md#cuda)
- [RAGs](rags/README.md) — vector databases, hybrid search, evaluation, advanced + production [RAG](../GLOSSARY.md#rag-retrieval-augmented-generation)
- [Multimodal](multimodal/README.md) — vision, diffusion, audio, video, screen AI
- [Evals](evals/README.md) — golden sets, judges, red-teaming, gates
- [Agents](agents/README.md) — agent loop, tools, [MCP](../GLOSSARY.md#mcp-model-context-protocol), memory, multi-agent, harness/software factory, safety, evals

## The map

| # | Doc | Question it answers |
|---|-----|---------------------|
| 01 | [Foundations](01-foundations.md) | What is AI, and how does a model actually turn text into text? |
| 02 | [Models: LLM, SLM, Local, Cloud](02-models-llm-slm-local-cloud.md) | Which kind of model should I use, and where should it run? |
| 03 | [Hardware](03-hardware.md) | What hardware do I need, and why does memory decide everything? |
| 04 | [Inference and Serving](04-inference-and-serving.md) | How do I run a model fast and measure it honestly? |
| 05 | [Training and Fine-Tuning](05-training-and-fine-tuning.md) | How do I teach a model my task without fooling myself? |
| 06 | [RAG, Context, and Memory](06-rag-context-memory.md) | How does a model use *my* documents and remember things? |
| 07 | [Agents and Harnesses](07-agents-and-harnesses.md) | How does a model become a reliable worker, not just a chatbot? |
| 08 | [Architecture and Design Patterns](08-architecture-and-design-patterns.md) | How do I design an AI system that survives production? |
| 09 | [Evaluation, Safety, Observability](09-evaluation-safety-observability.md) | How do I prove it works and keep it safe? |
| 10 | [Providers and Ecosystem](10-providers-and-ecosystem.md) | How do I choose a provider without lock-in or surprises? |

## Reference shelf

- [Comparisons & decisions](comparisons.md) — 12 decision tables (RAG vs fine-tuning, [GGUF](../GLOSSARY.md#gguf) vs [AWQ](../GLOSSARY.md#awq-activation-aware-weight-quantization) vs [GPTQ](../GLOSSARY.md#gptq), local vs cloud vs hybrid…) with worked choices.
- [Cheat sheets](cheat-sheets.md) — sizing math, quantization ladder, sampling, context budget, harness/eval/provider checklists.
- [FAQ](faq.md) — 30 questions from "will a 4B model fit 8 GB?" to teacher-data licensing.
- [References & reading](references.md) — annotated papers, specs, and how to read a model card.
- [Labs](../labs/README.md) — four hands-on, measurement-first labs.
- [Glossary data](../data/README.md) — the glossary as JSON/CSV for your own tools.

## Learning paths

### 1. Beginner — "I want to understand AI"
1. [01 Foundations](01-foundations.md) — tokens, embeddings, transformers.
2. [02 Models](02-models-llm-slm-local-cloud.md) — [LLM](../GLOSSARY.md#llm-large-language-model) vs SLM, local vs cloud.
3. [Glossary](../GLOSSARY.md) — keep it open while reading; every doc links terms there.
4. [Examples](../examples/README.md) — run `ollama_chat.py` against a local model.
5. [FAQ](faq.md) — the questions every beginner asks, answered with links deeper.

### 2. Local AI Builder — "I want AI on my own machine"
1. [03 Hardware](03-hardware.md) — size a model for your GPU (Graphics Processing Unit).
2. [04 Inference and Serving](04-inference-and-serving.md) — Ollama/llama.cpp, quantization.
3. [02 Models](02-models-llm-slm-local-cloud.md) — pick an open-weight SLM.
4. [05 Training and Fine-Tuning](05-training-and-fine-tuning.md) — [QLoRA](../GLOSSARY.md#qlora-quantized-low-rank-adaptation) on consumer hardware.
5. [06 RAG, Context, and Memory](06-rag-context-memory.md) — chat with your documents.
6. Labs: [01 Local inference benchmark](../labs/01-local-inference-benchmark.md), then [04 QLoRA fine-tune](../labs/04-qlora-fine-tune.md).

### 3. Agent Architect — "I want agents that do real work"
1. [07 Agents and Harnesses](07-agents-and-harnesses.md) — loop, tools, Model Context Protocol (MCP).
2. [06 RAG, Context, and Memory](06-rag-context-memory.md) — context engineering, memory types.
3. [08 Architecture and Design Patterns](08-architecture-and-design-patterns.md) — verifier-gated autonomy.
4. [09 Evaluation, Safety, Observability](09-evaluation-safety-observability.md) — eval gates, injection defense.
5. Examples: `agent_loop.py`, then `toy_rag.py`. Lab: [03 Agent loop with verifier](../labs/03-agent-loop-with-verifier.md).

### 4. Principal / Platform — "I own the AI platform decision"
1. [08 Architecture and Design Patterns](08-architecture-and-design-patterns.md) — reference architectures, cost budgets.
2. [10 Providers and Ecosystem](10-providers-and-ecosystem.md) — provider evaluation checklist.
3. [09 Evaluation, Safety, Observability](09-evaluation-safety-observability.md) — regression gates, tracing, tokens per accepted change.
4. [02 Models](02-models-llm-slm-local-cloud.md) — hybrid local/cloud routing economics.
5. [05 Training and Fine-Tuning](05-training-and-fine-tuning.md) — distillation and licensing.

> **How to read:** each doc is self-contained, expands acronyms on first use,
> and ends with a worked example and "try it" pointers. Terms in **bold** on
> first use are defined in the [Glossary](../GLOSSARY.md).

- [The Library](library/README.md) — ever-growing [technical blogs](library/technical-blogs.md), [research papers](library/research-papers.md), [patents](library/patents.md)
