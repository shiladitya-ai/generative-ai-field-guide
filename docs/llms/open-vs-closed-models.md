# Open vs Closed Models

*Snapshot framing as of Dec 2026. Model line-ups and licenses change; verify current terms before building on any specific model. This page explains the trade-offs, not a ranking.*

## Start with an analogy

A closed model is a restaurant: you order, they cook, you never see the kitchen. An open-weight model is a recipe plus ingredients delivered to your kitchen: you cook, you control everything, and you also wash the dishes.

## The spectrum, not a binary

- **[Closed models](../../GLOSSARY.md#closed-model):** API-only. Examples of the pattern: OpenAI's GPT family, Anthropic's Claude, Google's Gemini. You get the frontier capability, managed scaling, and safety layers; you do not get weights.
- **[Open-weight models](../../GLOSSARY.md#open-weight-model):** downloadable weights you can run and fine-tune. Examples of the pattern: Meta's Llama, Alibaba's Qwen, DeepSeek, Mistral. "Open-weight" is not the same as [open-source model](../../GLOSSARY.md#open-source-model): training code and data are usually not released, so you cannot fully reproduce the model.
- **Licenses vary a lot.** Some weights use permissive MIT or Apache 2.0 terms. Others use custom licenses with conditions — user-count thresholds, acceptable-use clauses, restrictions on using outputs to train competing models (see [licensing of model outputs](../../GLOSSARY.md#licensing-of-model-outputs)). Read the license of the exact checkpoint, not the family name.

## Economics: rent vs own

[API](../../GLOSSARY.md#api-application-programming-interface) pricing is per token, with input, cached input, and output priced separately; output and reasoning tokens usually cost several times input. Self-hosting replaces that with [GPU](../../GLOSSARY.md#gpu-graphics-processing-unit) cost: a rented datacenter GPU or your own hardware, plus engineering time.

Rough intuition: at low or spiky volume, [APIs](../../GLOSSARY.md#api-application-programming-interface) win — no idle [GPUs](../../GLOSSARY.md#gpu-graphics-processing-unit), no ops. At steady high volume, self-hosting an open model can win big, especially with batching and quantization, because one GPU serves many requests. The crossover depends on utilization: a GPU at 10% utilization is an expensive API; at 80%, it is usually cheap. Always measure cost per successful task, not cost per token — a stronger model that needs one try can beat a cheap model that needs three retries and a human fix.

## Privacy, control, and risk

- **Privacy:** self-hosting keeps data inside your boundary — decisive for regulated, medical, legal, or source-code workloads. With APIs, check retention terms such as [zero data retention](../../GLOSSARY.md#zero-data-retention), region pinning, and training-use exclusions.
- **Control:** open weights let you fine-tune deeply, pin an exact version forever, run offline, and inspect behavior. Closed APIs can deprecate or silently update models; pin dated versions where offered.
- **Safety and quality floor:** closed providers ship mature guardrails, abuse monitoring, and support. Self-hosting makes those your job.
- **Capability ceiling:** as of this snapshot, the strongest frontier reasoning and agentic performance is generally API-first, with open weights following months behind — but the gap varies by task, and for many narrow tasks a fine-tuned open model already matches or beats a general frontier model.
- **Supply risk:** open weights cannot be taken away once downloaded; APIs can change price, limits, or availability.

## A practical evaluation checklist

1. Build a small golden set of your real tasks (50–200 cases) with expected outputs.
2. Score candidate models on it — accuracy, format reliability, latency, cost per success.
3. Test your ugliest inputs: long documents, ambiguous requests, adversarial text.
4. Check license, retention, region, and version-pinning terms in writing.
5. Prototype the fallback: if this model vanished tomorrow, what replaces it?

Many production systems mix both: a frontier API for hard cases, an open [SLM (Small Language Model)](../../GLOSSARY.md#slm-small-language-model) for the high-volume easy 80%, routed by difficulty. See the [SLMs folder](../slms/README.md) for running small open models locally, and [Local vs cloud LLMs](local-vs-cloud-llms.md) for the deployment view.

## When each wins

| Situation | Usually wins |
|---|---|
| Fastest path to frontier quality | Closed API |
| Sensitive data, offline, air-gapped | Open weights, self-hosted |
| Steady very high volume, narrow task | Open weights, fine-tuned |
| Tiny team, spiky traffic | Closed API |
| Deep customization, exact version control | Open weights |
| Regulated audit of model behavior | Open weights (inspectable) |

## The fine-tuning and exit angles

Open weights unlock a ladder of customization closed APIs only partly match: full fine-tuning, [LoRA](../../GLOSSARY.md#lora-low-rank-adaptation) adapters you can swap per customer, vocabulary or tokenizer changes, and merging models together. API fine-tuning exists, but the resulting model stays on the provider's infrastructure, under their terms, and cannot be exported. If your differentiation lives in proprietary data and behavior, owning the adapted weights is a strategic asset; if your differentiation is product and distribution, renting frontier intelligence is usually smarter.

Plan the exit either way. Keep prompts and evals model-agnostic, hide the provider behind your own interface (many stacks speak an [OpenAI-compatible API](../../GLOSSARY.md#openai-compatible-api)), and re-run your golden set quarterly — both open releases and API prices move fast enough that last year's right answer is often this year's overpay.

> **3 things to remember**
> 1. Open-weight ≠ open-source: weights are shared, data and training code usually are not.
> 2. Compare cost per successful task at your real utilization, not price per token.
> 3. Mixing frontier API + local [SLM](../../GLOSSARY.md#slm-small-language-model) behind a router is often the best answer.

Deeper: [02 Models](../02-models-llm-slm-local-cloud.md) · [10 Providers and ecosystem](../10-providers-and-ecosystem.md) · [Choosing an LLM](choosing-an-llm.md) · [Glossary](../../GLOSSARY.md)
