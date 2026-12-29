# Multimodal AI — The Simple Guide

A [multimodal model](../../GLOSSARY.md#multimodal-model) can see, hear, and read — not just chat. You show it a photo, a screenshot, a voice note, or a video, and it answers about what it perceived.

## The one-picture idea

Think of a person with senses and one brain.

- Your **eyes** turn light into signals. Your **ears** turn sound into signals.
- The signals travel to one **brain**, which reasons over all of them together.
- You answer with your **mouth** — or your hands, drawing a picture.

A multimodal model works the same way. Each sense (image, audio, video, document) is chopped into [tokens](../../GLOSSARY.md#token) — the same kind of pieces text becomes. One transformer brain reads all the tokens together and answers, sometimes in text, sometimes by generating an image or speech.

![Multimodal hub: eyes, ears, and documents become tokens feeding one model brain](../../assets/multimodal-hub.svg)

```mermaid
flowchart LR
    I["Image"] --> T["Tokens"]
    A["Audio"] --> T
    V["Video"] --> T
    X["Text"] --> T
    T --> B["One model brain"]
    B --> O["Answer: text,<br/>image, or speech"]
```

## Why it matters

Most real information is not plain text. It is screenshots, charts, invoices, photos of broken machines, voice calls, and screen recordings. A text-only model forces you to describe all of that in words first — slow, and lossy. A multimodal model skips the describing step.

The catch: senses cost tokens. One photo can cost as much [context](../../GLOSSARY.md#context-window) as a few pages of text, and a minute of video can cost more than a chapter. The pages in this folder show the math.

## Map of this folder

| Page | Question it answers |
|---|---|
| [What is multimodal?](what-is-multimodal.md) | Early vs late fusion, omni models, when text-only wins |
| [Vision models](vision-models.md) | How images become tokens; resolution and cost math |
| [Image generation](image-generation.md) | How diffusion turns noise into a picture |
| [Audio and speech](audio-and-speech.md) | Speech recognition, text-to-speech, realtime voice budgets |
| [Video models](video-models.md) | Frames, temporal tokens, and why video is expensive |
| [Document and screen AI](document-and-screen-ai.md) | Invoices, charts, screenshots, and clicking the right button |
| [Multimodal RAG](multimodal-rag.md) | Searching images and text together |
| [Evaluating multimodal](evaluating-multimodal.md) | Benchmarks, failure modes, golden sets with images |

## A tiny example

You photograph a whiteboard after a meeting and ask: "Turn this into action items." The image becomes roughly 1,000 tokens. The model reads the handwriting, the arrows, and the circled deadline together, and replies with a clean list. No transcription step, no describing the board in words.

> **3 things to remember**
> 1. Multimodal = senses become tokens, one brain reasons over all of them.
> 2. Images, audio, and video cost far more tokens than text — budget for it.
> 3. The model can still mis-see. Verify numbers, names, and small print.

**Go deeper:** [Models guide](../02-models-llm-slm-local-cloud.md) · [Foundations](../01-foundations.md) · [Glossary](../../GLOSSARY.md)
