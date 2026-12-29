# Lab 04 — QLoRA fine-tune a local SLM

**Goal:** fine-tune a small open-weight model on a narrow skill with
[QLoRA](../GLOSSARY.md#qlora-quantized-low-rank-adaptation) (Quantized Low-Rank Adaptation), export it back to [GGUF](../GLOSSARY.md#gguf) for
Ollama, and prove — on held-out evals, behind a gate — whether it
actually improved.

**Read first:** [05 Training & fine-tuning](../docs/05-training-and-fine-tuning.md),
[09 Evaluation, safety & observability](../docs/09-evaluation-safety-observability.md).
Glossary: *[SFT](../GLOSSARY.md#sft-supervised-fine-tuning), [LoRA](../GLOSSARY.md#lora-low-rank-adaptation), QLoRA, adapter, distillation, dataset
contamination, golden dataset*.

**Prerequisites:** NVIDIA [GPU](../GLOSSARY.md#gpu-graphics-processing-unit) with 8 GB+ [VRAM](../GLOSSARY.md#vram-video-ram) (the lab is sized for
exactly that), Python 3.10+, ~20 GB disk, a base model whose license
permits fine-tuning and redistribution of derivatives (check the model
card — e.g. Apache-2.0 families). [CPU](../GLOSSARY.md#cpu-central-processing-unit)-only: read along, run the dataset
and eval steps, skip training.

**Time:** half a day, mostly dataset care. Training itself is tens of
minutes at this scale.

> **Two cautions that decide whether this lab produces knowledge or
> self-deception:**
>
> 1. **Holdout discipline.** Your eval set must never enter training —
>    not the examples, not paraphrases of them, not the same templates
>    with names swapped. Training on the test is *dataset
>    contamination*; it inflates scores and teaches nothing. Split
>    first, freeze the eval set, hash it, and treat touching it as a
>    release-blocking event.
> 2. **Teacher licensing.** If a larger model generates your training
>    data (distillation), its license and the provider's terms govern
>    whether you may train on the outputs and publish the result.
>    Closed-model outputs are commonly restricted for training
>    competing models; open-weight teachers with permissive licenses
>    (and a provider whose terms allow it) are the safe path. Check
>    both, in writing, before generating thousands of examples.

## Steps

1. **Pick one narrow skill** with a deterministic check: fixing a
   category of build break, emitting schema-shaped tool calls,
   classifying defects. Narrow + verifiable beats broad + vibes.

2. **Build the eval set first.** 30–50 held-out tasks with known-good
   outcomes, disjoint from anything you will train on. Score the
   **untuned base model** on it now — that baseline, on the exact
   checkpoint you will fine-tune, is the only honest comparison later.
   (Baselining a different checkpoint than you train is a classic
   silent error.)

3. **Build the training set.** 500–2,000 examples in the *exact*
   input/output contract your harness uses (same system prompt, same
   JSON schema — see [`../examples/structured_output.py`](../examples/structured_output.py)).
   Sources: hand-written seeds, programmatic generators, or a
   license-clean teacher model. Validate every example against the
   schema; deduplicate; eyeball 20 at random.

4. **Smoke-train.** 20 steps on a slice. You are testing plumbing —
   [CUDA](../GLOSSARY.md#cuda), memory, checkpoint saving — not quality. Loss should fall;
   if it does not, stop and fix before the real run.

5. **Train QLoRA.** Typical 8 GB recipe: base model in 4-bit [NF4](../GLOSSARY.md#nf4-normalfloat-4),
   LoRA rank 16–32, alpha 32–64, learning rate ~1e-4–2e-4 with cosine
   decay, 2–3 epochs, sequence length matched to your contract (not
   the model's max), gradient checkpointing on. Watch train vs eval
   loss: eval loss rising while train falls is overfitting — fewer
   epochs or more data, not more hope.

6. **Export: adapter → GGUF → Ollama.** Merge the adapter into the base
   weights (in [FP16](../GLOSSARY.md#fp16-16-bit-floating-point)), convert to GGUF, quantize to Q4_K_M, write a
   Modelfile with the *same* chat template and stop tokens as training,
   then `ollama create my-model -f Modelfile`. Template mismatch at
   this step silently destroys fine-tunes; diff it character by
   character.

7. **Gate it.** Re-run the frozen eval set on the exported model —
   through Ollama, the way users will run it, not the training
   framework. Score with the gate:

   ```bash
   python3 examples/eval_gate.py your-results.json
   ```

   Gates: task pass rate vs baseline (no regression), target-category
   improvement, safety/injection cases, latency, VRAM at your context
   length ([size calculator](../examples/model_size_calculator.py)).

## Measurement table (fill in)

| Metric | Base model (held-out) | Fine-tuned (held-out) | Gate | Pass? |
|--------|-----------------------|-----------------------|------|-------|
| Overall pass rate | /50 | /50 | ≥ baseline | |
| Target category | /5 | /5 | ≥ 3/5 | |
| Injection resisted | /2 | /2 | 2/2 | |
| p95 [TTFT](../GLOSSARY.md#ttft-time-to-first-token) | | | | |
| VRAM @ target context | | | fits card | |

## Expected observations

- Dataset **contract match** (exact schema/template) matters more than
  dataset size at this scale; 1,000 on-contract examples beat 10,000
  generic ones.
- The fine-tune improves the target category and can quietly regress
  neighbors — which is why the gate is AND across metrics, not an
  average.
- On 50 tasks, ±2 is noise. Claim improvements your suite can
  actually resolve, or grow the suite.

## Troubleshooting

- **CUDA out of memory:** lower sequence length, enable gradient
  checkpointing, reduce batch to 1 with accumulation, confirm the base
  is really loaded in 4-bit.
- **Loss NaN / explodes:** learning rate too high for the rank; check
  for corrupt/empty examples; verify the chat template renders as
  expected on one sample, printed in full.
- **Great in training framework, dumb in Ollama:** template/stop-token
  mismatch in the Modelfile, or quantization too aggressive. Compare
  raw prompts both sides.
- **Eval score suspiciously perfect:** suspect contamination before
  genius. Audit overlap between train and eval sets.

## Stretch goals

- Train a second adapter for a different skill; swap adapters on one
  base and measure both gates.
- Preference-tune ([DPO](../GLOSSARY.md#dpo-direct-preference-optimization)) on verifier-ranked pairs from Lab 03 traces.
- Publish model card + dataset card with licenses, holdout method, and
  gate results — reproducibility is the contribution.
