# Anatomy of a Training Run

## Start with an analogy

Training is teaching with flashcards. Show an example, let the model guess, measure how wrong it was, nudge the adapter slightly toward right. Repeat a few thousand times.

That measured wrongness is the [loss](../../../GLOSSARY.md#loss). Everything in this page is about nudging well: not too hard, not too soft, not too long.

![Circular training loop: batch, forward, loss, backward, update, checkpoint](../../../assets/training-loop-circle.svg)

![Loss curve falling over training steps](../../../assets/training-loss.gif)

## The knobs, in plain words

| Knob | Plain meaning | Laptop [SLM](../../../GLOSSARY.md#slm-small-language-model) starting point |
|---|---|---|
| [Learning rate](../../../GLOSSARY.md#learning-rate) | Size of each nudge | 1e-4 to 2e-4 for [LoRA](../../../GLOSSARY.md#lora-low-rank-adaptation); 1e-5–2e-5 full FT |
| [Epoch](../../../GLOSSARY.md#epoch) | One full pass over the dataset | 2–3 epochs; more invites memorization |
| Batch size | Examples per nudge | 4–8 per step on 8 GB, times accumulation |
| Gradient accumulation | Fake a bigger batch by adding small ones | 4 steps × batch 4 = effective 16 |
| Sequence length | Longest example, in [tokens](../../../GLOSSARY.md#token) | 1,024–2,048 for most skill data |
| Warmup | Nudges start tiny, ramp up | 3–5% of steps; prevents early blowups |
| Schedule | Nudge size over time | Cosine decay to near zero |
| Weight decay | Gentle pull toward small weights | 0–0.1; often 0 for short LoRA runs |

Effective batch = per-device batch × accumulation × [GPUs](../../../GLOSSARY.md#gpu-graphics-processing-unit). Aim for 16–64 for [SFT (Supervised Fine-Tuning)](../../../GLOSSARY.md#sft-supervised-fine-tuning) of a small model. Too small and updates jitter; too big and you get few nudges per epoch.

**Packing** glues several short examples into one sequence so no compute is wasted on padding. With 300-token examples in a 2,048 window, packing can triple throughput. Good tools handle the attention masking so examples do not leak into each other.

## Reading the loss curve

Loss starts high — often 2–5 for a fresh adapter on a new format — and should fall smoothly, fast at first, then flattening. Healthy [QLoRA (Quantized Low-Rank Adaptation)](../../../GLOSSARY.md#qlora-quantized-low-rank-adaptation) runs on 2,000 examples commonly end around 0.2–0.6.

| Curve shape | Diagnosis | Fix |
|---|---|---|
| Smooth fall, gentle flattening | Healthy | Let it finish; judge on held-out eval |
| Falls to near 0 quickly | Memorizing ([overfitting](../../../GLOSSARY.md#overfitting)) | Fewer epochs, more diverse data, lower rank |
| Spikes upward mid-run | Bad batch or learning rate too high | Lower LR, check data outliers, gradient clipping |
| Flat from the start | Nothing learning | Alpha/rank scaling, wrong target modules, loss masked wrong |
| NaN (not a number) | Numerical blowup | Lower LR, check precision settings, bad rows |
| Train loss falls, eval loss rises | Overfitting | Stop earlier; the best checkpoint was behind you |

Loss is a speedometer, not the destination. A run can halve its loss and get worse at the job. The held-out gate decides — see [Evaluating an SLM](../evaluating-an-slm.md).

## Checkpoints: save the waypoints

Save a [checkpoint](../../../GLOSSARY.md#checkpoint) every 100–200 steps or each epoch. Disk is cheaper than re-running. Then evaluate checkpoints, not just the final one: the best model is often epoch 2 of 3. Keep the adapter, the exact config, the dataset version, and the seed together — that bundle is what makes a run reproducible.

## Fitting in 8 GB: the memory tricks

- **[Gradient checkpointing](../../../GLOSSARY.md#gradient-checkpointing)** — recompute activations during the backward pass instead of storing them. Costs ~30% speed, saves gigabytes. On 8 GB, usually worth it.
- **[FlashAttention](../../../GLOSSARY.md#flashattention)** — computes attention without materializing the giant score matrix. Less memory, more speed, exact same math.
- **Shorter sequences** — memory grows with sequence length; halving 4,096 → 2,048 frees real space if your data allows.
- **8-bit optimizers / paged optimizers** — shrink optimizer state for the adapter.

## Time math for a laptop

Worked example: 2,096 examples, average ~450 tokens packed, 3 epochs.

- Total tokens ≈ 2,096 × 450 × 3 ≈ **2.8 million tokens**.
- A laptop [GPU](../../../GLOSSARY.md#gpu-graphics-processing-unit) (RTX 5060 class, 8 GB) fine-tuning a 4B [QLoRA](../../../GLOSSARY.md#qlora-quantized-low-rank-adaptation) adapter processes roughly 2,500–4,000 tokens/second at sequence length 1,024–2,048.
- Time ≈ 2.8M ÷ 3,000 ≈ 16 minutes of pure compute; with checkpointing and eval pauses, **plan 20–40 minutes**.

That is coffee-break training, not overnight training. Which means you can afford the real workflow: train, evaluate on the frozen gate, fix the dataset, train again — several honest iterations in an evening.

## Before you press run

1. Smoke test first: 20 steps on a slice. Loss should fall. Adapter should save and reload.
2. Confirm the base model checkpoint is the one you think it is. Training on a different checkpoint than your baseline invalidates comparisons.
3. Log everything: config, data hash, seed, loss curve, eval scores per checkpoint.

> **3 things to remember**
> 1. LoRA recipe: LR 1e-4–2e-4, 2–3 epochs, effective batch 16–64, cosine decay.
> 2. Read the curve for health, but judge only on the held-out gate.
> 3. A 2k-example QLoRA run is ~30 minutes on a laptop. Iterate, don't agonize.

Deeper: [SFT vs preference tuning](sft-vs-preference-tuning.md) · [Lab 04: QLoRA fine-tune](../../../labs/04-qlora-fine-tune.md) · [Glossary](../../../GLOSSARY.md)
