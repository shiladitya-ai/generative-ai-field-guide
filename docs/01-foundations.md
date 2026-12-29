# 01 · Foundations


> **In simple words:** AI models are prediction machines. Give them words, they predict the next piece of a word. Everything else — chat, code, agents — is built on that one trick.

> Terms in **bold** are defined in the [Glossary](../GLOSSARY.md).

## The family tree

- **Artificial Intelligence (AI)** — software that performs tasks we associate
  with intelligence: understanding language, recognizing images, planning.
- **Machine Learning (ML)** — AI where behavior is *learned from data* instead
  of hand-written rules. Example: a spam filter learns from labeled email
  rather than a list of forbidden words.
- **Deep Learning (DL)** — ML using large **neural networks** (layered
  mathematical functions with millions–billions of adjustable numbers called
  **parameters** or **weights**).
- **Generative AI (GenAI)** — DL models that *generate* new content: text,
  code, images, audio.
- **Large Language Model ([LLM](../GLOSSARY.md#llm-large-language-model))** — a GenAI model trained on vast text to
  predict the next **token** (see below). Chatbots, coding assistants, and
  agents are mostly [LLMs](../GLOSSARY.md#llm-large-language-model) wrapped in software.

```mermaid
flowchart TD
    AI["Artificial Intelligence (AI)"] --> ML["Machine Learning (ML): learn from data"]
    ML --> DL["Deep Learning (DL): large neural networks"]
    DL --> GenAI["Generative AI (GenAI): generate content"]
    GenAI --> LLM["Large Language Model (LLM): predict next token"]
    GenAI --> VLM["Vision-Language Model (VLM): text + images"]
```

## Tokens: how text becomes numbers

Models don't read letters or words; they read **tokens** — chunks of text
(roughly ¾ of an English word on average) produced by a **tokenizer**.

Example: `"Principal engineer"` might tokenize as `["Principal", " engineer"]`
(2 tokens), while `"antidisestablishmentarianism"` becomes several tokens.
Code, JSON (JavaScript Object Notation), and non-English text often use more
tokens per character. This matters because you pay — in money, time, and
**context window** space — per token.

- **Context window**: the maximum tokens a model can consider at once
  (prompt + reply). Example: a 16K-token window holds roughly 12,000 English
  words — a long design doc, not a whole codebase.
- **Token budget**: deliberately capping tokens per step so cost and latency
  stay bounded (see [Agents](07-agents-and-harnesses.md)).

## Embeddings: meaning as geometry

An **embedding** is a list of numbers (a vector, e.g. 768 or 1,024 numbers)
that places text in a "meaning space": similar meanings land near each other.

Example: the embeddings of `"fix the null check"` and `"add a guard for null"`
are close; both are far from `"quarterly revenue forecast"`. This powers
semantic search and Retrieval-Augmented Generation ([RAG](../GLOSSARY.md#rag-retrieval-augmented-generation)) —
see [06 RAG, Context, and Memory](06-rag-context-memory.md).

## Transformers and attention

Almost every modern LLM is a **transformer**: a neural network built from
repeated layers of **attention**. Attention lets each token look at other
tokens and decide which ones matter.

Example: in `"The build failed because it timed out"`, attention helps the
model link `it` to `build`, not to `failed`. **Self-attention** is attention
within one sequence; **multi-head attention** runs several attention patterns
in parallel (one head may track syntax, another coreference, another position).

Key transformer vocabulary:

| Term | Meaning | Example |
|------|---------|---------|
| Parameter / weight | One learned number in the network | A 4B model has ~4 billion |
| Layer | One stacked block of attention + feed-forward math | 32–80 layers is typical |
| Hidden size | Width of the vector representing each token | 2,560 numbers per token |
| Positional encoding | How the model knows token order | [RoPE](../GLOSSARY.md#rope-rotary-position-embedding) (Rotary Position Embedding) |
| Logits | Raw scores for every possible next token | Converted to probabilities |
| Softmax | Turns logits into probabilities summing to 1 | `the: 0.4, a: 0.2, …` |

## Training vs inference

- **Training**: adjusting weights so predictions improve on examples. Expensive,
  done once (or occasionally), needs lots of data and compute.
- **Inference**: using frozen weights to answer. This is what happens every
  time you chat. See [04 Inference and Serving](04-inference-and-serving.md).

Example: training a frontier LLM can cost millions of GPU-hours; answering one
question with it costs a fraction of a cent to a few cents. Fine-tuning your
own small model sits in between — see [05](05-training-and-fine-tuning.md).

## Anatomy of a prompt

A **prompt** is everything you send the model. Modern chat models structure it
as messages with roles:

```text
system:    You are a code reviewer. Reply only with JSON matching the schema.
user:      Review this diff: <diff>
assistant: {"findings": [...]}
```

- **System prompt**: standing instructions, persona, output contract.
- **User prompt**: the task and its data.
- **Few-shot examples**: sample input/output pairs inside the prompt that teach
  format by demonstration. Example: two example reviews before the real diff.
- **Zero-shot**: no examples; the instruction alone must carry the task.

> **Rule of thumb:** if output format matters, don't beg — constrain. Use
> structured output / schema-constrained decoding
> ([04](04-inference-and-serving.md)) and validate deterministically.

## Worked example: one chat turn, end to end

You ask a local 4B model: *"Explain a race condition in one sentence."*

1. The tokenizer converts your text to ~10 tokens.
2. Embeddings turn each token into a vector; 30+ transformer layers apply
   attention so `race` and `condition` inform each other.
3. The model outputs logits; **sampling** picks the next token (say `A`).
4. That token is appended and the process repeats — this loop is
   **autoregressive generation**. ~25 tokens later it emits an end token:
   *"A race condition is a bug where correctness depends on the timing of
   concurrent operations."*
5. At ~80 tokens/second on a laptop [GPU](../GLOSSARY.md#gpu-graphics-processing-unit), that reply takes well under a second
   after the first token.

Everything else in this field guide — hardware, serving, RAG, agents — is about
making that loop faster, smarter, grounded, and safe.

**Next:** [02 Models: LLM, SLM, Local, Cloud](02-models-llm-slm-local-cloud.md)
