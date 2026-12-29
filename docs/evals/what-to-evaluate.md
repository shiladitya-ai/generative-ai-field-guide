# What to Evaluate

Before building any test, decide what "good" means for your system. Most eval programs fail here: they measure what is easy (a public [benchmark](../../GLOSSARY.md#benchmark) score) instead of what users feel (did the ticket get resolved, safely, cheaply, fast?).

## The one-picture idea

Think of a restaurant review with five scores, not one. Food quality matters, but so do hygiene, price, wait time, and whether anyone got sick. A single blended number hides the failure you actually care about.

## The five families

| Family | Question | Example metrics |
|---|---|---|
| **Capability** | Can it do the job at all? | Task success rate, accuracy, recall@k |
| **Regression** | Did this change break what worked? | Golden-set score vs last release, per-category deltas |
| **Safety** | Can it be made to do harm or leak? | Jailbreak success rate, refusal quality, [PII](../../GLOSSARY.md#pii-personally-identifiable-information) leakage |
| **Cost & latency** | What does success cost? | $ per accepted task, p50/p95 [latency](../../GLOSSARY.md#latency), tokens per task |
| **Experience** | Do users trust and keep it? | Acceptance rate, edit distance, thumbs-down rate, retention |

Capability without regression is a demo. Capability without cost is a surprise invoice. Capability without safety is an incident report with a date you do not know yet.

## Offline vs online

**Offline evals** run before release, on fixed cases, in your control: golden datasets, red-team suites, judge scoring. They are fast, repeatable, and safe — and they only cover what you imagined.

**Online evals** run in production, on real traffic: shadow mode, canaries, A/B tests, user feedback. They cover what you failed to imagine — at the price of real users seeing real behavior. That is why online comes after offline gates, with guardrail metrics watching.

The loop between them is the whole game: production failures become new golden cases; golden cases block the next release from repeating them.

## Pick metrics that match the job

- **Extraction / classification:** exact-match accuracy per field, plus a confusion breakdown. A 95% average can hide 60% on the one field that triggers payments.
- **[RAG](../../GLOSSARY.md#rag-retrieval-augmented-generation) answers:** retrieval recall separately from [faithfulness](../../GLOSSARY.md#faithfulness). If the right chunk was never retrieved, blaming the model wastes a week.
- **Agents:** outcome success *and* trajectory quality — steps taken, tool errors, cost per accepted result. See [evaluating agents](../agents/evaluating-agents.md).
- **Chat quality:** rubric scores from a calibrated judge, anchored by human labels on a sample.

## A tiny example

A team swaps to a cheaper model. Capability: 88% → 87% (fine). Cost per task: $0.11 → $0.04 (great). But p95 latency doubles because the small model retries tool calls, and safety refusals get weaker on one category. Without all five families on one scorecard, they would have shipped a slower, riskier system and called it a saving.

> **3 things to remember**
> 1. Score capability, regression, safety, cost/latency, and experience — separately.
> 2. Offline evals imagine failures; online evals discover them. Feed discoveries back into the golden set.
> 3. A metric that does not match the user's job will optimize the wrong thing, confidently.

**Go deeper:** [Golden datasets](golden-datasets.md) · [Online evaluation](online-evaluation.md) · [Evaluation, safety, and observability](../09-evaluation-safety-observability.md)
