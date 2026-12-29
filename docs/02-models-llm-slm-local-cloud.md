# 02 · Models: LLM, SLM, Local, Cloud


> **In simple words:** Big model in the cloud = giant generalist you rent. Small model on your laptop = pocket specialist you own. Most real systems use both.

> Terms in **bold** are defined in the [Glossary](../GLOSSARY.md).

![Model choices: cloud LLM, local SLM, dense versus MoE, and routing between them](../assets/guide-models.svg)

## Size classes

| Class | Typical size | Runs where | Good at | Example use |
|-------|-------------|------------|---------|-------------|
| **Small Language Model ([SLM](../GLOSSARY.md#slm-small-language-model))** | 0.5B–14B params | Laptop/phone [GPU](../GLOSSARY.md#gpu-graphics-processing-unit) (Graphics Processing Unit), [CPU](../GLOSSARY.md#cpu-central-processing-unit) (Central Processing Unit) | Narrow, well-specified tasks; private, offline, free per token | Build-break repair station, classification, extraction |
| **Large Language Model ([LLM](../GLOSSARY.md#llm-large-language-model))** | 30B–1T+ params | Server [GPUs](../GLOSSARY.md#gpu-graphics-processing-unit) / cloud Application Programming Interfaces ([APIs](../GLOSSARY.md#api-application-programming-interface)) | Broad reasoning, long context, open-ended tasks | Architecture review, hard debugging |
| **Vision-Language Model ([VLM](../GLOSSARY.md#vlm-vision-language-model))** | Any | Local or cloud | Text + images/screenshots/diagrams | UI (User Interface) review, document understanding |
| **Embedding model** | 0.1B–1B | Anywhere, cheap | Turning text into vectors for search | [RAG](../GLOSSARY.md#rag-retrieval-augmented-generation) retrieval ([06](06-rag-context-memory.md)) |
| **Reranker** | 0.1B–1B | Anywhere | Re-scoring retrieved candidates | Improving RAG precision |

"B" = billions of **parameters**. Bigger is generally more capable and more
expensive; the engineering question is *smallest model that passes your eval*.

## Dense vs Mixture of Experts (MoE)

- **Dense model**: every parameter is used for every token. Simple, predictable
  memory use. Example: a dense 8B model loads ~8B weights.
- **Mixture of Experts ([MoE](../GLOSSARY.md#moe-mixture-of-experts))**: many specialist sub-networks ("experts"); a
  router activates only a few per token. Example: a "235B-A22B" MoE has 235B
  total parameters (all must fit in memory) but only ~22B *active* per token
  (so it computes like a 22B model). MoE trades memory for speed/quality.

## Base vs instruct vs reasoning

| Variant | Trained to | Example behavior |
|---------|-----------|------------------|
| **Base model** | Continue text | Prompted with a question, may generate more questions |
| **Instruct / chat model** | Follow instructions (Supervised [Fine-Tuning](../GLOSSARY.md#fine-tuning) ([SFT](../GLOSSARY.md#sft-supervised-fine-tuning)) + preference tuning) | Answers the question, follows format |
| **Reasoning model** | Think step-by-step before answering (often trained with Reinforcement Learning (RL)) | Long internal chain-of-thought, better hard math/code, slower and pricier |

> Practical note: "thinking" modes can help open-ended reasoning but hurt
> strict tool-calling JSON (JavaScript Object Notation) output and latency.
> Measure on *your* task; see [09 Evaluation](09-evaluation-safety-observability.md).

## Open-weight vs closed

- **Open-weight**: weights are downloadable (e.g. Qwen, Llama, Mistral, Gemma
  families) under a license — check it: Apache 2.0 and MIT are permissive;
  some licenses restrict commercial use, size, or distillation. You can run,
  fine-tune, and ship them yourself.
- **Closed / proprietary**: only an [API](../GLOSSARY.md#api-application-programming-interface). You get frontier capability and zero
  ops; you accept pricing, data-policy, deprecation, and lock-in risk.
  See [10 Providers](10-providers-and-ecosystem.md).

"Open-weight" ≠ "open-source": training data and code may not be published.

## Local vs cloud vs hybrid

| Dimension | Local (your hardware) | Cloud / provider API | Hybrid router |
|-----------|----------------------|----------------------|---------------|
| Privacy | Data never leaves | Data leaves under provider policy | Sensitive → local |
| Marginal cost | ~Electricity | Per-token pricing | Optimize per task |
| Latency | No network; limited by your GPU | Network + queue; big GPUs | Best of both |
| Capability ceiling | Your [VRAM](../GLOSSARY.md#vram-video-ram) (Video RAM) | Frontier models | Escalate hard cases |
| Offline | Yes | No | Degrades gracefully |
| Ops burden | You | Provider | You (the router) |

**Hybrid routing** example: a code-review station sends routine diffs to a
local 4B SLM; diffs touching concurrency or security escalate to a cloud
frontier model; a deterministic verifier checks both outputs the same way.

```mermaid
flowchart LR
    Task["Task arrives"] --> Router{"Router: difficulty, privacy, budget"}
    Router -->|routine / private| Local["Local SLM on laptop GPU"]
    Router -->|hard / long context| Cloud["Cloud frontier LLM via API"]
    Local --> Verify["Deterministic verifier + eval gate"]
    Cloud --> Verify
    Verify -->|pass| Accept["Accept result"]
    Verify -->|fail| Escalate["Escalate or ask human"]
```

## Decision table: choosing a model

| Ask | If yes → | If no → |
|-----|----------|---------|
| Must data stay on-device? | Local open-weight | Cloud is allowed |
| Is the task narrow with a checkable output? | SLM + schema + verifier | Larger instruct/reasoning model |
| Context > ~64K tokens routinely? | Cloud long-context or RAG first | Local SLM is viable |
| Latency budget < 1s first token, offline? | Local | Either |
| Volume huge and repetitive? | Local or small cloud model + caching | Frontier model per call is fine |

## Worked example: code-review station, 4B local vs cloud frontier

Scenario: review every pull request diff for seeded defect classes
(null handling, async misuse, injection, race conditions).

- **Local 4B SLM (Qwen-class), 8GB laptop GPU, Q4_K_M quantization, 16K
  context:** ~80 tokens/second, zero per-token cost, code never leaves the
  machine. On a 10-case seeded-defect eval it might catch 5/10 — strong on
  surface defects, weak on concurrency reasoning.
- **Cloud frontier model:** catches more subtle defects, handles whole-repo
  context, but every diff leaves the machine and costs per token; latency
  varies with provider load.
- **Principal answer:** don't choose by vibes — build the eval first
  ([09](09-evaluation-safety-observability.md)), run both, then route:
  local-first for routine diffs, escalate concurrency/security diffs, and
  fine-tune the SLM on the defect classes it misses
  ([05](05-training-and-fine-tuning.md)). Track **tokens per accepted change**,
  not tokens per call ([08](08-architecture-and-design-patterns.md)).

## Worked example and failure modes

A code-review feature handles 200 diffs/day. A cloud frontier model at ~$0.04/review costs $8/day and catches 8/10 seeded defects. A local 4B SLM costs ~$0 marginal, runs offline, catches 5/10 — missing both concurrency defects. Routing sends routine diffs local-first and escalates concurrency/security diffs (about 15%) to the cloud: ~$1.20/day, blended catch rate near the frontier model, and code never leaves the laptop for 85% of reviews. Measure tokens per accepted review, not per call.

Routing only works with a measured escalation rule: confidence, task class, or verifier disagreement — never vibes. Log every escalation with its reason; if escalations creep from 15% to 40%, either the local model regressed or the task mix changed, and both are worth knowing. Re-run the comparison quarterly, because both size classes improve and last quarter's routing table quietly becomes this quarter's waste.

| Symptom | Cause | Fix |
|---|---|---|
| Cloud bill surprises | No routing, retries, or token budgets | Local-first cascade; per-task caps; cache |
| Local model "too dumb" | Wrong size class for the task | Eval per defect class; escalate weak classes |
| MoE model won't fit | Total params drive memory, not active | Size by total weights + KV cache |
| Vendor lock-in pain | Proprietary APIs/prompts everywhere | OpenAI-compatible layer; portable prompts/evals |

**Next:** [03 Hardware](03-hardware.md) · **Related:** [10 Providers](10-providers-and-ecosystem.md)
