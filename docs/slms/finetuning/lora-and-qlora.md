# LoRA and QLoRA: Training on a Laptop GPU

## Start with an analogy

Full fine-tuning is rewriting the whole textbook. Every page changes. You need a big desk, many pencils, and a second copy of the book to compare against.

[LoRA (Low-Rank Adaptation)](../../../GLOSSARY.md#lora-low-rank-adaptation) is sticky notes. The textbook stays untouched. You train only a thin layer of notes that steer how the book is read. The notes are tiny — often under 1% of the model's size.

[QLoRA (Quantized Low-Rank Adaptation)](../../../GLOSSARY.md#qlora-quantized-low-rank-adaptation) adds one trick: the textbook itself is printed in tiny type ([quantization](../../../GLOSSARY.md#quantization)) so it fits a small desk — your 8 GB [VRAM (Video RAM)](../../../GLOSSARY.md#vram-video-ram). You still write the sticky notes in normal size.

![LoRA matrices: frozen W plus thin trainable A and B whose product is the update](../../../assets/lora-matrices.svg)

![Memory anatomy: full fine-tuning versus QLoRA against an 8 GB VRAM limit](../../../assets/qlora-memory.svg)

![Animated: adapter matrices brighten as loss falls while the base stays frozen](../../../assets/lora-training.gif)

## The math, in plain words

Inside the model, each layer multiplies your text by a big grid of numbers, called a weight matrix. A grid might be 2,560 × 2,560 — about 6.5 million numbers, for one layer of one kind.

Full fine-tuning updates every number in every grid. [LoRA](../../../GLOSSARY.md#lora-low-rank-adaptation) freezes the grid and learns a **correction** made of two thin grids multiplied together: **A × B**. If the [rank](../../../GLOSSARY.md#lora-rank) is 16, A is 2,560 × 16 and B is 16 × 2,560. That is about 82,000 numbers instead of 6.5 million — 80 times fewer.

Why does thin work? Because the change you want — "answer in this format, judge code this way" — is a small nudge to behavior, not new knowledge. Small nudges live in a low-dimensional space. That is the whole insight.

Three knobs matter:

- **[Rank (r)](../../../GLOSSARY.md#lora-rank)** — thickness of the sticky notes. r=8 for style, r=16–32 for a real skill, r=64 when the task is hard and data is plentiful. Bigger rank, more capacity, more overfitting risk.
- **[Alpha](../../../GLOSSARY.md#lora-alpha)** — how loudly the notes speak. The correction is scaled by alpha ÷ r. A common setting is alpha = 2 × r. If training does nothing, alpha is often the reason.
- **Target modules** — which grids get notes. Attention grids only (q, k, v, o) is the classic start. Adding the [FFN (Feed-Forward Network)](../../../GLOSSARY.md#ffn-feed-forward-network) grids (gate, up, down) usually helps skill tasks. "All linear layers" is a safe default for small models.

## Why full fine-tuning does not fit, in numbers

Take a 4B model — 4 billion [parameters](../../../GLOSSARY.md#parameter). Training needs much more memory than running:

| Piece | Full fine-tune | [QLoRA](../../../GLOSSARY.md#qlora-quantized-low-rank-adaptation) |
|---|---|---|
| Base weights | 8 GB (2 bytes each, [BF16 (Brain Floating Point 16)](../../../GLOSSARY.md#bf16-brain-floating-point-16)) | ~2.3 GB (4-bit [NF4 (NormalFloat 4)](../../../GLOSSARY.md#nf4-normalfloat-4)) |
| Gradients (what to change) | 8 GB | ~0.1 GB (adapter only) |
| Optimizer state (Adam keeps 2 numbers per trainable weight) | 32 GB (8 bytes × 4B) | ~0.4 GB |
| Master weight copy | 16 GB | 0 (base frozen) |
| Activations + workspace | several GB | 1–3 GB |
| **Total** | **~64 GB** | **~4–6 GB** |

Full fine-tuning a 4B model wants a datacenter card. QLoRA fits your 8 GB laptop [GPU](../../../GLOSSARY.md#gpu-graphics-processing-unit) with room for a 2K–4K [context window](../../../GLOSSARY.md#context-window). That is not a small optimization. It is the difference between possible and not.

## The three QLoRA ingredients

1. **[NF4](../../../GLOSSARY.md#nf4-normalfloat-4) quantization.** Weights are stored at 4 bits using a number format shaped for how neural weights actually distribute. Quality loss is tiny. See [Quantization deep dive](../quantization-deep-dive.md).
2. **Double quantization.** Even the quantization bookkeeping gets quantized. Saves roughly another 0.4 bits per weight — about 200 MB on a 4B model.
3. **Paged optimizers.** If memory spikes, optimizer state pages out to system RAM instead of crashing the run. Slow beats dead.

The adapter itself trains in [BF16](../../../GLOSSARY.md#bf16-brain-floating-point-16), so learning stays precise even though the base is squeezed.

## Choosing settings by task

| Task | Rank | Targets | Notes |
|---|---|---|---|
| Format / style only | 8 | attention | 200–500 examples can be enough |
| One skill (repair, review, extract) | 16–32 | all linear | The sweet spot for most [SLM](../../../GLOSSARY.md#slm-small-language-model) work |
| Hard reasoning behavior | 32–64 | all linear | Needs thousands of good examples, watch [overfitting](../../../GLOSSARY.md#overfitting) |
| New language or domain vocabulary | 64+ or full FT | all linear + embeddings | LoRA alone may not stretch this far |

A 4B model at rank 16, all linear layers, trains roughly 30–40 million parameters — about 0.8% of the model. The saved [adapter](../../../GLOSSARY.md#adapter) file is around 130 MB. You can keep ten adapters for ten jobs and swap them like cartridges.

## Honest limits

- LoRA cannot easily teach facts the base never learned. That is [RAG](../../../GLOSSARY.md#rag-retrieval-augmented-generation) territory.
- Very high rank on tiny data memorizes instead of learning. Loss looks great. Held-out score tells the truth.
- The base model still sets the ceiling. A tuned 4B is a specialist, not a frontier model.

> **3 things to remember**
> 1. LoRA trains thin A×B corrections; the base stays frozen. Under 1% of parameters move.
> 2. QLoRA squeezes the frozen base to 4 bits, so a 4B model trains in ~5 GB instead of ~64 GB.
> 3. Rank 16–32, all linear layers, alpha = 2×rank is the starting recipe for skill tasks.

Deeper: [Dataset design](dataset-design.md) · [05 Training and Fine-Tuning](../../05-training-and-fine-tuning.md) · [Glossary](../../../GLOSSARY.md)
