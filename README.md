# Generative AI Field Guide

**An open, community-built field guide to generative AI concepts — every term explained in plain language, with an example.**

Large Language Models ([LLMs](GLOSSARY.md#llm-large-language-model)), Small Language Models ([SLMs](GLOSSARY.md#slm-small-language-model)), local and cloud models, Retrieval-Augmented Generation ([RAG](GLOSSARY.md#rag-retrieval-augmented-generation)), agents and agent harnesses, AI hardware, training and fine-tuning, architecture and design patterns, evaluation and safety — mapped in one place, for builders at every level.

> **New here?** Start with the [Glossary](GLOSSARY.md) for any term you meet, then follow a [learning path](docs/README.md).
>
> 🌐 **Read it as a website:** https://shiladitya-ai.github.io/generative-ai-field-guide/ — searchable, with the same content.

## Why this exists

AI vocabulary moves faster than any one person's reading list. Terms like *quantization*, *[KV](GLOSSARY.md#kv-cache-key-value-cache) cache*, *[QLoRA](GLOSSARY.md#qlora-quantized-low-rank-adaptation)*, *context engineering*, and *agent harness* decide real architecture — what fits on an 8 GB laptop [GPU](GLOSSARY.md#gpu-graphics-processing-unit), what must go to a cloud provider, what an agent may do unsupervised — yet they are scattered across papers, vendor docs, and forum threads.

This field guide collects them into one maintained, example-first reference:

- **Every concept gets an example.** A definition you cannot picture is not finished.
- **Local and cloud, side by side.** Running a 4B [SLM](GLOSSARY.md#slm-small-language-model) on your own hardware and calling a frontier provider model are both first-class; the trade-offs are the lesson.
- **Software and hardware together.** Model choices are memory-bandwidth choices; agent choices are budget and verifier choices.
- **Built in public, corrected in public.** Definitions are original, community-maintained, and open to pull requests.

## What's inside

### 📖 [Glossary](GLOSSARY.md) — the centerpiece

**322 terms as quick-view cards**, A–Z, across ten categories: Foundations · Models · Hardware · Inference & Serving · Training & [Fine-Tuning](GLOSSARY.md#fine-tuning) · RAG / Context / Memory · Agents & Harnesses · Architecture & Design · Evaluation / Safety / Observability · Providers / Formats / Ecosystem. Each card: full-form acronym, plain definition, concrete example, cross-references — spacious and scannable, one term per card.

### 🌱 Start simple — dedicated folders

New to this? Start here. Short pages, everyday analogies, pictures and animations first; depth later.

| Folder | In simple words |
|---|---|
| [LLMs](docs/llms/README.md) | Autocomplete that read a library — how big models write, local vs cloud, choosing one |
| [SLMs](docs/slms/README.md) | A pocket specialist on your own laptop — run it, fine-tune it, when small beats big |
| [GPUs](docs/gpus/README.md) | 10,000 cooks and a desk called [VRAM](GLOSSARY.md#vram-video-ram) — how chips are made, racks & switches, Rubin vs AMD, [CUDA](GLOSSARY.md#cuda) |
| [RAGs](docs/rags/README.md) | An open-book exam for AI — look it up, then answer with citations |
| [Agents](docs/agents/README.md) | An intern with a laptop — loop, tools, [MCP](GLOSSARY.md#mcp-model-context-protocol), memory, harness, safety, evals |

### 🧭 [Concept guides](docs/README.md)

| # | Guide | What you will be able to do |
|---|-------|------------------------------|
| 01 | [Foundations](docs/01-foundations.md) | Explain tokens, embeddings, transformers, training vs inference |
| 02 | [Models: LLM, SLM, local, cloud](docs/02-models-llm-slm-local-cloud.md) | Choose dense vs Mixture of Experts ([MoE](GLOSSARY.md#moe-mixture-of-experts)), open-weight vs closed, local vs provider vs hybrid |
| 03 | [Hardware](docs/03-hardware.md) | Size a model to Video RAM (VRAM): parameters × bits per weight + KV cache |
| 04 | [Inference & serving](docs/04-inference-and-serving.md) | Pick an engine (llama.cpp, Ollama, [vLLM](GLOSSARY.md#vllm)…), quantization, sampling, structured output |
| 05 | [Training & fine-tuning](docs/05-training-and-fine-tuning.md) | Design Supervised Fine-Tuning ([SFT](GLOSSARY.md#sft-supervised-fine-tuning)) / [LoRA](GLOSSARY.md#lora-low-rank-adaptation) / QLoRA data without contaminating your evals |
| 06 | [RAG, context & memory](docs/06-rag-context-memory.md) | Build retrieval that grounds answers, and memory an agent can trust |
| 07 | [Agents & harnesses](docs/07-agents-and-harnesses.md) | Design the loop, tools, Model Context Protocol (MCP), approvals, deterministic verifiers |
| 08 | [Architecture & design patterns](docs/08-architecture-and-design-patterns.md) | Compose routers, cascades, eval gates, control planes; avoid the anti-patterns |
| 09 | [Evaluation, safety & observability](docs/09-evaluation-safety-observability.md) | Golden sets, regression gates, prompt-injection defense, tracing, cost control |
| 10 | [Providers & ecosystem](docs/10-providers-and-ecosystem.md) | Evaluate any provider on price, latency, data policy, license, and lock-in |

Four guided routes through the guides — **Beginner**, **Local AI Builder**, **Agent Architect**, **Principal / Platform** — live in [docs/README.md](docs/README.md).

### 📚 Reference shelf

- [Comparisons & decisions](docs/comparisons.md) — 12 decision tables with worked choices: RAG vs fine-tuning vs long context, local vs cloud vs hybrid, [GGUF](GLOSSARY.md#gguf) vs [AWQ](GLOSSARY.md#awq-activation-aware-weight-quantization) vs [GPTQ](GLOSSARY.md#gptq), agent vs workflow…
- [Cheat sheets](docs/cheat-sheets.md) — sizing math, quantization ladder, sampling table, context-budget worksheet, harness/eval/provider checklists
- [FAQ](docs/faq.md) — 30 questions, beginner to principal
- [References & reading](docs/references.md) — annotated papers and specs, what to read first
- [Glossary as data](data/README.md) — all 322 terms as JSON/CSV, regenerated and freshness-checked in CI

### 🧪 [Examples](examples/README.md)

Runnable, standard-library-only Python — no installs:

- [`ollama_chat.py`](examples/ollama_chat.py) — chat with a local model via Ollama, prints tokens/second
- [`openai_compatible_chat.py`](examples/openai_compatible_chat.py) — the same call against any OpenAI-compatible endpoint, cloud or local
- [`toy_rag.py`](examples/toy_rag.py) — chunk → retrieve → grounded prompt with citations, in ~100 lines
- [`agent_loop.py`](examples/agent_loop.py) — a toy agent loop with a tool registry, step budget, and trace log
- [`model_size_calculator.py`](examples/model_size_calculator.py) — will it fit? Weights + KV-cache sizing for any quant/context/hardware
- [`eval_gate.py`](examples/eval_gate.py) — regression-gate scorecard runner (pass/fail exit code for CI)
- [`structured_output.py`](examples/structured_output.py) — why small models need schema-constrained tool calls, shown by breaking them
- [`csharp-ollama-chat/`](examples/csharp-ollama-chat/README.md) — C#/.NET + Ollama with zero NuGet dependencies

### 🔬 [Labs](labs/README.md)

Four hands-on, measurement-first labs: [local inference benchmark](labs/01-local-inference-benchmark.md) · [RAG from scratch](labs/02-rag-from-scratch.md) · [agent loop with verifier](labs/03-agent-loop-with-verifier.md) · [QLoRA fine-tune](labs/04-qlora-fine-tune.md).

### 🛠 Templates

[Concept](templates/concept-template.md) · [Glossary term](templates/glossary-term-template.md) · [Example](templates/example-template.md) · [Architecture Decision Record (ADR)](templates/adr-template.md)

## Companion projects

This field guide is the map; these are two territories being built with it:

- **[slm-agent-harness](https://github.com/shiladitya-ai/slm-agent-harness)** — SpindleHarness: a local-first agent harness around a fine-tuned principal-expert SLM. Agents propose, deterministic systems decide.
- **[ai-software-factory](https://github.com/shiladitya-ai/ai-software-factory)** — a vendor-neutral reference architecture for agentic software engineering.

## Contributing

This is a community reference — corrections and additions are the point. A good first contribution is one glossary term, one clearer example, or one correction with a source. See [CONTRIBUTING.md](CONTRIBUTING.md) for the style guide (original definitions, example required, acronyms expanded) and the pull-request checklist. The [roadmap](ROADMAP.md) shows where the field guide is heading.

## Watch

Animated narrated videos in three depths — [3-minute flow, advanced engineer cut, and engineers & integrators cut](docs/videos.md).

## The Library — ever-growing

[Technical blogs](docs/library/technical-blogs.md) · [Research papers & publications](docs/library/research-papers.md) · [Patents](docs/library/patents.md) — popular public sources with synopses, reviewed quarterly. Propose additions with the [library entry template](templates/library-entry.md).

## License

[MIT](LICENSE) — use it, teach from it, build on it. Attribution appreciated via [CITATION.cff](CITATION.cff).

---

*Maintained by [Shiladitya Srivastava](https://github.com/shiladitya-ai) and contributors. Found a term that's missing or wrong? [Open an issue](https://github.com/shiladitya-ai/generative-ai-field-guide/issues) or send a pull request.*
