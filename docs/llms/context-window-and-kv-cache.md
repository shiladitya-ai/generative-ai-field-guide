# Context Window and KV Cache

![KV cache](../../assets/kv-cache.svg)

## Start with an analogy

The [context window](../../GLOSSARY.md#context-window) is the model's desk: everything on it — system prompt, documents, chat history, the answer so far — is visible at once. Anything off the desk does not exist for the model.

The [KV cache (Key-Value Cache)](../../GLOSSARY.md#kv-cache-key-value-cache) is the model's notebook on that desk. For every token already processed, it stores the attention keys and values computed in [Inside a Transformer](inside-a-transformer.md), so it never recomputes them. The notebook makes generation fast, but it grows with every token.

## Prefill vs decode: two very different phases

Generation has two phases, together called [prefill and decode](../../GLOSSARY.md#prefill-and-decode):

- **Prefill:** your whole prompt is processed in parallel. This is compute-heavy and sets the [time to first token](../../GLOSSARY.md#ttft-time-to-first-token). A 100k-token prompt can take seconds before anything appears.
- **Decode:** new tokens are produced one at a time. Each step reads all the model weights and the whole [KV](../../GLOSSARY.md#kv-cache-key-value-cache) cache from memory, so decode is memory-bandwidth-bound. This sets your [tokens per second](../../GLOSSARY.md#tokens-per-second-tok-s).

That split explains a common surprise: pasting a huge document makes the first token slow, and then every following token is also slower, because the notebook it must scan is bigger.

## The size math, worked

KV cache size = 2 (K and V) × layers × KV heads × head dimension × tokens × bytes per number.

Worked example, a typical 8B model: 32 layers, 8 KV heads ([GQA](../../GLOSSARY.md#grouped-query-attention-gqa)), head dimension 128, stored in 16-bit (2 bytes):

- Per token: 2 × 32 × 8 × 128 × 2 bytes = 131,072 bytes ≈ **128 KB per token**
- At 8k context: ≈ **1 GB**
- At 128k context: ≈ **16 GB** — more than the 4-bit weights of the model itself (~4.5 GB)

Without GQA (32 KV heads instead of 8), multiply by four: 64 GB at 128k. That is why GQA exists. It is also why "1M context" marketing needs care: the cache for one such request can exceed a whole [GPU](../../GLOSSARY.md#gpu-graphics-processing-unit), so providers limit concurrency, charge more, or compress aggressively. [Long context](../../GLOSSARY.md#long-context) is never free; you pay in memory, latency, and price per token.

Quality also drops before the desk is full: models show [lost in the middle](../../GLOSSARY.md#lost-in-the-middle) effects and [context rot](../../GLOSSARY.md#context-rot), where relevant facts buried in a huge prompt get used less reliably.

## How engineers shrink the notebook

- **GQA:** fewer KV heads shared by query heads — the 4× saving above.
- **MLA (Multi-head Latent Attention):** compress keys/values into a small latent vector and expand on the fly; used by DeepSeek-style models for big savings.
- **[Sliding window attention](../../GLOSSARY.md#sliding-window-attention):** most layers only attend to the last few thousand tokens, capping cache growth; a few global layers keep long-range reach.
- **[KV cache quantization](../../GLOSSARY.md#kv-cache-quantization):** store the cache in 8-bit or 4-bit instead of 16-bit, roughly halving or quartering it.
- **[Prefix caching](../../GLOSSARY.md#prefix-caching) / [prompt caching](../../GLOSSARY.md#prompt-caching):** if many requests share the same beginning (system prompt, document), reuse its computed cache instead of redoing prefill. Providers often discount cached input tokens heavily.

## Practical tips

1. **Put stable text first.** System prompt and documents before the changing question maximizes prefix-cache hits.
2. **Trim history.** Summarize old turns instead of resending everything; every resent token is prefilled and cached again.
3. **Retrieve, don't dump.** For documents, [RAG](../../GLOSSARY.md#rag-retrieval-augmented-generation) with the top few chunks usually beats pasting 200 pages — cheaper, faster, and often more accurate. See the [RAGs folder](../rags/README.md).
4. **Budget output too.** The answer also lives on the desk; a near-full context leaves little room to reply.
5. **Local models:** on an 8 GB GPU, weights + KV cache + overhead must all fit in [VRAM](../../GLOSSARY.md#vram-video-ram). A 4-bit 8B model (~4.5 GB) with 32k context (~4 GB cache) already overflows — lower context or quantize the cache. See [VRAM and model size](../gpus/vram-and-model-size.md).

## Batching: many notebooks on one desk

Servers rarely handle one request at a time. With [continuous batching](../../GLOSSARY.md#continuous-batching), dozens of users' decodes share each GPU step, which raises throughput enormously — but every active request carries its own KV cache. Fifty users at 32k context on the 8B example above need 50 × 4 GB = 200 GB of cache alone, far beyond one GPU. That arithmetic, not compute, is what caps how many long-context users a server can hold, and why engines like [vLLM](../../GLOSSARY.md#vllm) use [PagedAttention](../../GLOSSARY.md#pagedattention) to pack cache blocks tightly and share identical prefixes between requests.

It also explains pricing: long inputs cost more not just to read once, but because they occupy scarce cache memory for the whole generation, blocking other customers. Shortening prompts is the single most reliable way to cut both latency and bill.

> **3 things to remember**
> 1. Prefill sets time to first token; decode sets tokens per second.
> 2. KV cache grows linearly with context and can exceed the model weights.
> 3. GQA, MLA, sliding windows, and prefix caching exist to tame that growth.

Deeper: [04 Inference and serving](../04-inference-and-serving.md) · [06 RAG, context and memory](../06-rag-context-memory.md) · [Glossary](../../GLOSSARY.md)
