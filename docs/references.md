# References — Annotated Bibliography

Primary sources worth your time, and what to read first in each. Papers link to arXiv (the canonical preprint archive); specs and tools link to official sites. Concepts these sources underpin are explained in the [Glossary](../GLOSSARY.md) and the numbered guides.

> Reading strategy: abstract + figures first, method second, appendices when implementing. A paper's limitations section is usually the most honest page in it.

## Foundational papers

### Attention Is All You Need (Vaswani et al., 2017)
[arXiv:1706.03762](https://arxiv.org/abs/1706.03762) — The Transformer architecture: self-attention, multi-head attention, positional encoding. **Why it matters:** every modern [LLM](../GLOSSARY.md#llm-large-language-model) (Large Language Model) descends from this design. **Read first:** §3 (Model Architecture) with the diagram; skip training details on first pass. Pairs with [01 Foundations](01-foundations.md).

### Language Models are Few-Shot Learners — GPT-3 (Brown et al., 2020)
[arXiv:2005.14165](https://arxiv.org/abs/2005.14165) — Scale plus in-context learning: prompting as programming. **Why it matters:** explains why prompt engineering and few-shot examples work at all. **Read first:** abstract, §2, and the few-shot results tables.

### Scaling Laws (Kaplan et al., 2020) and Chinchilla (Hoffmann et al., 2022)
[arXiv:2001.08361](https://arxiv.org/abs/2001.08361) · [arXiv:2203.15556](https://arxiv.org/abs/2203.15556) — How quality scales with parameters, data, and compute; Chinchilla corrected the balance toward more data. **Why it matters:** the economics behind model-size choices and [SLM](../GLOSSARY.md#slm-small-language-model) (Small Language Model) data curation. **Read first:** Chinchilla's abstract and conclusions.

### Chain-of-Thought Prompting (Wei et al., 2022)
[arXiv:2201.11903](https://arxiv.org/abs/2201.11903) — Eliciting step-by-step reasoning improves multi-step tasks. **Why it matters:** ancestor of reasoning models and structured deliberation. **Watch out:** reasoning text is not a faithful audit trail. **Read first:** §2 examples.

### Training Language Models to Follow Instructions with Human Feedback — InstructGPT (Ouyang et al., 2022)
[arXiv:2203.02155](https://arxiv.org/abs/2203.02155) — [SFT](../GLOSSARY.md#sft-supervised-fine-tuning) (Supervised [Fine-Tuning](../GLOSSARY.md#fine-tuning)) + [RLHF](../GLOSSARY.md#rlhf-reinforcement-learning-from-human-feedback) (Reinforcement Learning from Human Feedback) pipeline behind instruct models. **Why it matters:** the base-to-instruct transformation every product depends on. **Read first:** Figure 2 (the three-step pipeline). See [05 Training and Fine-Tuning](05-training-and-fine-tuning.md).

### Deep Reinforcement Learning from Human Preferences (Christiano et al., 2017)
[arXiv:1706.03741](https://arxiv.org/abs/1706.03741) — The original preference-learning formulation RLHF builds on. **Read first:** introduction; skim the robotics experiments.

### Direct Preference Optimization — DPO (Rafailov et al., 2023)
[arXiv:2305.18290](https://arxiv.org/abs/2305.18290) — Preference tuning without a separate reward model. **Why it matters:** simpler, stabler alignment stage after SFT. **Read first:** abstract + practical recipe. Compare in [Comparisons §10](comparisons.md).

### LoRA: Low-Rank Adaptation (Hu et al., 2021)
[arXiv:2106.09685](https://arxiv.org/abs/2106.09685) — Train small adapter matrices, freeze the base. **Why it matters:** fine-tuning on modest hardware; swappable task adapters. **Read first:** §4 method; note rank/alpha choices.

### QLoRA (Dettmers et al., 2023)
[arXiv:2305.14314](https://arxiv.org/abs/2305.14314) — [LoRA](../GLOSSARY.md#lora-low-rank-adaptation) on a 4-bit [NF4](../GLOSSARY.md#nf4-normalfloat-4) (Normal Float 4-bit) quantized base. **Why it matters:** fine-tuning multi-billion-parameter models on a single consumer [GPU](../GLOSSARY.md#gpu-graphics-processing-unit) (Graphics Processing Unit). **Read first:** abstract + memory analysis. This is the recipe behind the 8 GB workflow in [05 Training and Fine-Tuning](05-training-and-fine-tuning.md).

### Retrieval-Augmented Generation — RAG (Lewis et al., 2020)
[arXiv:2005.11401](https://arxiv.org/abs/2005.11401) — The original retrieve-then-generate architecture. **Why it matters:** grounding, citations, updatable knowledge. **Read first:** §2 architecture; modern practice adds chunking/reranking/hybrid search ([06 RAG, Context, and Memory](06-rag-context-memory.md)).

### ReAct (Yao et al., 2022)
[arXiv:2210.03629](https://arxiv.org/abs/2210.03629) — Interleaving reasoning and tool actions. **Why it matters:** the conceptual template for agent loops. **Watch out:** production agents need budgets/verifiers the paper does not provide. See [07 Agents and Harnesses](07-agents-and-harnesses.md).

### Toolformer (Schick et al., 2023)
[arXiv:2302.04761](https://arxiv.org/abs/2302.04761) — Models learning tool use from self-generated examples. **Why it matters:** tool calling as a trained behavior, not magic. **Read first:** §2 approach.

### FlashAttention (Dao et al., 2022)
[arXiv:2205.14135](https://arxiv.org/abs/2205.14135) — IO-aware exact attention; memory hierarchy as the bottleneck. **Why it matters:** why inference speed is a memory-bandwidth story. Pairs with [03 Hardware](03-hardware.md).

### Efficient Memory Management for LLM Serving with PagedAttention — vLLM (Kwon et al., 2023)
[arXiv:2309.06180](https://arxiv.org/abs/2309.06180) — Virtual-memory-style KV-cache paging for high-throughput serving. **Why it matters:** continuous-batching economics behind production inference. **Read first:** §3–4. See [04 Inference and Serving](04-inference-and-serving.md).

### Self-Instruct (Wang et al., 2022)
[arXiv:2212.10560](https://arxiv.org/abs/2212.10560) — Bootstrapping instruction data from a model. **Why it matters:** synthetic-data pipelines — and their quality/contamination risks. **Read first:** pipeline figure; then read your teacher model's license before imitating it.

## Specifications and official docs

- **Model Context Protocol ([MCP](../GLOSSARY.md#mcp-model-context-protocol))** — [modelcontextprotocol.io](https://modelcontextprotocol.io) — Open protocol for exposing tools/resources/prompts to models. Read the architecture overview first, then the tools specification; treat third-party servers as untrusted code. See [07 Agents and Harnesses](07-agents-and-harnesses.md).
- **[OpenTelemetry](../GLOSSARY.md#opentelemetry)** — [opentelemetry.io](https://opentelemetry.io) — Vendor-neutral tracing/metrics/logs standard. Read the concepts pages (traces, spans, context propagation) before instrumenting an agent. See [09 Evaluation, Safety, Observability](09-evaluation-safety-observability.md).
- **llama.cpp** — [github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) — Reference local inference engine and [GGUF](../GLOSSARY.md#gguf) format home. Read the README quantization table and server docs; record flags with every benchmark.
- **Ollama** — [ollama.com](https://ollama.com) — Local model runner with a simple [API](../GLOSSARY.md#api-application-programming-interface) (Application Programming Interface). Read the API docs and Modelfile reference (system prompt, parameters, template live there).
- **[vLLM](../GLOSSARY.md#vllm)** — [docs.vllm.ai](https://docs.vllm.ai) — Production serving engine. Read the OpenAI-compatible server docs and the [PagedAttention](../GLOSSARY.md#pagedattention) paper above together.
- **Hugging Face documentation** — [huggingface.co/docs](https://huggingface.co/docs) — Transformers, datasets, model cards, and the hub ecosystem. Read the model-card guide before publishing or trusting a model.

## Books and course categories

- *AI Engineering* (Chip Huyen) — building applications on foundation models: evaluation, [RAG](../GLOSSARY.md#rag-retrieval-augmented-generation), agents, deployment. Closest book to this field guide's scope.
- *Designing Machine Learning Systems* (Chip Huyen) — production ML (Machine Learning) systems thinking that transfers to AI platforms.
- *Build a Large Language Model (from Scratch)* (Sebastian Raschka) — implement tokenization, attention, and training yourself; best intuition-per-page for [01 Foundations](01-foundations.md).
- *Hands-On Machine Learning* (Aurélien Géron) — broad ML practice with runnable code.
- *Deep Learning* (Goodfellow, Bengio, Courville) — the mathematical reference; use as a dictionary, not a novel.
- *Speech and Language Processing* (Jurafsky & Martin) — NLP (Natural Language Processing) foundations, free draft chapters online.
- **Course categories to look for:** university NLP/LLM courses with public lectures and assignments; framework-vendor courses for the stack you actually use; evaluation/observability workshops — then verify every claim against your own golden set.

## How to read a model card and license

Before adopting any model, answer from the card/license itself — not from social posts:

1. **Identity:** exact checkpoint, parameter count (total vs active for [MoE](../GLOSSARY.md#moe-mixture-of-experts) — Mixture of Experts), context length, tokenizer/chat template.
2. **Training data:** sources, cutoff date, known contamination or duplication handling.
3. **Intended use and limits:** tasks evaluated, languages, known failure modes, safety testing.
4. **License:** commercial use? Redistribution? Derivative models/fine-tunes? Distillation from outputs? Attribution or acceptable-use clauses? Apache 2.0 / MIT are permissive; custom "community" licenses carry conditions — read them.
5. **Quantization provenance:** who quantized this artifact, from which checkpoint, with what calibration data.
6. **Reproducibility:** can you pin this exact artifact (hash/revision) so tomorrow's download is the same model?

Example: two identically named 4B checkpoints — one Apache-2.0 instruct, one custom-license base — are different products for a published fine-tune. The license line decides; the benchmark table does not. See [10 Providers and Ecosystem](10-providers-and-ecosystem.md) and the [FAQ](faq.md) on training from teacher outputs.

---

*Missing a primary source? Contributions welcome with the same annotation format: what it is, why it matters, what to read first. See [CONTRIBUTING.md](../CONTRIBUTING.md).*
