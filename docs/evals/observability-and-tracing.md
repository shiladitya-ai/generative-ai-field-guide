# Observability and Tracing

[Observability](../../GLOSSARY.md#observability) is knowing what your AI system actually did: which prompt, which model, which tools, how many tokens, how long, at what cost, and where it went wrong. Evals tell you the score; traces tell you the story behind one bad run.

![Trace waterfall: spans of one agent run with time and cost](../../assets/trace-waterfall.svg)

## The one-picture idea

Think of a flight recorder plus a dashboard. The dashboard shows altitude and fuel right now (metrics). The recorder lets investigators replay one flight second by second (traces). When a user reports a bad answer, "the model was weird" is not an investigation — the trace is.

## Anatomy of a trace

A **trace** is one end-to-end run: a user request, an agent task, a [RAG](../../GLOSSARY.md#rag-retrieval-augmented-generation) answer. Inside it, **spans** are the steps, nested like a waterfall:

```text
trace: ticket-4821 (4.2s, $0.031)
├─ retrieve chunks        0.3s
├─ model call #1          1.8s  2,140 in / 380 out tokens
├─ tool: order_lookup     0.4s
├─ model call #2          1.5s  2,900 in / 210 out tokens
└─ guardrail check        0.2s  pass
```

Log per span: inputs and outputs (redacted), model + version, prompt version, token counts, latency, cost, tool arguments and results, errors and retries. This is [trace and replay](../../GLOSSARY.md#trace-and-replay): with the trace saved, you can reproduce the run, swap the model, and see exactly which step changed.

## Token and cost accounting

[Token economics](../../GLOSSARY.md#token-economics) only works with real numbers:

- **Cost per accepted task**, not cost per call. Retries and judge calls count.
- **Token mix:** input vs output vs cached. A prompt that grows 500 tokens per release is a slow leak.
- **Tail costs:** the p95 run that loops 40 tool calls can cost 20× the median. Budgets and loop guards exist because of tails.
- Attribute cost by feature, model, and customer tier, or finance will attribute it for you, rudely.

## Drift: the system changes even when you don't

[Drift](../../GLOSSARY.md#drift) is quality or behavior shifting over time without a code change: provider updates a model, user inputs evolve, a data source rots, retrieval corpus grows stale. Detect it by:

- Running the golden set on a schedule against production config, not only at release.
- Watching input/output distributions: length, language, refusal rate, tool-error rate.
- Alerting on step changes, not just thresholds. Refusals doubling overnight is a signal even if still "low."

## Privacy and retention

Traces contain user data by construction. Decide deliberately: redact [PII](../../GLOSSARY.md#pii-personally-identifiable-information) at write time, set retention (30–90 days is common), restrict access, and honor deletion requests. A trace store that leaks is worse than no trace store. Sample smartly if volume is huge: keep all failures and a random slice of successes.

## A tiny example

Users report the assistant "got dumber this week." Traces show the model version changed Tuesday (provider-side), average output tokens fell 30%, and tool-call errors doubled on one [API](../../GLOSSARY.md#api-application-programming-interface). The team pins the previous model version, files the evidence with the provider, and adds a scheduled golden-set run so the next silent change pages them instead of users.

> **3 things to remember**
> 1. Every run gets a trace: spans, tokens, cost, versions — replayable after the fact.
> 2. Track cost per accepted task and tail behavior, not averages alone.
> 3. Drift is guaranteed; scheduled evals and step-change alerts catch it before users do.

**Go deeper:** [Evals in CI](evals-in-ci.md) · [Online evaluation](online-evaluation.md) · [Evaluation, safety, and observability](../09-evaluation-safety-observability.md)
