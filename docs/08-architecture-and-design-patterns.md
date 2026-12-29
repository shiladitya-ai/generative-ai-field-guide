# 08 · Architecture and Design Patterns


> **In simple words:** Good AI architecture is boring on purpose: small parts, clear contracts, a router, a verifier, and a cost budget.

> Terms in **bold** are defined in the [Glossary](../GLOSSARY.md).

![Reference architecture: router, stations, verifier, gateway, observability, and cost budget](../assets/guide-architecture.svg)

## Reference architectures

### A. Local-first (single user, private)
```mermaid
flowchart LR
    UI["Desktop / CLI (Command-Line Interface) UI"] --> Harness["Agent harness: policy, budgets, trace"]
    Harness --> Local["Local SLM via Ollama / llama.cpp"]
    Harness --> Tools["Local tools + MCP servers"]
    Harness --> Store["Local store: traces, memory, evals"]
```
Example: SpindleHarness — C#/.NET harness core, Python ML lab, TypeScript/React
control plane, model on an 8GB laptop [GPU](../GLOSSARY.md#gpu-graphics-processing-unit). Zero marginal cost, full privacy.

### B. Cloud AI feature (multi-user product)
Client → [API](../GLOSSARY.md#api-application-programming-interface) gateway (auth, rate limits) → orchestration service →
provider [LLM](../GLOSSARY.md#llm-large-language-model) API + [RAG](../GLOSSARY.md#rag-retrieval-augmented-generation) service + tool services → observability (traces, cost).
Key concerns: per-tenant budgets, prompt/version management, provider failover.

### C. Hybrid router / gateway
One internal gateway fronts local models and multiple providers behind an
OpenAI-compatible API. Routing policy decides per request by task type,
privacy class, latency budget, and cost. Example: classification → local [SLM](../GLOSSARY.md#slm-small-language-model);
architecture review → frontier cloud; provider outage → fallback provider.
The gateway is where caching, redaction, and cost accounting live — once,
not per feature team.

### D. RAG service
Ingestion pipeline (parse → chunk → embed → index, with permission metadata)
decoupled from query path (hybrid retrieve → rerank → ground → cite).
See [06](06-rag-context-memory.md). Scale ingestion and query independently;
version the index like code.

### E. Agent platform / control plane
Stations/agents registered with contracts; control plane manages model
routing, [MCP](../GLOSSARY.md#mcp-model-context-protocol) (Model Context Protocol) servers, approvals, eval gates,
schedules/triggers, and audit. Programmatic parity: UI, CLI, REST
(Representational State Transfer) API, and MCP expose the same operations
with the same security checks.

## Patterns catalog

| Pattern | Problem → solution | Example |
|---------|-------------------|---------|
| **Router** | One model for everything is wasteful → classify and dispatch | Easy diffs local, hard diffs cloud |
| **Cascade** | Try cheap first, escalate on low confidence/failure | SLM answer → verifier fail → frontier retry |
| **Verifier-gated autonomy** | Model output untrusted → deterministic gate decides | Build+tests must pass before patch applies |
| **Schema-constrained tools** | Free text breaks parsers → constrained decoding + validation | Tool JSON guaranteed parseable ([04](04-inference-and-serving.md)) |
| **Eval gate** | "Seems better" ships regressions → pre-committed thresholds in CI | Repair ≥45/50 or merge blocked |
| **Prompt versioning** | Prompt edits are code changes → version, review, A/B | `review-prompt v7` with changelog + eval delta |
| **Canary / shadow** | New model risk → run on % of traffic or shadow-copy first | Shadow new SLM for a week, compare gates |
| **Cost budgets** | Runaway loops → hard caps per run/user/day | 100K tokens, $1, 20 steps per agent run |
| **Tokens per accepted change** | Cost per call misleads → cost per *verified outcome* | Cheap model with 3 retries can cost more than frontier once |
| **Untrusted-data fencing** | Tool/doc text injects instructions → delimit + sanitize + policy | Retrieved docs wrapped as data, never instructions |
| **Handoff packet** | Stations lose context → typed artifact between stations | Plan + acceptance criteria + evidence links |
| **Resumable runs** | Long jobs crash → checkpoint state, verified mid-pipeline entry | Resume at review station, skip verified repair |

## Anti-patterns

- **Prompt-and-pray**: no schema, no verifier, no eval — demo-grade only.
- **Big-model-everywhere**: frontier model for classification; cost and latency explode.
- **Agent without budget**: unbounded loop, unbounded bill.
- **Training on the eval set**: contamination ([05](05-training-and-fine-tuning.md)).
- **Memory without governance**: ever-growing, uninspectable, poisonable.
- **Provider lock-in by accident**: proprietary [APIs](../GLOSSARY.md#api-application-programming-interface) everywhere, no gateway,
  no export path for prompts/evals/data.
- **Human approval theater**: approving what no human can realistically review
  (10,000-line diffs). Make artifacts reviewable or automate the gate.

## Decision records

Record significant choices as **Architecture Decision Records (ADRs)**:
context, decision, alternatives, consequences, revisit trigger. Example ADR:
"Local-first routing for code review — context: code cannot leave laptops;
decision: SLM-first cascade; consequence: concurrency defects escalate;
revisit when SLM review eval ≥8/10." Use `templates/adr-template.md`.

## Worked example and failure modes

A support platform routes 10k tickets/day: a classifier station sends 70% to a local SLM with RAG ($0.001/ticket), 25% to a cloud model ($0.02), and 5% to humans. Blended cost ≈ $0.006/ticket versus $0.02 all-cloud — a 70% saving — while a verifier station checks citations before sending and a gateway enforces rate limits, [PII](../GLOSSARY.md#pii-personally-identifiable-information) redaction, and per-tenant budgets. Every station logs tokens, latency, and outcome, so cost per resolved ticket is a dashboard number, not a guess.

Design for the change you know is coming: model swaps, provider exits, and autonomy increases. Contracts between stations (typed inputs, acceptance criteria, budgets) are what make those changes local instead of archaeological. If replacing the model requires rewriting prompts in five places and re-tuning thresholds by feel, the architecture — not the model — is the bottleneck, and the next investment should go there.

| Symptom | Cause | Fix |
|---|---|---|
| One mega-prompt does everything | No station contracts | Split plan/act/verify; typed handoffs |
| Costs scale with retries | No budget/idempotency design | Caps, backoff, idempotency keys |
| Can't debug bad outputs | No traces across stations | End-to-end tracing with prompt versions |
| Provider outage = product outage | Single dependency | Router with fallback; degrade gracefully |

**Next:** [09 Evaluation, Safety, Observability](09-evaluation-safety-observability.md)
