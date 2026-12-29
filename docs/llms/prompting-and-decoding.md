# Prompting and Decoding

## Start with an analogy

Prompting is writing the brief; decoding is how the model picks each next word from its shortlist. The same model can be a careful clerk or a wild poet depending on both. Most "the model got worse" stories are really brief or dial changes.

## The roles in a chat prompt

Chat models are trained on a [chat template](../../GLOSSARY.md#chat-template) with roles:

- **System:** standing instructions from the developer — persona, rules, output format. Set via the [system prompt](../../GLOSSARY.md#system-prompt). Highest priority, but not a security boundary; treat user text as untrusted (see [prompt injection](../../GLOSSARY.md#prompt-injection)).
- **User:** the request, plus any documents or tool results you paste.
- **Assistant:** the model's replies, including earlier turns you resend as history.

[Few-shot learning](../../GLOSSARY.md#few-shot-learning) means showing 2–5 examples of input → desired output inside the prompt. It is often the cheapest accuracy boost available: examples pin down format and edge cases better than paragraphs of description. Zero examples is [zero-shot](../../GLOSSARY.md#zero-shot-learning).

## Structured output: making the model fill a form

Free text is hard to parse. [Structured output](../../GLOSSARY.md#structured-output) asks for JSON matching a [JSON Schema](../../GLOSSARY.md#json-schema). The strong version is [constrained decoding](../../GLOSSARY.md#constrained-decoding): at each step, tokens that would break the schema are banned before sampling, so invalid JSON becomes impossible rather than unlikely. Prefer it whenever software consumes the answer. Still validate values — valid shape is not valid content.

## The sampling dials, with a tiny example

At each step the model produces probabilities. Suppose the next-token shortlist is:

| Token | Probability |
|---|---|
| Paris | 0.70 |
| Lyon | 0.15 |
| France | 0.08 |
| banana | 0.02 |
| …everything else | 0.05 |

- **Greedy decoding** always picks the top token: Paris, every time. Steady, but can loop ("the the the") and never explores. See [greedy decoding](../../GLOSSARY.md#greedy-decoding).
- **[Temperature](../../GLOSSARY.md#temperature)** reshapes the probabilities before [sampling](../../GLOSSARY.md#sampling). At 0.2, Paris becomes ~0.97 — nearly greedy. At 1.0, probabilities stay as-is. At 1.5, the tail fattens and banana gets real chances: creative, then incoherent.
- **[Top-p (nucleus sampling)](../../GLOSSARY.md#top-p-nucleus-sampling)** keeps the smallest set of tokens whose probabilities sum to p (0.9 keeps Paris, Lyon, France), then samples within it. It adapts the shortlist size to the model's confidence.
- **[Top-k](../../GLOSSARY.md#top-k)** keeps a fixed number of top tokens (k=40 is common), regardless of confidence.
- **[Repetition penalty](../../GLOSSARY.md#repetition-penalty)** discounts tokens already used, fighting loops — but too much also bans legitimately repeated words like names or code keywords.
- **[Stop tokens](../../GLOSSARY.md#stop-token)** end generation: the model's own end-of-turn token, or strings you set, like "\n\n".

Use temperature **or** top-p as your main dial, not both aggressively; stacking extremes makes behavior hard to reason about.

## Thinking tokens and budgets

[Reasoning models](../../GLOSSARY.md#reasoning-model) spend hidden [chain-of-thought](../../GLOSSARY.md#cot-chain-of-thought-reasoning) tokens before answering. More thinking usually means better hard-problem accuracy and higher cost/latency. [APIs](../../GLOSSARY.md#api-application-programming-interface) expose this as a reasoning-effort or thinking-budget setting. Practical rule: low effort for extraction and chat, high for math, code debugging, and planning. Watch the failure mode: tiny budgets can truncate mid-thought and produce no answer at all.

## The determinism myth

Temperature 0 plus a fixed seed feels deterministic, but usually is not guaranteed: batched [GPU](../../GLOSSARY.md#gpu-graphics-processing-unit) math, floating-point order, and provider-side changes can flip near-tie tokens, and one flipped token changes everything after it. Design for near-determinism — schemas, validators, retries — not bit-identical output.

## Settings by task

| Task | Temperature | [Top-p](../../GLOSSARY.md#top-p-nucleus-sampling) | Notes |
|---|---|---|---|
| Extraction, classification, JSON | 0–0.2 | 0.9 | Constrained decoding on; validate output |
| Code generation | 0.2–0.6 | 0.95 | Lower for edits, higher for brainstorming |
| Chat assistant | 0.5–0.8 | 0.9 | System prompt carries tone and rules |
| Creative writing | 0.8–1.1 | 0.95 | Repetition penalty light or off |
| Brainstorming many options | 1.0–1.2 | 0.98 | Generate several, then rank at low temperature |

## Prompt structure that works

Order matters because attention is not uniform: instructions at the very start and very end get followed most reliably, while the middle of a long prompt suffers [lost in the middle](../../GLOSSARY.md#lost-in-the-middle). A dependable layout is: role and task first, then context documents clearly fenced with headings or XML-style tags, then examples, then the actual question repeated at the end. Tell the model what to do, not only what to avoid — "answer with the invoice total only" beats "don't explain". For hard reasoning, ask for step-by-step work before the final answer, or use a reasoning model whose thinking budget does this for you; for extraction, the opposite — forbid explanation and constrain the format.

Finally, version your prompts like code ([prompt versioning](../../GLOSSARY.md#prompt-versioning)): keep a small test set, change one thing at a time, and measure. Prompt tweaks that "feel better" on two examples routinely regress the other fifty.

> **3 things to remember**
> 1. Examples in the prompt beat longer instructions.
> 2. Temperature/top-p control risk per token; greedy is safest but can loop.
> 3. Constrained decoding makes format reliable; you must still validate meaning.

Deeper: [01 Foundations](../01-foundations.md) · [04 Inference and serving](../04-inference-and-serving.md) · [Glossary](../../GLOSSARY.md)
