# Watch — Learning Videos

The same concepts as the folders, as animated narrated videos. Three depths: quick flow, advanced engineer, and plain-language for engineers & integrators.

## How LLMs Work — 3-minute flow

Tokenize → embed → attention → transformer → GPU: prefill vs decode, KV cache in an 8 GB budget. Pairs with [LLMs](llms/README.md) and [GPUs](gpus/README.md).

<video controls width="100%" src="https://raw.githubusercontent.com/shiladitya-ai/generative-ai-field-guide/main/videos/how-llms-work-v2.mp4"></video>

## LLM — Advanced Engineer Cut (5:56)

Shapes, math, and the hardware roofline: BPE, RoPE, RMSNorm, grouped-query attention, FlashAttention, SwiGLU, 2N FLOPs, decode bandwidth ceiling, KV-cache formula, quantization, speculative decoding, MoE. Reference model: 4B parameters, 36 layers, d_model 2560, 32 Q heads, 8 KV heads.

<video controls width="100%" src="https://raw.githubusercontent.com/shiladitya-ai/generative-ai-field-guide/main/videos/llm-advanced.mp4"></video>

## LLM for Engineers & Integrators (5:30)

The same visuals re-narrated in plain mental-model language: embeddings as coordinates, residual stream as a shared whiteboard, query asks / key advertises / value shares, reading is compute-bound and writing is bandwidth-bound.

<video controls width="100%" src="https://raw.githubusercontent.com/shiladitya-ai/generative-ai-field-guide/main/videos/llm-engineers-integrators.mp4"></video>

## How LLMs Work — 90-second pilot

The original short cut: next-token prediction, the loop, attention, training, context.

<video controls width="100%" src="https://raw.githubusercontent.com/shiladitya-ai/generative-ai-field-guide/main/videos/how-llms-work.mp4"></video>

> Scripts and narration text live beside each video in the repository `videos/` folder, so every cut is reproducible and editable.
