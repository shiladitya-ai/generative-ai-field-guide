# FAQ — Frequently Asked Questions

Short answers, deeper links. Terms in the [Glossary](../GLOSSARY.md); tables in [Comparisons](comparisons.md) and [Cheat Sheets](cheat-sheets.md).

## Getting started

### 1. Will a 4B model fit in 8 GB of VRAM (Video RAM)?
Yes, comfortably at Q4_K_M: weights ≈ 2.4 GB, plus [KV](../GLOSSARY.md#kv-cache-key-value-cache) cache and overhead ≈ 4.5–5.5 GB total at 16K context. An 8B at Q4_K_M (~4.8 GB weights) also fits but gets tight at long context. Do the math in [Cheat Sheets §1](cheat-sheets.md) and [03 Hardware](03-hardware.md).

### 2. What do "4B", "Q4_K_M", and "16K context" actually mean?
4B = ~4 billion parameters. Q4_K_M = a ~4.8-bits-per-weight quantization of those parameters. 16K context = the model can attend to ~16,000 tokens of input plus output combined. All three decide fit and quality together — see the [Glossary](../GLOSSARY.md).

### 3. Local or cloud — where do I start?
Start cloud for breadth (no hardware, frontier quality) and local for privacy, volume, and learning how models really behave. Most serious systems end hybrid with a router. Decision table: [Comparisons §2](comparisons.md).

### 4. Open-weight vs open-source — is there a difference?
Yes. Open-weight means the trained weights are downloadable; training data, code, and recipe may stay closed, and the license may restrict use. Open-source implies the fuller package. Always read the model license, not the marketing label. See [10 Providers and Ecosystem](10-providers-and-ecosystem.md).

### 5. Which model should I use?
The one that passes *your* golden set within your latency/cost/privacy budget — there is no durable universal ranking, and this guide intentionally carries none. Build a 30–50 task eval first ([09 Evaluation](09-evaluation-safety-observability.md)), then audition candidates.

## Running models

### 6. Why is local inference sometimes slower — and sometimes faster — than cloud?
Slower: consumer [GPU](../GLOSSARY.md#gpu-graphics-processing-unit) memory bandwidth caps tokens/second, and big models spill to RAM (Random-Access Memory). Faster: no network round trip, no queue, small model, short prompt — time to first token can beat a distant [API](../GLOSSARY.md#api-application-programming-interface) (Application Programming Interface). Measure [TTFT](../GLOSSARY.md#ttft-time-to-first-token) (Time To First Token) and tok/s separately; they fail for different reasons.

### 7. How do I measure TTFT and tok/s honestly?
Record model + quantization + engine + context length + temperature + hardware + prompt size, run warm (after first load), report median of several runs, and separate prefill (prompt processing) from decode (generation). A tok/s number without that context cannot be reproduced. See [04 Inference and Serving](04-inference-and-serving.md).

### 8. Why does temperature 0 still produce different outputs?
Greedy decoding is deterministic in exact arithmetic, but GPU kernels use floating-point reductions whose order can vary with batching and hardware, flipping near-tie tokens. Provider-side batching and silent model updates add more variance. Temperature 0 reduces variance; it does not promise bit-identical output across runs or machines.

### 9. Q4 or Q8 — can I tell the difference?
Often not on chat; sometimes on exacting tasks (code patches, structured output, math). Q8 costs ~1.8× the memory of Q4_K_M. Decide with your golden set: if Q4 passes the gate, the saved memory buys context or a bigger model. Ladder: [Cheat Sheets §2](cheat-sheets.md).

### 10. My model got worse with a longer context. Why?
Attention dilutes over more tokens, relevant text gets buried mid-context, and truncation may silently drop instructions. Long context is capacity, not comprehension. Prefer retrieval of the right 5 chunks over dumping 200K tokens. See [06 RAG, Context, and Memory](06-rag-context-memory.md).

### 11. Why do JSON (JavaScript Object Notation) tool calls fail on small models?
The model must simultaneously reason, remember the schema, and emit exact syntax — small models drop fields, add prose, or leak reasoning text. Fixes that work: schema-constrained decoding, thinking off for tool stations, small output caps, schema-shaped prompt packs, and a validator with one repair retry. See [07 Agents and Harnesses](07-agents-and-harnesses.md).

## RAG and knowledge

### 12. RAG (Retrieval-Augmented Generation) or fine-tuning?
[RAG](../GLOSSARY.md#rag-retrieval-augmented-generation) for knowledge that changes or needs citations; fine-tuning for stable behavior/format/skill; prompt engineering first for both. They compose — retrieve facts, fine-tune the answer shape. Full table: [Comparisons §5](comparisons.md).

### 13. My RAG answers are wrong. Is the model bad?
Usually retrieval is. Check recall@k: was the right chunk retrieved and ranked into the prompt? Classify failures as retrieval vs generation before touching the model. Checklist: [Cheat Sheets §5](cheat-sheets.md).

### 14. Do I need a vector database?
Not at first. An in-process index or your existing database with a vector extension handles tens of thousands of chunks with simpler operations. Adopt a dedicated/managed store when measurements — recall, latency, filtering, scale — demand it. Categories: [Comparisons §8](comparisons.md).

### 15. How big should chunks be?
Start 256–1,024 tokens with overlap, aligned to document structure (headings, sections) rather than blind character counts, then tune against retrieval evals. Too small loses context; too large dilutes relevance and burns context budget.

## Training and fine-tuning

### 16. How many examples do I need for QLoRA (Quantized Low-Rank Adaptation)?
Hundreds can smoke-test plumbing; ~1,000–5,000 curated, schema-exact examples is a realistic first real run for a narrow station. Quality and format fidelity beat raw count, and a held-out golden set matters more than either. See [05 Training and Fine-Tuning](05-training-and-fine-tuning.md).

### 17. Can I train on outputs from a cloud model?
Only if that provider's terms and the model license permit distillation/derivative training — many closed providers prohibit it, and employer tooling adds its own restrictions. License-clean path: open-weight teachers whose license permits it (for example Apache-2.0-licensed models), with provider output terms checked in writing. When in doubt, do not train on it.

### 18. What is dataset contamination and why does it matter?
Training on your evaluation set (or near-duplicates) inflates scores and destroys the gate's meaning. Keep golden/eval sets held out from day one, deduplicate against them, and treat any leak as invalidating the result. See [09 Evaluation](09-evaluation-safety-observability.md).

### 19. My fine-tune got worse at everything else. What happened?
Catastrophic forgetting or overfitting: too many epochs, too-high learning rate, or data too narrow. Lower epochs/LR, mix general instruction data, prefer [LoRA](../GLOSSARY.md#lora-low-rank-adaptation)/QLoRA adapters you can dial back, and gate on both target and regression sets.

### 20. LoRA, QLoRA, or full fine-tuning on an 8 GB GPU?
[QLoRA](../GLOSSARY.md#qlora-quantized-low-rank-adaptation) — it exists for exactly this constraint. LoRA if the base fits comfortably in higher precision; full fine-tuning needs far more memory and data than a laptop station justifies. Table: [Comparisons §10](comparisons.md).

## Agents and architecture

### 21. What breaks first in agents?
Stopping. Loops, repeated tool calls, and unbounded token spend — followed by tool misuse and prompt injection through observations. Budgets, loop guards, schema validation, deterministic verifiers, and traces are harness responsibilities, not prompt requests. Checklist: [Cheat Sheets §6](cheat-sheets.md).

### 22. Agent, workflow, or chatbot?
Chatbot to answer, workflow when steps are known, agent when the path depends on intermediate results. Autonomy is earned per station behind a verifier and an eval gate. See [Comparisons §9](comparisons.md).

### 23. MCP (Model Context Protocol) or plain function calling?
Function calling for one app's own tools; [MCP](../GLOSSARY.md#mcp-model-context-protocol) when tools should be reusable across clients/models or come from third parties. Remember an MCP server is code execution — allowlist and sandbox it. See [Comparisons §12](comparisons.md).

### 24. How do I stop prompt injection?
You do not stop it with a sterner system prompt. Treat tool/document output as untrusted data: fence it, sanitize it deterministically, least-privilege the tools, require approval for irreversible actions, and test with injection evals. See [09 Evaluation, Safety, Observability](09-evaluation-safety-observability.md).

### 25. When should a human approve an agent action?
By risk tier: reads auto, writes logged, irreversible/external actions approved — until that station holds its eval gate over many consecutive runs. Approval fatigue is real; spend human attention where consequence lives. See [08 Architecture and Design Patterns](08-architecture-and-design-patterns.md).

## Cost, providers, and careers

### 26. When is cloud cheaper than local?
Low or spiky volume, frontier quality required, no suitable GPU owned, or your maintenance time is the real cost. Local wins at sustained high volume on narrow tasks, strict privacy, or offline needs. Compare cost per *accepted outcome*, including retries. Math: [Cheat Sheets §10](cheat-sheets.md).

### 27. How do I avoid provider lock-in?
OpenAI-compatible API surface where possible, your own eval set as the portability test, prompts/schemas in version control, data export verified, and a written exit plan scored in the provider scorecard ([Cheat Sheets §8](cheat-sheets.md)). See [10 Providers and Ecosystem](10-providers-and-ecosystem.md).

### 28. What should I learn first to build AI systems as an engineer?
Tokens/embeddings/transformers at concept level, one local model end-to-end, RAG with evals, one agent loop with tools and budgets, then architecture patterns. The four learning paths in [docs/README.md](README.md) sequence it.

### 29. Do I need deep math to be effective?
For building systems: enough linear algebra/probability intuition to reason about embeddings, sampling, and loss curves. For training frontier models: yes, substantially more. Most principal-level AI engineering is systems, data, evals, and architecture — see [01 Foundations](01-foundations.md).

### 30. How do I keep up without drowning?
Follow primary sources (papers, specs, release notes) over commentary, keep a glossary habit — every new term gets a definition and an example — and build one small thing per concept. [References](references.md) is the reading shelf; this field guide is the notebook.
