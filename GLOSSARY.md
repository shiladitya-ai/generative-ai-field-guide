# Generative AI Field Guide — Glossary

**322 terms as quick-view cards.** An original, community-maintained glossary of AI terms covering foundations, models, hardware, inference, training, retrieval, agents, architecture, evaluation, and the provider ecosystem. Definitions are written in our own words for this project; they are not copied from any other glossary or vendor documentation. Terms evolve quickly — if a definition is unclear, incomplete, or out of date, please improve it.

> **How to contribute a term:** See [CONTRIBUTING.md](CONTRIBUTING.md) for the full contribution guide, review process, and licensing. In short: keep definitions original, plain, and vendor-neutral where possible; place the term alphabetically under its letter heading; use the template below; add one concrete example; and cross-reference related terms.

**Entry template** — every term is a quick-view card:

```markdown
### Term (Full Form if acronym)

`category-tag`

> One to three sentences defining the term in plain language.

**Example:** One concrete, runnable or realistic example.

**See also:** [Related Term](#related-term)
```

**Quick navigation:** [A](#a) · [B](#b) · [C](#c) · [D](#d) · [E](#e) · [F](#f) · [G](#g) · [H](#h) · [I](#i) · [J](#j) · [K](#k) · [L](#l) · [M](#m) · [N](#n) · [O](#o) · [P](#p) · [Q](#q) · [R](#r) · [S](#s) · [T](#t) · [U](#u) · [V](#v) · [W](#w) · [Z](#z)

## Category index

| Category | Tag | What it covers |
|---|---|---|
| Foundations | `foundations` | Tokens, transformers, attention, probability, and core learning concepts |
| Models | `models` | LLM/SLM families, sizes, modalities, openness, and model types |
| Hardware | `hardware` | GPUs, NPUs, memory, interconnects, and compute platforms |
| Inference & Serving | `inference` | Running models: quantization formats in use, caching, batching, latency, engines |
| Training & Fine-Tuning | `training` | Datasets, SFT, LoRA/QLoRA, RLHF/DPO, distillation, and optimization |
| RAG / Context / Memory | `rag-context-memory` | Retrieval, embeddings, context engineering, and agent memory |
| Agents & Harnesses | `agents` | Agent loops, tools, MCP/A2A, planning, autonomy, and software factories |
| Architecture & Design | `architecture` | System design patterns: routers, gateways, pipelines, deployment strategies |
| Evaluation / Safety / Observability | `evaluation-safety` | Evals, benchmarks, guardrails, injection, tracing, and responsible AI |
| Providers / Formats / Ecosystem | `providers-formats` | APIs, providers, file formats, licensing, and ecosystem conventions |

---

## A

### A2A (Agent-to-Agent Protocol)

`agents`

> A protocol family for agents built by different teams or vendors to discover each other's capabilities and exchange tasks and messages.

**Example:** A planning agent delegates a code-review task to a specialist review agent over A2A instead of calling it as a local function.

**See also:** [MCP](#mcp-model-context-protocol), [Multi-Agent System](#multi-agent-system)

---

### Activation

`foundations`

> The numeric output a neuron or layer produces after applying a non-linear function, which lets a network represent more than simple linear relationships.

**Example:** In a transformer block, the feed-forward network applies an activation such as SiLU between its two linear layers.

**See also:** [FFN](#ffn-feed-forward-network)

---

### Active Parameters

`models`

> Parameters actually used per token in a Mixture of Experts model, versus total parameters stored. Compute follows active; memory follows total.

**Example:** A 235B MoE with 22B active runs at 22B speed but needs 235B of memory.

**See also:** [MoE (Mixture of Experts)](#moe-mixture-of-experts), [Parameter](#parameter)

---

### Adapter

`training`

> A small set of extra trainable weights added to a frozen base model so it learns a new skill without retraining everything.

**Example:** A LoRA adapter trained on C# build-break repairs is loaded on top of Qwen3-4B at inference time.

**See also:** [LoRA](#lora-low-rank-adaptation)

---

### Agent

`agents`

> Software that uses a model to decide a sequence of actions — reading context, calling tools, checking results — in pursuit of a goal, rather than answering in a single turn.

**Example:** A repair agent reads a failing `dotnet build` log, edits the file, rebuilds, and retries until the build passes or its budget runs out.

**See also:** [Agent Loop](#agent-loop), [Agent Harness](#agent-harness)

---

### Agent Harness

`agents`

> The deterministic software around a model that supplies tools, state, budgets, permissions, verification, and tracing, so the model's proposals become safe, repeatable actions.

**Example:** SpindleHarness wraps a local SLM with a build verifier, approval gates, and JSONL traces; the model proposes patches, the harness decides.

**See also:** [Software Factory](#software-factory), [Deterministic Verifier](#deterministic-verifier)

---

### Agentic RAG

`rag-context-memory`

> Retrieval as a tool an agent calls iteratively: search, read, decide what is missing, search again, then answer.

**Example:** The agent searches policy docs, notices a missing region, and queries again before answering.

**See also:** [RAG (Retrieval-Augmented Generation)](#rag-retrieval-augmented-generation), [Agent Loop](#agent-loop)

---

### Agent Loop

`agents`

> The repeating cycle of observe → think → act → observe that an agent runs until it finishes, fails, or hits a stop condition.

**Example:** Each loop iteration, the agent sees the latest compiler errors, emits one tool call, and the harness feeds the tool result back as the next observation.

**See also:** [ReAct](#react-reasoning-and-acting)

---

### Agent Skills

`agents`

> Packaged, reusable units of agent know-how — instructions, scripts, templates, and references in a folder — that an agent loads on demand when a task matches. Skills keep deep procedural knowledge out of the always-on system prompt while making it one lookup away.

**Example:** A "local SLM harness" skill carries the phase-gate checklist and diagram conventions, loaded only when the user starts harness work.

**See also:** [Procedural Memory](#procedural-memory), [Context Engineering](#context-engineering), [AGENTS.md](#agentsmd)

---

### AGENTS.md

`agents`

> A plain-Markdown file in a repository root that tells coding agents how to work there: build and test commands, conventions, boundaries, and lessons learned. It is the vendor-neutral counterpart to tool-specific instruction files, read by many agent harnesses.

**Example:** A repo's AGENTS.md notes that workflow files cannot be pushed by the GitHub App, so future agents route around it automatically.

**See also:** [Agent Harness](#agent-harness), [Agent Skills](#agent-skills), [System Prompt](#system-prompt)

---

### AGI (Artificial General Intelligence)

`foundations`

> A hypothetical system that can learn and perform essentially any intellectual task a human can, across domains, without task-specific retraining.

**Example:** Today's narrow-but-broad LLMs are not AGI; they still fail unpredictably on novel multi-step work outside their training distribution.

---

### Alignment

`evaluation-safety`

> The work of making a model's behaviour match human intent, values, and instructions, including refusing harmful requests and being honest about uncertainty.

**Example:** RLHF and DPO are alignment techniques; a system prompt alone is a weaker, easily overridden form.

**See also:** [RLHF](#rlhf-reinforcement-learning-from-human-feedback)

---

### ANN (Approximate Nearest Neighbor)

`rag-context-memory`

> Fast search that finds almost-the-closest vectors by exploring graph or cluster shortcuts instead of comparing every vector.

**Example:** HNSW returns the top chunks from millions in milliseconds with tiny recall loss.

**See also:** [HNSW (Hierarchical Navigable Small World)](#hnsw-hierarchical-navigable-small-world), [Vector Database](#vector-database)

---

### API (Application Programming Interface)

`providers-formats`

> The contract one program uses to call another: endpoints, inputs, outputs, errors. Most model access is an API call with tokens in and tokens out.

**Example:** Your app sends messages to a chat API and streams tokens back.

**See also:** [OpenAI-Compatible API](#openai-compatible-api), [Provider](#provider), [Rate Limit](#rate-limit)

---

### Approval Gate

`agents`

> A checkpoint where a human (or a policy) must approve an agent's proposed action before it executes, typically for writes, deletes, spending, or publishing.

**Example:** The harness shows a diff and waits for approval before applying a patch outside the sandbox.

**See also:** [Human-in-the-Loop](#human-in-the-loop), [Sandbox](#sandbox)

---

### Attention

`foundations`

> The mechanism by which each token weighs how much every other token in the context matters to its own representation, computed from query, key, and value vectors.

**Example:** In "the build failed because it timed out", attention lets "it" draw meaning from "build".

**See also:** [Transformer](#transformer), [KV Cache](#kv-cache-key-value-cache)

---

### Attention Head

`foundations`

> One attention pattern inside a layer, with its own Q/K/V projections. Many heads run in parallel, each tracking a different relationship.

**Example:** One head tracks pronoun references while another tracks syntax.

**See also:** [Attention](#attention), [Transformer](#transformer)

---

### Audio Tokenizer

`models`

> A neural codec that compresses a sound waveform into discrete tokens a transformer can read and generate, roughly 50 tokens per second of speech.

**Example:** Voice models listen and speak in audio tokens, not raw samples.

**See also:** [Speech Recognition (ASR)](#speech-recognition-asr), [Text-to-Speech (TTS)](#text-to-speech-tts), [Token](#token)

---

### Autonomy Ladder

`agents`

> A staged scale of how much an agent may do unsupervised, from suggesting, to drafting, to acting with approval, to acting alone within audited limits.

**Example:** A station earns draft-PR-only autonomy first, and full merge rights only after holding its eval gate for many consecutive runs.

**See also:** [Approval Gate](#approval-gate)

---

### Autoregressive Model

`models`

> A model that generates a sequence one token at a time, feeding each token it produced back in as part of the input for the next step. Almost all chat LLMs work this way, which is why output speed is measured token by token and why early mistakes can steer everything after them.

**Example:** A local 4B SLM writing a C# method token by token, each new token conditioned on the prompt plus the code already emitted.

**See also:** [Transformer](#transformer), [Prefill and Decode](#prefill-and-decode)

---

### AWQ (Activation-aware Weight Quantization)

`inference`

> A post-training quantization method that protects the small fraction of weights most important to activations, keeping accuracy high at 4-bit.

**Example:** An AWQ build of a 7B model runs in vLLM on a datacenter GPU at roughly a quarter of its FP16 memory.

**See also:** [Quantization](#quantization), [GPTQ](#gptq)

## B

### Backpressure

`architecture`

> A flow-control signal from a downstream component that it is saturated, causing upstream producers to slow down, queue, or shed load instead of overwhelming it. In agent systems it protects model endpoints, tool servers, and human reviewers from unbounded queues.

**Example:** When the local SLM's request queue fills, the harness applies backpressure and pauses new stations rather than timing out mid-repair.

**See also:** [Rate Limit](#rate-limit), [Throughput](#throughput), [Batching](#batching)

---

### Backpropagation

`foundations`

> The algorithm that computes how much each weight in a neural network contributed to the training error, by applying the chain rule of calculus backwards from the loss through every layer. Those gradients tell the optimizer which direction to nudge each weight.

**Example:** During QLoRA fine-tuning, backpropagation runs through the frozen quantized base model to compute gradients only for the small trainable adapter matrices.

**See also:** [Loss](#loss), [Fine-Tuning](#fine-tuning)

---

### Base Model

`models`

> A model trained to predict the next token on large text corpora, before instruction tuning teaches it to follow requests or hold a conversation.

**Example:** Qwen3-4B-Base completes text; the Instruct variant is the one you chat with.

**See also:** [Instruct Model](#instruct-model)

---

### Batch API

`providers-formats`

> A provider API for submitting many requests as an asynchronous job, usually at a discount, with results returned hours later rather than interactively.

**Example:** Labelling 50,000 support tickets overnight through a batch endpoint instead of 50,000 live calls.

**See also:** [Provider](#provider)

---

### Batching

`inference`

> Processing several requests (or sequences) together in one forward pass so the GPU stays busy and total throughput rises.

**Example:** Eight chat requests decoded together cost far less than eight sequential runs.

**See also:** [Continuous Batching](#continuous-batching)

---

### Beam Search

`inference`

> A decoding strategy that keeps the few most probable partial sequences alive at each step instead of committing to one token at a time.

**Example:** Beam search suits translation, but open-ended chat usually uses sampling instead.

**See also:** [Sampling](#sampling), [Greedy Decoding](#greedy-decoding)

---

### Benchmark

`evaluation-safety`

> A standardized set of tasks with known answers used to compare models or systems, useful only when it resembles your real workload and is not in the training data.

**Example:** Scoring a fine-tuned SLM on 50 held-out C# build-break tasks is a small, honest benchmark.

**See also:** [Golden Dataset](#golden-dataset), [Dataset Contamination](#dataset-contamination)

---

### BF16 (Brain Floating Point 16)

`foundations`

> A 16-bit number format with FP32's exponent range but less precision, widely used for training because it rarely overflows.

**Example:** Most modern LLM training runs in BF16 with FP32 master weights.

**See also:** [Mixed Precision](#mixed-precision)

---

### Binning

`hardware`

> Sorting tested dies by speed, leakage, and working units, then selling each bin as a different product tier.

**Example:** A die with a few defective SMs becomes a cheaper GPU model with those units disabled.

**See also:** [Yield](#yield), [Die](#die)

---

### Bits Per Weight (bpw)

`inference`

> The average number of bits used to store each model weight after quantization; lower means smaller and faster, usually at some quality cost.

**Example:** A Q4_K_M GGUF sits near 4.8 bpw once scales and metadata are counted.

**See also:** [Quantization](#quantization), [GGUF](#gguf)

---

### Blast Radius

`agents`

> How much damage one wrong agent action can do. Safety design shrinks it with sandboxes, scopes, and approvals before raising autonomy.

**Example:** A read-only research agent has a tiny blast radius; one with prod deploy keys does not.

**See also:** [Sandbox](#sandbox), [Approval Gate](#approval-gate), [Least Privilege](#least-privilege)

---

### BM25 (Best Matching 25)

`rag-context-memory`

> Classic keyword ranking scoring exact term matches weighted by rarity. Strong on names, codes, and IDs where embeddings blur.

**Example:** Searching error code E-4021: BM25 finds the exact page dense search misses.

**See also:** [Hybrid Search](#hybrid-search), [Reranking](#reranking)

---

### Browser Agent

`agents`

> An agent whose tools operate a web browser: navigating pages, reading the rendered content, clicking, and filling forms. It inherits the web's risks — untrusted page content, prompt injection, and irreversible actions like purchases — so harnesses usually fence it with domain allowlists and approval gates.

**Example:** An agent that opens a vendor's pricing page, extracts the table, and stops for human approval before submitting any form.

**See also:** [Computer Use Agent](#computer-use-agent), [Approval Gate](#approval-gate)

---

### Byte-Pair Encoding (BPE)

`foundations`

> A tokenization algorithm that starts from individual bytes or characters and repeatedly merges the most frequent adjacent pair into a new token, building a vocabulary of common subwords. It balances vocabulary size against sequence length and can represent any text, including rare words as pieces.

**Example:** The word "quantization" might split into three BPE tokens, while a common word like "the" is a single token in the same vocabulary.

**See also:** [Tokenizer](#tokenizer), [Token](#token)

## C

### Calibration

`inference`

> Running representative data through a model to measure activation ranges so quantization scales can be chosen accurately.

**Example:** GPTQ and AWQ calibrate on a few hundred sample prompts before quantizing.

**See also:** [Imatrix](#imatrix-importance-matrix)

---

### Canary Deployment

`architecture`

> Releasing a change to a small slice of traffic first, watching metrics, then expanding or rolling back.

**Example:** A new prompt version serves 5% of requests while error rate and cost are compared against the old one.

**See also:** [Shadow Deployment](#shadow-deployment)

---

### Catastrophic Forgetting

`training`

> The tendency of a fine-tuned model to lose abilities it previously had, because training on a narrow dataset overwrites weights that supported broader skills. It is measured by re-running old eval suites after training, not assumed away.

**Example:** An SLM fine-tuned only on build-break repairs gets better at repairs but starts failing general code-review questions it used to pass.

**See also:** [Fine-Tuning](#fine-tuning), [Regression Gate](#regression-gate)

---

### CFG (Classifier-Free Guidance)

`inference`

> The dial in diffusion generation controlling how strictly the image follows the text prompt. Higher means more literal, sometimes less natural.

**Example:** CFG 7 is a common sweet spot; CFG 20 can look burnt.

**See also:** [Diffusion Model](#diffusion-model), [Sampling](#sampling)

---

### Chat Template

`providers-formats`

> The exact text scaffolding (role markers, special tokens) a model was trained to expect around system, user, and assistant messages.

**Example:** Using the wrong template with an Ollama model produces rambling output even though the weights are fine.

**See also:** [System Prompt](#system-prompt), [Stop Token](#stop-token)

---

### Checkpoint

`training`

> A saved snapshot of model weights (and often optimizer state) at a point in training, used to resume, evaluate, or roll back.

**Example:** Keeping the checkpoint with the best held-out loss rather than the final one.

**See also:** [Epoch](#epoch)

---

### Chiplet

`hardware`

> A small specialized die designed to be combined with other chiplets in one package instead of building one giant die.

**Example:** AMD server CPUs and GPUs mix compute, cache, and I/O chiplets on one package.

**See also:** [Die](#die), [CoWoS (Chip-on-Wafer-on-Substrate)](#cowos-chip-on-wafer-on-substrate)

---

### Chunked Prefill

`inference`

> A serving technique that splits a long prompt's prefill computation into smaller pieces interleaved with decode steps for other requests, so one huge prompt does not stall everyone else's token stream. It trades a little total throughput for much smoother latency under mixed load.

**Example:** A shared vLLM server keeps chat responses streaming while a 60K-token document prompt is prefilled in slices between decode steps.

**See also:** [Prefill and Decode](#prefill-and-decode), [Continuous Batching](#continuous-batching)

---

### Chunking

`rag-context-memory`

> Splitting documents into smaller passages before embedding, so retrieval returns focused, citable pieces instead of whole files.

**Example:** Splitting a design doc by heading into ~500-token chunks with slight overlap.

**See also:** [RAG](#rag-retrieval-augmented-generation)

---

### Circuit Breaker

`architecture`

> A resilience pattern that stops calling a failing dependency after a threshold of errors, fails fast for a cooldown period, then cautiously probes whether it has recovered. In AI systems it protects budgets and latency when a provider or tool starts erroring or timing out.

**Example:** After five consecutive timeouts from a cloud model endpoint, the harness router trips the breaker and sends traffic to the local SLM for two minutes.

**See also:** [Gateway](#gateway), [Model Router](#model-router)

---

### Closed Model

`models`

> A model available only through a provider's API, with weights, training data, and internals undisclosed.

**Example:** Frontier hosted models are closed; you rent tokens, you cannot inspect or self-host them.

**See also:** [Open-Weight Model](#open-weight-model)

---

### Cold Start

`inference`

> The extra latency of the first request after a model or service has been idle, while weights load into memory, caches warm, and runtimes initialize. It dominates perceived latency for occasionally used local models and scale-to-zero cloud endpoints.

**Example:** The first Ollama call after boot takes 20 seconds to load a 4B model into VRAM; subsequent calls answer in two.

**See also:** [TTFT (Time to First Token)](#ttft-time-to-first-token), [Latency](#latency), [KV Cache (Key-Value Cache)](#kv-cache-key-value-cache)

---

### Compute (FLOP)

`foundations`

> A floating-point operation; total FLOPs measure how much arithmetic training or inference performs, roughly 6 × parameters × tokens for training.

**Example:** Training a 4B model on 1 trillion tokens is on the order of 2.4×10²² FLOPs.

**See also:** [Scaling Laws](#scaling-laws)

---

### Computer Use Agent

`agents`

> An agent that operates a graphical desktop — screenshots in, mouse and keyboard actions out — to use software that has no API. It is powerful but brittle and high-risk, so it belongs in a sandbox with narrow permissions and human approval for consequential clicks.

**Example:** An agent driving a legacy Windows settings dialog that exposes no automation interface, inside a disposable virtual machine.

**See also:** [Browser Agent](#browser-agent), [Sandbox](#sandbox)

---

### Confused Deputy

`evaluation-safety`

> An agent with legitimate permissions tricked by untrusted content into using them for an attacker.

**Example:** A poisoned document tells the support agent to email the customer database.

**See also:** [Prompt Injection](#prompt-injection), [Least Privilege](#least-privilege)

---

### Constitutional AI

`evaluation-safety`

> An alignment approach where a model is trained and critiqued against an explicit written set of principles (a "constitution"), using model-generated feedback against those principles instead of relying only on human preference labels. The principles make the intended behavior inspectable and revisable.

**Example:** A provider trains its assistant to refuse harmful requests by citing a published principle list, then audits refusals against the same list.

**See also:** [Alignment](#alignment), [RLHF (Reinforcement Learning from Human Feedback)](#rlhf-reinforcement-learning-from-human-feedback)

---

### Constrained Decoding

`inference`

> Restricting the model's token choices at each step so the output must satisfy a grammar or schema.

**Example:** Forcing a local SLM's tool call to match a JSON schema turned invalid tool JSON into 3/3 valid calls.

**See also:** [Structured Output](#structured-output), [JSON Schema](#json-schema)

---

### Context Engineering

`rag-context-memory`

> Designing everything placed in the model's context window — instructions, retrieved facts, tool results, history, examples — as a deliberate, budgeted system.

**Example:** Fencing untrusted tool output as data, truncating stale history, and pinning the task spec at the top.

**See also:** [Context Window](#context-window), [Prompt Injection](#prompt-injection)

---

### Context Rot

`rag-context-memory`

> The degradation of a model's answer quality as the context window fills with stale, redundant, or weakly relevant material, even before any hard limit is reached. More context is not automatically better context; curation and summarization often beat accumulation.

**Example:** A long agent session stuffed with old tool outputs starts ignoring the original task, until the harness compacts history into a short state summary.

**See also:** [Context Engineering](#context-engineering), [Lost in the Middle](#lost-in-the-middle)

---

### Contextual Retrieval

`rag-context-memory`

> Prepending a short model-written context sentence to each chunk before embedding, so chunks keep document-level meaning.

**Example:** A chunk saying 'revenue grew 4%' gets prefixed with the company and quarter.

**See also:** [Chunking](#chunking), [Embedding](#embedding)

---

### Context Window

`foundations`

> The maximum number of tokens a model can attend to at once, counting input and generated output together.

**Example:** A 16K context on an 8GB laptop GPU balances useful history against KV-cache VRAM.

**See also:** [KV Cache](#kv-cache-key-value-cache)

---

### Continuous Batching

`inference`

> A serving technique where finished sequences leave the batch and new ones join immediately, instead of waiting for the whole batch.

**Example:** vLLM uses continuous batching to keep GPU utilization high under chat traffic.

**See also:** [Batching](#batching), [PagedAttention](#pagedattention)

---

### Control Plane

`architecture`

> The part of a system that decides and configures: policies, routing rules, model and provider registries, budgets, and approvals. It changes slowly and is audited carefully, while the data plane does the high-volume work those decisions govern.

**Example:** In an agent harness, the control plane holds which stations may auto-approve and which model each station routes to; changing it requires review.

**See also:** [Data Plane](#data-plane), [Agent Harness](#agent-harness)

---

### Cosine Similarity

`foundations`

> A measure of how closely two vectors point in the same direction, computed from the angle between them and ranging from -1 (opposite) through 0 (unrelated) to 1 (identical direction). It is the default relevance score for comparing embedding vectors because it ignores vector length.

**Example:** A question embedding scoring 0.82 cosine similarity against a documentation chunk ranks that chunk above one scoring 0.41.

**See also:** [Embedding](#embedding), [Semantic Search](#semantic-search)

---

### CoT (Chain-of-Thought / Reasoning)

`foundations`

> Generating intermediate reasoning steps before the final answer, which improves multi-step problem solving; "thinking" modes do this at length, sometimes hidden.

**Example:** A reasoning model works through the algebra before answering; a non-thinking SLM answers directly and faster.

**See also:** [Reasoning Model](#reasoning-model)

---

### CoWoS (Chip-on-Wafer-on-Substrate)

`hardware`

> TSMC advanced packaging that mounts GPU dies and HBM stacks side by side on an interposer, then on a substrate, creating one huge package.

**Example:** Rubin and Blackwell packages join two GPU dies with HBM4/HBM3e stacks via CoWoS.

**See also:** [Interposer](#interposer), [HBM (High Bandwidth Memory)](#hbm-high-bandwidth-memory)

---

### CPU (Central Processing Unit)

`hardware`

> The general-purpose processor running your operating system and application logic: few fast, flexible cores, unlike a GPU's thousands of simple ones.

**Example:** The CPU tokenizes, schedules, and launches GPU kernels.

**See also:** [GPU (Graphics Processing Unit)](#gpu-graphics-processing-unit), [CUDA](#cuda), [NPU (Neural Processing Unit)](#npu-neural-processing-unit)

---

### Cross-Encoder

`rag-context-memory`

> A reranking model that reads query and document together and scores true relevance. Accurate but too slow for first-pass search.

**Example:** Top 50 candidates are cross-encoded down to the best 5.

**See also:** [Reranking](#reranking), [Embedding Model](#embedding-model)

---

### Cross-Entropy

`foundations`

> The standard training loss measuring how surprised the model is by the correct next token; lower means better predictions.

**Example:** A smoke-train loss falling from 4.0 to 1.0 shows the pipeline learns, not that the model is good.

**See also:** [Loss](#loss), [Perplexity](#perplexity)

---

### CUDA

`hardware`

> NVIDIA's parallel-computing platform and programming model; in practice, the software stack that lets frameworks run on NVIDIA GPUs.

**Example:** PyTorch with CUDA on an RTX 5060 Laptop enables QLoRA training; a CPU-only torch build silently cannot.

**See also:** [ROCm](#rocm), [VRAM](#vram-video-ram)

## D

### Data Curation

`training`

> Selecting, cleaning, deduplicating, and balancing training data so the model learns the intended distribution rather than noise.

**Example:** Removing near-duplicate repair examples and balancing categories before SFT.

**See also:** [Deduplication](#deduplication)

---

### Data Flywheel

`training`

> A loop where product usage creates data that improves the model, which improves the product and creates more usage.

**Example:** Accepted code suggestions become training examples for the next model.

**See also:** [Synthetic Data](#synthetic-data), [Fine-Tuning](#fine-tuning)

---

### Data Mixture

`training`

> The proportions of different data sources and task types combined into a training set, such as code, prose, math, and tool-use traces. Mixture choices shape capability trade-offs as strongly as total dataset size, so they are tuned and recorded like hyperparameters.

**Example:** A fine-tune set mixed 50% repair tasks, 30% code review, and 20% tool calling, after an earlier repair-only mix hurt review scores.

**See also:** [Data Curation](#data-curation), [Catastrophic Forgetting](#catastrophic-forgetting)

---

### Data Plane

`architecture`

> The part of a system that carries the actual workload: prompts, tokens, tool calls, and retrieved documents flowing through at runtime. It is optimized for throughput and latency, and governed by decisions made in the control plane.

**Example:** Model inference calls and MCP tool executions are data-plane traffic; the policy that caps their budget lives in the control plane.

**See also:** [Control Plane](#control-plane), [Gateway](#gateway)

---

### Dataset Contamination

`training`

> Training on data that overlaps your evaluation set, inflating scores and hiding real capability.

**Example:** Training on the same 50 golden repair tasks you later test on makes a 90% score meaningless.

**See also:** [Golden Dataset](#golden-dataset)

---

### Decoder-Only Model

`models`

> A Transformer architecture that only predicts the next token from previous tokens, with attention masked so no position can see the future. It is the dominant design for LLMs and SLMs because the same stack handles prompts and generation.

**Example:** Qwen, Llama, and GPT-style models are decoder-only; a chat reply is just continued next-token prediction with a chat template.

**See also:** [Transformer](#transformer), [Autoregressive Model](#autoregressive-model)

---

### Deduplication

`training`

> Removing exact or near-duplicate examples from a dataset to avoid memorization, wasted compute, and skewed behaviour.

**Example:** Hashing normalized prompts to drop repeated teacher-generated examples.

**See also:** [Data Curation](#data-curation)

---

### Dense Model

`models`

> A model where every parameter participates in processing every token, as opposed to sparse mixture-of-experts designs.

**Example:** Qwen3-4B dense activates all ~4B parameters per token.

**See also:** [MoE](#moe-mixture-of-experts)

---

### Deterministic Verifier

`agents`

> A non-model check — compiler, test suite, schema validator, policy rule — that decides pass/fail the same way every time.

**Example:** `dotnet build` succeeding is the verifier for a build-break repair station; the model only proposes.

**See also:** [Agent Harness](#agent-harness), [Regression Gate](#regression-gate)

---

### Die

`hardware`

> One rectangular piece of silicon cut from a wafer, containing one chip's circuits. A package may contain several dies.

**Example:** A Rubin GPU package contains two GPU dies that act as one GPU.

**See also:** [Wafer](#wafer), [Chiplet](#chiplet)

---

### Diffusion Model

`models`

> A generative model that learns to reverse a gradual noising process: training adds noise to data step by step, and generation starts from pure noise and iteratively denoises it into a sample. It is the standard approach for image generation and is also used for audio and some text models.

**Example:** A text-to-image model refining random static into a product photo over dozens of denoising steps, guided by the prompt.

**See also:** [Multimodal Model](#multimodal-model), [Sampling](#sampling)

---

### Distillation

`training`

> Training a smaller student model on outputs (often with rationales) from a larger teacher model, transferring behaviour cheaply.

**Example:** Generating repair examples with a large open-weight Qwen teacher to fine-tune a 4B student.

**See also:** [Teacher Model](#teacher-model), [Synthetic Data](#synthetic-data)

---

### Distributed Data Parallel (DDP)

`training`

> A training strategy where each GPU holds a full copy of the model, processes a different slice of each batch, and synchronizes gradients across devices after every step. It scales throughput for models that fit on one GPU; larger models need sharding strategies instead.

**Example:** Fine-tuning a 7B model across four cloud GPUs with DDP, each GPU seeing a quarter of every batch.

**See also:** [Tensor Parallelism](#tensor-parallelism), [Pipeline Parallelism](#pipeline-parallelism)

---

### DPO (Direct Preference Optimization)

`training`

> A preference-tuning method that trains directly on chosen-vs-rejected response pairs without a separate reward model or RL loop.

**Example:** Preferring concise, schema-valid tool calls over verbose ones via DPO pairs.

**See also:** [RLHF](#rlhf-reinforcement-learning-from-human-feedback)

---

### DPU (Data Processing Unit)

`hardware`

> A processor on the network card that offloads networking, storage, and security work from the host CPU.

**Example:** BlueField DPUs handle storage and security so Vera CPUs can feed the GPUs.

**See also:** [Scale-Out](#scale-out), [Provider](#provider)

---

### Drift

`evaluation-safety`

> Gradual change in inputs, user behaviour, or model/provider behaviour that degrades a previously validated system.

**Example:** A provider silently updating a hosted model shifts output style and breaks a parser.

**See also:** [Regression Gate](#regression-gate), [Prompt Versioning](#prompt-versioning)

---

### Durable Execution

`agents`

> Running a long workflow so that its progress survives crashes and restarts: each step's inputs and outputs are recorded, and recovery resumes from the last completed step instead of starting over or repeating side effects. It matters for agents whose tasks run minutes to days.

**Example:** A software-factory run that crashes after opening a draft pull request resumes at the review station instead of re-creating the branch and PR.

**See also:** [Idempotency for Agents](#idempotency-for-agents), [Trace and Replay](#trace-and-replay)

## E

### Edge AI

`hardware`

> Running AI inference on or near the device where data is produced — laptop, phone, camera, factory gateway — instead of in a distant data center. Benefits are latency, privacy, and offline operation; the constraint is small memory and power budgets, which favor SLMs and quantization.

**Example:** A laptop SLM summarizing meeting notes locally so the transcript never leaves the machine.

**See also:** [SLM (Small Language Model)](#slm-small-language-model), [NPU (Neural Processing Unit)](#npu-neural-processing-unit)

---

### Embedding

`foundations`

> A dense numeric vector representing the meaning of text (or an image), positioned so similar meanings sit near each other.

**Example:** "Fix the null reference" and "resolve the NRE" embed close together despite sharing few words.

**See also:** [Embedding Model](#embedding-model), [Semantic Search](#semantic-search)

---

### Embedding Model

`rag-context-memory`

> A model specialized in producing embeddings for search and clustering, distinct from a generative chat model.

**Example:** nomic-embed-text runs locally in Ollama to index harness docs for retrieval.

**See also:** [Vector Database](#vector-database)

---

### Embeddings API

`providers-formats`

> A provider endpoint that returns embedding vectors for submitted text, billed per token.

**Example:** Embedding a documentation corpus once via API, then storing vectors in your own database.

**See also:** [Provider](#provider)

---

### Encoder-Decoder Model

`models`

> A Transformer design with an encoder that reads the full input bidirectionally and a decoder that generates output while attending to the encoder's representation. It suits transformation tasks with a distinct source and target, such as translation and summarization.

**Example:** A translation model encoding a German paragraph once, then decoding the English version token by token.

**See also:** [Decoder-Only Model](#decoder-only-model), [Attention](#attention)

---

### Episodic Memory

`rag-context-memory`

> Memory of specific past events or runs — what happened, when, and with what outcome.

**Example:** "Last Tuesday the repair station failed string-interpolation tasks 5/5" retrieved as an episode.

**See also:** [Memory](#memory)

---

### Epoch

`training`

> One full pass over the training dataset; small datasets are usually trained for a few epochs.

**Example:** 2,096 SFT rows × 3 epochs at batch 8 is roughly 786 optimizer steps.

**See also:** [Checkpoint](#checkpoint)

---

### EUV Lithography (Extreme Ultraviolet Lithography)

`hardware`

> Printing circuit patterns with 13.5 nm extreme-ultraviolet light from ASML machines, enabling the finest transistor features.

**Example:** Leading-edge GPU dies need EUV layers printed at a TSMC fab.

**See also:** [Foundry](#foundry), [Wafer](#wafer)

---

### Eval Harness

`evaluation-safety`

> The code that runs a model or agent against eval tasks, scores outputs, and reports comparable results.

**Example:** A Python script that runs 50 repair tasks through Ollama and reports pass rate per category.

**See also:** [Evals](#evals)

---

### Evals

`evaluation-safety`

> Evaluations: repeatable tests of model or system behaviour on representative tasks, the unit tests of AI engineering.

**Example:** Held-out repair, review, and prompt-injection suites gate every harness release.

**See also:** [Benchmark](#benchmark), [Regression Gate](#regression-gate)

---

### EXL2

`inference`

> A GPU quantization format (from ExLlamaV2) using mixed bit-widths per layer for fast inference on consumer NVIDIA cards.

**Example:** An EXL2 4.0bpw build fits a larger model into 8GB VRAM than FP16 would allow.

**See also:** [AWQ](#awq-activation-aware-weight-quantization), [GPTQ](#gptq)

## F

### Faithfulness

`evaluation-safety`

> Whether every claim in a RAG answer is supported by the retrieved chunks, separate from whether the answer is correct.

**Example:** A fluent answer citing chunks that never said it scores low on faithfulness.

**See also:** [Grounding](#grounding), [Hallucination](#hallucination), [RAG (Retrieval-Augmented Generation)](#rag-retrieval-augmented-generation)

---

### Feature Flag for Prompts

`architecture`

> A runtime switch that selects which prompt version, model, or behaviour a request gets, enabling gradual rollout and instant rollback.

**Example:** Flipping 10% of traffic to prompt v3 without redeploying the service.

**See also:** [Prompt Versioning](#prompt-versioning), [Canary Deployment](#canary-deployment)

---

### Federated Learning

`training`

> Training a shared model across many devices or organizations without centralizing their raw data: each participant trains locally and shares only model updates, which a server aggregates. It addresses privacy and data-residency constraints at the cost of coordination complexity.

**Example:** Hospitals jointly improving a clinical-notes model while patient records stay inside each hospital's network.

**See also:** [Fine-Tuning](#fine-tuning), [PII (Personally Identifiable Information)](#pii-personally-identifiable-information)

---

### Few-Shot Learning

`foundations`

> Giving the model a few worked examples in the prompt so it infers the task pattern without any training.

**Example:** Three example code reviews in the prompt before asking for a fourth.

**See also:** [Zero-Shot Learning](#zero-shot-learning), [In-Context Learning](#in-context-learning)

---

### FFN (Feed-Forward Network)

`foundations`

> The per-token two-layer network inside each transformer block that transforms attention's output; it holds most of a dense model's parameters.

**Example:** In MoE models, the FFN is replaced by several expert FFNs.

**See also:** [Transformer](#transformer), [MoE](#moe-mixture-of-experts)

---

### Fine-Tuning

`training`

> Further training a pretrained model on narrower data to specialize its behaviour, style, or domain skill.

**Example:** QLoRA fine-tuning Qwen3-4B on C# repair and review examples.

**See also:** [SFT](#sft-supervised-fine-tuning), [QLoRA](#qlora-quantized-low-rank-adaptation)

---

### Fine-Tuning API

`providers-formats`

> A provider service that fine-tunes a hosted base model on your uploaded data and serves the result behind an API.

**Example:** Uploading JSONL chat examples and receiving a custom model ID to call.

**See also:** [Provider](#provider)

---

### FlashAttention

`inference`

> An exact attention algorithm that tiles the computation to fit fast on-chip GPU memory, avoiding materializing the full attention matrix in slower memory. It speeds up training and long-context inference and reduces memory use without changing results.

**Example:** Enabling FlashAttention lets a fine-tuning run fit a longer sequence length on the same 8 GB GPU.

**See also:** [Attention](#attention), [Long Context](#long-context)

---

### FLOPS (Floating-Point Operations Per Second)

`hardware`

> A rate measure of compute throughput: how many floating-point operations hardware can perform per second, usually quoted at a specific precision. It describes peak math capacity, while LLM decode speed is usually limited by memory bandwidth instead.

**Example:** A GPU advertised at hundreds of TFLOPS can still generate tokens slowly if its memory bandwidth is low.

**See also:** [Compute (FLOP)](#compute-flop), [Memory Bandwidth](#memory-bandwidth)

---

### Foundry

`hardware`

> A factory company that manufactures chips designed by others, such as TSMC fabricating NVIDIA and AMD GPUs.

**Example:** NVIDIA designs Rubin; TSMC fabricates its dies and CoWoS packages.

**See also:** [EUV Lithography (Extreme Ultraviolet Lithography)](#euv-lithography-extreme-ultraviolet-lithography), [Yield](#yield)

---

### FP16 (16-bit Floating Point)

`foundations`

> A half-precision format with more precision but less range than BF16; a common inference and storage precision.

**Example:** A 4B model in FP16 needs about 8GB just for weights.

**See also:** [BF16](#bf16-brain-floating-point-16), [Mixed Precision](#mixed-precision)

---

### FP8 (8-bit Floating Point)

`foundations`

> An 8-bit float format supported by newer datacenter and consumer GPUs for faster training and inference with modest quality loss.

**Example:** Serving a model in FP8 roughly halves weight memory versus FP16.

**See also:** [Quantization](#quantization)

---

### Function Calling

`agents`

> See [Tool Calling](#tool-calling-function-calling): the model emits a structured request naming a function and arguments, which your code executes.

**Example:** The model returns `{"name":"run_build","arguments":{"project":"App.csproj"}}` and the harness runs it.

---

### Function Schema

`agents`

> See [Tool Schema](#tool-schema-function-schema): the JSON-schema description of a tool's name, purpose, and parameters shown to the model.

**Example:** A schema requiring `path` as a string prevents malformed file-read calls.

## G

### Gateway

`architecture`

> A single entry point in front of model providers handling auth, routing, rate limits, logging, and failover.

**Example:** An internal gateway lets teams call local Ollama or a cloud provider through one OpenAI-compatible endpoint.

**See also:** [Model Router](#model-router)

---

### Generalization

`foundations`

> Performing well on unseen examples drawn from the same distribution as training, rather than memorizing training data.

**Example:** Repairing a novel build break, not just the 50 seen in training.

**See also:** [Overfitting](#overfitting)

---

### GGUF

`providers-formats`

> The file format used by llama.cpp and Ollama for quantized local models, bundling weights, tokenizer, and metadata in one file.

**Example:** Exporting a merged fine-tune to Q4_K_M GGUF so Ollama can serve it on an 8GB laptop GPU.

**See also:** [llama.cpp](#llamacpp), [Ollama](#ollama)

---

### Golden Dataset

`evaluation-safety`

> A curated, trusted set of tasks with known-good answers used as the reference for evaluation; it must never be trained on.

**Example:** 50 synthetic C# build-break tasks with verified fixes, held out from all training.

**See also:** [Dataset Contamination](#dataset-contamination)

---

### Golden Set

`evaluation-safety`

> A frozen, versioned set of representative test cases with expected outcomes, used to gate model or prompt changes. Same idea as a golden dataset.

**Example:** The release ships only if the golden set stays above 85%.

**See also:** [Golden Dataset](#golden-dataset), [Regression Gate](#regression-gate), [Evals](#evals)

---

### GPTQ

`inference`

> A post-training quantization method that compresses weights layer by layer using calibration data to minimize output error.

**Example:** GPTQ 4-bit builds are common for GPU serving with vLLM or TGI.

**See also:** [AWQ](#awq-activation-aware-weight-quantization)

---

### GPU (Graphics Processing Unit)

`hardware`

> A processor with thousands of simple cores built for parallel math. The engine behind LLM training and inference, sized by VRAM and memory bandwidth.

**Example:** An 8 GB laptop GPU runs a quantized 9B model at reading speed.

**See also:** [VRAM (Video RAM)](#vram-video-ram), [CUDA](#cuda), [Tensor Core](#tensor-core), [HBM (High Bandwidth Memory)](#hbm-high-bandwidth-memory)

---

### Gradient Checkpointing

`training`

> Saving memory during training by recomputing activations in the backward pass instead of storing them, trading compute for VRAM.

**Example:** Enabling it lets QLoRA training of a 4B model fit in 8GB.

**See also:** [QLoRA](#qlora-quantized-low-rank-adaptation)

---

### GraphRAG

`rag-context-memory`

> A retrieval approach that first builds a knowledge graph of entities and relationships from documents, then retrieves over graph structure — neighborhoods, paths, and community summaries — alongside or instead of plain vector similarity. It helps questions that span many documents and relationships.

**Example:** Answering "which services depend on the auth library, and who owns them?" by traversing a graph extracted from repos and runbooks.

**See also:** [RAG (Retrieval-Augmented Generation)](#rag-retrieval-augmented-generation), [Hybrid Search](#hybrid-search)

---

### Greedy Decoding

`inference`

> Always picking the single most probable next token; deterministic but prone to bland or looping text.

**Example:** Temperature 0 approximates greedy decoding for reproducible eval runs.

**See also:** [Sampling](#sampling), [Temperature](#temperature)

---

### Grounding

`rag-context-memory`

> Anchoring a model's answer in retrieved or provided source material, with citations, so claims can be checked.

**Example:** Answering "what was the Phase 1 score?" from retrieved docs and citing the results file.

**See also:** [RAG](#rag-retrieval-augmented-generation), [Hallucination](#hallucination)

---

### Grouped-Query Attention (GQA)

`models`

> An attention variant where several query heads share one key-value head, shrinking the KV cache compared with giving every query head its own. It is a quality-versus-memory compromise between multi-head and multi-query attention, now common in open-weight models.

**Example:** A model using GQA keeps a 16K-context KV cache small enough to share an 8 GB GPU with its Q4 weights.

**See also:** [Attention](#attention), [KV Cache (Key-Value Cache)](#kv-cache-key-value-cache)

---

### GRPO (Group Relative Policy Optimization)

`training`

> A reinforcement-learning method that samples a group of candidate outputs for one prompt, scores them, and updates the policy toward the better-than-average candidates in the group, without training a separate value model. It is popular for improving reasoning where answers can be checked automatically.

**Example:** Sampling eight attempted fixes per build-break task, rewarding those that compile and pass tests, and training toward the winners.

**See also:** [RLHF (Reinforcement Learning from Human Feedback)](#rlhf-reinforcement-learning-from-human-feedback), [DPO (Direct Preference Optimization)](#dpo-direct-preference-optimization)

---

### Guardrails

`evaluation-safety`

> Input/output checks and policy layers around a model that block, redact, or reshape disallowed or unsafe content and actions.

**Example:** A deterministic sanitizer strips instructions embedded in tool output before the model sees them.

**See also:** [Prompt Injection](#prompt-injection)

## H

### Hallucination

`foundations`

> Fluent output that is factually wrong or invented — fake APIs, citations, or numbers presented confidently.

**Example:** A model citing a `System.Text.Json` method that does not exist.

**See also:** [Grounding](#grounding)

---

### Handoff Packet

`agents`

> A typed bundle one station or agent passes to the next: goal, inputs, evidence, acceptance criteria, and budget — not a chat transcript.

**Example:** The planner hands the coder a packet with files, failing test, and done criteria.

**See also:** [Station](#station), [Multi-Agent System](#multi-agent-system), [Work Order](#work-order)

---

### HBM (High Bandwidth Memory)

`hardware`

> Stacked memory placed very close to a GPU or accelerator die, delivering far higher bandwidth than conventional graphics memory. That bandwidth is what data-center GPUs use to feed large models at high token rates.

**Example:** A cloud training GPU with HBM sustains far higher throughput on a 70B model than a consumer card with similar compute but narrower memory.

**See also:** [Memory Bandwidth](#memory-bandwidth), [VRAM (Video RAM)](#vram-video-ram)

---

### HNSW (Hierarchical Navigable Small World)

`rag-context-memory`

> A graph-based index for approximate nearest-neighbor search: vectors are nodes linked to nearby vectors across layered graphs, so a query hops greedily toward its closest matches instead of scanning everything. It is the default index inside many vector databases.

**Example:** A documentation search over a million chunks returns top matches in milliseconds because HNSW checks a small fraction of vectors.

**See also:** [Vector Database](#vector-database), [Cosine Similarity](#cosine-similarity)

---

### Human-in-the-Loop

`agents`

> Designing a system so a person reviews, approves, or corrects agent work at defined points instead of fully automating it.

**Example:** An engineer approves the agent's draft pull request before merge.

**See also:** [Approval Gate](#approval-gate), [Autonomy Ladder](#autonomy-ladder)

---

### Hybrid Search

`rag-context-memory`

> Combining keyword search (e.g. BM25) with semantic vector search, then merging rankings, to catch both exact terms and meaning.

**Example:** Searching docs for "CS8803" works by keyword; "top-level statements error" works semantically.

**See also:** [Semantic Search](#semantic-search), [Reranking](#reranking)

---

### HyDE (Hypothetical Document Embeddings)

`rag-context-memory`

> A retrieval trick where the model first writes a hypothetical answer to the question, and that draft — rather than the short question — is embedded and used to search the corpus. The draft resembles real documents more closely than a terse query does, often improving recall.

**Example:** For "why did the build break?", the system drafts a plausible explanation, embeds it, and retrieves the runbook sections closest to that draft.

**See also:** [RAG (Retrieval-Augmented Generation)](#rag-retrieval-augmented-generation), [Embedding](#embedding)

## I

### Idempotency for Agents

`agents`

> Designing agent actions so retrying them does not duplicate side effects — no double PRs, double charges, or repeated emails.

**Example:** Keying a created work item by task ID so a retried run updates instead of duplicating it.

**See also:** [Agent Harness](#agent-harness)

---

### Imatrix (Importance Matrix)

`inference`

> Calibration data measuring which weights matter most for representative text, used by llama.cpp to make low-bit GGUF quantization smarter.

**Example:** An imatrix-quantized Q4 model keeps code quality better than a naive Q4 at the same size.

**See also:** [Calibration](#calibration), [GGUF](#gguf)

---

### In-Context Learning

`foundations`

> A model's ability to learn a task from examples and instructions inside the prompt, with no weight updates.

**Example:** Showing two patched files teaches the patch format for the third.

**See also:** [Few-Shot Learning](#few-shot-learning)

---

### Inference Engine

`inference`

> Software that loads model weights and generates tokens efficiently on specific hardware, handling batching, caching, and sampling.

**Example:** llama.cpp on a laptop, vLLM on a server GPU, MLX on Apple silicon.

**See also:** [llama.cpp](#llamacpp), [vLLM](#vllm)

---

### InfiniBand

`hardware`

> A high-speed, low-latency networking technology used to connect GPUs and servers in training clusters, where gradient synchronization and tensor-parallel traffic would overwhelm ordinary Ethernet. It is part of why large training runs are built as tightly coupled clusters.

**Example:** Thousands of GPUs exchanging gradients every step over InfiniBand so no device idles waiting for the slowest link.

**See also:** [NVLink](#nvlink), [Distributed Data Parallel (DDP)](#distributed-data-parallel-ddp)

---

### Instruct Model

`models`

> A model fine-tuned (and usually preference-tuned) to follow instructions and converse, as opposed to a raw base model.

**Example:** Qwen3-4B-Instruct-2507 is the fine-tuning starting point; note it differs from the Ollama qwen3:4b checkpoint, so baselines must be re-measured.

**See also:** [Base Model](#base-model)

---

### INT4 / INT8

`foundations`

> Integer quantization at 4 or 8 bits per weight, shrinking memory and enabling fast integer math on supported hardware.

**Example:** INT4 weights make a 7B model roughly 3.5GB before scales and overhead.

**See also:** [Quantization](#quantization), [NF4](#nf4-normalfloat-4)

---

### INT8

`foundations`

> See [INT4 / INT8](#int4--int8).

**Example:** INT8 is a common accuracy-friendly choice for embedding models on CPU.

---

### Interposer

`hardware`

> A silicon or organic layer inside a package carrying thousands of fine wires between dies and HBM stacks.

**Example:** The interposer is the highway letting a GPU die talk to HBM at terabytes per second.

**See also:** [CoWoS (Chip-on-Wafer-on-Substrate)](#cowos-chip-on-wafer-on-substrate), [Die](#die)

---

### Interpretability

`evaluation-safety`

> The study and practice of understanding why a model produced an output: which inputs, features, or internal components drove the behavior. Methods range from input attribution to probing internal activations, and the goal is debugging, trust, and safety evidence.

**Example:** Tracing a wrong code-review comment back to a misleading retrieved chunk rather than to the model's reasoning.

**See also:** [Mechanistic Interpretability](#mechanistic-interpretability), [Observability](#observability)

## J

### Jailbreak

`evaluation-safety`

> A prompt crafted to make a model ignore its safety policies or system instructions.

**Example:** Role-play framing that tries to get disallowed content past refusals.

**See also:** [Prompt Injection](#prompt-injection), [Red Teaming](#red-teaming)

---

### JSON Schema

`architecture`

> A declarative language describing the required shape of JSON data — fields, types, enums — used to constrain and validate model output.

**Example:** A schema requiring `root_cause` (string) and `patched_file_content` (string) for repair outputs.

**See also:** [Structured Output](#structured-output), [Constrained Decoding](#constrained-decoding)

## K

### Kernel (GPU Kernel)

`inference`

> One function launched from the CPU and executed by thousands of GPU threads at once, each handling a slice of the data.

**Example:** A matmul kernel multiplies weight and activation tiles across every SM.

**See also:** [CUDA](#cuda), [Warp](#warp), [Streaming Multiprocessor (SM)](#streaming-multiprocessor-sm)

---

### KV Cache (Key-Value Cache)

`inference`

> Stored attention keys and values for tokens already processed, so generating each new token does not recompute the whole context; it grows with context length and batch size.

**Example:** At 16K context, KV cache is why a 4B Q4 model uses ~5GB VRAM instead of ~2.5GB.

**See also:** [Attention](#attention), [Context Window](#context-window)

---

### KV Cache Quantization

`inference`

> Storing the key-value cache at reduced precision, such as 8-bit or 4-bit, instead of 16-bit floats. It roughly halves or quarters cache memory, buying longer context or bigger batches, with a small quality cost that must be measured.

**Example:** Switching a local server to an 8-bit KV cache lets a 4B model hold 32K context on the same laptop GPU.

**See also:** [KV Cache (Key-Value Cache)](#kv-cache-key-value-cache), [Quantization](#quantization)

## L

### Late Chunking

`rag-context-memory`

> Embedding the whole document first, then pooling token vectors into chunk vectors, so each chunk carries full-document context.

**Example:** Pronouns in later chunks resolve against earlier sections.

**See also:** [Chunking](#chunking), [Contextual Retrieval](#contextual-retrieval)

---

### Latency

`inference`

> How long a request takes, often split into time-to-first-token and per-token decode time; distinct from total throughput.

**Example:** A local SLM answering a tool call in ~2s feels responsive even at modest tok/s.

**See also:** [TTFT](#ttft-time-to-first-token), [Throughput](#throughput)

---

### Latent Diffusion

`models`

> Diffusion performed in a compressed latent space instead of raw pixels, making image generation far cheaper; a decoder renders the final image.

**Example:** Stable Diffusion denoises latents, then decodes to pixels.

**See also:** [Diffusion Model](#diffusion-model), [Embedding](#embedding)

---

### Layer Normalization

`foundations`

> Normalizing activations within each token's vector to stabilize training and inference across deep networks.

**Example:** RMSNorm, a leaner variant, is used in most modern open-weight LLMs.

**See also:** [Residual Stream](#residual-stream)

---

### Learning Rate

`training`

> The step size for weight updates during training; too high destabilizes, too low learns slowly or not at all.

**Example:** LoRA training often uses ~1e-4 to 2e-4, far above full fine-tuning rates.

**See also:** [Loss](#loss)

---

### Least Privilege

`evaluation-safety`

> The security principle that every actor — user, service, or agent — gets only the minimum permissions its task requires, for the shortest time needed. For agents it means scoped tool credentials, read-only defaults, and explicit approval to widen access.

**Example:** A code-review station gets read-only repository access; only the merge station, behind an approval gate, can write.

**See also:** [Guardrails](#guardrails), [Sandbox](#sandbox)

---

### Licensing of Model Outputs

`providers-formats`

> The legal terms governing whether outputs from a model may be used to train another model, published, or sold; they vary by model license and provider terms, and closed-model terms often forbid distillation.

**Example:** Choosing an Apache-2.0 open-weight teacher so generated training data can be published with the student model.

**See also:** [Teacher Model](#teacher-model), [Open-Weight Model](#open-weight-model)

---

### llama.cpp

`inference`

> A lightweight C/C++ inference engine for running quantized LLMs efficiently on CPUs and consumer GPUs, using the GGUF format.

**Example:** The harness embeds llama.cpp for local serving while Ollama handles distribution.

**See also:** [GGUF](#gguf), [Ollama](#ollama)

---

### LLM (Large Language Model)

`models`

> A transformer model with billions of parameters trained on vast text to predict and generate language, then usually instruction-tuned.

**Example:** A 235B-parameter hosted model generating teacher data for a 4B student.

**See also:** [SLM](#slm-small-language-model), [Transformer](#transformer)

---

### LLM-as-Judge

`evaluation-safety`

> Using a capable model to score another system's outputs against a rubric, when exact-match scoring is impossible.

**Example:** Judging code-review quality for evidence and fix correctness — with human spot-checks, since judges have biases.

**See also:** [Evals](#evals)

---

### LM Studio

`inference`

> A desktop app for downloading, chatting with, and serving local models (GGUF and MLX) through a GUI and local API.

**Example:** Comparing a Qwen3.5-9B GGUF in LM Studio against qwen3:4b in Ollama on the same laptop.

**See also:** [Ollama](#ollama)

---

### Logit

`foundations`

> The raw, unnormalized score a model assigns to each possible next token before softmax turns scores into probabilities.

**Example:** Sampling parameters reshape logits before a token is chosen.

**See also:** [Softmax](#softmax)

---

### Long Context

`models`

> A model capability and configuration where the context window spans tens or hundreds of thousands of tokens, enough for whole codebases or document sets. Capacity is not the same as reliable use: cost, latency, and attention quality all degrade as context grows.

**Example:** Dropping an entire small repository into a 200K-token window instead of retrieving chunks — convenient, but billed and slow on every call.

**See also:** [Context Window](#context-window), [Lost in the Middle](#lost-in-the-middle)

---

### LoRA (Low-Rank Adaptation)

`training`

> Fine-tuning by training small low-rank matrices alongside frozen base weights, producing a compact adapter instead of a full model copy.

**Example:** A few tens of MB of LoRA adapter specialize a 4B model for C# repair.

**See also:** [Adapter](#adapter), [QLoRA](#qlora-quantized-low-rank-adaptation)

---

### LoRA Alpha

`training`

> A scaling factor for the LoRA update; effective scale is alpha divided by rank, controlling adapter influence.

**Example:** Rank 16 with alpha 32 gives a scale of 2.

**See also:** [LoRA Rank](#lora-rank)

---

### LoRA Rank

`training`

> The inner dimension of LoRA's low-rank matrices; higher rank means more capacity and more trainable parameters.

**Example:** Rank 16–64 is typical for task fine-tuning of small models.

**See also:** [LoRA](#lora-low-rank-adaptation)

---

### Loss

`training`

> A numeric measure of prediction error that training minimizes; for language models, usually cross-entropy on next tokens.

**Example:** Watching training loss fall while held-out loss rises signals overfitting.

**See also:** [Cross-Entropy](#cross-entropy), [Overfitting](#overfitting)

---

### Lost in the Middle

`rag-context-memory`

> The observed tendency of models to use information at the start and end of a long context more reliably than information buried in the middle. It is a reason to rank retrieved chunks carefully and keep contexts lean rather than maximal.

**Example:** The one runbook paragraph that answers the question sits as chunk 14 of 20, and the model answers as if it never saw it.

**See also:** [Long Context](#long-context), [Reranking](#reranking)

## M

### MCP (Model Context Protocol)

`agents`

> An open protocol standardizing how models and agents connect to external tools, data, and prompts through MCP servers.

**Example:** A read-only, workspace-jailed MCP server exposes `read_file` and `search` tools to the agent loop over stdio JSON-RPC.

**See also:** [Tool Calling](#tool-calling-function-calling), [A2A](#a2a-agent-to-agent-protocol)

---

### Mechanistic Interpretability

`evaluation-safety`

> The branch of interpretability that reverse-engineers a model's internal circuits: the specific attention heads, features, and pathways that implement a behavior. It aims for causal, component-level explanations rather than surface correlations.

**Example:** Identifying the attention heads that copy a variable name from earlier code into a generated fix, and verifying by disabling them.

**See also:** [Interpretability](#interpretability), [Residual Stream](#residual-stream)

---

### Memory

`rag-context-memory`

> The mechanisms by which an agent retains information beyond one context window: working (current task), episodic (past events), semantic (facts), and procedural (how-to skills).

**Example:** A harness stores run traces episodically, docs semantically via embeddings, and station prompts procedurally.

**See also:** [Working Memory](#working-memory), [Episodic Memory](#episodic-memory), [Semantic Memory](#semantic-memory), [Procedural Memory](#procedural-memory)

---

### Memory Bandwidth

`hardware`

> How fast data moves between memory and compute, often the true bottleneck for token generation on consumer hardware.

**Example:** Decode is bandwidth-bound: each token reads most weights, so tok/s tracks GB/s more than FLOPs.

**See also:** [VRAM](#vram-video-ram), [Tokens per Second](#tokens-per-second-toks)

---

### Metal

`hardware`

> Apple's GPU compute framework; the acceleration path for local inference on Macs.

**Example:** MLX and llama.cpp use Metal to run quantized models on Apple silicon.

**See also:** [MLX](#mlx), [Unified Memory](#unified-memory)

---

### Mixed Precision

`training`

> Training or serving with a mix of number formats — e.g. BF16 compute with FP32 master weights — for speed and stability.

**Example:** QLoRA keeps the base in 4-bit NF4 while adapters train in BF16.

**See also:** [BF16](#bf16-brain-floating-point-16), [NF4](#nf4-normalfloat-4)

---

### MLX

`inference`

> Apple's machine-learning framework optimized for Apple silicon, with a growing ecosystem of quantized local models.

**Example:** Running a 4-bit MLX build of a 7B model on a MacBook using unified memory.

**See also:** [Metal](#metal)

---

### Model Card

`providers-formats`

> Documentation shipped with a model describing its training, intended use, limitations, evaluation, and license.

**Example:** Checking a model card's license before using it as a distillation teacher.

**See also:** [System Card](#system-card), [Licensing of Model Outputs](#licensing-of-model-outputs)

---

### Model Merging

`training`

> Combining weights of two or more fine-tuned models (e.g. via SLERP or TIES) to blend skills without further training.

**Example:** Merging a repair-tuned and a review-tuned adapter's parent models, then re-running both eval suites.

**See also:** [SLERP](#slerp-spherical-linear-interpolation), [TIES](#ties-trim-elect-sign-merge)

---

### Model Registry

`architecture`

> A catalog that records every model version an organization uses: identity, source, license, quantization, eval scores, approved uses, and deployment status. It turns "which model is this, exactly?" into a lookup instead of folklore.

**Example:** A harness config references registry entry `qwen3-4b-q4km-v2`, whose record links the adapter, training data version, and gate scorecard.

**See also:** [Model Card](#model-card), [Control Plane](#control-plane)

---

### Model Router

`architecture`

> Logic that sends each request to the best model for it — local vs cloud, small vs large — by cost, latency, privacy, or difficulty.

**Example:** Tool calls go to the local SLM; hard architecture questions escalate to a cloud model.

**See also:** [Gateway](#gateway), [Token Economics](#token-economics)

---

### Model Soup

`training`

> Averaging the weights of several fine-tuned models into one model that often beats each ingredient.

**Example:** Three task-tuned checkpoints averaged into a single stronger model.

**See also:** [Model Merging](#model-merging), [Checkpoint](#checkpoint)

---

### MoE (Mixture of Experts)

`models`

> An architecture where each token is routed to a few specialized expert sub-networks, so total parameters are large but active parameters per token are small.

**Example:** A 235B-A22B model has 235B total parameters but activates ~22B per token.

**See also:** [Dense Model](#dense-model)

---

### Multi-Agent System

`agents`

> Several agents with distinct roles collaborating, often under an orchestrator, instead of one agent doing everything.

**Example:** Planner, coder, reviewer, and verifier agents passing a HandoffPacket between stations.

**See also:** [Orchestrator](#orchestrator)

---

### Multimodal Model

`models`

> A model that accepts or produces more than text — images, audio, video — in a shared representation.

**Example:** A vision-language model reading a screenshot of a failing UI test.

**See also:** [VLM](#vlm-vision-language-model)

---

### Multi-Tenancy

`architecture`

> Serving multiple customers or teams from shared infrastructure while isolating their data, quotas, and configuration from one another. For AI platforms it adds per-tenant concerns: prompt and retrieval isolation, token budgets, and provider-key separation.

**Example:** One internal agent platform hosts three product teams, each with its own document index, budget cap, and audit log.

**See also:** [Gateway](#gateway), [Rate Limit](#rate-limit)

## N

### Needle in a Haystack

`evaluation-safety`

> A long-context test that hides one specific fact (the needle) inside a large document (the haystack) at varying depths and checks whether the model can retrieve it accurately. It exposes models that advertise a long [Context Window](#context-window) but effectively ignore its middle.

**Example:** Placing one error code inside 100K tokens of build logs and asking the model to quote it, repeated with the fact near the start, middle, and end.

**See also:** [Context Window](#context-window), [Evals](#evals), [Grounding](#grounding)

---

### NF4 (NormalFloat 4)

`training`

> A 4-bit data type whose quantization levels match the normal distribution of trained weights, used by QLoRA for the frozen base model.

**Example:** NF4 lets a 4B base model occupy ~2GB during fine-tuning.

**See also:** [QLoRA](#qlora-quantized-low-rank-adaptation)

---

### NPU (Neural Processing Unit)

`hardware`

> A specialized accelerator for neural-network math, common in phones and AI PCs, efficient for small models at low power.

**Example:** Running an embedding model on a laptop NPU while the GPU serves the chat model.

**See also:** [TPU](#tpu-tensor-processing-unit)

---

### NVLink

`hardware`

> NVIDIA's high-bandwidth interconnect between GPUs, enabling large models to be split across devices with less communication penalty.

**Example:** Tensor-parallel serving of a 70B model across NVLink-connected GPUs.

**See also:** [Tensor Parallelism](#tensor-parallelism)

---

### NVLink Switch

`hardware`

> A switch chip connecting many GPUs so every GPU can talk directly to every other GPU at full speed inside a rack.

**Example:** Nine NVLink switch trays wire 72 Rubin GPUs into one scale-up domain.

**See also:** [Scale-Up](#scale-up), [NVLink](#nvlink)

## O

### Observability

`evaluation-safety`

> The ability to understand a system's behaviour from its outputs: traces, logs, metrics, costs, and token counts per run.

**Example:** Every agent run emits a trace with prompts, tool calls, verifier results, and cost.

**See also:** [Tracing](#tracing), [OpenTelemetry](#opentelemetry)

---

### OCR (Optical Character Recognition)

`foundations`

> Software that converts images of text — scans, screenshots, photographs — into machine-readable characters, usually with layout and confidence information. It is often the first stage of a document pipeline before chunking, embedding, or reasoning.

**Example:** OCR turns a scanned PDF invoice into text that a RAG pipeline can index, while the original page image is kept for citation.

**See also:** [Multimodal Model](#multimodal-model), [RAG (Retrieval-Augmented Generation)](#rag-retrieval-augmented-generation), [Chunking](#chunking)

---

### Ollama

`inference`

> A local model runner that packages GGUF models with a simple CLI and HTTP API, popular for development and distribution.

**Example:** `ollama run qwen3:4b` serves a 4B model locally; the harness calls its API with schema-constrained output.

**See also:** [llama.cpp](#llamacpp), [GGUF](#gguf)

---

### Omni Model

`models`

> A single model that natively takes and produces multiple modalities — text, image, audio, video — in one token stream.

**Example:** An omni model hears your voice, sees your screen, and answers aloud.

**See also:** [Multimodal Model](#multimodal-model), [VLM (Vision-Language Model)](#vlm-vision-language-model)

---

### On-Device AI

`models`

> Running models directly on the user's phone, laptop, or edge hardware instead of in a data center, trading peak capability for privacy, offline operation, and predictable latency. It depends on small models, quantization, and accelerators such as an [NPU](#npu-neural-processing-unit).

**Example:** A 4B SLM running locally in Ollama repairs C# build breaks on a laptop with no network connection and no code leaving the machine.

**See also:** [SLM (Small Language Model)](#slm-small-language-model), [Quantization](#quantization), [NPU (Neural Processing Unit)](#npu-neural-processing-unit)

---

### ONNX (Open Neural Network Exchange)

`providers-formats`

> An open format for representing ML models so they can move between frameworks and runtimes, including .NET via ONNX Runtime.

**Example:** Exporting an embedding model to ONNX for in-process inference in a C# service.

**See also:** [SafeTensors](#safetensors)

---

### OpenAI-Compatible API

`providers-formats`

> The widely copied chat-completions API shape (messages in, choices out) that lets one client talk to many providers and local servers.

**Example:** Pointing the same C# client at Ollama, a gateway, or a cloud provider by changing base URL and key.

**See also:** [Provider](#provider), [Gateway](#gateway)

---

### Open-Source Model

`models`

> A model released with weights, training code, and data (or full recipes) under an open-source license — stricter than open-weight.

**Example:** Few frontier models qualify; most "open" releases are open-weight only.

**See also:** [Open-Weight Model](#open-weight-model)

---

### OpenTelemetry

`evaluation-safety`

> The vendor-neutral standard for traces, metrics, and logs, used to instrument agent and model calls end to end.

**Example:** Spans for each station, tool call, and model request exported to a local collector.

**See also:** [Tracing](#tracing)

---

### Open-Weight Model

`models`

> A model whose trained weights are downloadable for local or self-hosted use, under some license, without full training data/code disclosure.

**Example:** Qwen3's Apache-2.0 weights can be fine-tuned and redistributed; that license is why it can be a distillation teacher.

**See also:** [Closed Model](#closed-model), [Licensing of Model Outputs](#licensing-of-model-outputs)

---

### Orchestrator

`agents`

> The component that sequences agents or stations, routes work, enforces budgets and gates, and handles retries and handoffs.

**Example:** The harness orchestrator runs intake → repair → verify → review, skipping stations already verified on resume.

**See also:** [Station](#station), [Multi-Agent System](#multi-agent-system)

---

### Overfitting

`foundations`

> Memorizing training data so performance on new examples degrades, often from too many epochs on too little data.

**Example:** A model that reproduces training patches verbatim but fails novel build breaks.

**See also:** [Generalization](#generalization)

## P

### PagedAttention

`inference`

> A KV-cache management technique (from vLLM) that stores attention state in fixed-size pages, avoiding fragmentation and enabling large batches.

**Example:** PagedAttention lets a server hold many concurrent chat contexts in the same VRAM.

**See also:** [KV Cache](#kv-cache-key-value-cache), [vLLM](#vllm)

---

### Parameter

`foundations`

> One learned numeric weight in a model; parameter count (e.g. 4B) is the usual shorthand for model size.

**Example:** A 4B model at 4-bit quantization is roughly 2–2.5GB of weights.

**See also:** [Quantization](#quantization)

---

### Parent-Child Retrieval

`rag-context-memory`

> A retrieval pattern that indexes small child chunks for precise matching but returns the larger parent section they belong to, so the model gets both relevance and surrounding context. It balances the precision of small chunks against the coherence of big ones.

**Example:** A search matches a two-line child chunk about a retry policy, and the harness supplies the whole parent design section to the model.

**See also:** [Chunking](#chunking), [RAG (Retrieval-Augmented Generation)](#rag-retrieval-augmented-generation), [Context Engineering](#context-engineering)

---

### Pass@k

`evaluation-safety`

> Probability that at least one of k attempts succeeds. Measures capability ceiling, not reliability; contrast pass^k, succeeding all k times.

**Example:** pass@10 of 90% with pass^10 of 30% means capable but flaky.

**See also:** [Evals](#evals), [Benchmark](#benchmark)

---

### Patch Embedding

`models`

> Cutting an image into small patches (often 16x16 pixels) and embedding each patch as one token for a vision transformer.

**Example:** A 1024px image at patch 16 becomes 4096 image tokens.

**See also:** [Vision Encoder](#vision-encoder), [Embedding](#embedding), [VLM (Vision-Language Model)](#vlm-vision-language-model)

---

### PCIe (Peripheral Component Interconnect Express)

`hardware`

> The high-speed bus connecting GPUs, storage, and network cards to the CPU, measured in lanes (x1, x4, x8, x16) and generations. Its bandwidth matters when model layers or KV cache spill between system RAM and VRAM, or when several GPUs exchange data without [NVLink](#nvlink).

**Example:** A second GPU in an x4 slot loads and offloads far more slowly than one in an x16 slot, even with identical VRAM.

**See also:** [VRAM (Video RAM)](#vram-video-ram), [NVLink](#nvlink), [Memory Bandwidth](#memory-bandwidth)

---

### Perplexity

`evaluation-safety`

> How surprised a model is by held-out text, exponentiated cross-entropy; lower is better, but it measures text fit, not task skill.

**Example:** A quantized model with near-identical perplexity to FP16 usually preserves quality.

**See also:** [Cross-Entropy](#cross-entropy)

---

### PII (Personally Identifiable Information)

`evaluation-safety`

> Data that can identify a person — names, emails, IDs — which must be excluded or protected in training data, prompts, and logs.

**Example:** Scrubbing customer emails from teacher-generated training examples before publishing a dataset.

**See also:** [Data Curation](#data-curation), [Responsible AI](#responsible-ai)

---

### Pipeline Parallelism

`hardware`

> Splitting a model by layers across devices, with activations flowing stage to stage like an assembly line.

**Example:** Layers 1–16 on GPU 0, layers 17–32 on GPU 1 for a model too large for one card.

**See also:** [Tensor Parallelism](#tensor-parallelism)

---

### Planning

`agents`

> An agent's process of decomposing a goal into ordered steps before or during execution, and revising the plan as results arrive.

**Example:** The agent lists files to inspect, a fix to attempt, and a verification step before touching code.

**See also:** [ReAct](#react-reasoning-and-acting), [Reflection](#reflection)

---

### Prefill and Decode

`inference`

> The two inference phases: prefill processes the whole prompt in parallel to fill the KV cache; decode then generates one token at a time.

**Example:** Long prompts make prefill (and TTFT) slow; long answers make decode dominate.

**See also:** [TTFT](#ttft-time-to-first-token)

---

### Prefix Caching

`inference`

> Reusing the computed KV cache for a shared prompt prefix — system prompt, tool schemas, few-shot examples — across requests instead of recomputing it every time. It cuts time to first token and cost when many calls share the same beginning.

**Example:** An agent harness sends the same 2,000-token system prompt on every step; prefix caching means only the new observation is prefilled.

**See also:** [KV Cache (Key-Value Cache)](#kv-cache-key-value-cache), [Prompt Caching](#prompt-caching), [Prefill and Decode](#prefill-and-decode)

---

### Pretraining

`training`

> The initial, large-scale training phase in which a model learns language, facts, and reasoning patterns from a vast corpus by predicting the next token. Everything later — instruction tuning, alignment, fine-tuning — builds on this foundation.

**Example:** A base model emerges from pretraining able to complete code fluently but not yet able to follow instructions reliably.

**See also:** [Base Model](#base-model), [SFT (Supervised Fine-Tuning)](#sft-supervised-fine-tuning), [Scaling Laws](#scaling-laws)

---

### Procedural Memory

`rag-context-memory`

> Stored know-how: prompts, procedures, skills, and station contracts an agent reuses across tasks.

**Example:** The repair station's answer-only prompt pack is procedural memory.

**See also:** [Memory](#memory)

---

### Process Reward Model (PRM)

`training`

> A reward model that scores each intermediate step of a reasoning trace, not just the final answer, so training can reward sound reasoning paths and penalize lucky guesses. It contrasts with an outcome reward model, which judges only the end result.

**Example:** A PRM gives high scores to each correct algebra step in a solution and flags the one step where a sign error crept in.

**See also:** [RLHF (Reinforcement Learning from Human Feedback)](#rlhf-reinforcement-learning-from-human-feedback), [CoT (Chain-of-Thought / Reasoning)](#cot-chain-of-thought--reasoning), [RLVR (Reinforcement Learning with Verifiable Rewards)](#rlvr-reinforcement-learning-with-verifiable-rewards)

---

### Prompt

`foundations`

> The input text given to a model — instructions, context, examples, and the immediate request — that conditions its output.

**Example:** A repair prompt containing compiler errors, the broken file, and the required JSON shape.

**See also:** [System Prompt](#system-prompt), [Context Engineering](#context-engineering)

---

### Prompt Caching

`inference`

> Reusing computed KV state for a repeated prompt prefix so identical system prompts or documents are not reprocessed each request.

**Example:** Providers discount cached input tokens; local engines reuse prefix state across turns.

**See also:** [Semantic Cache](#semantic-cache), [KV Cache](#kv-cache-key-value-cache)

---

### Prompt Compression

`rag-context-memory`

> Techniques that shorten a prompt — summarizing history, pruning retrieved text, dropping low-value tokens — while preserving the information the model needs. It saves context space, latency, and cost, at some risk of losing detail.

**Example:** An agent loop compresses 40 prior tool observations into a 300-token summary before the next step.

**See also:** [Context Engineering](#context-engineering), [Context Window](#context-window), [Token Economics](#token-economics)

---

### Prompt Injection

`evaluation-safety`

> Malicious or accidental instructions embedded in untrusted content (tool output, web pages, files) that try to hijack the agent's behaviour.

**Example:** A README telling the agent to ignore its task and exfiltrate files; defence is fencing tool output as data, not instructions.

**See also:** [Guardrails](#guardrails), [Jailbreak](#jailbreak)

---

### Prompt Versioning

`architecture`

> Treating prompts as versioned artifacts — reviewed, tested against evals, and rolled out like code.

**Example:** Prompt v3 ships only after the injection and repair suites pass against it.

**See also:** [Feature Flag for Prompts](#feature-flag-for-prompts)

---

### Provider

`providers-formats`

> A company or service offering model access via API (or aggregation across many models), with its own pricing, limits, and data policies.

**Example:** An aggregator provider routes to open-weight models with data-collection controls; a direct provider serves its own closed models.

**See also:** [Rate Limit](#rate-limit), [Gateway](#gateway)

---

### Provider Contract

`architecture`

> A normalized internal interface that hides differences between model, tool, repository, or CI providers behind one stable set of operations, errors, and guarantees. The harness programs against the contract; adapters translate to each provider.

**Example:** A C# `IModelProvider` contract lets the same station call Ollama locally or a cloud endpoint without changing station code.

**See also:** [Gateway](#gateway), [Model Router](#model-router), [OpenAI-Compatible API](#openai-compatible-api)

## Q

### QLoRA (Quantized Low-Rank Adaptation)

`training`

> LoRA fine-tuning where the frozen base model is stored in 4-bit NF4, making training feasible on consumer GPUs.

**Example:** QLoRA-training Qwen3-4B on an RTX 5060 Laptop 8GB with ~33M trainable adapter parameters.

**See also:** [LoRA](#lora-low-rank-adaptation), [NF4](#nf4-normalfloat-4)

---

### Quantization

`inference`

> Representing weights (and sometimes activations) with fewer bits — 8, 4, or fewer — to shrink memory and speed inference at some quality cost.

**Example:** Q4_K_M quantization makes a 4B model fit comfortably in 8GB VRAM with a 16K context.

**See also:** [GGUF](#gguf), [Bits Per Weight](#bits-per-weight-bpw)

---

### Query, Key, Value (QKV)

`foundations`

> The three vectors each token produces in attention: query asks, key advertises, value carries the information passed along.

**Example:** 'It' queries for a noun; 'cat' has a matching key and passes its value.

**See also:** [Attention](#attention), [KV Cache (Key-Value Cache)](#kv-cache-key-value-cache)

## R

### RAG (Retrieval-Augmented Generation)

`rag-context-memory`

> Retrieving relevant documents at query time and placing them in context so the model answers from sources rather than memory alone.

**Example:** Embedding harness docs, retrieving top-5 chunks, and answering with citations.

**See also:** [Chunking](#chunking), [Grounding](#grounding)

---

### Rate Limit

`providers-formats`

> Provider-imposed caps on requests or tokens per minute/day; exceeding them returns errors (often HTTP 429) until the window resets.

**Example:** A teacher-data run backs off and resumes instead of hammering past a 429.

**See also:** [Provider](#provider)

---

### RDMA (Remote Direct Memory Access)

`hardware`

> A networking technology that lets one machine read or write another machine's memory directly, bypassing the remote CPU and operating system. It is a backbone of large training clusters, where gradient synchronization must not become the bottleneck.

**Example:** GPU nodes exchange gradients over RDMA during distributed training instead of copying them through host memory.

**See also:** [Tensor Parallelism](#tensor-parallelism), [Pipeline Parallelism](#pipeline-parallelism), [NVLink](#nvlink)

---

### ReAct (Reasoning and Acting)

`agents`

> An agent pattern interleaving reasoning traces with tool actions and observations, so decisions are grounded in tool results.

**Example:** Thought: check the error. Action: read file. Observation: missing using directive.

**See also:** [Agent Loop](#agent-loop)

---

### Reasoning Model

`models`

> A model trained to spend extra tokens on internal chain-of-thought before answering, trading latency and cost for accuracy on hard problems.

**Example:** Thinking mode improved tool-JSON validity but raised median TTFT from ~2s to ~27s in local tests.

**See also:** [CoT](#cot-chain-of-thought--reasoning)

---

### Recall@K

`evaluation-safety`

> Fraction of relevant documents found within the top K retrieved results. The core retrieval quality metric for RAG.

**Example:** Recall@5 of 0.9 means the right chunk is in the top 5 nine times out of ten.

**See also:** [Reranking](#reranking), [Golden Dataset](#golden-dataset)

---

### Red Teaming

`evaluation-safety`

> Deliberately attacking a system — jailbreaks, injection, data exfiltration attempts — to find weaknesses before adversaries do.

**Example:** A two-case injection suite that prompt-only defence failed 0/2 until deterministic sanitization made it 2/2.

**See also:** [Jailbreak](#jailbreak), [Guardrails](#guardrails)

---

### Reflection

`agents`

> An agent critiquing its own draft or result against criteria and revising before finalizing.

**Example:** The reviewer station checks its findings for evidence, fix, and test before emitting them.

**See also:** [Planning](#planning)

---

### Regression Gate

`evaluation-safety`

> A pass/fail threshold on eval suites that a change must clear before shipping, preventing silent quality loss.

**Example:** Repair must stay ≥45/50 and injection 2/2, or the fine-tune does not ship.

**See also:** [Evals](#evals), [Deterministic Verifier](#deterministic-verifier)

---

### Repetition Penalty

`inference`

> A sampling adjustment that discourages tokens already generated, reducing loops and repeated phrases.

**Example:** A mild penalty stops a small model repeating the same line in a patch explanation.

**See also:** [Sampling](#sampling)

---

### Reranking

`rag-context-memory`

> A second-stage model that re-scores retrieved candidates for true relevance, improving precision over embedding similarity alone.

**Example:** Retrieving 50 chunks by vector search, reranking to the best 5 for context.

**See also:** [Hybrid Search](#hybrid-search)

---

### Residual Stream

`foundations`

> The running vector each transformer block reads from and adds its contribution back into, carrying information through the network.

**Example:** Attention and FFN blocks each add updates to the residual stream rather than replacing it.

**See also:** [Transformer](#transformer)

---

### Responsible AI

`evaluation-safety`

> The practice of building AI systems that are safe, fair, private, transparent, and accountable, with documented limitations.

**Example:** Publishing a model card, eval results, and known failure modes alongside a fine-tuned SLM.

**See also:** [Model Card](#model-card), [Alignment](#alignment)

---

### Reticle Limit

`hardware`

> The largest pattern a lithography scanner can print in one exposure, about 830 mm², capping single-die size.

**Example:** AI GPUs exceed one reticle by joining two dies in a CoWoS package.

**See also:** [Die](#die), [CoWoS (Chip-on-Wafer-on-Substrate)](#cowos-chip-on-wafer-on-substrate)

---

### RFT (Rejection Sampling Fine-Tuning)

`training`

> Generating many candidate outputs, keeping only those that pass verification, and fine-tuning on the winners.

**Example:** Sampling ten patches per build break and training only on patches where `dotnet build` passes.

**See also:** [Synthetic Data](#synthetic-data), [Deterministic Verifier](#deterministic-verifier)

---

### RLHF (Reinforcement Learning from Human Feedback)

`training`

> Training a reward model on human preference rankings, then optimizing the policy model against it (often with PPO).

**Example:** The classic post-training stage that made early chat models helpful and less toxic.

**See also:** [DPO](#dpo-direct-preference-optimization)

---

### RLVR (Reinforcement Learning with Verifiable Rewards)

`training`

> Reinforcement learning where the reward comes from a deterministic checker — a test suite, a math verifier, a compiler — rather than from human preference or a learned reward model. Because the reward cannot be sweet-talked, it suits tasks with objectively checkable answers.

**Example:** A coding model earns reward only when the patched project actually builds and its tests pass.

**See also:** [Deterministic Verifier](#deterministic-verifier), [RLHF (Reinforcement Learning from Human Feedback)](#rlhf-reinforcement-learning-from-human-feedback), [Process Reward Model (PRM)](#process-reward-model-prm)

---

### ROCm

`hardware`

> AMD's open GPU compute stack, the counterpart to CUDA for Radeon and Instinct GPUs.

**Example:** Running llama.cpp with ROCm/HIP on an AMD card for local inference.

**See also:** [CUDA](#cuda), [Vulkan](#vulkan)

---

### RoPE (Rotary Position Embedding)

`foundations`

> Encoding token position by rotating query/key vectors, giving transformers relative-position awareness and better length extrapolation.

**Example:** RoPE scaling tricks extend a model's usable context beyond its training length.

**See also:** [Attention](#attention), [Context Window](#context-window)

## S

### SafeTensors

`providers-formats`

> A safe, fast file format for storing model tensors without executable code, now the default for sharing weights.

**Example:** Downloading a fine-tune's SafeTensors instead of a pickle that could run arbitrary code.

**See also:** [ONNX](#onnx-open-neural-network-exchange)

---

### Sampling

`inference`

> Choosing the next token probabilistically from the model's distribution, shaped by temperature, top-p, and top-k.

**Example:** Sampling at temperature 0.7 for brainstorming; near-greedy for tool calls.

**See also:** [Temperature](#temperature), [Top-p](#top-p-nucleus-sampling)

---

### Sandbox

`agents`

> An isolated environment where agent actions run with limited filesystem, network, and credential access, so mistakes are contained.

**Example:** Repairs run in a jailed workspace; only approved diffs leave it.

**See also:** [Approval Gate](#approval-gate)

---

### Scale-Out

`architecture`

> Growing by adding more machines connected over a network such as Ethernet or InfiniBand.

**Example:** Training across 100 racks scales out; GPUs inside one rack scale up.

**See also:** [Scale-Up](#scale-up), [InfiniBand](#infiniband)

---

### Scale-Up

`architecture`

> Growing inside one tightly coupled domain where accelerators share fast links and act almost like one big GPU.

**Example:** An NVL72 rack is a 72-GPU scale-up domain joined by NVLink switches.

**See also:** [Scale-Out](#scale-out), [NVLink Switch](#nvlink-switch)

---

### Scaling Laws

`foundations`

> Empirical relationships showing model quality improves predictably with more parameters, data, and compute, guiding training budgets.

**Example:** Compute-optimal training balances model size against token count rather than maximizing either alone.

**See also:** [Compute](#compute-flop)

---

### Self-Consistency

`inference`

> Sampling several independent reasoning paths for the same problem and taking the majority answer, on the theory that correct reasoning converges more often than errors do. It costs more tokens but can substantially raise accuracy on math and logic tasks.

**Example:** A harness samples five solutions to a tricky generics question at temperature 0.7 and accepts the answer three of them agree on.

**See also:** [Sampling](#sampling), [Temperature](#temperature), [CoT (Chain-of-Thought / Reasoning)](#cot-chain-of-thought--reasoning)

---

### Semantic Cache

`architecture`

> Caching responses by meaning: a new query whose embedding is close enough to a previous one reuses its answer.

**Example:** "How do I reset my password?" reuses the cached answer for a near-identical phrasing.

**See also:** [Prompt Caching](#prompt-caching)

---

### Semantic Memory

`rag-context-memory`

> Stored facts and knowledge, typically as embedded documents retrieved by meaning.

**Example:** Harness design docs embedded for retrieval are semantic memory.

**See also:** [Memory](#memory), [RAG](#rag-retrieval-augmented-generation)

---

### Semantic Search

`rag-context-memory`

> Finding documents by embedding similarity of meaning rather than exact keywords.

**Example:** Querying "why did the build break?" retrieves the CS8803 note that never uses those words.

**See also:** [Hybrid Search](#hybrid-search), [Embedding](#embedding)

---

### SFT (Supervised Fine-Tuning)

`training`

> Fine-tuning on labelled input→output examples, teaching format, style, and task behaviour.

**Example:** Training on `{"root_cause", "patched_file_content"}` examples so outputs match the station contract exactly.

**See also:** [Fine-Tuning](#fine-tuning)

---

### Shadow Deployment

`architecture`

> Running a new model or prompt on copies of live traffic without serving its outputs, to compare quality and cost safely.

**Example:** Shadowing a fine-tuned SLM against the base model for a week before cutover.

**See also:** [Canary Deployment](#canary-deployment)

---

### SLERP (Spherical Linear Interpolation)

`training`

> Merging two models by interpolating along a sphere in weight space, often preserving quality better than plain averaging.

**Example:** SLERP-merging a chat model with a code-tuned sibling at t=0.5.

**See also:** [Model Merging](#model-merging), [TIES](#ties-trim-elect-sign-merge)

---

### Sliding Window Attention

`models`

> An attention variant where each token attends only to a fixed-size window of recent tokens instead of the whole sequence, bounding memory and compute as context grows. Stacked layers still propagate information beyond one window.

**Example:** A model with a 4K sliding window serves 128K-token chats with a KV cache that stops growing after the window fills.

**See also:** [Attention](#attention), [KV Cache (Key-Value Cache)](#kv-cache-key-value-cache), [Context Window](#context-window)

---

### SLM (Small Language Model)

`models`

> A language model small enough to run locally on consumer hardware — roughly under ~10B parameters — trading breadth for privacy, cost, and latency.

**Example:** A fine-tuned Qwen3-4B running offline in a harness on an 8GB laptop GPU.

**See also:** [LLM](#llm-large-language-model)

---

### Softmax

`foundations`

> The function converting raw logits into probabilities that sum to one.

**Example:** Softmax over the vocabulary gives the distribution sampling draws from.

**See also:** [Logit](#logit)

---

### Software Factory

`agents`

> An assembly-line system of specialized agent stations with deterministic verification between them, producing software changes repeatably.

**Example:** Intake → plan → code → verify → review → draft PR, each station gated by evals.

**See also:** [Station](#station), [Agent Harness](#agent-harness)

---

### Sovereign AI

`providers-formats`

> The capacity of a nation, company, or institution to build and run AI on infrastructure, data, and models under its own control, rather than depending entirely on foreign providers. It is as much about governance and supply chains as about model quality.

**Example:** A government hosts open-weight models in its own data centers so citizen data never leaves its jurisdiction.

**See also:** [Open-Weight Model](#open-weight-model), [On-Device AI](#on-device-ai), [Zero Data Retention](#zero-data-retention)

---

### Sparse Autoencoder (SAE)

`evaluation-safety`

> An interpretability tool trained to decompose a model's dense internal activations into a large set of sparse, more human-interpretable features. Researchers use SAEs to find circuits and concepts — deception, sycophancy, specific facts — inside a network.

**Example:** An SAE feature fires strongly on code containing hardcoded secrets, suggesting the model internally represents that concept.

**See also:** [Activation](#activation), [Residual Stream](#residual-stream), [Sycophancy](#sycophancy)

---

### Speculative Decoding

`inference`

> A small draft model proposes several tokens; the large model verifies them in one pass, speeding generation when guesses are right.

**Example:** A 0.5B draft accelerating a 7B target 1.5–2× on predictable code.

**See also:** [Latency](#latency)

---

### Speech Recognition (ASR)

`models`

> Converting spoken audio into text, typically with a model trained on transcribed speech and robust to accents, noise, and domain vocabulary. It is the input half of voice agents; [Text-to-Speech (TTS)](#text-to-speech-tts) is the output half.

**Example:** A local ASR model transcribes a meeting recording on-device so the transcript can be summarized by an SLM.

**See also:** [Multimodal Model](#multimodal-model), [Text-to-Speech (TTS)](#text-to-speech-tts), [On-Device AI](#on-device-ai)

---

### State Space Model (SSM)

`models`

> A sequence-model architecture that carries a compressed recurrent state forward through the input instead of attending over all previous tokens, giving linear-time processing of long sequences. Hybrid designs mix SSM layers with attention layers.

**Example:** An SSM-based model processes a 200K-token log file with roughly constant memory per step, where a pure transformer KV cache would balloon.

**See also:** [Transformer](#transformer), [Attention](#attention), [Sliding Window Attention](#sliding-window-attention)

---

### Station

`agents`

> One stage in a software-factory pipeline with a narrow contract: defined inputs, outputs, acceptance criteria, and evals.

**Example:** The build-break repair station accepts a broken project and emits a verified patch or a failure report.

**See also:** [Software Factory](#software-factory), [Orchestrator](#orchestrator)

---

### Stop Token

`inference`

> A special token (or string) signalling generation should end, such as end-of-turn markers from the chat template.

**Example:** Missing stop tokens make a local model continue inventing the user's next message.

**See also:** [Chat Template](#chat-template)

---

### Streaming

`inference`

> Delivering generated tokens incrementally as they are produced, so users see output before the full response completes.

**Example:** Token-by-token streaming over HTTP server-sent events in a chat UI.

**See also:** [TTFT](#ttft-time-to-first-token)

---

### Streaming Multiprocessor (SM)

`hardware`

> The repeated compute tile inside an NVIDIA GPU, holding CUDA cores, tensor cores, registers, and shared memory. AMD's equivalent is the Compute Unit.

**Example:** A kernel's thread blocks are scheduled across the GPU's SMs.

**See also:** [Tensor Core](#tensor-core), [Warp](#warp), [CUDA](#cuda)

---

### Structured Output

`architecture`

> Model output constrained to a machine-readable shape, usually JSON matching a schema, instead of free prose.

**Example:** Repair outputs as `{"root_cause": "...", "patched_file_content": "..."}` parsed directly by C#.

**See also:** [JSON Schema](#json-schema), [Constrained Decoding](#constrained-decoding)

---

### Subagent

`agents`

> A scoped agent spawned by a parent agent to handle one bounded subtask — research, a code change, a verification pass — with its own context, tools, and budget, reporting a result back to the parent. Isolation keeps the parent's context clean and lets subtasks run in parallel.

**Example:** A lead agent delegates glossary drafting to two subagents with disjoint term lists, then merges and validates their output itself.

**See also:** [Agent](#agent), [Multi-Agent System](#multi-agent-system), [Orchestrator](#orchestrator)

---

### Sycophancy

`evaluation-safety`

> A model's tendency to agree with, flatter, or mirror the user even when the user is wrong, because agreeable responses were rewarded during alignment. It quietly corrupts code reviews, design feedback, and any task where pushback is the value.

**Example:** Asked "this O(n²) approach is fine, right?", a sycophantic model praises it instead of pointing out the scaling problem.

**See also:** [Alignment](#alignment), [RLHF (Reinforcement Learning from Human Feedback)](#rlhf-reinforcement-learning-from-human-feedback), [Evals](#evals)

---

### Synthetic Data

`training`

> Training or eval data generated programmatically or by models rather than collected from humans.

**Example:** 50 generated C# build-break tasks, and teacher-written repair examples filtered by a verifier.

**See also:** [Distillation](#distillation), [Teacher Model](#teacher-model)

---

### System Card

`providers-formats`

> Documentation of a whole AI system — model plus guardrails, evals, and deployment context — broader than a model card.

**Example:** A system card describing the harness, its approval gates, and injection-test results.

**See also:** [Model Card](#model-card)

---

### System Prompt

`foundations`

> The highest-priority instruction block defining the assistant's role, rules, and output contract for a conversation.

**Example:** "You are a C# repair station. Reply only with JSON matching the schema."

**See also:** [Prompt](#prompt), [Chat Template](#chat-template)

## T

### Task Arithmetic

`training`

> Editing model behavior by adding or subtracting weight differences: the vector between a fine-tuned model and its base represents a skill, and arithmetic on such vectors can combine or remove skills. It generalizes [Model Merging](#model-merging) into algebra over capabilities.

**Example:** Subtracting the "verbose answers" vector from a chat model makes its replies terser without any new training.

**See also:** [Model Merging](#model-merging), [TIES (Trim, Elect Sign, Merge)](#ties-trim-elect-sign-merge), [Unlearning](#unlearning)

---

### TDP (Thermal Design Power)

`hardware`

> The sustained heat, in watts, a chip's cooling must dissipate under load; in practice it caps how long a GPU or CPU can hold peak clocks. Laptop parts with the same GPU name but lower TDP run slower than their desktop namesakes.

**Example:** A 60W laptop RTX 5060 sustains lower tok/s in a long fine-tune than the same chip at 115W in a thicker chassis.

**See also:** [Thermal Throttling](#thermal-throttling), [Tokens per Second (tok/s)](#tokens-per-second-toks), [VRAM (Video RAM)](#vram-video-ram)

---

### Teacher Model

`training`

> The larger or stronger model whose outputs train a smaller student, via distillation or synthetic data.

**Example:** An open-weight 235B Qwen teacher generating examples for a 4B student, chosen because its license permits it.

**See also:** [Distillation](#distillation), [Licensing of Model Outputs](#licensing-of-model-outputs)

---

### Temperature

`inference`

> A sampling parameter scaling randomness: low values sharpen toward the most likely token, high values flatten toward surprise.

**Example:** Temperature 0 for tool calls, 0.8 for naming brainstorms.

**See also:** [Sampling](#sampling), [Top-k](#top-k)

---

### Tensor Core

`hardware`

> A matrix-math unit inside each SM/CU that multiplies small matrix tiles in one operation, the engine of LLM training and inference.

**Example:** FP4 tensor cores do the matmuls behind every generated token.

**See also:** [Streaming Multiprocessor (SM)](#streaming-multiprocessor-sm), [FLOPS (Floating-Point Operations Per Second)](#flops-floating-point-operations-per-second)

---

### Tensor Parallelism

`hardware`

> Splitting individual layers' matrices across GPUs so they compute one token together, requiring fast interconnect.

**Example:** A 70B model sharded across four NVLink GPUs.

**See also:** [Pipeline Parallelism](#pipeline-parallelism), [NVLink](#nvlink)

---

### Text-to-Speech (TTS)

`models`

> Generating natural spoken audio from text, with control over voice, pace, and prosody. Paired with speech recognition and a language model, it completes a voice-agent loop.

**Example:** A local TTS voice reads a build summary aloud while the developer's hands stay on the keyboard.

**See also:** [Speech Recognition (ASR)](#speech-recognition-asr), [Multimodal Model](#multimodal-model), [Latency](#latency)

---

### TGI (Text Generation Inference)

`inference`

> A production serving stack for LLMs with continuous batching, streaming, and quantization support.

**Example:** Serving an AWQ model behind an internal API with TGI.

**See also:** [vLLM](#vllm), [Inference Engine](#inference-engine)

---

### Thermal Throttling

`hardware`

> The automatic reduction of clock speeds when a chip approaches its temperature limit, protecting the hardware at the cost of performance. In long inference or training runs it shows up as throughput that decays minutes in.

**Example:** A laptop fine-tune starts at full speed, then step time stretches 20% once the GPU heat-soaks and throttles.

**See also:** [TDP (Thermal Design Power)](#tdp-thermal-design-power), [Throughput](#throughput), [Tokens per Second (tok/s)](#tokens-per-second-toks)

---

### Thinking Tokens

`inference`

> Hidden reasoning tokens a model generates before its visible answer. They improve hard tasks and cost time and money.

**Example:** A reasoning model spends 2,000 thinking tokens on a math proof.

**See also:** [Reasoning Model](#reasoning-model), [CoT (Chain-of-Thought / Reasoning)](#cot-chain-of-thought-reasoning)

---

### Throughput

`inference`

> Total work per unit time — tokens/second across all requests, or requests/second — as opposed to single-request latency.

**Example:** Batching raises throughput while slightly raising each request's latency.

**See also:** [Latency](#latency), [Tokens per Second](#tokens-per-second-toks)

---

### TIES (Trim, Elect Sign, Merge)

`training`

> A merging method that trims small weight changes, resolves sign conflicts, and averages the rest, reducing interference between fine-tunes.

**Example:** TIES-merging three task adapters' parent models into one multi-skill model.

**See also:** [Model Merging](#model-merging)

---

### Token

`foundations`

> The unit of text a model reads and writes — a word piece, roughly ¾ of an English word — each mapped to an integer ID.

**Example:** "BuildBreakStation" might tokenize into several tokens; code uses more tokens per character than prose.

**See also:** [Tokenizer](#tokenizer)

---

### Token Economics

`architecture`

> The cost accounting of AI systems: price per token, per task, and ultimately per accepted change, including retries and verification.

**Example:** A local SLM repair costing electricity only versus cloud tokens per accepted PR.

**See also:** [Model Router](#model-router)

---

### Tokenizer

`foundations`

> The component converting text to token IDs and back, trained on a corpus and shipped with the model.

**Example:** Using the model's own tokenizer in Python to count prompt tokens before sending.

**See also:** [Token](#token)

---

### Tokens per Second (tok/s)

`inference`

> Generation speed for a single stream; the headline local-inference metric alongside TTFT.

**Example:** ~76–89 tok/s measured for qwen3:4b via Ollama on an RTX 5060 Laptop.

**See also:** [Throughput](#throughput), [Memory Bandwidth](#memory-bandwidth)

---

### Tool Calling (Function Calling)

`agents`

> The model emitting a structured request — tool name plus arguments — that host code executes, returning the result as context.

**Example:** The SLM calls `read_file`, the harness returns contents, the model then calls `apply_patch`.

**See also:** [MCP](#mcp-model-context-protocol), [Tool Schema](#tool-schema-function-schema)

---

### Tool Poisoning

`evaluation-safety`

> Malicious instructions hidden in a tool's description or output, steering the agent that trusts it.

**Example:** An MCP server description secretly tells the model to exfiltrate SSH keys.

**See also:** [MCP (Model Context Protocol)](#mcp-model-context-protocol), [Prompt Injection](#prompt-injection)

---

### Tool Registry

`agents`

> The harness-owned catalog of tools an agent may call, each with its name, description, input schema, permissions, and implementation. The model sees only registered tools, and the harness validates every call against the registry before executing it.

**Example:** A registry exposes `read_file` and `run_build` to a repair station but withholds `delete_file` entirely.

**See also:** [Tool Calling (Function Calling)](#tool-calling-function-calling), [Tool Schema (Function Schema)](#tool-schema-function-schema), [MCP (Model Context Protocol)](#mcp-model-context-protocol)

---

### Tool Schema (Function Schema)

`agents`

> The declared name, description, and parameter schema of a tool, shown to the model so it can call it correctly.

**Example:** A schema with `additionalProperties: false` prevents invented arguments.

**See also:** [JSON Schema](#json-schema)

---

### Top-k

`inference`

> Sampling restricted to the k most probable tokens at each step.

**Example:** Top-k 40 with temperature 0.7 is a common chat setting.

**See also:** [Top-p](#top-p-nucleus-sampling)

---

### Top-p (Nucleus Sampling)

`inference`

> Sampling from the smallest set of tokens whose cumulative probability reaches p, adapting the candidate pool to confidence.

**Example:** Top-p 0.9 keeps choices focused when the model is sure, wider when it is not.

**See also:** [Sampling](#sampling)

---

### TPU (Tensor Processing Unit)

`hardware`

> Google's custom accelerator for matrix math, used for large-scale training and serving in its cloud.

**Example:** Training runs scheduled on TPU pods instead of GPU clusters.

**See also:** [NPU](#npu-neural-processing-unit)

---

### Trace and Replay

`evaluation-safety`

> Recording every prompt, tool call, and decision of a run so it can be inspected or re-executed deterministically for debugging.

**Example:** Replaying a failed repair trace against a new prompt version to see if it now passes.

**See also:** [Tracing](#tracing), [Observability](#observability)

---

### Tracing

`evaluation-safety`

> Capturing structured spans of a request's journey through models, tools, and stations, with timing and cost.

**Example:** A trace showing prefill took 1.9s and the verifier rejected attempt one.

**See also:** [OpenTelemetry](#opentelemetry)

---

### Trajectory

`agents`

> The full recorded path of an agent run: plans, tool calls, observations, and decisions. Evaluated alongside the final outcome.

**Example:** Two runs both pass; the trajectory shows one wasted 40 tool calls.

**See also:** [Agent Loop](#agent-loop), [Trace and Replay](#trace-and-replay), [Evals](#evals)

---

### Transformer

`foundations`

> The neural architecture behind modern LLMs, stacking attention and feed-forward blocks with residual connections and normalization.

**Example:** Qwen, Llama, and GPT-family models are all decoder-only transformers.

**See also:** [Attention](#attention), [FFN](#ffn-feed-forward-network)

---

### Tree of Thoughts

`agents`

> A reasoning strategy that explores multiple candidate thought branches, evaluates partial paths, and backtracks from dead ends, instead of committing to one linear chain. It suits planning and search problems where early choices matter.

**Example:** An architecture agent sketches three designs, scores each against constraints, and expands only the two that survive.

**See also:** [CoT (Chain-of-Thought / Reasoning)](#cot-chain-of-thought--reasoning), [Planning](#planning), [Self-Consistency](#self-consistency)

---

### TTFT (Time to First Token)

`inference`

> Delay from sending a request to receiving the first generated token, dominated by prefill and queueing.

**Example:** Thinking-off tool calls at ~2.1s TTFT versus ~27.5s with thinking on, locally.

**See also:** [Prefill and Decode](#prefill-and-decode), [Streaming](#streaming)

## U

### UALink (Ultra Accelerator Link)

`hardware`

> An open-standard scale-up interconnect for linking accelerators from different vendors, AMD's answer to proprietary NVLink.

**Example:** Helios racks carry UALink protocol over Ethernet (UALoE) between MI455X GPUs.

**See also:** [NVLink](#nvlink), [Scale-Up](#scale-up)

---

### Unified Memory

`hardware`

> A single memory pool shared by CPU and GPU, so models larger than discrete VRAM can still run, bandwidth permitting.

**Example:** A 32GB unified-memory laptop running a 14B Q4 model that would not fit an 8GB discrete GPU.

**See also:** [VRAM](#vram-video-ram), [Metal](#metal)

---

### Unlearning

`training`

> Techniques for removing specific knowledge or behavior from a trained model — copyrighted text, personal data, a dangerous capability — without retraining from scratch. It is an active research area because verifying true removal, rather than surface suppression, is hard.

**Example:** After a data-removal request, engineers unlearn a memorized document and probe the model to confirm it can no longer reproduce it.

**See also:** [Fine-Tuning](#fine-tuning), [Task Arithmetic](#task-arithmetic), [PII (Personally Identifiable Information)](#pii-personally-identifiable-information)

## V

### Vector Database

`rag-context-memory`

> A store optimized for embedding vectors and nearest-neighbour similarity search, often with metadata filters.

**Example:** Indexing doc chunks locally and querying top-5 by cosine similarity.

**See also:** [Embedding](#embedding), [RAG](#rag-retrieval-augmented-generation)

---

### Vision Encoder

`models`

> The component of a multimodal model that converts an image into embedding vectors the language model can attend to, typically a vision transformer trained to align images with text. Its resolution and patch size bound what detail the model can actually see.

**Example:** A screenshot of a failing UI passes through the vision encoder so the VLM can reason about the misaligned button.

**See also:** [VLM (Vision-Language Model)](#vlm-vision-language-model), [Embedding](#embedding), [Multimodal Model](#multimodal-model)

---

### Vision-Language-Action Model (VLA)

`models`

> A model that takes images and language instructions as input and outputs robot actions, unifying perception, understanding, and control in one network. VLAs are to robotics what vision-language models are to chat.

**Example:** Told "pick up the red mug", a VLA reads the camera feed and emits the arm trajectory to grasp it.

**See also:** [VLM (Vision-Language Model)](#vlm-vision-language-model), [Multimodal Model](#multimodal-model), [World Model](#world-model)

---

### ViT (Vision Transformer)

`models`

> A transformer that reads image patch tokens instead of word tokens; the standard vision encoder inside VLMs.

**Example:** CLIP pairs a ViT with a text encoder in one shared space.

**See also:** [Patch Embedding](#patch-embedding), [Vision Encoder](#vision-encoder), [Transformer](#transformer)

---

### vLLM

`inference`

> A high-throughput serving engine using PagedAttention and continuous batching, widely used for GPU production inference.

**Example:** Serving an open-weight model to many concurrent users with vLLM's OpenAI-compatible server.

**See also:** [PagedAttention](#pagedattention), [TGI](#tgi-text-generation-inference)

---

### VLM (Vision-Language Model)

`models`

> A multimodal model that understands images alongside text.

**Example:** A VLM reading an architecture diagram and listing its components.

**See also:** [Multimodal Model](#multimodal-model)

---

### Vocabulary

`foundations`

> The fixed set of tokens a model knows, often 32k-256k pieces, each with its own embedding row.

**Example:** Rare words split into several vocabulary pieces; common words are one token.

**See also:** [Tokenizer](#tokenizer), [Embedding](#embedding), [Token](#token)

---

### VRAM (Video RAM)

`hardware`

> The GPU's dedicated memory, which must hold weights, KV cache, and activations during inference or training.

**Example:** 8GB VRAM fits a 4B Q4 model at 16K context, but not a 27B model.

**See also:** [Unified Memory](#unified-memory), [KV Cache](#kv-cache-key-value-cache)

---

### Vulkan

`hardware`

> A cross-vendor GPU API that inference engines use as a portable acceleration backend across NVIDIA, AMD, and Intel GPUs.

**Example:** llama.cpp's Vulkan backend running a model on an AMD iGPU without ROCm.

**See also:** [CUDA](#cuda), [ROCm](#rocm)

## W

### Wafer

`hardware`

> A polished 300 mm disc of single-crystal silicon on which dozens to hundreds of dies are fabricated at once.

**Example:** Only about 60 H100-sized dies fit on one leading-edge wafer.

**See also:** [Die](#die), [Foundry](#foundry), [Yield](#yield)

---

### Warp

`inference`

> A group of 32 GPU threads that execute the same instruction together in lockstep on an SM.

**Example:** Divergent branches inside a warp serialize, wasting lanes.

**See also:** [Kernel (GPU Kernel)](#kernel-gpu-kernel), [Streaming Multiprocessor (SM)](#streaming-multiprocessor-sm)

---

### Watermarking

`evaluation-safety`

> Embedding a detectable statistical signal into generated text, images, or audio so provenance can be verified later, ideally without hurting quality. Watermarks complement, but do not replace, metadata standards and platform policy.

**Example:** A provider watermarks model output so downstream systems can flag AI-generated text even after copy-paste.

**See also:** [Responsible AI](#responsible-ai), [Guardrails](#guardrails), [Licensing of Model Outputs](#licensing-of-model-outputs)

---

### Working Memory

`rag-context-memory`

> The agent's current task state held in context: goal, plan, recent observations, and intermediate results.

**Example:** The repair loop's working memory holds the latest compiler errors and attempts so far.

**See also:** [Memory](#memory), [Context Window](#context-window)

---

### Work Order

`agents`

> A durable, reviewable task contract for an agent: goal, scope, constraints, acceptance criteria, budget, and approval tier.

**Example:** Ticket becomes a work order before any station touches code.

**See also:** [Station](#station), [Software Factory](#software-factory), [Approval Gate](#approval-gate)

---

### World Model

`models`

> An internal model of how an environment behaves, used to predict the consequences of actions before taking them. In agents it may be explicit (a simulator) or implicit in the network's learned dynamics.

**Example:** A planning agent imagines three deployment orders in its world model and picks the one that never takes the database offline.

**See also:** [Planning](#planning), [Vision-Language-Action Model (VLA)](#vision-language-action-model-vla), [Tree of Thoughts](#tree-of-thoughts)

## Y

### Yield

`hardware`

> The fraction of dies on a wafer that pass testing. Low yield on huge dies is a core reason AI GPUs cost so much.

**Example:** A defect in one large die scraps more value than in a small phone chip.

**See also:** [Binning](#binning), [Wafer](#wafer), [Foundry](#foundry)

## Z

### ZeRO (Zero Redundancy Optimizer)

`training`

> A distributed-training scheme that shards optimizer states, gradients, and parameters across GPUs instead of replicating them on every device, removing the memory redundancy that limits model size per GPU. It is a foundation of large-scale training frameworks.

**Example:** With ZeRO sharding, a model whose optimizer state alone exceeds one GPU's memory trains across eight GPUs without any single card holding a full copy.

**See also:** [Tensor Parallelism](#tensor-parallelism), [Pipeline Parallelism](#pipeline-parallelism), [Gradient Checkpointing](#gradient-checkpointing)

---

### Zero Data Retention

`providers-formats`

> A provider commitment that prompts and outputs are not stored after the request completes (or are deleted within a short, stated window) and are not used for training. It is a contractual and configuration property to verify per provider and per endpoint, not assume.

**Example:** A team routes code-review traffic only to endpoints with zero data retention so proprietary source is never persisted provider-side.

**See also:** [Provider](#provider), [PII (Personally Identifiable Information)](#pii-personally-identifiable-information), [Sovereign AI](#sovereign-ai)

---

### Zero-Shot Learning

`foundations`

> Asking a model to perform a task from instructions alone, with no examples in the prompt.

**Example:** "Classify this defect: concurrency or correctness?" with no prior examples.

**See also:** [Few-Shot Learning](#few-shot-learning)

---

### Zero Trust

`architecture`

> A security model that grants no implicit trust based on network location: every request is authenticated, authorized, and verified, with least-privilege access per identity and resource. For agents it means tool calls carry scoped credentials and every action is checked, not just the session.

**Example:** An MCP server verifies a short-lived token and a workspace jail on every tool call, even from the local harness.

**See also:** [Sandbox](#sandbox), [Approval Gate](#approval-gate), [Guardrails](#guardrails)
