# Merging and Export: From Adapter to Runnable Model

## Start with an analogy

Training produced sticky notes. Serving wants a finished book.

Merging writes the notes into the pages. Export prints the book in the format your reader — [Ollama](../../../GLOSSARY.md#ollama) or [llama.cpp](../../../GLOSSARY.md#llamacpp) — can open: [GGUF](../../../GLOSSARY.md#gguf), quantized to fit your desk.

![Merge flow: base weights plus adapter become merged model, quantized to GGUF, served by Ollama](../../../assets/merge-export-flow.svg)

## Step 1: Merge the adapter into the base

The [adapter](../../../GLOSSARY.md#adapter) is a small folder (~130 MB for a 4B at rank 16). Merging adds its A×B corrections into the base weights, producing a normal full model (~8 GB in [BF16 (Brain Floating Point 16)](../../../GLOSSARY.md#bf16-brain-floating-point-16)).

Two ways to serve, choose deliberately:

- **Merged model** — one artifact, simplest serving, works everywhere. You lose the ability to swap adapters.
- **Base + adapter at runtime** — some stacks load adapters dynamically. Handy for A/B tests and many specialists on one base; serving support is narrower.

For a published or shipped [SLM (Small Language Model)](../../../GLOSSARY.md#slm-small-language-model), merged is the default. Keep the unmerged adapter and base name recorded — merging is one-way, and you may want to re-merge at a different strength or combine adapters later.

Merge on [CPU](../../../GLOSSARY.md#cpu-central-processing-unit) with plenty of RAM (32 GB is comfortable for 4B–9B). Precision matters: merge in [BF16](../../../GLOSSARY.md#bf16-brain-floating-point-16)/FP16, not in the 4-bit form you trained against. Loading the base in 4-bit and merging into it bakes quantization error into your only copy.

## A cousin: merging whole models

[Model merging](../../../GLOSSARY.md#model-merging) averages or blends several fine-tuned models — a [model soup](../../../GLOSSARY.md#model-soup). Three specialists averaged can beat each ingredient, if they share a base and architecture. It is cheap to try and cheap to evaluate: merge, run the gate, keep or discard. It is not a substitute for training, and it cannot combine models with different tokenizers.

## Step 2: Convert to GGUF and quantize

llama.cpp's converter turns the merged Hugging Face folder into a GGUF file, then quantizes it. Choice of size, from [Quantization deep dive](../quantization-deep-dive.md):

| Quant | 4B size | When |
|---|---|---|
| Q8_0 | ~4.3 GB | Quality-first; still fits 8 GB with context |
| Q5_K_M | ~3.0 GB | Slightly smaller, near-identical behavior |
| Q4_K_M | ~2.5 GB | The laptop sweet spot; leaves room for long context |
| Q3 and below | ~2 GB | Noticeable skill loss; last resort |

Your fine-tune was trained against a 4-bit base, so Q4_K_M export rarely surprises. Still: quantization is a change to the artifact, and changed artifacts get re-measured.

Practical notes: conversion needs the tokenizer files present in the merged folder, and building llama.cpp needs cmake plus a C++ compiler — see [The fine-tuning stack](finetuning-stack.md). Keep the converter version noted; GGUF metadata (chat template especially) must survive the trip. A lost [chat template](../../../GLOSSARY.md#chat-template) makes a good model look broken.

## Step 3: Register with Ollama

A Modelfile is a tiny recipe:

```text
FROM ./my-specialist-q4_k_m.gguf
PARAMETER num_ctx 16384
PARAMETER temperature 0.2
SYSTEM "You repair C# build breaks. Reply with JSON only."
```

Then `ollama create my-specialist -f Modelfile` and it serves like any local model, including the [OpenAI-compatible [API](../../../GLOSSARY.md#api-application-programming-interface) (Application Programming Interface)](../../../GLOSSARY.md#openai-compatible-api) your harness already speaks. Match `num_ctx` and the system prompt to what you trained and evaluated with. Serving with different defaults than training is a silent quality leak.

## Step 4: Re-run the gate on the exported artifact

This is the step people skip, and it is the one that catches real bugs:

1. Same frozen golden set as training-time eval. Never trained on, still.
2. Same prompts, same decoding settings, same scorer.
3. Compare three numbers: base model, merged [BF16](../../../GLOSSARY.md#bf16-brain-floating-point-16), exported GGUF in Ollama.

Small drops from quantization (a task or two in 50) are normal noise territory. A cliff means something broke in merge, template, or conversion. Debugging order: chat template → system prompt/context mismatch → merge precision → quant level. Details in [Evaluating an SLM](../evaluating-an-slm.md).

## Versioning and naming

Name artifacts so future-you can reconstruct them: `base-model + dataset-version + method + quant`, for example `qwen3-4b_repair-v2_qlora-r16_q4km`. Record beside it: base checkpoint, dataset card, training config, gate scores before/after, export tool versions. That bundle is your [model card](../../../GLOSSARY.md#model-card) and your rollback plan. Keep the previous version runnable until the new one passes the gate in production conditions.

## Merge strength and adapter scaling

Merging has one subtle knob: how strongly the adapter is applied. Standard merge uses full strength (scale 1.0). If the tuned model overfits the house style and loses general ability — [catastrophic forgetting](../../../GLOSSARY.md#catastrophic-forgetting) in miniature — merging at 0.7–0.9 sometimes recovers generality while keeping most of the skill. Treat scale as a hyperparameter: merge at two strengths, run the gate on both, keep the winner. The same trick applies when combining two adapters trained for related jobs, though joint training usually beats post-hoc blending.

Also verify the merged folder loads standalone before converting: generate a few answers in plain Transformers. Catching a broken merge here takes two minutes; catching it after GGUF conversion and Ollama registration takes an hour of blaming the wrong layer.

> **3 things to remember**
> 1. Merge in BF16 on [CPU](../../../GLOSSARY.md#cpu-central-processing-unit); never merge into the 4-bit training copy.
> 2. Export Q4_K_M GGUF, register with a Modelfile matching your training prompt and context.
> 3. The exported artifact re-runs the frozen gate. Unmeasured exports are unshipped exports.

Deeper: [Serving an SLM](../serving-an-slm.md) · [04 Inference and Serving](../../04-inference-and-serving.md) · [Glossary](../../../GLOSSARY.md)
