# Comparisons — Decision Tables

Side-by-side choices builders actually face, each with **choose when / avoid when / watch out** and a worked decision. Terms are defined in the [Glossary](../GLOSSARY.md); deeper treatment lives in the numbered guides — start with [02 Models](02-models-llm-slm-local-cloud.md) and [08 Architecture](08-architecture-and-design-patterns.md).

> How to read these tables: there is no universal winner. Every row is a trade among quality, latency, cost, privacy, and operational effort. If a vendor table has no "avoid when" column, it is marketing, not engineering.

## 1. LLM (Large Language Model) vs SLM (Small Language Model)

| Dimension | [LLM](../GLOSSARY.md#llm-large-language-model) (frontier-class, tens–hundreds of billions of parameters, usually cloud) | [SLM](../GLOSSARY.md#slm-small-language-model) (roughly 1–14B parameters, often local) |
|---|---|---|
| Choose when | Open-ended reasoning, broad knowledge, hard code/architecture, low volume | Narrow repeated task, high volume, privacy/offline, tight latency or cost budget |
| Avoid when | Every keystroke needs a response; data cannot leave the machine; cost per call dominates | Task needs broad world knowledge or multi-step reasoning you cannot verify |
| Watch out | Per-token cost scales with context; provider behavior changes under you | Quality cliff is task-shaped: great at one station, silently weak at the next |
| Example | Design review of a distributed system | Classifying 10,000 log lines into 6 categories |

**Worked decision:** A code-repair station runs hundreds of attempts a day against a deterministic build verifier. An SLM proposes patches locally at near-zero marginal cost; only failures escalate to a cloud LLM. The verifier, not the model size, is what makes the small model safe to use. See [07 Agents and Harnesses](07-agents-and-harnesses.md).

## 2. Local vs cloud vs hybrid

| Dimension | Local (your hardware) | Cloud / provider | Hybrid (router) |
|---|---|---|---|
| Choose when | Privacy, offline, predictable cost, learning, high-volume narrow tasks | Frontier quality, spiky load, no [GPU](../GLOSSARY.md#gpu-graphics-processing-unit) (Graphics Processing Unit), fast start | Mixed task difficulty; privacy tiers; cost optimization |
| Avoid when | Model does not fit memory; you need elastic scale | Regulated/private data with no suitable agreement; offline requirement | Team cannot operate routing, evals, and two failure modes yet |
| Watch out | You own drivers, quantization, updates, and the electricity bill | Data policy, rate limits, silent model updates, egress of prompts | Router mistakes are silent quality bugs; measure escalation rate |
| Example | Fine-tuned 4B model repairing builds on a laptop | One-off architecture critique | Local first, cloud on verifier failure or low confidence |

**Worked decision:** Support-ticket triage contains customer data, so a local SLM labels and redacts; a cloud model only sees redacted summaries for hard cases. Privacy boundary first, quality second, cost third — in that order, written down as an Architecture Decision Record (ADR).

## 3. Dense vs MoE (Mixture of Experts)

| Dimension | Dense (every parameter active per token) | [MoE](../GLOSSARY.md#moe-mixture-of-experts) (router activates a subset of experts per token) |
|---|---|---|
| Choose when | Predictable memory/latency; small models; simple serving | Large total capacity with lower compute per token; server [GPUs](../GLOSSARY.md#gpu-graphics-processing-unit) with room for all experts |
| Avoid when | You need maximum quality per [FLOP](../GLOSSARY.md#compute-flop) (floating-point operation) at large scale | Memory is the constraint — all experts must still be stored/loaded |
| Watch out | Quality per parameter is the ceiling | "13B active" marketing hides 47B-class memory footprint; routing can imbalance |
| Example | 4B dense model in ~2.5 GB at Q4 | 47B-total / ~13B-active model needing ~26 GB at Q4 |

**Worked decision:** On an 8 GB laptop GPU, a dense 8B at Q4_K_M fits with KV-cache room; a sparse model with fewer *active* parameters but 30B total does not. For local sizing, total parameters decide fit; active parameters decide speed. See [03 Hardware](03-hardware.md).

## 4. Base vs instruct vs reasoning models

| Dimension | Base (pretrained completion) | Instruct (fine-tuned to follow instructions/chat) | Reasoning (trained to deliberate before answering) |
|---|---|---|---|
| Choose when | Fine-tuning starting point; completion-style tasks; research | Almost all product use: chat, tools, structured output | Hard math/logic/planning where latency budget allows minutes |
| Avoid when | Direct user-facing chat — it continues text instead of answering | Tasks needing long internal search you cannot prompt into existence | High-volume simple tasks; strict latency; tool loops with tight budgets |
| Watch out | Needs the right chat template/prompt format to behave at all | Instruction tuning can reduce raw completion diversity | Thinking tokens cost money/time and can leak into output if uncapped |
| Example | Pretrain checkpoint before [SFT](../GLOSSARY.md#sft-supervised-fine-tuning) (Supervised [Fine-Tuning](../GLOSSARY.md#fine-tuning)) | Default choice for an agent station | One deep design critique, not 500 classifications |

**Worked decision:** A repair station needs schema-valid JSON (JavaScript Object Notation) in ~2 seconds. An instruct SLM with thinking disabled and constrained decoding beats a reasoning model that deliberates for 30 seconds and then emits prose. Match deliberation to the station's latency budget. See [04 Inference and Serving](04-inference-and-serving.md).

## 5. RAG vs fine-tuning vs long context vs prompt engineering

The most-asked architecture question. Short version: **prompt first, retrieve for knowledge, fine-tune for behavior, long context for convenience — and measure each step.**

| Dimension | Prompt engineering | [RAG](../GLOSSARY.md#rag-retrieval-augmented-generation) (Retrieval-Augmented Generation) | Fine-tuning | Long context |
|---|---|---|---|---|
| Changes | Instructions/examples in context | Knowledge available at answer time | Model weights/behavior | How much fits in one call |
| Choose when | Always — first iteration | Private/changing facts; citations required | Stable format/style/skill; repeated narrow task | One big document; prototyping; low volume |
| Avoid when | Facts are missing from the model | Corpus is tiny/static (just paste it) or retrieval quality is unmeasured | Facts change weekly; you cannot build a clean dataset | Cost/latency per call matters; needle-in-haystack accuracy unproven |
| Watch out | Prompt bloat; brittle to model updates | Chunking/retrieval failures look like model failures | Contamination, catastrophic forgetting, license of training data | You pay for every token, every call; attention dilutes |
| Example | "Answer with citations [1][2]" | Company runbooks with sources | Repair model that always emits patch JSON | Whole contract in one prompt |

**Worked decision:** "Answer questions over our runbooks" → RAG, because runbooks change and answers need citations. "Always output our patch schema" → fine-tune or constrained decoding, because that is behavior, not knowledge. Doing both is normal; confusing them is the expensive mistake. See [06 RAG, Context, and Memory](06-rag-context-memory.md) and [05 Training and Fine-Tuning](05-training-and-fine-tuning.md).

## 6. GGUF vs AWQ vs GPTQ vs SafeTensors

| Dimension | [GGUF](../GLOSSARY.md#gguf) | [AWQ](../GLOSSARY.md#awq-activation-aware-weight-quantization) (Activation-Aware Weight Quantization) | [GPTQ](../GLOSSARY.md#gptq) (Generalized Post-Training Quantization) | [SafeTensors](../GLOSSARY.md#safetensors) |
|---|---|---|---|---|
| What it is | Self-contained quantized format for llama.cpp ecosystem | 4-bit GPU quantization preserving salient weights | 4-bit GPU quantization with calibration/error correction | Safe weight-storage format (not itself quantization) |
| Choose when | Local [CPU](../GLOSSARY.md#cpu-central-processing-unit)/GPU/Apple Silicon; widest hardware support | High-throughput NVIDIA serving ([vLLM](../GLOSSARY.md#vllm)/TGI) | NVIDIA serving where GPTQ kernels are supported | Distributing full-precision or AWQ/GPTQ weights safely |
| Avoid when | You need maximum multi-user GPU throughput | CPU or non-NVIDIA targets | CPU/non-NVIDIA; tooling you use lacks kernels | You expected compression — [FP16](../GLOSSARY.md#fp16-16-bit-floating-point) (16-bit float) weights stay FP16-sized |
| Watch out | Quant level naming (Q4_K_M etc.) is ecosystem-specific | Calibration data influences quality | Group size/calibration affect quality | Loading untrusted pickle weights instead is a security risk |
| Example | `model-Q4_K_M.gguf` in Ollama/llama.cpp | AWQ checkpoint in vLLM | GPTQ checkpoint in ExLlama/vLLM | `model.safetensors` from a model hub |

**Worked decision:** Laptop with 8 GB [VRAM](../GLOSSARY.md#vram-video-ram) (Video RAM): GGUF Q4_K_M, because it runs everywhere and offloads gracefully. Shared server GPU with 50 concurrent users: AWQ/GPTQ in a throughput engine. Same model, different format, decided by serving shape. See [04 Inference and Serving](04-inference-and-serving.md).

## 7. Inference engines: Ollama vs llama.cpp vs vLLM vs LM Studio vs TGI vs MLX

| Engine | Choose when | Avoid when | Watch out |
|---|---|---|---|
| Ollama | Fastest local start; simple [API](../GLOSSARY.md#api-application-programming-interface) (Application Programming Interface); model management built in | Fine-grained control; max throughput serving | Defaults (context, template) can hide what the model actually received |
| llama.cpp | Maximum control/portability; embedding in your own app; CPU+GPU hybrid | You want a managed registry/UI out of the box | Flags matter: context size, GPU layers, batch — record them with results |
| vLLM | Production GPU serving, many concurrent users, [PagedAttention](../GLOSSARY.md#pagedattention)/continuous batching | Single-user laptop use; CPU-only | GPU memory preallocation surprises; version/hardware matrix |
| LM Studio | Desktop GUI (Graphical User Interface), model browsing, quick comparison | Headless automation/production serving | GUI settings are easy to forget when reporting benchmarks |
| [TGI](../GLOSSARY.md#tgi-text-generation-inference) (Text Generation Inference) | Hugging Face-ecosystem production serving | Local experimentation | Operational weight for a single user |
| [MLX](../GLOSSARY.md#mlx) | Apple Silicon native performance, unified memory | Non-Apple hardware | Ecosystem smaller than [CUDA](../GLOSSARY.md#cuda) (Compute Unified Device Architecture) |

**Worked decision:** Prototype in Ollama, benchmark honestly in llama.cpp with recorded flags, serve a team with vLLM. The engine is part of the measurement — a tok/s number without engine, quant, context, and hardware is not a result. See [Cheat Sheets](cheat-sheets.md).

## 8. Vector database options (categories, not rankings)

| Category | Examples of the shape | Choose when | Avoid when | Watch out |
|---|---|---|---|---|
| Library / embedded | FAISS-style index in-process | Prototype, small corpus, single app | Multi-service shared index | You own persistence, updates, filtering |
| Local-first database | Chroma/Qdrant-style local service | Dev + small production, metadata filters | Huge scale/high availability needs | Backup/upgrade path |
| Managed cloud vector service | Hosted index [APIs](../GLOSSARY.md#api-application-programming-interface) | Team wants zero operations | Data-residency constraints | Per-query cost, lock-in of index format |
| Existing database + vector extension | PostgreSQL + pgvector-style | You already run it; joins with relational data | Extreme vector scale/latency needs | Index tuning shares resources with OLTP (Online Transaction Processing) |
| Search engine with vectors | Hybrid keyword+vector engines | Hybrid search is a requirement | Pure semantic search only | Operational weight |

**Worked decision:** 20,000 runbook chunks with department filters: your existing PostgreSQL with a vector extension beats a new managed service — one backup story, joins for permissions. Revisit when recall/latency measurements say so, not before. See [06 RAG, Context, and Memory](06-rag-context-memory.md).

## 9. Agent vs workflow vs chatbot

| Dimension | Chatbot (single-turn Q&A) | Workflow (fixed steps, model inside steps) | Agent (model chooses next action in a loop) |
|---|---|---|---|
| Choose when | Answers, drafting, explanation | Process is known; reliability/audit matter | Path depends on intermediate results; tools needed |
| Avoid when | Actions in the world are required | Steps genuinely cannot be enumerated | A fixed pipeline would do — agents add variance and cost |
| Watch out | No grounding/action; hallucination presented fluently | Rigidity when reality deviates | Loops, tool misuse, prompt injection, unbounded cost without budgets |
| Example | "Explain [KV](../GLOSSARY.md#kv-cache-key-value-cache) cache" | Extract → validate → summarize → file | Investigate failing build, choose files/tools, patch, verify |

**Worked decision:** Invoice processing with known steps is a workflow with model-powered extraction — deterministic routing, human approval over a threshold. Debugging an unknown build break is an agent inside a harness with step/token budgets and a build verifier. Autonomy is earned per station, not granted globally. See [07 Agents and Harnesses](07-agents-and-harnesses.md).

## 10. LoRA vs QLoRA vs full fine-tune vs DPO

| Dimension | [LoRA](../GLOSSARY.md#lora-low-rank-adaptation) (Low-Rank Adaptation) | [QLoRA](../GLOSSARY.md#qlora-quantized-low-rank-adaptation) (Quantized LoRA) | Full fine-tuning | [DPO](../GLOSSARY.md#dpo-direct-preference-optimization) (Direct Preference Optimization) |
|---|---|---|---|---|
| Trains | Small adapter matrices; base frozen | Adapters on a 4-bit quantized base | All weights | Preference between chosen/rejected outputs |
| Choose when | Task adaptation on modest GPU; swappable adapters | Consumer GPU (e.g. 8 GB) adaptation | Large data/compute; deep behavior change | You have preference pairs and SFT already works |
| Avoid when | Base model lacks the capability entirely | Maximum final quality is critical and compute is plentiful | Small dataset — overfitting/forgetting risk | No SFT baseline yet; pairs are noisy |
| Watch out | Rank/alpha and target modules matter | Quantization + training interaction; export path to GGUF | Checkpoint size, catastrophic forgetting | Reward hacking in disguise; pair quality is everything |
| Example | Adapter per customer style | 4B model QLoRA on a laptop GPU | Continued pretraining on a domain corpus | Prefer concise patch explanations over verbose ones |

**Worked decision:** 2,000 curated repair examples, 8 GB GPU, 3 epochs: QLoRA, then merge adapter, export Q4_K_M GGUF, and gate on held-out golden tasks. Full fine-tuning would not fit; DPO comes later, once SFT output exists to prefer against. See [05 Training and Fine-Tuning](05-training-and-fine-tuning.md).

## 11. Embedding model vs reranker

| Dimension | Embedding model (bi-encoder) | Reranker (cross-encoder) |
|---|---|---|
| Job | Turn text into vectors; fast approximate retrieval over millions | Score query+document together; precise ordering of top candidates |
| Choose when | First-stage recall: get top 50–200 candidates cheaply | Precision at top 5 matters for grounding/citations |
| Avoid when | Final ranking quality is the bottleneck | Corpus-scale search — too slow per pair |
| Watch out | Query/document embedding mismatch; dimension ≠ quality | Latency adds up; domain mismatch hurts |
| Example | Embed all runbook chunks once | Rerank top 50 → feed top 5 to the model |

**Worked decision:** Retrieval returns the right runbook at rank 12, so answers miss it. Adding a reranker over the top 50 fixes ordering without re-embedding the corpus. Measure recall@k before and after; if recall itself is low, fix chunking/embeddings first.

## 12. MCP vs function/tool calling vs A2A

| Dimension | Function/tool calling | [MCP](../GLOSSARY.md#mcp-model-context-protocol) (Model Context Protocol) | [A2A](../GLOSSARY.md#a2a-agent-to-agent-protocol) (Agent-to-Agent protocol) |
|---|---|---|---|
| What it standardizes | How a model emits a structured tool request | How apps expose tools/resources/prompts to models via servers | How agents delegate tasks to other agents |
| Choose when | One app, its own tools, one provider API | Reusable tools across clients/models; marketplace of servers | Multi-agent systems across teams/vendors |
| Avoid when | You need tool portability across hosts | Single hard-coded tool — protocol overhead without payoff | One agent with tools suffices |
| Watch out | Schema quality decides success; small models need constrained decoding | Server trust: a tool server is code execution — sandbox and allowlist | Identity, authorization, and audit across agent boundaries |
| Example | `get_weather(city)` JSON schema | Filesystem/GitHub MCP server reused by many clients | Planner agent delegates research to a specialist agent |

**Worked decision:** Your harness needs file, git, and build tools today and third-party tools tomorrow: implement tool calling inside the loop, expose/consume tools over MCP for portability, and defer A2A until a second autonomous agent with its own owner exists. See [07 Agents and Harnesses](07-agents-and-harnesses.md) and [References](references.md).

---

*Disagree with a row? That is a contribution: open a pull request with your measurement. See [CONTRIBUTING.md](../CONTRIBUTING.md).*
