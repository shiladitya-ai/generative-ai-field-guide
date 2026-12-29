# How LLMs Work


![Animation: an LLM predicts one token at a time](../../assets/llm-token-loop.gif)

## Start with an analogy

Imagine a friend who has read almost everything. You say half a sentence. They finish it the way the books would. They do not look anything up. They just have a strong feel for what comes next.

An [LLM](../../GLOSSARY.md#llm-large-language-model) works like that. The real name for the guessing step is **next-token prediction**.

![One token at a time](../../assets/llm-next-token.svg)

## Step by step

1. Your text is cut into [tokens](../../GLOSSARY.md#token). "Unbelievable" might become "un", "believ", "able".
2. The model reads all tokens so far.
3. It scores every possible next token. High score means "this fits well here."
4. It picks one token and adds it to the text.
5. It repeats, until it picks a stop token or hits a limit.

```mermaid
flowchart LR
    A["Your text"] --> B["Cut into tokens"]
    B --> C["Model scores next tokens"]
    C --> D["Pick one token"]
    D --> E{"Stop token?"}
    E -->|No| C
    E -->|Yes| F["Full answer"]
```

## How does it know what matters?

The engine inside is called a [Transformer](../../GLOSSARY.md#transformer). Its key trick is [attention](../../GLOSSARY.md#attention).

Attention is like highlighting. For each token, the model asks: "Which earlier tokens matter for me?" In "The cat sat because it was tired," the word "it" highlights "cat." That is how the model tracks meaning across a long text.

The amount of text it can look at is the [context window](../../GLOSSARY.md#context-window). Think of it as the size of its desk. Papers that fall off the desk are forgotten.

## Training vs using

**Training** is school. The model reads huge amounts of text and adjusts its billions of settings, over and over, to guess better. This takes months and many large computers.

**Using** a model is called inference. No learning happens. The settings are frozen. It just guesses tokens for you. When you chat, you are doing inference.

## Why answers vary

[Temperature](../../GLOSSARY.md#temperature) is a dial for risk. Low temperature picks the safest token. Answers get steady and plain. High temperature sometimes picks a surprising token. Answers get creative, but also more likely to wander.

Tiny example: at low temperature, "The capital of France is" always ends with "Paris." At high temperature, it might add a joke, a story, or a mistake.

> **3 things to remember**
> 1. An LLM writes by guessing one token at a time.
> 2. Attention lets each token highlight the earlier tokens that matter.
> 3. Training teaches once; inference just uses what was learned.

Deeper: [01 Foundations](../01-foundations.md) · [Glossary](../../GLOSSARY.md)
