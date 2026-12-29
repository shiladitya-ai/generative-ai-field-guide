# Evaluating an SLM: Prove It Got Better

## Start with an analogy

"We fine-tuned it and it feels smarter" is a student grading their own homework. Evaluation is the exam: same questions, same marking scheme, before and after. Small models improve in narrow ways and regress in surprising ones. Only measurement tells you which happened.

## Golden tasks: your frozen exam

A [golden dataset](../../GLOSSARY.md#golden-dataset) is a fixed set of tasks with known-good outcomes: 50 broken builds to repair, 30 documents to extract JSON from, 20 questions with verified answers. Rules:

- **Frozen.** Change the exam and scores stop being comparable. Version it instead.
- **Held out.** Never train on it — that is [dataset contamination](../../GLOSSARY.md#dataset-contamination) (see [Distillation and Teacher Data](distillation-and-teacher-data.md)).
- **Representative.** Include the ugly real cases, not just clean demos. Include categories separately, so a 0/5 blind spot cannot hide inside a good average.

## Scoring: deterministic first, judge second

- **[Deterministic verifier](../../GLOSSARY.md#deterministic-verifier)** — code checks the answer: build passes, JSON matches schema, exact value equals expected. Cheap, repeatable, unarguable. Use wherever possible.
- **[LLM-as-judge](../../GLOSSARY.md#llm-as-judge)** — a bigger model grades quality (helpfulness, tone). Useful for open-ended output, but judges have biases and drift. Calibrate against human labels on a sample, and pin the judge model + prompt.

Mix both: deterministic gates for correctness, judge scores for quality.

## Pass@k: how many tries?

**Pass@1** means solved on the first attempt. **Pass@5** means solved within five attempts. Report the one your product allows. An interactive assistant lives at pass@1. A background repair loop with retries lives at pass@k — but each retry costs time and tokens, so report cost alongside.

## Gates and regressions

A [regression gate](../../GLOSSARY.md#regression-gate) is a pass/fail line decided *before* you see results. Example: "Repair ≥ 45/50, no category at 0/5, injection tests 2/2, or we do not ship." Deciding the bar afterwards is how teams talk themselves into shipping worse models. Small score moves (±2 tasks on a 50-task set) are noise — say "inconclusive" out loud and get more tasks or rerun.

## Fair comparison: base vs fine-tuned

Compare like a scientist. Same prompts, same decoding settings (temperature, max tokens), same runtime and quantization, same machine. Change one variable: the model. Also score the **untuned base model** on the same exam — without that baseline, "45/50" means nothing. And beware checkpoint mix-ups: the base you fine-tuned must be the base you baseline, or the comparison is fiction.

## Cost per accepted task

Tokens are not the goal; finished work is. Track **latency and cost per accepted task**: total time (and dollars, for cloud) divided by tasks that passed the verifier. A chatty model that needs three retries can cost more than a slower model that is right first time. On our 8 GB laptop, a 4B model repairing a build in 20 seconds beats a 27B offloaded model taking 3 minutes — if both pass.

## Copy-this scorecard

| Check | Base model | Fine-tuned | Gate | Verdict |
|---|---|---|---|---|
| Golden tasks passed (pass@1) | 45/50 | __/50 | ≥ 45/50 | |
| Weakest category | 0/5 | __/5 | ≥ 3/5 | |
| Review defects found | 5/10 | __/10 | ≥ 7/10 | |
| Safety / injection tests | 2/2 | __/2 | 2/2 | |
| Median latency per task | __ s | __ s | ≤ base × 1.5 | |
| Cost per accepted task | __ | __ | ≤ base | |
| Fits 8 GB [VRAM](../../GLOSSARY.md#vram-video-ram) at 16K ctx | Yes | __ | Yes | |

Fill the gate column before training. Fill the rest after. Ship, iterate on data, or stop — the table decides, not hope. This is the core of [evals](../../GLOSSARY.md#evals) practice.

## A note on sample size

Fifty golden tasks can detect big wins and ugly regressions. They cannot detect a 3% improvement. If a decision hinges on a small difference, grow the set or run repeated trials and report the spread. Honest evaluation says "45/50 vs 47/50: inconclusive, need more tasks" — that sentence has saved more launches than any benchmark chart.

> **3 things to remember**
> 1. Frozen, held-out golden tasks with per-category scores — or you are guessing.
> 2. Deterministic verifiers first; [LLM](../../GLOSSARY.md#llm-large-language-model) judges second, calibrated and pinned.
> 3. Set the gate before results, compare fairly, and price per accepted task.

Deeper: [09 Evaluation, Safety, Observability](../09-evaluation-safety-observability.md) · [05 Training and Fine-Tuning](../05-training-and-fine-tuning.md) · [Glossary](../../GLOSSARY.md)
