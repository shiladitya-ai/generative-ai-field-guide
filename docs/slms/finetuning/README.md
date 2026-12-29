# Fine-Tuning an SLM — The Deep-but-Simple Guide

## Start with an analogy

A base [SLM (Small Language Model)](../../../GLOSSARY.md#slm-small-language-model) is a smart new hire. It read a lot. It does not know your job yet.

[Fine-tuning](../../../GLOSSARY.md#fine-tuning) is training week. You show examples of your work, done your way. The model practices on them. It comes back doing the job your way, every time, without being reminded.

This folder goes deeper than [Fine-Tune an SLM](../fine-tune-an-slm.md). Same simple style. More real numbers. Everything assumes a laptop-class machine: **8 GB of [VRAM (Video RAM)](../../../GLOSSARY.md#vram-video-ram)** on the graphics card and **32 GB of RAM (Random Access Memory)**.

## First decision: do you even need fine-tuning?

Three tools fix three different problems. Picking the wrong one wastes weeks.

| Problem | Right tool | Why |
|---|---|---|
| The model does not know your facts | [RAG (Retrieval-Augmented Generation)](../../../GLOSSARY.md#rag-retrieval-augmented-generation) | Facts change. Retrieval reads today's documents. Fine-tuning bakes in yesterday's. |
| The model knows enough but answers in the wrong shape | Better [prompt](../../../GLOSSARY.md#prompt) + [structured output](../../../GLOSSARY.md#structured-output) | Cheapest fix. Try examples in the prompt first. |
| Same task, thousands of times, format and judgment must be automatic | Fine-tuning | Behavior becomes habit. No long prompt to pay for on every call. |
| The model must run small, fast, offline, in your style | Fine-tuning a small model | A tuned 4B can beat a general 30B on one narrow job. |

Rule of thumb: prompt first, retrieve second, fine-tune when the task is stable and repeated. Fine-tuning teaches **behavior**, not facts.

## Map of this folder

| Page | Question it answers |
|---|---|
| [LoRA and QLoRA](lora-and-qlora.md) | How can training fit on an 8 GB laptop [GPU](../../../GLOSSARY.md#gpu-graphics-processing-unit) at all? |
| [Dataset design](dataset-design.md) | What examples do I feed it, and how many? |
| [Training run anatomy](training-run-anatomy.md) | What do the knobs mean, and is this loss curve healthy? |
| [SFT vs preference tuning](sft-vs-preference-tuning.md) | After examples, how do I teach taste and reasoning? |
| [The fine-tuning stack](finetuning-stack.md) | Unsloth, TRL, Axolotl… which tool, and what breaks on Windows? |
| [Merging and export](merging-and-export.md) | How does the adapter become a model Ollama can run? |

## Tiny example

Your 4B model fixes simple C# build errors, but its answers are messy prose. Your repair station needs exact [JSON (JavaScript Object Notation)](../../../GLOSSARY.md#json-schema): a root cause and the patched file, nothing else.

You collect 600 verified examples: broken file in, tidy JSON out. You train a small [adapter](../../../GLOSSARY.md#adapter) with [QLoRA (Quantized Low-Rank Adaptation)](../../../GLOSSARY.md#qlora-quantized-low-rank-adaptation) — about 30 minutes on the laptop. On 50 held-out tasks it never saw, valid JSON goes from 0/50 to 47/50. Same small model. New house style, permanently.

## What it costs, honestly

A first specialist run on this laptop class: an evening of dataset work (the real cost), ~30 minutes of training, ~15 minutes of merge/export, and one honest evaluation. Money cost is electricity. The expensive part is never the training run — it is building verified examples and a trustworthy test set. Budget your effort accordingly: 80% data and eval, 20% training mechanics.

You also need a base model whose license permits your use, especially if you publish the result. Check that before the first run, not after the last one.

> **3 things to remember**
> 1. Fine-tuning teaches behavior, not facts. Facts belong in [RAG](../../../GLOSSARY.md#rag-retrieval-augmented-generation).
> 2. [QLoRA](../../../GLOSSARY.md#qlora-quantized-low-rank-adaptation) makes a laptop GPU enough: frozen squeezed base, tiny trainable adapter.
> 3. The dataset is the product. Training is the easy part.

![Animated [LoRA](../../../GLOSSARY.md#lora-low-rank-adaptation) training: only the adapter matrices learn while the base model stays frozen](../../../assets/lora-training.gif)

Deeper: [05 Training and Fine-Tuning](../../05-training-and-fine-tuning.md) · [Evaluating an SLM](../evaluating-an-slm.md) · [Glossary](../../../GLOSSARY.md)
