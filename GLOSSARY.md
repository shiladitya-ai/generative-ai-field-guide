# Generative AI Field Guide — Glossary

An original, community-maintained glossary of AI terms covering foundations, models, hardware, inference, training, retrieval, agents, architecture, evaluation, and the provider ecosystem. Definitions are written in our own words for this project; they are not copied from any other glossary or vendor documentation. Terms evolve quickly — if a definition is unclear, incomplete, or out of date, please improve it.

> **How to contribute a term:** See [CONTRIBUTING.md](CONTRIBUTING.md) for the full contribution guide, review process, and licensing. In short: keep definitions original, plain, and vendor-neutral where possible; place the term alphabetically under its letter heading; use the template below; add one concrete example; and cross-reference related terms.

**Entry template**

```markdown
**Term (Full Form if acronym)** `category-tag` — One to three sentences defining the term in plain language. *Example:* One concrete, runnable or realistic example. See also [Related Term](#related-term).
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

**A2A (Agent-to-Agent Protocol)** `agents` — A protocol family for agents built by different teams or vendors to discover each other's capabilities and exchange tasks and messages. *Example:* A planning agent delegates a code-review task to a specialist review agent over A2A instead of calling it as a local function. See also [MCP](#mcp-model-context-protocol), [Multi-Agent System](#multi-agent-system).

**Activation** `foundations` — The numeric output a neuron or layer produces after applying a non-linear function, which lets a network represent more than simple linear relationships. *Example:* In a transformer block, the feed-forward network applies an activation such as SiLU between its two linear layers. See also [FFN](#ffn-feed-forward-network).

**Adapter** `training` — A small set of extra trainable weights added to a frozen base model so it learns a new skill without retraining everything. *Example:* A LoRA adapter trained on C# build-break repairs is loaded on top of Qwen3-4B at inference time. See also [LoRA](#lora-low-rank-adaptation).

**Agent** `agents` — Software that uses a model to decide a sequence of actions — reading context, calling tools, checking results — in pursuit of a goal, rather than answering in a single turn. *Example:* A repair agent reads a failing `dotnet build` log, edits the file, rebuilds, and retries until the build passes or its budget runs out. See also [Agent Loop](#agent-loop), [Agent Harness](#agent-harness).

**Agent Harness** `agents` — The deterministic software around a model that supplies tools, state, budgets, permissions, verification, and tracing, so the model's proposals become safe, repeatable actions. *Example:* SpindleHarness wraps a local SLM with a build verifier, approval gates, and JSONL traces; the model proposes patches, the harness decides. See also [Software Factory](#software-factory), [Deterministic Verifier](#deterministic-verifier).

**Agent Loop** `agents` — The repeating cycle of observe → think → act → observe that an agent runs until it finishes, fails, or hits a stop condition. *Example:* Each loop iteration, the agent sees the latest compiler errors, emits one tool call, and the harness feeds the tool result back as the next observation. See also [ReAct](#react-reasoning-and-acting).

**AGI (Artificial General Intelligence)** `foundations` — A hypothetical system that can learn and perform essentially any intellectual task a human can, across domains, without task-specific retraining. *Example:* Today's narrow-but-broad LLMs are not AGI; they still fail unpredictably on novel multi-step work outside their training distribution.

**Alignment** `evaluation-safety` — The work of making a model's behaviour match human intent, values, and instructions, including refusing harmful requests and being honest about uncertainty. *Example:* RLHF and DPO are alignment techniques; a system prompt alone is a weaker, easily overridden form. See also [RLHF](#rlhf-reinforcement-learning-from-human-feedback).

**Approval Gate** `agents` — A checkpoint where a human (or a policy) must approve an agent's proposed action before it executes, typically for writes, deletes, spending, or publishing. *Example:* The harness shows a diff and waits for approval before applying a patch outside the sandbox. See also [Human-in-the-Loop](#human-in-the-loop), [Sandbox](#sandbox).

**Attention** `foundations` — The mechanism by which each token weighs how much every other token in the context matters to its own representation, computed from query, key, and value vectors. *Example:* In "the build failed because it timed out", attention lets "it" draw meaning from "build". See also [Transformer](#transformer), [KV Cache](#kv-cache-key-value-cache).

**Autonomy Ladder** `agents` — A staged scale of how much an agent may do unsupervised, from suggesting, to drafting, to acting with approval, to acting alone within audited limits. *Example:* A station earns draft-PR-only autonomy first, and full merge rights only after holding its eval gate for many consecutive runs. See also [Approval Gate](#approval-gate).

**AWQ (Activation-aware Weight Quantization)** `inference` — A post-training quantization method that protects the small fraction of weights most important to activations, keeping accuracy high at 4-bit. *Example:* An AWQ build of a 7B model runs in vLLM on a datacenter GPU at roughly a quarter of its FP16 memory. See also [Quantization](#quantization), [GPTQ](#gptq).

## B

**Base Model** `models` — A model trained to predict the next token on large text corpora, before instruction tuning teaches it to follow requests or hold a conversation. *Example:* Qwen3-4B-Base completes text; the Instruct variant is the one you chat with. See also [Instruct Model](#instruct-model).

**Batch API** `providers-formats` — A provider API for submitting many requests as an asynchronous job, usually at a discount, with results returned hours later rather than interactively. *Example:* Labelling 50,000 support tickets overnight through a batch endpoint instead of 50,000 live calls. See also [Provider](#provider).

**Batching** `inference` — Processing several requests (or sequences) together in one forward pass so the GPU stays busy and total throughput rises. *Example:* Eight chat requests decoded together cost far less than eight sequential runs. See also [Continuous Batching](#continuous-batching).

**Beam Search** `inference` — A decoding strategy that keeps the few most probable partial sequences alive at each step instead of committing to one token at a time. *Example:* Beam search suits translation, but open-ended chat usually uses sampling instead. See also [Sampling](#sampling), [Greedy Decoding](#greedy-decoding).

**Benchmark** `evaluation-safety` — A standardized set of tasks with known answers used to compare models or systems, useful only when it resembles your real workload and is not in the training data. *Example:* Scoring a fine-tuned SLM on 50 held-out C# build-break tasks is a small, honest benchmark. See also [Golden Dataset](#golden-dataset), [Dataset Contamination](#dataset-contamination).

**BF16 (Brain Floating Point 16)** `foundations` — A 16-bit number format with FP32's exponent range but less precision, widely used for training because it rarely overflows. *Example:* Most modern LLM training runs in BF16 with FP32 master weights. See also [Mixed Precision](#mixed-precision).

**Bits Per Weight (bpw)** `inference` — The average number of bits used to store each model weight after quantization; lower means smaller and faster, usually at some quality cost. *Example:* A Q4_K_M GGUF sits near 4.8 bpw once scales and metadata are counted. See also [Quantization](#quantization), [GGUF](#gguf).

## C

**Calibration** `inference` — Running representative data through a model to measure activation ranges so quantization scales can be chosen accurately. *Example:* GPTQ and AWQ calibrate on a few hundred sample prompts before quantizing. See also [Imatrix](#imatrix-importance-matrix).

**Canary Deployment** `architecture` — Releasing a change to a small slice of traffic first, watching metrics, then expanding or rolling back. *Example:* A new prompt version serves 5% of requests while error rate and cost are compared against the old one. See also [Shadow Deployment](#shadow-deployment).

**Chat Template** `providers-formats` — The exact text scaffolding (role markers, special tokens) a model was trained to expect around system, user, and assistant messages. *Example:* Using the wrong template with an Ollama model produces rambling output even though the weights are fine. See also [System Prompt](#system-prompt), [Stop Token](#stop-token).

**Checkpoint** `training` — A saved snapshot of model weights (and often optimizer state) at a point in training, used to resume, evaluate, or roll back. *Example:* Keeping the checkpoint with the best held-out loss rather than the final one. See also [Epoch](#epoch).

**Chunking** `rag-context-memory` — Splitting documents into smaller passages before embedding, so retrieval returns focused, citable pieces instead of whole files. *Example:* Splitting a design doc by heading into ~500-token chunks with slight overlap. See also [RAG](#rag-retrieval-augmented-generation).

**Closed Model** `models` — A model available only through a provider's API, with weights, training data, and internals undisclosed. *Example:* Frontier hosted models are closed; you rent tokens, you cannot inspect or self-host them. See also [Open-Weight Model](#open-weight-model).

**Compute (FLOP)** `foundations` — A floating-point operation; total FLOPs measure how much arithmetic training or inference performs, roughly 6 × parameters × tokens for training. *Example:* Training a 4B model on 1 trillion tokens is on the order of 2.4×10²² FLOPs. See also [Scaling Laws](#scaling-laws).

**Constrained Decoding** `inference` — Restricting the model's token choices at each step so the output must satisfy a grammar or schema. *Example:* Forcing a local SLM's tool call to match a JSON schema turned invalid tool JSON into 3/3 valid calls. See also [Structured Output](#structured-output), [JSON Schema](#json-schema).

**Context Engineering** `rag-context-memory` — Designing everything placed in the model's context window — instructions, retrieved facts, tool results, history, examples — as a deliberate, budgeted system. *Example:* Fencing untrusted tool output as data, truncating stale history, and pinning the task spec at the top. See also [Context Window](#context-window), [Prompt Injection](#prompt-injection).

**Context Window** `foundations` — The maximum number of tokens a model can attend to at once, counting input and generated output together. *Example:* A 16K context on an 8GB laptop GPU balances useful history against KV-cache VRAM. See also [KV Cache](#kv-cache-key-value-cache).

**Continuous Batching** `inference` — A serving technique where finished sequences leave the batch and new ones join immediately, instead of waiting for the whole batch. *Example:* vLLM uses continuous batching to keep GPU utilization high under chat traffic. See also [Batching](#batching), [PagedAttention](#pagedattention).

**CoT (Chain-of-Thought / Reasoning)** `foundations` — Generating intermediate reasoning steps before the final answer, which improves multi-step problem solving; "thinking" modes do this at length, sometimes hidden. *Example:* A reasoning model works through the algebra before answering; a non-thinking SLM answers directly and faster. See also [Reasoning Model](#reasoning-model).

**Cross-Entropy** `foundations` — The standard training loss measuring how surprised the model is by the correct next token; lower means better predictions. *Example:* A smoke-train loss falling from 4.0 to 1.0 shows the pipeline learns, not that the model is good. See also [Loss](#loss), [Perplexity](#perplexity).

**CUDA** `hardware` — NVIDIA's parallel-computing platform and programming model; in practice, the software stack that lets frameworks run on NVIDIA GPUs. *Example:* PyTorch with CUDA on an RTX 5060 Laptop enables QLoRA training; a CPU-only torch build silently cannot. See also [ROCm](#rocm), [VRAM](#vram-video-ram).

## D

**Data Curation** `training` — Selecting, cleaning, deduplicating, and balancing training data so the model learns the intended distribution rather than noise. *Example:* Removing near-duplicate repair examples and balancing categories before SFT. See also [Deduplication](#deduplication).

**Dataset Contamination** `training` — Training on data that overlaps your evaluation set, inflating scores and hiding real capability. *Example:* Training on the same 50 golden repair tasks you later test on makes a 90% score meaningless. See also [Golden Dataset](#golden-dataset).

**Deduplication** `training` — Removing exact or near-duplicate examples from a dataset to avoid memorization, wasted compute, and skewed behaviour. *Example:* Hashing normalized prompts to drop repeated teacher-generated examples. See also [Data Curation](#data-curation).

**Dense Model** `models` — A model where every parameter participates in processing every token, as opposed to sparse mixture-of-experts designs. *Example:* Qwen3-4B dense activates all ~4B parameters per token. See also [MoE](#moe-mixture-of-experts).

**Deterministic Verifier** `agents` — A non-model check — compiler, test suite, schema validator, policy rule — that decides pass/fail the same way every time. *Example:* `dotnet build` succeeding is the verifier for a build-break repair station; the model only proposes. See also [Agent Harness](#agent-harness), [Regression Gate](#regression-gate).

**Distillation** `training` — Training a smaller student model on outputs (often with rationales) from a larger teacher model, transferring behaviour cheaply. *Example:* Generating repair examples with a large open-weight Qwen teacher to fine-tune a 4B student. See also [Teacher Model](#teacher-model), [Synthetic Data](#synthetic-data).

**DPO (Direct Preference Optimization)** `training` — A preference-tuning method that trains directly on chosen-vs-rejected response pairs without a separate reward model or RL loop. *Example:* Preferring concise, schema-valid tool calls over verbose ones via DPO pairs. See also [RLHF](#rlhf-reinforcement-learning-from-human-feedback).

**Drift** `evaluation-safety` — Gradual change in inputs, user behaviour, or model/provider behaviour that degrades a previously validated system. *Example:* A provider silently updating a hosted model shifts output style and breaks a parser. See also [Regression Gate](#regression-gate), [Prompt Versioning](#prompt-versioning).

## E

**Embedding** `foundations` — A dense numeric vector representing the meaning of text (or an image), positioned so similar meanings sit near each other. *Example:* "Fix the null reference" and "resolve the NRE" embed close together despite sharing few words. See also [Embedding Model](#embedding-model), [Semantic Search](#semantic-search).

**Embedding Model** `rag-context-memory` — A model specialized in producing embeddings for search and clustering, distinct from a generative chat model. *Example:* nomic-embed-text runs locally in Ollama to index harness docs for retrieval. See also [Vector Database](#vector-database).

**Embeddings API** `providers-formats` — A provider endpoint that returns embedding vectors for submitted text, billed per token. *Example:* Embedding a documentation corpus once via API, then storing vectors in your own database. See also [Provider](#provider).

**Episodic Memory** `rag-context-memory` — Memory of specific past events or runs — what happened, when, and with what outcome. *Example:* "Last Tuesday the repair station failed string-interpolation tasks 5/5" retrieved as an episode. See also [Memory](#memory).

**Epoch** `training` — One full pass over the training dataset; small datasets are usually trained for a few epochs. *Example:* 2,096 SFT rows × 3 epochs at batch 8 is roughly 786 optimizer steps. See also [Checkpoint](#checkpoint).

**Eval Harness** `evaluation-safety` — The code that runs a model or agent against eval tasks, scores outputs, and reports comparable results. *Example:* A Python script that runs 50 repair tasks through Ollama and reports pass rate per category. See also [Evals](#evals).

**Evals** `evaluation-safety` — Evaluations: repeatable tests of model or system behaviour on representative tasks, the unit tests of AI engineering. *Example:* Held-out repair, review, and prompt-injection suites gate every harness release. See also [Benchmark](#benchmark), [Regression Gate](#regression-gate).

**EXL2** `inference` — A GPU quantization format (from ExLlamaV2) using mixed bit-widths per layer for fast inference on consumer NVIDIA cards. *Example:* An EXL2 4.0bpw build fits a larger model into 8GB VRAM than FP16 would allow. See also [AWQ](#awq-activation-aware-weight-quantization), [GPTQ](#gptq).

## F

**Feature Flag for Prompts** `architecture` — A runtime switch that selects which prompt version, model, or behaviour a request gets, enabling gradual rollout and instant rollback. *Example:* Flipping 10% of traffic to prompt v3 without redeploying the service. See also [Prompt Versioning](#prompt-versioning), [Canary Deployment](#canary-deployment).

**Few-Shot Learning** `foundations` — Giving the model a few worked examples in the prompt so it infers the task pattern without any training. *Example:* Three example code reviews in the prompt before asking for a fourth. See also [Zero-Shot Learning](#zero-shot-learning), [In-Context Learning](#in-context-learning).

**FFN (Feed-Forward Network)** `foundations` — The per-token two-layer network inside each transformer block that transforms attention's output; it holds most of a dense model's parameters. *Example:* In MoE models, the FFN is replaced by several expert FFNs. See also [Transformer](#transformer), [MoE](#moe-mixture-of-experts).

**Fine-Tuning** `training` — Further training a pretrained model on narrower data to specialize its behaviour, style, or domain skill. *Example:* QLoRA fine-tuning Qwen3-4B on C# repair and review examples. See also [SFT](#sft-supervised-fine-tuning), [QLoRA](#qlora-quantized-low-rank-adaptation).

**Fine-Tuning API** `providers-formats` — A provider service that fine-tunes a hosted base model on your uploaded data and serves the result behind an API. *Example:* Uploading JSONL chat examples and receiving a custom model ID to call. See also [Provider](#provider).

**FP16 (16-bit Floating Point)** `foundations` — A half-precision format with more precision but less range than BF16; a common inference and storage precision. *Example:* A 4B model in FP16 needs about 8GB just for weights. See also [BF16](#bf16-brain-floating-point-16), [Mixed Precision](#mixed-precision).

**FP8 (8-bit Floating Point)** `foundations` — An 8-bit float format supported by newer datacenter and consumer GPUs for faster training and inference with modest quality loss. *Example:* Serving a model in FP8 roughly halves weight memory versus FP16. See also [Quantization](#quantization).

**Function Calling** `agents` — See [Tool Calling](#tool-calling-function-calling): the model emits a structured request naming a function and arguments, which your code executes. *Example:* The model returns `{"name":"run_build","arguments":{"project":"App.csproj"}}` and the harness runs it.

**Function Schema** `agents` — See [Tool Schema](#tool-schema-function-schema): the JSON-schema description of a tool's name, purpose, and parameters shown to the model. *Example:* A schema requiring `path` as a string prevents malformed file-read calls.

## G

**Gateway** `architecture` — A single entry point in front of model providers handling auth, routing, rate limits, logging, and failover. *Example:* An internal gateway lets teams call local Ollama or a cloud provider through one OpenAI-compatible endpoint. See also [Model Router](#model-router).

**Generalization** `foundations` — Performing well on unseen examples drawn from the same distribution as training, rather than memorizing training data. *Example:* Repairing a novel build break, not just the 50 seen in training. See also [Overfitting](#overfitting).

**GGUF** `providers-formats` — The file format used by llama.cpp and Ollama for quantized local models, bundling weights, tokenizer, and metadata in one file. *Example:* Exporting a merged fine-tune to Q4_K_M GGUF so Ollama can serve it on an 8GB laptop GPU. See also [llama.cpp](#llamacpp), [Ollama](#ollama).

**Golden Dataset** `evaluation-safety` — A curated, trusted set of tasks with known-good answers used as the reference for evaluation; it must never be trained on. *Example:* 50 synthetic C# build-break tasks with verified fixes, held out from all training. See also [Dataset Contamination](#dataset-contamination).

**GPTQ** `inference` — A post-training quantization method that compresses weights layer by layer using calibration data to minimize output error. *Example:* GPTQ 4-bit builds are common for GPU serving with vLLM or TGI. See also [AWQ](#awq-activation-aware-weight-quantization).

**Gradient Checkpointing** `training` — Saving memory during training by recomputing activations in the backward pass instead of storing them, trading compute for VRAM. *Example:* Enabling it lets QLoRA training of a 4B model fit in 8GB. See also [QLoRA](#qlora-quantized-low-rank-adaptation).

**Greedy Decoding** `inference` — Always picking the single most probable next token; deterministic but prone to bland or looping text. *Example:* Temperature 0 approximates greedy decoding for reproducible eval runs. See also [Sampling](#sampling), [Temperature](#temperature).

**Grounding** `rag-context-memory` — Anchoring a model's answer in retrieved or provided source material, with citations, so claims can be checked. *Example:* Answering "what was the Phase 1 score?" from retrieved docs and citing the results file. See also [RAG](#rag-retrieval-augmented-generation), [Hallucination](#hallucination).

**Guardrails** `evaluation-safety` — Input/output checks and policy layers around a model that block, redact, or reshape disallowed or unsafe content and actions. *Example:* A deterministic sanitizer strips instructions embedded in tool output before the model sees them. See also [Prompt Injection](#prompt-injection).

## H

**Hallucination** `foundations` — Fluent output that is factually wrong or invented — fake APIs, citations, or numbers presented confidently. *Example:* A model citing a `System.Text.Json` method that does not exist. See also [Grounding](#grounding).

**Human-in-the-Loop** `agents` — Designing a system so a person reviews, approves, or corrects agent work at defined points instead of fully automating it. *Example:* An engineer approves the agent's draft pull request before merge. See also [Approval Gate](#approval-gate), [Autonomy Ladder](#autonomy-ladder).

**Hybrid Search** `rag-context-memory` — Combining keyword search (e.g. BM25) with semantic vector search, then merging rankings, to catch both exact terms and meaning. *Example:* Searching docs for "CS8803" works by keyword; "top-level statements error" works semantically. See also [Semantic Search](#semantic-search), [Reranking](#reranking).

## I

**Idempotency for Agents** `agents` — Designing agent actions so retrying them does not duplicate side effects — no double PRs, double charges, or repeated emails. *Example:* Keying a created work item by task ID so a retried run updates instead of duplicating it. See also [Agent Harness](#agent-harness).

**Imatrix (Importance Matrix)** `inference` — Calibration data measuring which weights matter most for representative text, used by llama.cpp to make low-bit GGUF quantization smarter. *Example:* An imatrix-quantized Q4 model keeps code quality better than a naive Q4 at the same size. See also [Calibration](#calibration), [GGUF](#gguf).

**In-Context Learning** `foundations` — A model's ability to learn a task from examples and instructions inside the prompt, with no weight updates. *Example:* Showing two patched files teaches the patch format for the third. See also [Few-Shot Learning](#few-shot-learning).

**Inference Engine** `inference` — Software that loads model weights and generates tokens efficiently on specific hardware, handling batching, caching, and sampling. *Example:* llama.cpp on a laptop, vLLM on a server GPU, MLX on Apple silicon. See also [llama.cpp](#llamacpp), [vLLM](#vllm).

**Instruct Model** `models` — A model fine-tuned (and usually preference-tuned) to follow instructions and converse, as opposed to a raw base model. *Example:* Qwen3-4B-Instruct-2507 is the fine-tuning starting point; note it differs from the Ollama qwen3:4b checkpoint, so baselines must be re-measured. See also [Base Model](#base-model).

**INT4 / INT8** `foundations` — Integer quantization at 4 or 8 bits per weight, shrinking memory and enabling fast integer math on supported hardware. *Example:* INT4 weights make a 7B model roughly 3.5GB before scales and overhead. See also [Quantization](#quantization), [NF4](#nf4-normalfloat-4).

**INT8** `foundations` — See [INT4 / INT8](#int4--int8). *Example:* INT8 is a common accuracy-friendly choice for embedding models on CPU.

## J

**Jailbreak** `evaluation-safety` — A prompt crafted to make a model ignore its safety policies or system instructions. *Example:* Role-play framing that tries to get disallowed content past refusals. See also [Prompt Injection](#prompt-injection), [Red Teaming](#red-teaming).

**JSON Schema** `architecture` — A declarative language describing the required shape of JSON data — fields, types, enums — used to constrain and validate model output. *Example:* A schema requiring `root_cause` (string) and `patched_file_content` (string) for repair outputs. See also [Structured Output](#structured-output), [Constrained Decoding](#constrained-decoding).

## K

**KV Cache (Key-Value Cache)** `inference` — Stored attention keys and values for tokens already processed, so generating each new token does not recompute the whole context; it grows with context length and batch size. *Example:* At 16K context, KV cache is why a 4B Q4 model uses ~5GB VRAM instead of ~2.5GB. See also [Attention](#attention), [Context Window](#context-window).

## L

**Latency** `inference` — How long a request takes, often split into time-to-first-token and per-token decode time; distinct from total throughput. *Example:* A local SLM answering a tool call in ~2s feels responsive even at modest tok/s. See also [TTFT](#ttft-time-to-first-token), [Throughput](#throughput).

**Layer Normalization** `foundations` — Normalizing activations within each token's vector to stabilize training and inference across deep networks. *Example:* RMSNorm, a leaner variant, is used in most modern open-weight LLMs. See also [Residual Stream](#residual-stream).

**Learning Rate** `training` — The step size for weight updates during training; too high destabilizes, too low learns slowly or not at all. *Example:* LoRA training often uses ~1e-4 to 2e-4, far above full fine-tuning rates. See also [Loss](#loss).

**Licensing of Model Outputs** `providers-formats` — The legal terms governing whether outputs from a model may be used to train another model, published, or sold; they vary by model license and provider terms, and closed-model terms often forbid distillation. *Example:* Choosing an Apache-2.0 open-weight teacher so generated training data can be published with the student model. See also [Teacher Model](#teacher-model), [Open-Weight Model](#open-weight-model).

**llama.cpp** `inference` — A lightweight C/C++ inference engine for running quantized LLMs efficiently on CPUs and consumer GPUs, using the GGUF format. *Example:* The harness embeds llama.cpp for local serving while Ollama handles distribution. See also [GGUF](#gguf), [Ollama](#ollama).

**LLM (Large Language Model)** `models` — A transformer model with billions of parameters trained on vast text to predict and generate language, then usually instruction-tuned. *Example:* A 235B-parameter hosted model generating teacher data for a 4B student. See also [SLM](#slm-small-language-model), [Transformer](#transformer).

**LLM-as-Judge** `evaluation-safety` — Using a capable model to score another system's outputs against a rubric, when exact-match scoring is impossible. *Example:* Judging code-review quality for evidence and fix correctness — with human spot-checks, since judges have biases. See also [Evals](#evals).

**LM Studio** `inference` — A desktop app for downloading, chatting with, and serving local models (GGUF and MLX) through a GUI and local API. *Example:* Comparing a Qwen3.5-9B GGUF in LM Studio against qwen3:4b in Ollama on the same laptop. See also [Ollama](#ollama).

**Logit** `foundations` — The raw, unnormalized score a model assigns to each possible next token before softmax turns scores into probabilities. *Example:* Sampling parameters reshape logits before a token is chosen. See also [Softmax](#softmax).

**LoRA (Low-Rank Adaptation)** `training` — Fine-tuning by training small low-rank matrices alongside frozen base weights, producing a compact adapter instead of a full model copy. *Example:* A few tens of MB of LoRA adapter specialize a 4B model for C# repair. See also [Adapter](#adapter), [QLoRA](#qlora-quantized-low-rank-adaptation).

**LoRA Alpha** `training` — A scaling factor for the LoRA update; effective scale is alpha divided by rank, controlling adapter influence. *Example:* Rank 16 with alpha 32 gives a scale of 2. See also [LoRA Rank](#lora-rank).

**LoRA Rank** `training` — The inner dimension of LoRA's low-rank matrices; higher rank means more capacity and more trainable parameters. *Example:* Rank 16–64 is typical for task fine-tuning of small models. See also [LoRA](#lora-low-rank-adaptation).

**Loss** `training` — A numeric measure of prediction error that training minimizes; for language models, usually cross-entropy on next tokens. *Example:* Watching training loss fall while held-out loss rises signals overfitting. See also [Cross-Entropy](#cross-entropy), [Overfitting](#overfitting).

## M

**MCP (Model Context Protocol)** `agents` — An open protocol standardizing how models and agents connect to external tools, data, and prompts through MCP servers. *Example:* A read-only, workspace-jailed MCP server exposes `read_file` and `search` tools to the agent loop over stdio JSON-RPC. See also [Tool Calling](#tool-calling-function-calling), [A2A](#a2a-agent-to-agent-protocol).

**Memory** `rag-context-memory` — The mechanisms by which an agent retains information beyond one context window: working (current task), episodic (past events), semantic (facts), and procedural (how-to skills). *Example:* A harness stores run traces episodically, docs semantically via embeddings, and station prompts procedurally. See also [Working Memory](#working-memory), [Episodic Memory](#episodic-memory), [Semantic Memory](#semantic-memory), [Procedural Memory](#procedural-memory).

**Memory Bandwidth** `hardware` — How fast data moves between memory and compute, often the true bottleneck for token generation on consumer hardware. *Example:* Decode is bandwidth-bound: each token reads most weights, so tok/s tracks GB/s more than FLOPs. See also [VRAM](#vram-video-ram), [Tokens per Second](#tokens-per-second-toks).

**Metal** `hardware` — Apple's GPU compute framework; the acceleration path for local inference on Macs. *Example:* MLX and llama.cpp use Metal to run quantized models on Apple silicon. See also [MLX](#mlx), [Unified Memory](#unified-memory).

**Mixed Precision** `training` — Training or serving with a mix of number formats — e.g. BF16 compute with FP32 master weights — for speed and stability. *Example:* QLoRA keeps the base in 4-bit NF4 while adapters train in BF16. See also [BF16](#bf16-brain-floating-point-16), [NF4](#nf4-normalfloat-4).

**MLX** `inference` — Apple's machine-learning framework optimized for Apple silicon, with a growing ecosystem of quantized local models. *Example:* Running a 4-bit MLX build of a 7B model on a MacBook using unified memory. See also [Metal](#metal).

**Model Card** `providers-formats` — Documentation shipped with a model describing its training, intended use, limitations, evaluation, and license. *Example:* Checking a model card's license before using it as a distillation teacher. See also [System Card](#system-card), [Licensing of Model Outputs](#licensing-of-model-outputs).

**Model Merging** `training` — Combining weights of two or more fine-tuned models (e.g. via SLERP or TIES) to blend skills without further training. *Example:* Merging a repair-tuned and a review-tuned adapter's parent models, then re-running both eval suites. See also [SLERP](#slerp-spherical-linear-interpolation), [TIES](#ties-trim-elect-sign-merge).

**Model Router** `architecture` — Logic that sends each request to the best model for it — local vs cloud, small vs large — by cost, latency, privacy, or difficulty. *Example:* Tool calls go to the local SLM; hard architecture questions escalate to a cloud model. See also [Gateway](#gateway), [Token Economics](#token-economics).

**MoE (Mixture of Experts)** `models` — An architecture where each token is routed to a few specialized expert sub-networks, so total parameters are large but active parameters per token are small. *Example:* A 235B-A22B model has 235B total parameters but activates ~22B per token. See also [Dense Model](#dense-model).

**Multi-Agent System** `agents` — Several agents with distinct roles collaborating, often under an orchestrator, instead of one agent doing everything. *Example:* Planner, coder, reviewer, and verifier agents passing a HandoffPacket between stations. See also [Orchestrator](#orchestrator).

**Multimodal Model** `models` — A model that accepts or produces more than text — images, audio, video — in a shared representation. *Example:* A vision-language model reading a screenshot of a failing UI test. See also [VLM](#vlm-vision-language-model).

## N

**NF4 (NormalFloat 4)** `training` — A 4-bit data type whose quantization levels match the normal distribution of trained weights, used by QLoRA for the frozen base model. *Example:* NF4 lets a 4B base model occupy ~2GB during fine-tuning. See also [QLoRA](#qlora-quantized-low-rank-adaptation).

**NPU (Neural Processing Unit)** `hardware` — A specialized accelerator for neural-network math, common in phones and AI PCs, efficient for small models at low power. *Example:* Running an embedding model on a laptop NPU while the GPU serves the chat model. See also [TPU](#tpu-tensor-processing-unit).

**NVLink** `hardware` — NVIDIA's high-bandwidth interconnect between GPUs, enabling large models to be split across devices with less communication penalty. *Example:* Tensor-parallel serving of a 70B model across NVLink-connected GPUs. See also [Tensor Parallelism](#tensor-parallelism).

## O

**Observability** `evaluation-safety` — The ability to understand a system's behaviour from its outputs: traces, logs, metrics, costs, and token counts per run. *Example:* Every agent run emits a trace with prompts, tool calls, verifier results, and cost. See also [Tracing](#tracing), [OpenTelemetry](#opentelemetry).

**Ollama** `inference` — A local model runner that packages GGUF models with a simple CLI and HTTP API, popular for development and distribution. *Example:* `ollama run qwen3:4b` serves a 4B model locally; the harness calls its API with schema-constrained output. See also [llama.cpp](#llamacpp), [GGUF](#gguf).

**ONNX (Open Neural Network Exchange)** `providers-formats` — An open format for representing ML models so they can move between frameworks and runtimes, including .NET via ONNX Runtime. *Example:* Exporting an embedding model to ONNX for in-process inference in a C# service. See also [SafeTensors](#safetensors).

**OpenAI-Compatible API** `providers-formats` — The widely copied chat-completions API shape (messages in, choices out) that lets one client talk to many providers and local servers. *Example:* Pointing the same C# client at Ollama, a gateway, or a cloud provider by changing base URL and key. See also [Provider](#provider), [Gateway](#gateway).

**Open-Source Model** `models` — A model released with weights, training code, and data (or full recipes) under an open-source license — stricter than open-weight. *Example:* Few frontier models qualify; most "open" releases are open-weight only. See also [Open-Weight Model](#open-weight-model).

**OpenTelemetry** `evaluation-safety` — The vendor-neutral standard for traces, metrics, and logs, used to instrument agent and model calls end to end. *Example:* Spans for each station, tool call, and model request exported to a local collector. See also [Tracing](#tracing).

**Open-Weight Model** `models` — A model whose trained weights are downloadable for local or self-hosted use, under some license, without full training data/code disclosure. *Example:* Qwen3's Apache-2.0 weights can be fine-tuned and redistributed; that license is why it can be a distillation teacher. See also [Closed Model](#closed-model), [Licensing of Model Outputs](#licensing-of-model-outputs).

**Orchestrator** `agents` — The component that sequences agents or stations, routes work, enforces budgets and gates, and handles retries and handoffs. *Example:* The harness orchestrator runs intake → repair → verify → review, skipping stations already verified on resume. See also [Station](#station), [Multi-Agent System](#multi-agent-system).

**Overfitting** `foundations` — Memorizing training data so performance on new examples degrades, often from too many epochs on too little data. *Example:* A model that reproduces training patches verbatim but fails novel build breaks. See also [Generalization](#generalization).

## P

**PagedAttention** `inference` — A KV-cache management technique (from vLLM) that stores attention state in fixed-size pages, avoiding fragmentation and enabling large batches. *Example:* PagedAttention lets a server hold many concurrent chat contexts in the same VRAM. See also [KV Cache](#kv-cache-key-value-cache), [vLLM](#vllm).

**Parameter** `foundations` — One learned numeric weight in a model; parameter count (e.g. 4B) is the usual shorthand for model size. *Example:* A 4B model at 4-bit quantization is roughly 2–2.5GB of weights. See also [Quantization](#quantization).

**Perplexity** `evaluation-safety` — How surprised a model is by held-out text, exponentiated cross-entropy; lower is better, but it measures text fit, not task skill. *Example:* A quantized model with near-identical perplexity to FP16 usually preserves quality. See also [Cross-Entropy](#cross-entropy).

**PII (Personally Identifiable Information)** `evaluation-safety` — Data that can identify a person — names, emails, IDs — which must be excluded or protected in training data, prompts, and logs. *Example:* Scrubbing customer emails from teacher-generated training examples before publishing a dataset. See also [Data Curation](#data-curation), [Responsible AI](#responsible-ai).

**Pipeline Parallelism** `hardware` — Splitting a model by layers across devices, with activations flowing stage to stage like an assembly line. *Example:* Layers 1–16 on GPU 0, layers 17–32 on GPU 1 for a model too large for one card. See also [Tensor Parallelism](#tensor-parallelism).

**Planning** `agents` — An agent's process of decomposing a goal into ordered steps before or during execution, and revising the plan as results arrive. *Example:* The agent lists files to inspect, a fix to attempt, and a verification step before touching code. See also [ReAct](#react-reasoning-and-acting), [Reflection](#reflection).

**Prefill and Decode** `inference` — The two inference phases: prefill processes the whole prompt in parallel to fill the KV cache; decode then generates one token at a time. *Example:* Long prompts make prefill (and TTFT) slow; long answers make decode dominate. See also [TTFT](#ttft-time-to-first-token).

**Procedural Memory** `rag-context-memory` — Stored know-how: prompts, procedures, skills, and station contracts an agent reuses across tasks. *Example:* The repair station's answer-only prompt pack is procedural memory. See also [Memory](#memory).

**Prompt** `foundations` — The input text given to a model — instructions, context, examples, and the immediate request — that conditions its output. *Example:* A repair prompt containing compiler errors, the broken file, and the required JSON shape. See also [System Prompt](#system-prompt), [Context Engineering](#context-engineering).

**Prompt Caching** `inference` — Reusing computed KV state for a repeated prompt prefix so identical system prompts or documents are not reprocessed each request. *Example:* Providers discount cached input tokens; local engines reuse prefix state across turns. See also [Semantic Cache](#semantic-cache), [KV Cache](#kv-cache-key-value-cache).

**Prompt Injection** `evaluation-safety` — Malicious or accidental instructions embedded in untrusted content (tool output, web pages, files) that try to hijack the agent's behaviour. *Example:* A README telling the agent to ignore its task and exfiltrate files; defence is fencing tool output as data, not instructions. See also [Guardrails](#guardrails), [Jailbreak](#jailbreak).

**Prompt Versioning** `architecture` — Treating prompts as versioned artifacts — reviewed, tested against evals, and rolled out like code. *Example:* Prompt v3 ships only after the injection and repair suites pass against it. See also [Feature Flag for Prompts](#feature-flag-for-prompts).

**Provider** `providers-formats` — A company or service offering model access via API (or aggregation across many models), with its own pricing, limits, and data policies. *Example:* An aggregator provider routes to open-weight models with data-collection controls; a direct provider serves its own closed models. See also [Rate Limit](#rate-limit), [Gateway](#gateway).

## Q

**QLoRA (Quantized Low-Rank Adaptation)** `training` — LoRA fine-tuning where the frozen base model is stored in 4-bit NF4, making training feasible on consumer GPUs. *Example:* QLoRA-training Qwen3-4B on an RTX 5060 Laptop 8GB with ~33M trainable adapter parameters. See also [LoRA](#lora-low-rank-adaptation), [NF4](#nf4-normalfloat-4).

**Quantization** `inference` — Representing weights (and sometimes activations) with fewer bits — 8, 4, or fewer — to shrink memory and speed inference at some quality cost. *Example:* Q4_K_M quantization makes a 4B model fit comfortably in 8GB VRAM with a 16K context. See also [GGUF](#gguf), [Bits Per Weight](#bits-per-weight-bpw).

## R

**RAG (Retrieval-Augmented Generation)** `rag-context-memory` — Retrieving relevant documents at query time and placing them in context so the model answers from sources rather than memory alone. *Example:* Embedding harness docs, retrieving top-5 chunks, and answering with citations. See also [Chunking](#chunking), [Grounding](#grounding).

**Rate Limit** `providers-formats` — Provider-imposed caps on requests or tokens per minute/day; exceeding them returns errors (often HTTP 429) until the window resets. *Example:* A teacher-data run backs off and resumes instead of hammering past a 429. See also [Provider](#provider).

**ReAct (Reasoning and Acting)** `agents` — An agent pattern interleaving reasoning traces with tool actions and observations, so decisions are grounded in tool results. *Example:* Thought: check the error. Action: read file. Observation: missing using directive. See also [Agent Loop](#agent-loop).

**Reasoning Model** `models` — A model trained to spend extra tokens on internal chain-of-thought before answering, trading latency and cost for accuracy on hard problems. *Example:* Thinking mode improved tool-JSON validity but raised median TTFT from ~2s to ~27s in local tests. See also [CoT](#cot-chain-of-thought--reasoning).

**Red Teaming** `evaluation-safety` — Deliberately attacking a system — jailbreaks, injection, data exfiltration attempts — to find weaknesses before adversaries do. *Example:* A two-case injection suite that prompt-only defence failed 0/2 until deterministic sanitization made it 2/2. See also [Jailbreak](#jailbreak), [Guardrails](#guardrails).

**Reflection** `agents` — An agent critiquing its own draft or result against criteria and revising before finalizing. *Example:* The reviewer station checks its findings for evidence, fix, and test before emitting them. See also [Planning](#planning).

**Regression Gate** `evaluation-safety` — A pass/fail threshold on eval suites that a change must clear before shipping, preventing silent quality loss. *Example:* Repair must stay ≥45/50 and injection 2/2, or the fine-tune does not ship. See also [Evals](#evals), [Deterministic Verifier](#deterministic-verifier).

**Repetition Penalty** `inference` — A sampling adjustment that discourages tokens already generated, reducing loops and repeated phrases. *Example:* A mild penalty stops a small model repeating the same line in a patch explanation. See also [Sampling](#sampling).

**Reranking** `rag-context-memory` — A second-stage model that re-scores retrieved candidates for true relevance, improving precision over embedding similarity alone. *Example:* Retrieving 50 chunks by vector search, reranking to the best 5 for context. See also [Hybrid Search](#hybrid-search).

**Residual Stream** `foundations` — The running vector each transformer block reads from and adds its contribution back into, carrying information through the network. *Example:* Attention and FFN blocks each add updates to the residual stream rather than replacing it. See also [Transformer](#transformer).

**Responsible AI** `evaluation-safety` — The practice of building AI systems that are safe, fair, private, transparent, and accountable, with documented limitations. *Example:* Publishing a model card, eval results, and known failure modes alongside a fine-tuned SLM. See also [Model Card](#model-card), [Alignment](#alignment).

**RFT (Rejection Sampling Fine-Tuning)** `training` — Generating many candidate outputs, keeping only those that pass verification, and fine-tuning on the winners. *Example:* Sampling ten patches per build break and training only on patches where `dotnet build` passes. See also [Synthetic Data](#synthetic-data), [Deterministic Verifier](#deterministic-verifier).

**RLHF (Reinforcement Learning from Human Feedback)** `training` — Training a reward model on human preference rankings, then optimizing the policy model against it (often with PPO). *Example:* The classic post-training stage that made early chat models helpful and less toxic. See also [DPO](#dpo-direct-preference-optimization).

**ROCm** `hardware` — AMD's open GPU compute stack, the counterpart to CUDA for Radeon and Instinct GPUs. *Example:* Running llama.cpp with ROCm/HIP on an AMD card for local inference. See also [CUDA](#cuda), [Vulkan](#vulkan).

**RoPE (Rotary Position Embedding)** `foundations` — Encoding token position by rotating query/key vectors, giving transformers relative-position awareness and better length extrapolation. *Example:* RoPE scaling tricks extend a model's usable context beyond its training length. See also [Attention](#attention), [Context Window](#context-window).

## S

**SafeTensors** `providers-formats` — A safe, fast file format for storing model tensors without executable code, now the default for sharing weights. *Example:* Downloading a fine-tune's SafeTensors instead of a pickle that could run arbitrary code. See also [ONNX](#onnx-open-neural-network-exchange).

**Sampling** `inference` — Choosing the next token probabilistically from the model's distribution, shaped by temperature, top-p, and top-k. *Example:* Sampling at temperature 0.7 for brainstorming; near-greedy for tool calls. See also [Temperature](#temperature), [Top-p](#top-p-nucleus-sampling).

**Sandbox** `agents` — An isolated environment where agent actions run with limited filesystem, network, and credential access, so mistakes are contained. *Example:* Repairs run in a jailed workspace; only approved diffs leave it. See also [Approval Gate](#approval-gate).

**Scaling Laws** `foundations` — Empirical relationships showing model quality improves predictably with more parameters, data, and compute, guiding training budgets. *Example:* Compute-optimal training balances model size against token count rather than maximizing either alone. See also [Compute](#compute-flop).

**Semantic Cache** `architecture` — Caching responses by meaning: a new query whose embedding is close enough to a previous one reuses its answer. *Example:* "How do I reset my password?" reuses the cached answer for a near-identical phrasing. See also [Prompt Caching](#prompt-caching).

**Semantic Memory** `rag-context-memory` — Stored facts and knowledge, typically as embedded documents retrieved by meaning. *Example:* Harness design docs embedded for retrieval are semantic memory. See also [Memory](#memory), [RAG](#rag-retrieval-augmented-generation).

**Semantic Search** `rag-context-memory` — Finding documents by embedding similarity of meaning rather than exact keywords. *Example:* Querying "why did the build break?" retrieves the CS8803 note that never uses those words. See also [Hybrid Search](#hybrid-search), [Embedding](#embedding).

**SFT (Supervised Fine-Tuning)** `training` — Fine-tuning on labelled input→output examples, teaching format, style, and task behaviour. *Example:* Training on `{"root_cause", "patched_file_content"}` examples so outputs match the station contract exactly. See also [Fine-Tuning](#fine-tuning).

**Shadow Deployment** `architecture` — Running a new model or prompt on copies of live traffic without serving its outputs, to compare quality and cost safely. *Example:* Shadowing a fine-tuned SLM against the base model for a week before cutover. See also [Canary Deployment](#canary-deployment).

**SLERP (Spherical Linear Interpolation)** `training` — Merging two models by interpolating along a sphere in weight space, often preserving quality better than plain averaging. *Example:* SLERP-merging a chat model with a code-tuned sibling at t=0.5. See also [Model Merging](#model-merging), [TIES](#ties-trim-elect-sign-merge).

**SLM (Small Language Model)** `models` — A language model small enough to run locally on consumer hardware — roughly under ~10B parameters — trading breadth for privacy, cost, and latency. *Example:* A fine-tuned Qwen3-4B running offline in a harness on an 8GB laptop GPU. See also [LLM](#llm-large-language-model).

**Softmax** `foundations` — The function converting raw logits into probabilities that sum to one. *Example:* Softmax over the vocabulary gives the distribution sampling draws from. See also [Logit](#logit).

**Software Factory** `agents` — An assembly-line system of specialized agent stations with deterministic verification between them, producing software changes repeatably. *Example:* Intake → plan → code → verify → review → draft PR, each station gated by evals. See also [Station](#station), [Agent Harness](#agent-harness).

**Speculative Decoding** `inference` — A small draft model proposes several tokens; the large model verifies them in one pass, speeding generation when guesses are right. *Example:* A 0.5B draft accelerating a 7B target 1.5–2× on predictable code. See also [Latency](#latency).

**Station** `agents` — One stage in a software-factory pipeline with a narrow contract: defined inputs, outputs, acceptance criteria, and evals. *Example:* The build-break repair station accepts a broken project and emits a verified patch or a failure report. See also [Software Factory](#software-factory), [Orchestrator](#orchestrator).

**Stop Token** `inference` — A special token (or string) signalling generation should end, such as end-of-turn markers from the chat template. *Example:* Missing stop tokens make a local model continue inventing the user's next message. See also [Chat Template](#chat-template).

**Streaming** `inference` — Delivering generated tokens incrementally as they are produced, so users see output before the full response completes. *Example:* Token-by-token streaming over HTTP server-sent events in a chat UI. See also [TTFT](#ttft-time-to-first-token).

**Structured Output** `architecture` — Model output constrained to a machine-readable shape, usually JSON matching a schema, instead of free prose. *Example:* Repair outputs as `{"root_cause": "...", "patched_file_content": "..."}` parsed directly by C#. See also [JSON Schema](#json-schema), [Constrained Decoding](#constrained-decoding).

**Synthetic Data** `training` — Training or eval data generated programmatically or by models rather than collected from humans. *Example:* 50 generated C# build-break tasks, and teacher-written repair examples filtered by a verifier. See also [Distillation](#distillation), [Teacher Model](#teacher-model).

**System Card** `providers-formats` — Documentation of a whole AI system — model plus guardrails, evals, and deployment context — broader than a model card. *Example:* A system card describing the harness, its approval gates, and injection-test results. See also [Model Card](#model-card).

**System Prompt** `foundations` — The highest-priority instruction block defining the assistant's role, rules, and output contract for a conversation. *Example:* "You are a C# repair station. Reply only with JSON matching the schema." See also [Prompt](#prompt), [Chat Template](#chat-template).

## T

**Teacher Model** `training` — The larger or stronger model whose outputs train a smaller student, via distillation or synthetic data. *Example:* An open-weight 235B Qwen teacher generating examples for a 4B student, chosen because its license permits it. See also [Distillation](#distillation), [Licensing of Model Outputs](#licensing-of-model-outputs).

**Temperature** `inference` — A sampling parameter scaling randomness: low values sharpen toward the most likely token, high values flatten toward surprise. *Example:* Temperature 0 for tool calls, 0.8 for naming brainstorms. See also [Sampling](#sampling), [Top-k](#top-k).

**Tensor Parallelism** `hardware` — Splitting individual layers' matrices across GPUs so they compute one token together, requiring fast interconnect. *Example:* A 70B model sharded across four NVLink GPUs. See also [Pipeline Parallelism](#pipeline-parallelism), [NVLink](#nvlink).

**TGI (Text Generation Inference)** `inference` — A production serving stack for LLMs with continuous batching, streaming, and quantization support. *Example:* Serving an AWQ model behind an internal API with TGI. See also [vLLM](#vllm), [Inference Engine](#inference-engine).

**Throughput** `inference` — Total work per unit time — tokens/second across all requests, or requests/second — as opposed to single-request latency. *Example:* Batching raises throughput while slightly raising each request's latency. See also [Latency](#latency), [Tokens per Second](#tokens-per-second-toks).

**TIES (Trim, Elect Sign, Merge)** `training` — A merging method that trims small weight changes, resolves sign conflicts, and averages the rest, reducing interference between fine-tunes. *Example:* TIES-merging three task adapters' parent models into one multi-skill model. See also [Model Merging](#model-merging).

**Token** `foundations` — The unit of text a model reads and writes — a word piece, roughly ¾ of an English word — each mapped to an integer ID. *Example:* "BuildBreakStation" might tokenize into several tokens; code uses more tokens per character than prose. See also [Tokenizer](#tokenizer).

**Token Economics** `architecture` — The cost accounting of AI systems: price per token, per task, and ultimately per accepted change, including retries and verification. *Example:* A local SLM repair costing electricity only versus cloud tokens per accepted PR. See also [Model Router](#model-router).

**Tokenizer** `foundations` — The component converting text to token IDs and back, trained on a corpus and shipped with the model. *Example:* Using the model's own tokenizer in Python to count prompt tokens before sending. See also [Token](#token).

**Tokens per Second (tok/s)** `inference` — Generation speed for a single stream; the headline local-inference metric alongside TTFT. *Example:* ~76–89 tok/s measured for qwen3:4b via Ollama on an RTX 5060 Laptop. See also [Throughput](#throughput), [Memory Bandwidth](#memory-bandwidth).

**Tool Calling (Function Calling)** `agents` — The model emitting a structured request — tool name plus arguments — that host code executes, returning the result as context. *Example:* The SLM calls `read_file`, the harness returns contents, the model then calls `apply_patch`. See also [MCP](#mcp-model-context-protocol), [Tool Schema](#tool-schema-function-schema).

**Tool Schema (Function Schema)** `agents` — The declared name, description, and parameter schema of a tool, shown to the model so it can call it correctly. *Example:* A schema with `additionalProperties: false` prevents invented arguments. See also [JSON Schema](#json-schema).

**Top-k** `inference` — Sampling restricted to the k most probable tokens at each step. *Example:* Top-k 40 with temperature 0.7 is a common chat setting. See also [Top-p](#top-p-nucleus-sampling).

**Top-p (Nucleus Sampling)** `inference` — Sampling from the smallest set of tokens whose cumulative probability reaches p, adapting the candidate pool to confidence. *Example:* Top-p 0.9 keeps choices focused when the model is sure, wider when it is not. See also [Sampling](#sampling).

**TPU (Tensor Processing Unit)** `hardware` — Google's custom accelerator for matrix math, used for large-scale training and serving in its cloud. *Example:* Training runs scheduled on TPU pods instead of GPU clusters. See also [NPU](#npu-neural-processing-unit).

**Trace and Replay** `evaluation-safety` — Recording every prompt, tool call, and decision of a run so it can be inspected or re-executed deterministically for debugging. *Example:* Replaying a failed repair trace against a new prompt version to see if it now passes. See also [Tracing](#tracing), [Observability](#observability).

**Tracing** `evaluation-safety` — Capturing structured spans of a request's journey through models, tools, and stations, with timing and cost. *Example:* A trace showing prefill took 1.9s and the verifier rejected attempt one. See also [OpenTelemetry](#opentelemetry).

**Transformer** `foundations` — The neural architecture behind modern LLMs, stacking attention and feed-forward blocks with residual connections and normalization. *Example:* Qwen, Llama, and GPT-family models are all decoder-only transformers. See also [Attention](#attention), [FFN](#ffn-feed-forward-network).

**TTFT (Time to First Token)** `inference` — Delay from sending a request to receiving the first generated token, dominated by prefill and queueing. *Example:* Thinking-off tool calls at ~2.1s TTFT versus ~27.5s with thinking on, locally. See also [Prefill and Decode](#prefill-and-decode), [Streaming](#streaming).

## U

**Unified Memory** `hardware` — A single memory pool shared by CPU and GPU, so models larger than discrete VRAM can still run, bandwidth permitting. *Example:* A 32GB unified-memory laptop running a 14B Q4 model that would not fit an 8GB discrete GPU. See also [VRAM](#vram-video-ram), [Metal](#metal).

## V

**Vector Database** `rag-context-memory` — A store optimized for embedding vectors and nearest-neighbour similarity search, often with metadata filters. *Example:* Indexing doc chunks locally and querying top-5 by cosine similarity. See also [Embedding](#embedding), [RAG](#rag-retrieval-augmented-generation).

**vLLM** `inference` — A high-throughput serving engine using PagedAttention and continuous batching, widely used for GPU production inference. *Example:* Serving an open-weight model to many concurrent users with vLLM's OpenAI-compatible server. See also [PagedAttention](#pagedattention), [TGI](#tgi-text-generation-inference).

**VLM (Vision-Language Model)** `models` — A multimodal model that understands images alongside text. *Example:* A VLM reading an architecture diagram and listing its components. See also [Multimodal Model](#multimodal-model).

**VRAM (Video RAM)** `hardware` — The GPU's dedicated memory, which must hold weights, KV cache, and activations during inference or training. *Example:* 8GB VRAM fits a 4B Q4 model at 16K context, but not a 27B model. See also [Unified Memory](#unified-memory), [KV Cache](#kv-cache-key-value-cache).

**Vulkan** `hardware` — A cross-vendor GPU API that inference engines use as a portable acceleration backend across NVIDIA, AMD, and Intel GPUs. *Example:* llama.cpp's Vulkan backend running a model on an AMD iGPU without ROCm. See also [CUDA](#cuda), [ROCm](#rocm).

## W

**Working Memory** `rag-context-memory` — The agent's current task state held in context: goal, plan, recent observations, and intermediate results. *Example:* The repair loop's working memory holds the latest compiler errors and attempts so far. See also [Memory](#memory), [Context Window](#context-window).

## Z

**Zero-Shot Learning** `foundations` — Asking a model to perform a task from instructions alone, with no examples in the prompt. *Example:* "Classify this defect: concurrency or correctness?" with no prior examples. See also [Few-Shot Learning](#few-shot-learning).

---

*Missing a term, or spotted an error? Contributions are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). Definitions here are original to the Generative AI Field Guide community and maintained in the open.*
