# Local vs Cloud LLMs

## Start with an analogy

You can cook at home, or order from a restaurant. Home cooking is private and cheap per meal. But your kitchen is small. A restaurant has a huge kitchen and expert chefs. But you pay per meal, and they see your order.

Models are the same. **Local** means the model runs on your computer. **Cloud** means a [provider](../../GLOSSARY.md#provider) runs it, and you call it over the internet.

## Side by side

| | Local | Cloud |
|---|---|---|
| Privacy | Text stays on your machine. | Text goes to the provider. |
| Cost | Your hardware and electricity. | Pay per token, every time. |
| Quality | Limited by your hardware. | The biggest, smartest models. |
| Speed | No internet delay. Depends on your [GPU](../../GLOSSARY.md#gpu-graphics-processing-unit). | Fast computers, plus network delay. |
| Offline | Yes. | No. |
| Setup | You install and maintain it. | Sign up and call the [API](../../GLOSSARY.md#api-application-programming-interface). |

An [open-weight model](../../GLOSSARY.md#open-weight-model) can run locally, because you can download its settings. A [closed model](../../GLOSSARY.md#closed-model) lives only behind a provider's API. You can use it, but never hold it.

## The best of both: a router

Many real systems use both. A small local model handles easy, private jobs. Hard jobs go to the cloud. The traffic cop is called a [model router](../../GLOSSARY.md#model-router).

```mermaid
flowchart LR
    A["Your app"] --> B{"Easy or private?"}
    B -->|Yes| C["Local model<br/>on your machine"]
    B -->|No, hard job| D["Cloud model<br/>provider API"]
    C --> E["Answer"]
    D --> E
```

## Tiny example

A code helper on your laptop fixes simple build errors with a local model. Your code never leaves the machine. When it gets stuck, it asks a big cloud model for help, with only the failing snippet attached. Cheap and private by default. Smart when it counts.

> **3 things to remember**
> 1. Local means privacy and no per-use bill, but smaller models.
> 2. Cloud means the smartest models, but your text travels and every token costs.
> 3. A router lets you use both, job by job.

Deeper: [02 Models](../02-models-llm-slm-local-cloud.md) · [10 Providers](../10-providers-and-ecosystem.md) · [Glossary](../../GLOSSARY.md)
