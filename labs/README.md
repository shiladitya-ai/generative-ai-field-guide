# Labs

Hands-on, measurement-first exercises. Each lab ends with numbers you
measured on **your** hardware — because in generative AI, the difference
between a claim and a fact is a benchmark you ran yourself.

| Lab | You will build / measure | Time | Needs |
|-----|--------------------------|------|-------|
| [01 — Local inference benchmark](01-local-inference-benchmark.md) | [TTFT](../GLOSSARY.md#ttft-time-to-first-token) and tok/s across context lengths and quantizations; [VRAM](../GLOSSARY.md#vram-video-ram) vs the size calculator | 45–60 min | Ollama + one small model |
| [02 — [RAG](../GLOSSARY.md#rag-retrieval-augmented-generation) from scratch](02-rag-from-scratch.md) | Chunk → embed → retrieve → grounded answer with citations; retrieval quality by hand | 60–90 min | Python 3; Ollama optional |
| [03 — Agent loop with a verifier](03-agent-loop-with-verifier.md) | Tool-calling loop gated by schema validation, budgets, and a deterministic verifier | 60–90 min | Python 3; local model optional |
| [04 — QLoRA fine-tune](04-qlora-fine-tune.md) | Dataset with held-out evals → [QLoRA](../GLOSSARY.md#qlora-quantized-low-rank-adaptation) adapter → [GGUF](../GLOSSARY.md#gguf) → Ollama → gated comparison | Half a day | NVIDIA [GPU](../GLOSSARY.md#gpu-graphics-processing-unit) 8 GB+, Python, patience |

## How to use these labs

1. **Read the linked guide first** (each lab names it) — 10 minutes of
   concepts makes the measurements mean something.
2. **Fill the measurement table.** Predictions first, then results; the
   gap between them is where the learning is.
3. **Keep your numbers.** They become your personal baseline for every
   future model, quantization, or fine-tune decision — and, if you like,
   a pull request adding a results row for your hardware.
4. **Terms** are defined in the [Glossary](../GLOSSARY.md); examples you
   will run live in [examples/](../examples/README.md).

Suggested order: 01 → 02 → 03 → 04. Each assumes the previous one's
vocabulary, not its code.
