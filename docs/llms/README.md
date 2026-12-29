# LLMs, Simply

## The one-picture idea

Think of a phone keyboard that suggests the next word. Now imagine it read a whole library first. It got very, very good at guessing what word comes next.

That is an **[LLM](../../GLOSSARY.md#llm-large-language-model) (Large Language Model)**. It reads your text. It guesses the next small piece of text. Then it guesses again. And again. A full answer is just many small guesses in a row.

![How an LLM writes, one token at a time](../../assets/llm-next-token.svg)

The small pieces are called [tokens](../../GLOSSARY.md#token). A token is often a word, or part of a word. The model never sees letters the way you do. It sees tokens, numbered like items in a huge catalog.

"Large" means the model has billions of internal settings. These settings are called parameters. More settings usually means more skill. It also means more memory, more cost, and more power.

## What is in this folder

| Page | Question it answers |
|---|---|
| [How LLMs work](how-llms-work.md) | What happens inside, in plain words? |
| [Local vs cloud LLMs](local-vs-cloud-llms.md) | Should the model run on my computer, or on a provider's? |
| [Choosing an LLM](choosing-an-llm.md) | How do I pick one without guessing? |
| [Inside a transformer](inside-a-transformer.md) | Components picture: embedding, attention, [MLP](../../GLOSSARY.md#ffn-feed-forward-network), logits |
| [How LLMs are trained](how-llms-are-trained.md) | Data to pretraining to [SFT](../../GLOSSARY.md#sft-supervised-fine-tuning) to [RLHF](../../GLOSSARY.md#rlhf-reinforcement-learning-from-human-feedback)/RLVR journey |
| [Context window and KV cache](context-window-and-kv-cache.md) | Prefill vs decode, and why long context costs memory |
| [Prompting and decoding](prompting-and-decoding.md) | Temperature, top-p, structured output, thinking tokens |
| [Open vs closed models](open-vs-closed-models.md) | Licenses, rent vs own, when each wins |

Want the deep version? Read [01 Foundations](../01-foundations.md) and [02 Models](../02-models-llm-slm-local-cloud.md). Every bold term is also in the [Glossary](../../GLOSSARY.md).

## LLM or SLM?

An **[SLM](../../GLOSSARY.md#slm-small-language-model) (Small Language Model)** is the same idea, but smaller. Think giant generalist versus pocket specialist.

| | LLM | SLM |
|---|---|---|
| Skill | Broad. Handles hard, new problems. | Narrower. Best at known tasks. |
| Runs where | Usually a provider's cloud. | Often your own laptop. |
| Privacy | Your text leaves your machine. | Your text can stay home. |
| Cost | Pay per use. | Mostly free after setup. |
| Speed | Fast, but needs internet. | Fast for its size. Works offline. |

Neither is "better." The right choice depends on the job. See [SLM vs LLM](../slms/slm-vs-llm.md) for a simple decision chart.

## Tiny example

You type: "The capital of France is". The model scores likely next tokens. "Paris" scores highest. It writes "Paris". Then it scores again, and writes "." Done. Chat, code, and essays are this same trick, repeated thousands of times.

> **3 things to remember**
> 1. An LLM is a next-token guesser, trained on a library of text.
> 2. Large means billions of settings: more skill, more cost.
> 3. Small models ([SLMs](../../GLOSSARY.md#slm-small-language-model)) trade broad skill for privacy, price, and offline use.
