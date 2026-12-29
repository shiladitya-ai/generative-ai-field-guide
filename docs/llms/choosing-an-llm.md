# Choosing an LLM

## Start with an analogy

Picking a model is like hiring. The most famous candidate is not always the right one. You check: can they do *this* job, at *this* price, under *these* rules?

Do not start with model names. Start with your job.

## A simple checklist

1. **The task.** Writing? Coding? Sorting support tickets? One clear job beats "do everything."
2. **Where it runs.** Must data stay home? Then local or private cloud. Fine to send out? A provider [API](../../GLOSSARY.md#api-application-programming-interface) is simpler.
3. **Size.** Bigger is usually smarter and slower and pricier. Try the smallest model that passes your tests.
4. **Context window.** How much text must it hold at once? A [context window](../../GLOSSARY.md#context-window) is its desk size. Long documents need a big desk.
5. **License.** Can you use it in your product? Can you train on its outputs? Read the license before you build on it.
6. **Price.** Cloud models charge per token. Estimate: tokens per job, times jobs per day, times price. Small numbers grow fast.
7. **Speed.** How fast must the first word appear? Chat feels broken if it waits. Batch jobs can wait.

```mermaid
flowchart TD
    A["What is the job?"] --> B{"Must data stay private?"}
    B -->|Yes| C["Local or private model"]
    B -->|No| D["Provider API is fine"]
    C --> E["Pick 2-3 candidates"]
    D --> E
    E --> F["Test on YOUR examples"]
    F --> G{"Good enough?"}
    G -->|Yes| H["Ship the smallest winner"]
    G -->|No| I["Try bigger, or split the job"]
```

## The step everyone skips

Test on your own examples. Collect 30 to 50 real cases, with the answers you want. This is your [golden dataset](../../GLOSSARY.md#golden-dataset). Run each candidate model on it. Score the results. Public leaderboards test *their* jobs, not yours.

## Tiny example

You need summaries of support tickets. A giant model scores 96 out of 100 on your test set. A small model scores 93. The small one costs a tenth as much and runs on your laptop. Ship the small one. Spend the savings on better tests.

> **3 things to remember**
> 1. Start with the job, not the model name.
> 2. Check privacy, license, context, and price before you fall in love.
> 3. Your own test set decides. Leaderboards do not.

Deeper: [Comparisons](../comparisons.md) · [09 Evaluation](../09-evaluation-safety-observability.md) · [Glossary](../../GLOSSARY.md)
