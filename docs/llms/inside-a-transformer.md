# Inside a Transformer

![Transformer components](../../assets/transformer-components.svg)

## Start with an analogy

A [Transformer](../../GLOSSARY.md#transformer) is an assembly line of editors. Your text enters as raw tokens. Each station reads the whole draft, makes small notes in the margin, and passes it on. After dozens of stations, the last editor predicts the next token.

No station rewrites the draft. Each one adds its notes. That shared draft, with all notes layered on, is called the [residual stream](../../GLOSSARY.md#residual-stream).

## Station 0: tokens become numbers

First, a [tokenizer](../../GLOSSARY.md#tokenizer) cuts text into [tokens](../../GLOSSARY.md#token), usually word-pieces. "Unbelievable" might become "un", "believ", "able". The tokenizer has a fixed vocabulary — commonly 32,000 to 256,000 possible tokens. Rare words and non-English text often split into more pieces, which is why they cost more tokens.

Each token then becomes a list of numbers, its [embedding](../../GLOSSARY.md#embedding). Think of it as coordinates on a meaning map: "king" and "queen" start close together. An 8-billion-parameter model might use 4,096 numbers per token. Position matters too, so the model adds position information, usually with [RoPE (Rotary Position Embedding)](../../GLOSSARY.md#rope-rotary-position-embedding), which rotates those numbers by an angle that depends on where the token sits. That is how "dog bites man" differs from "man bites dog".

## The repeated block: attention, then MLP

The heart is a stack of identical blocks — 32 in a typical 8B model, 80 or more in a frontier model. Each block has two sub-stations.

**Attention: looking around.** [Attention](../../GLOSSARY.md#attention) lets each token gather information from earlier tokens. Every token makes three vectors:

- **Query (Q):** "What am I looking for?"
- **Key (K):** "What do I contain?"
- **Value (V):** "What do I pass on if picked?"

The model matches queries against keys, turns matches into weights, and mixes the values. In "The cat sat because it was tired", the token "it" queries, "cat" matches strongly, and "cat"'s value flows into "it". Many heads do this in parallel, each watching for something different — grammar, names, code brackets, long-range references. To save memory, modern models use [Grouped-Query Attention (GQA)](../../GLOSSARY.md#grouped-query-attention-gqa): several query heads share one key/value head.

![Attention flow](../../assets/attention-flow.gif)

**[MLP](../../GLOSSARY.md#ffn-feed-forward-network): thinking it over.** After gathering context, each token passes alone through a [Feed-Forward Network (FFN)](../../GLOSSARY.md#ffn-feed-forward-network), also called the MLP. It expands the numbers (say 4,096 → 14,336), applies a filter, and shrinks them back. This is where much of the model's stored knowledge lives — facts, patterns, associations. Attention moves information between tokens; the MLP processes information within one token.

Around both sits [Layer Normalization](../../GLOSSARY.md#layer-normalization), which keeps the numbers in a healthy range, like a volume knob preventing distortion as notes pile up.

**[MoE](../../GLOSSARY.md#moe-mixture-of-experts) variant.** In a [Mixture of Experts (MoE)](../../GLOSSARY.md#moe-mixture-of-experts) model, the single MLP is replaced by many expert MLPs, and a router sends each token to only a few of them — say 8 of 256. Total parameters can be huge while the active parameters per token stay small. That is why MoE specs quote two numbers: "235B total, 22B active". You pay memory for the total, speed for the active.

## The exit: logits and softmax

After the last block, a final normalization runs, then the LM head scores every vocabulary token as the possible next token. Those raw scores are [logits](../../GLOSSARY.md#logit). [Softmax](../../GLOSSARY.md#softmax) converts them into probabilities that sum to 1. Then decoding picks one — see [Prompting and decoding](prompting-and-decoding.md).

## Where do the parameters live?

Practical numbers for a dense 8B model (vocabulary 128k, width 4,096, 32 layers):

| Part | Rough share | Why |
|---|---|---|
| Token embeddings (+ LM head) | ~0.5–1B | 128k tokens × 4,096 numbers each |
| Attention (Q/K/V/O) per layer | ~40M × 32 ≈ 1.3B | Four matrices per block |
| MLP per layer | ~176M × 32 ≈ 5.6B | The wide expand-and-shrink matrices |

So in most [dense models](../../GLOSSARY.md#dense-model), about two-thirds of the [parameters](../../GLOSSARY.md#parameter) are MLP knowledge storage. Small models feel this most: a 1B model with a 128k vocabulary spends a large slice just on embeddings, leaving less for thinking.

## One token's journey, with numbers

Follow the token "it" through an 8B model. It enters as one of 128,000 vocabulary entries and becomes 4,096 numbers. In each of 32 blocks, attention mixes in context (32 query heads, 8 shared [KV](../../GLOSSARY.md#kv-cache-key-value-cache) heads, each 128 numbers wide), then the MLP expands to 14,336 numbers and back. By the last block, that vector encodes something like "the tired animal mentioned earlier, subject of this clause". The LM head multiplies it against all 128,000 token embeddings — a 128k × 4,096 matrix — producing 128,000 logits in one shot. "was" might score highest, "." low, "banana" near zero.

Two consequences follow. First, compute per generated token is roughly 2 × parameters floating-point operations — about 16 billion for an 8B model — which is why decode speed tracks memory bandwidth: those weights must stream from [VRAM](../../GLOSSARY.md#vram-video-ram) every step. Second, depth beats width for reasoning: more blocks means more sequential editing passes, which is why models grow deeper as they scale, not just wider. Early layers tend to handle syntax and local patterns; middle layers build meaning; late layers prepare the actual prediction — a pattern [interpretability](../../GLOSSARY.md#interpretability) research keeps confirming.

> **3 things to remember**
> 1. Attention moves information between tokens; the MLP processes each token alone.
> 2. The residual stream is the shared draft every layer annotates.
> 3. MoE separates total parameters (memory) from active parameters (speed).

Deeper: [01 Foundations](../01-foundations.md) · [02 Models](../02-models-llm-slm-local-cloud.md) · [How LLMs work](how-llms-work.md) · [Glossary](../../GLOSSARY.md)
