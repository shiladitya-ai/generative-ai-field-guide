# SLMs, Simply

## The one-picture idea

An [LLM](../../GLOSSARY.md#llm-large-language-model) is a giant generalist. It knows a bit of everything. An **[SLM](../../GLOSSARY.md#slm-small-language-model) (Small Language Model)** is a pocket specialist. It knows less overall. But for one known job, it can be just as good, and much easier to carry.

![A small model living on your laptop](../../assets/slm-on-laptop.svg)

"Small" usually means one to ten billion settings, called parameters. That sounds huge. But it is small enough to fit on a normal laptop, especially after [quantization](../../GLOSSARY.md#quantization), a trick that stores each setting in fewer bits. Think of it as a zip file for the model's brain.

## Why small wins

- **Private.** Your text never leaves your machine. No provider sees it.
- **Cheap.** No per-token bill. You already own the computer.
- **Fast.** No internet round trip. Answers start right away.
- **Offline.** Planes, factories, hospitals, bad Wi-Fi. It still works.
- **Yours.** You can fine-tune it, pin its version, and keep it forever. It will not change under you.

## What is in this folder

| Page | Question it answers |
|---|---|
| [Run an SLM locally](run-an-slm-locally.md) | How do I try one on my own computer? |
| [Fine-tune an SLM](fine-tune-an-slm.md) | How do I teach it my exact job? |
| [SLM vs LLM](slm-vs-llm.md) | Which one does my job need? |
| [Quantization deep dive](quantization-deep-dive.md) | [GGUF](../../GLOSSARY.md#gguf) Q4_K_M decoded, size tables vs 8 GB [VRAM](../../GLOSSARY.md#vram-video-ram) |
| [Serving an SLM](serving-an-slm.md) | Ollama, llama.cpp, [vLLM](../../GLOSSARY.md#vllm), local [API](../../GLOSSARY.md#api-application-programming-interface), offload |
| [Distillation and teacher data](distillation-and-teacher-data.md) | Verified lessons from a big model, license-safe |
| [SLM on device](slm-on-device.md) | Phone, laptop, [NPU](../../GLOSSARY.md#npu-neural-processing-unit), privacy, hybrid routing |
| [Evaluating an SLM](evaluating-an-slm.md) | Golden tasks, gates, copyable scorecard |
| [Fine-tuning deep dive](finetuning/README.md) | [LoRA](../../GLOSSARY.md#lora-low-rank-adaptation)/QLoRA, datasets, training runs, stack, merging & export |

Deep version: [02 Models](../02-models-llm-slm-local-cloud.md). Terms: [Glossary](../../GLOSSARY.md).

## Tiny example

A 4-billion-parameter model on a laptop reads a broken code file and suggests a fix. A build tool then checks the fix. If the build passes, done. No cloud, no bill, no code leaving the machine. The model is small. The checker makes it trustworthy.

One more picture. A giant model is a library you visit. A small model is a notebook in your pocket. The library knows more. But the notebook is there at 2 a.m., on a plane, inside your factory, with your notes already in it. For daily work, the notebook often wins.

> **3 things to remember**
> 1. An SLM is a pocket specialist, not a shrunken genius.
> 2. Small wins on privacy, cost, speed, and offline use.
> 3. Pair it with a checker, and small becomes reliable.

