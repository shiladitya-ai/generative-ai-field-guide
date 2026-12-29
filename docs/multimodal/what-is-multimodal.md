# What Is Multimodal? — Senses Into One Brain

"Multimodal" is a simple idea with expensive consequences. A **modality** is one kind of input or output: text, image, audio, video. A [multimodal model](../../GLOSSARY.md#multimodal-model) handles more than one.

## The translator analogy

Imagine a meeting where people speak different languages.

- **Late fusion** is like hiring separate translators. One person describes the photo in words. Another transcribes the audio. The boss reads only the written summaries and decides. Cheap to build — bolt a captioner and a transcriber onto a text model — but everything the summaries dropped is gone forever.
- **Early fusion** puts everyone in one room speaking one shared language. Image pieces, audio pieces, and words all become [tokens](../../GLOSSARY.md#token) in a single sequence, and the model attends across them directly. It can notice that the word "this" in your question points at the red valve in the photo — something a caption would rarely preserve.

Most modern frontier models use early fusion for input. The senses are trained jointly with the brain, not stapled on afterwards.

## Omni models

An **omni model** takes any modality in and produces any modality out: speak to it, show it a screen, and it replies in voice while pointing at what it means. The practical wins are latency and nuance — tone of voice, pauses, and overlapping speech survive instead of being flattened into a transcript first.

The trade-offs are real too: omni models are big, pricey per minute, and harder to [evaluate](../09-evaluation-safety-observability.md) than a text pipeline where every intermediate step is readable.

## What each sense costs

Rough token prices, order-of-magnitude, for planning:

| Input | Typical token cost |
|---|---|
| One page of text | ~500 tokens |
| One photo (medium detail) | ~800–1,500 tokens |
| One minute of speech | ~800–1,500 tokens |
| One minute of video (1 frame/sec) | ~15,000–60,000 tokens |

Text is the cheap sense. Video is the expensive one. That single fact drives most multimodal architecture decisions.

## When text-only wins

Multimodal is not automatically better. Stay text-only when:

- **The source is already text.** Logs, code, tickets, and contracts gain nothing from being rendered as images — and lose searchability.
- **Exactness matters.** A database query or a parser reads numbers perfectly; a vision model reads them *usually*.
- **Volume is huge.** Captioning a million images to answer a question a filename already answers is burning money.
- **You need an audit trail.** "The transcript said X" is checkable. "The model heard something like X" is not.

A common production pattern is hybrid: cheap specialized tools first ([OCR](../../GLOSSARY.md#ocr-optical-character-recognition) for text, transcription for audio), multimodal model only for the genuinely visual or ambiguous residue.

> **3 things to remember**
> 1. Early fusion = all senses become tokens in one brain; late fusion = summaries passed to a text model.
> 2. Omni models trade cost and auditability for latency and nuance.
> 3. Text is cheap, video is dear — route each input to the cheapest sense that works.

**Go deeper:** [Vision models](vision-models.md) · [Models guide](../02-models-llm-slm-local-cloud.md) · [Glossary](../../GLOSSARY.md)
