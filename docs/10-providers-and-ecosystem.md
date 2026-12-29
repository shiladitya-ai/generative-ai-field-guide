# 10 · Providers and Ecosystem


> **In simple words:** Choosing a provider is hiring a supplier: check quality, speed, price, privacy, license, and how hard it is to leave.

> Terms in **bold** are defined in the [Glossary](../GLOSSARY.md).
> This doc teaches *how to evaluate*; it deliberately avoids prices and
> rankings that go stale. Always check current provider docs/terms.

```mermaid
flowchart TD
    APP["Your application / agent harness"] --> GW["Model gateway / router<br/>(one internal contract)"]
    GW --> LOCAL["Local runtime<br/>(Ollama / llama.cpp / vLLM)"]
    GW --> AGG["Inference aggregator<br/>(many open-weight models, one API)"]
    GW --> CLOUD["Cloud platform<br/>(Azure / AWS / GCP model catalogs)"]
    GW --> LAB["Frontier lab API<br/>(closed models, direct)"]
    LOCAL --> EVAL["Same eval gate for every route<br/>(quality, latency, cost, license, data policy)"]
    AGG --> EVAL
    CLOUD --> EVAL
    LAB --> EVAL
```

## The landscape, by category

| Category | What they sell | Examples (illustrative) | Watch |
|----------|---------------|------------------------|-------|
| **Frontier labs** | Their own closed models via [API](../GLOSSARY.md#api-application-programming-interface) (Application Programming Interface) | OpenAI, Anthropic, Google DeepMind | Capability, terms on training use, deprecation policy |
| **Cloud platforms** | Models + infra + compliance in your cloud tenant | Microsoft Azure AI Foundry, AWS Bedrock, Google Vertex AI | Data residency, IAM (Identity and Access Management), private networking |
| **Inference providers / aggregators** | Many open-weight models behind one API | OpenRouter, Together, Fireworks, Groq | Which upstream actually serves you; data-collection settings; routing transparency |
| **Local runtimes** | Run open-weight models yourself | Ollama, llama.cpp, LM Studio, [MLX](../GLOSSARY.md#mlx), [vLLM](../GLOSSARY.md#vllm) | Hardware fit ([03](03-hardware.md)), license of the model |
| **Model/data hubs** | Weights, datasets, evals, demos | Hugging Face | License per artifact, provenance, security scanning |
| **Tooling ecosystem** | Orchestration, evals, observability, [MCP](../GLOSSARY.md#mcp-model-context-protocol) (Model Context Protocol) servers | LangChain/LangGraph, Semantic Kernel, [OpenTelemetry](../GLOSSARY.md#opentelemetry) | Abstraction cost vs lock-in |

## Provider evaluation checklist

Score each candidate on *your* workload, not their leaderboard:

1. **Capability on your eval**: run your golden set ([09](09-evaluation-safety-observability.md)).
   A model that's 2 points better globally can be worse on your station contract.
2. **Latency**: [TTFT](../GLOSSARY.md#ttft-time-to-first-token) (Time To First Token) and tok/s at your prompt sizes,
   p50/p95, streaming support, rate limits at your tier.
3. **Cost structure**: input vs output token price, cached-input price,
   batch discounts, minimums — compute **cost per accepted outcome**, and
   re-check prices at decision time (they change).
4. **Data policy**: retention, training on your data (opt-in/out), residency,
   subprocessors, deletion, compliance certifications you actually need.
5. **License / terms**: can you use outputs commercially? Distill into your
   own model ([05](05-training-and-fine-tuning.md))? Publish derivatives?
6. **Compatibility**: OpenAI-compatible API? Tool calling, structured output,
   embeddings — the features your harness depends on, verified by tests.
7. **Lock-in & exit**: prompts/evals portable? Model version pinning and
   deprecation notice? Can you route to a second provider via your gateway
   ([08](08-architecture-and-design-patterns.md))?
8. **Reliability**: uptime history, error semantics, retry/idempotency,
   support path when production breaks at 2 a.m.

## Example evaluation table (structure only — fill with your measurements)

| Criterion | Provider A | Provider B | Local [SLM](../GLOSSARY.md#slm-small-language-model) |
|-----------|-----------|-----------|-----------|
| Golden-set score (repair /50) | measured | measured | measured |
| p95 TTFT at 8K prompt | measured | measured | measured |
| Cost per accepted change | computed | computed | ~electricity |
| Data retention / training use | per terms, dated | per terms, dated | none leaves device |
| Distillation allowed? | per terms | per terms | per model license |
| OpenAI-compatible + tools + schema | tested Y/N | tested Y/N | tested Y/N |
| Exit cost | notes | notes | none |

Date every row. An undated provider claim in a design doc is a future incident.

## Worked example: choosing a teacher-data provider

Need: ~2,000 synthetic training examples from an open-weight teacher.
Checklist applied: teacher license permits distillation (Apache 2.0 model);
aggregator lets you pin the upstream provider and set data-collection to
deny; OpenAI-compatible API so the generation script is portable; hard cost
cap in the script ($5 stop) with resume/dedupe so a crash doesn't re-bill;
pilot 20 examples and verify against station contracts before the full run.
Capability was the *last* criterion checked, not the first — licensing and
data policy were the gates.

**Back to:** [Docs index](README.md) · [Glossary](../GLOSSARY.md) · [Examples](../examples/README.md)
