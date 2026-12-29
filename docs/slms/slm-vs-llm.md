# SLM vs LLM

## Start with an analogy

A pocket specialist versus a giant generalist. The specialist is fast, cheap, and at home in your building. The generalist knows more, but lives far away and charges by the hour.

Neither wins always. The job decides.

## Head to head

| | [SLM](../../GLOSSARY.md#slm-small-language-model) (small) | [LLM](../../GLOSSARY.md#llm-large-language-model) (large) |
|---|---|---|
| Best at | Known, repeated tasks | Hard, new, open-ended tasks |
| Runs on | Your laptop | Provider cloud |
| Privacy | Data stays home | Data travels |
| Cost | Near zero per use | Pay per token |
| Offline | Yes | No |
| Customizing | Easy to fine-tune | Limited, provider's rules |
| Weak spot | Deep reasoning, rare knowledge | Cost, privacy, dependence |

## Decide in four questions

```mermaid
flowchart TD
    A["Describe the job"] --> B{"Same kind of task,<br/>again and again?"}
    B -->|No, always new| C["Use an LLM"]
    B -->|Yes| D{"Can a checker verify<br/>the answer?"}
    D -->|Yes| E["SLM + checker<br/>fast, cheap, trusted"]
    D -->|No| F{"Must data stay private?"}
    F -->|Yes| G["Fine-tuned SLM"]
    F -->|No| H["Try SLM, escalate<br/>hard cases to LLM"]
```

A checker is a [deterministic verifier](../../GLOSSARY.md#deterministic-verifier): a compiler, a test suite, a rule. It does not guess. It knows. A small model plus a strict checker beats a big model alone, for many jobs.

## Tiny example: fixing broken code

Job: repair small code errors, all day. Option A: send every file to a cloud LLM. Smart, but code leaves the building and every fix costs money. Option B: a local SLM proposes a fix, then the compiler checks it. Build passes? Done. Build fails? Retry, or escalate that one case to the cloud.

In one real test, a local 4B model repaired 45 of 50 broken programs this way. The checker caught the rest. Small model, strict judge, honest score.

> **3 things to remember**
> 1. Repeated task plus a checker means SLM territory.
> 2. New, hard, open-ended work means LLM territory.
> 3. The smart design often uses both: local first, cloud for hard cases.

Deeper: [02 Models](../02-models-llm-slm-local-cloud.md) · [Comparisons](../comparisons.md) · [Glossary](../../GLOSSARY.md)
