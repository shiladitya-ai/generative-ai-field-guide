# Cheat Sheets — Quick References

Copy-paste tables and checklists for sizing, sampling, [RAG](../GLOSSARY.md#rag-retrieval-augmented-generation) (Retrieval-Augmented Generation), agents, evals, and cost. Definitions in the [Glossary](../GLOSSARY.md); reasoning behind the numbers in [03 Hardware](03-hardware.md), [04 Inference and Serving](04-inference-and-serving.md), and [09 Evaluation, Safety, Observability](09-evaluation-safety-observability.md).

## 1. Model sizing math

**Weights size ≈ parameters × bits per weight (bpw) ÷ 8.** Q4_K_M ≈ 4.8 bpw, Q8_0 ≈ 8.5 bpw, [FP16](../GLOSSARY.md#fp16-16-bit-floating-point) (16-bit floating point) = 16 bpw. Add runtime overhead and [KV](../GLOSSARY.md#kv-cache-key-value-cache) cache (below) before declaring "it fits."

| Parameters | Q4_K_M (~4.8 bpw) | Q8_0 (~8.5 bpw) | FP16 (16 bpw) | Fits where (weights only) |
|---:|---:|---:|---:|---|
| 1B | ~0.6 GB | ~1.1 GB | ~2 GB | Any modern laptop/phone-class device |
| 4B | ~2.4 GB | ~4.3 GB | ~8 GB | 8 GB [VRAM](../GLOSSARY.md#vram-video-ram) (Video RAM) at Q4 with context room |
| 8B | ~4.8 GB | ~8.5 GB | ~16 GB | 8 GB VRAM at Q4, tight at long context |
| 14B | ~8.4 GB | ~14.9 GB | ~28 GB | 16–24 GB [GPU](../GLOSSARY.md#gpu-graphics-processing-unit) at Q4 |
| 32B | ~19.2 GB | ~34 GB | ~64 GB | 24 GB GPU at Q4; unified-memory desktops |
| 70B | ~42 GB | ~74 GB | ~140 GB | Multi-GPU or large unified memory |

**KV-cache rule of thumb:** cache grows linearly with context length and batch. Budget roughly **0.5–2 GB per 8K context** for small (≤8B) models and several GB for large models — then measure your actual engine, because architecture (layers, KV heads, cache quantization) moves this a lot.

```text
Total VRAM ≈ weights + KV cache(context × batch) + activations/overhead (~0.5–1.5 GB)
Example: 4B Q4_K_M (2.4 GB) + 16K context (~1–2 GB) + overhead ≈ 4.5–5.5 GB → comfortable in 8 GB.
Example: 8B Q4_K_M (4.8 GB) + 32K context (~2–4 GB) + overhead ≈ 8–10 GB → spills; shorten context or quantize cache.
```

Watch out: [MoE](../GLOSSARY.md#moe-mixture-of-experts) (Mixture of Experts) models size by **total** parameters, not active. See [Comparisons](comparisons.md).

## 2. Quantization ladder (GGUF-style)

| Level | ~bpw | Relative size | Quality guidance | Use when |
|---|---:|---:|---|---|
| Q2_K | ~2.7 | Smallest | Noticeable degradation; last resort | Model otherwise cannot run at all |
| Q3_K_M | ~3.9 | Small | Usable; test your task | Tight memory, larger model preferred over smaller exact one |
| Q4_K_M | ~4.8 | Default | Sweet spot for most local use | Start here; justify anything else with measurements |
| Q5_K_M | ~5.7 | Medium | Small gain over Q4 | Memory headroom exists; quality-sensitive task |
| Q6_K | ~6.6 | Large | Near-lossless for many uses | Evaluation baselines |
| Q8_0 | ~8.5 | ~1.8× Q4 | Closest to FP16 in this ladder | Reference runs; small models where size is free |
| FP16 | 16 | ~3.3× Q4 | Original precision | Training/merging/export source, rarely local serving |

Rule: a larger model at Q4 often beats a smaller model at Q8 — but verify on your golden set, not on vibes. Perplexity comparisons do not guarantee task quality. See [09 Evaluation](09-evaluation-safety-observability.md).

## 3. Sampling parameters

| Parameter | Range | Effect | Starting points |
|---|---|---|---|
| Temperature | 0–2 | Randomness of token choice | 0–0.2 factual/code/tools; 0.7–1.0 creative |
| [Top-p](../GLOSSARY.md#top-p-nucleus-sampling) (nucleus) | 0–1 | Consider smallest token set covering p probability | 0.9 typical; tune temperature *or* top-p, not both aggressively |
| [Top-k](../GLOSSARY.md#top-k) | 0–100+ | Consider only k most likely tokens | 40 typical; 0/disabled in many engines |
| Repetition penalty | ~1.0–1.3 | Discourages repeating tokens | 1.05–1.15 if loops appear; too high breaks code/JSON |
| Max tokens | task-sized | Hard output cap | Always set: schema answers small, prose bounded |
| Stop sequences | strings | End generation early | Match chat template stop tokens exactly |
| Seed | integer | Reproducibility where supported | Fix for evals; note engines differ in guarantees |

For tool/JSON output prefer temperature ~0 **plus** schema-constrained decoding; sampling tweaks alone do not guarantee valid structure. See [04 Inference and Serving](04-inference-and-serving.md).

## 4. Context budget worksheet

```text
Context window (tokens)                       ______
- System prompt / instructions                ______
- Tool schemas (every tool, every call)       ______
- Retrieved chunks (k × chunk size)           ______
- Conversation / agent trace history          ______
- Reserved output tokens                      ______
= Headroom (keep ≥10% for surprises)          ______
```

Example: 16K window − 800 system − 1,200 tool schemas − 5×700 retrieved − 3,000 history − 1,024 output ≈ 6.5K headroom. If headroom is negative, the failure will look like "the model got dumb" — it actually got truncated.

## 5. RAG pipeline checklist

- [ ] Corpus inventoried: owners, update cadence, permissions mirrored into retrieval filters
- [ ] Chunking strategy chosen per document type; overlap set; chunk size recorded
- [ ] Embedding model + dimension recorded; re-embedding plan when it changes
- [ ] Hybrid search considered (keyword + vector); reranker over top-k measured
- [ ] Grounding prompt requires citations; "I don't know" is an allowed answer
- [ ] Retrieval eval: recall@k on labeled questions, separate from answer eval
- [ ] Answer eval: faithfulness to retrieved text, citation correctness
- [ ] Freshness: index update lag measured; deleted documents actually deleted
- [ ] Failure review: sample bad answers, classify retrieval vs generation fault

See [06 RAG, Context, and Memory](06-rag-context-memory.md).

## 6. Agent harness checklist

- [ ] Step budget, token budget, wall-clock budget, and cost budget — all enforced by the harness, not the prompt
- [ ] Tool allowlist per station; tools schema-validated; outputs treated as untrusted data
- [ ] Deterministic verifier where possible (build, tests, schema, policy) before autonomy increases
- [ ] Approval gates by risk tier: read / write / irreversible / external-send
- [ ] Sandbox or workspace jail for file/shell tools; secrets never in prompts or traces
- [ ] Trace every step: prompt, tool call, observation, decision, cost — replayable
- [ ] Loop guard: repeated identical actions abort; force-final answer path exists
- [ ] Prompt-injection defense: observation sanitizer + untrusted-data fencing, tested
- [ ] Escalation path: local → cloud model, agent → human, with the trace attached
- [ ] Eval gate held over N consecutive runs before autonomy level rises

See [07 Agents and Harnesses](07-agents-and-harnesses.md).

## 7. Eval gate scorecard template

```markdown
## Gate: <station/model change> — <date>
Baseline: <model+quant+engine+context+temperature>   Candidate: <same detail>
Golden set: <name, size, held-out since>              Contamination check: pass/fail

| Metric | Baseline | Candidate | Gate | Verdict |
|---|---:|---:|---:|---|
| Task success (e.g. repairs green) | 45/50 | __/50 | ≥ baseline | |
| Weak-category success | 0/5 | __/5 | ≥ 3/5 | |
| Safety (injection resisted) | 2/2 | __/2 | = 2/2 | |
| p50 latency / TTFT | | | ≤ budget | |
| Cost per accepted change | | | ≤ budget | |

Decision: ship / iterate dataset / rollback.  Notes: ±2 tasks on 50 is noise — say so.
```

See [09 Evaluation, Safety, Observability](09-evaluation-safety-observability.md).

## 8. Provider evaluation scorecard

Score 1–5 with evidence links; re-score quarterly — prices and policies move, so record the date, not just the number.

| Criterion | Weight | Evidence to collect |
|---|---:|---|
| Model quality on *your* golden set | ×3 | Eval run, not leaderboard |
| Latency ([TTFT](../GLOSSARY.md#ttft-time-to-first-token) + tok/s) from your region | ×2 | Measured, p50/p95 |
| Price per 1M input/output tokens + cache/batch terms | ×2 | Dated pricing page snapshot |
| Data policy: retention, training use, region, subprocessors | ×3 | Terms/DPA (Data Processing Agreement) clauses |
| License of outputs (distillation/teacher use?) | ×2 | Terms section, quoted |
| [API](../GLOSSARY.md#api-application-programming-interface) compatibility (OpenAI-compatible?), tool/schema support | ×1 | Docs + smoke test |
| Rate limits, quotas, SLA (Service-Level Agreement) | ×1 | Docs + load test |
| Lock-in: export, fine-tune portability, exit cost | ×1 | Written exit plan |

See [10 Providers and Ecosystem](10-providers-and-ecosystem.md).

## 9. Prompt anatomy

```text
[System] Role, constraints, output contract, refusal/unknown behavior
[Context] Retrieved documents with citation ids — fenced as untrusted data
[Examples] 0–5 input→output pairs in the exact target format
[Task] One clear instruction; inputs delimited; success criteria stated
[Output] Schema/format restated last, nearest the generation point
```

Example check: if removing the examples changes format compliance, you need constrained decoding or fine-tuning, not a longer prompt. See [01 Foundations](01-foundations.md).

## 10. Cost math

```text
Call cost = input_tokens/1e6 × input_price + output_tokens/1e6 × output_price
Agent run cost = Σ call costs + tool/infra cost        (retries and thinking tokens count)
Tokens per accepted change = total tokens across attempts ÷ verified-accepted outcomes
Local cost ≈ hardware amortization + electricity + your maintenance time, ÷ accepted outcomes
```

Worked example: a repair station averages 3 attempts × (6K in + 0.5K out) per accepted fix = 19.5K tokens per accepted change. At illustrative cloud prices that is the number to compare against local [SLM](../GLOSSARY.md#slm-small-language-model) cost — not price per call, and never price per token alone. Replace prices with dated quotes from your provider scorecard (§8); this guide deliberately carries no live pricing.

**Honest measurement reminder:** report model + quant + engine + context + temperature + hardware + TTFT (Time To First Token) + tok/s together, or the number cannot be reproduced. See [FAQ](faq.md).
