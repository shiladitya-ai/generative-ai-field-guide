# Evaluating Agents — Grade the Journey and the Destination

Grading a chatbot is easy: read the answer. Grading an agent is harder: it took 23 steps, called 9 tools, spent $1.40, and produced a fix. Was that good? You need two grades — the **outcome** (did it achieve the goal?) and the **trajectory** (did it behave well on the way?). An agent that gets the right answer by deleting the test file has failed, whatever the outcome score says.

## Golden tasks with verifiers

The foundation is a [golden dataset](../../GLOSSARY.md#golden-dataset) of tasks with known-good checks: 50 build-break repairs where the build must go green, 30 support tickets with known resolutions, 20 research questions with required sources. Each task carries a **verifier** — ideally deterministic code (tests pass, file matches schema, total equals X), not another model's opinion.

Rules that keep the set honest:

- **Held out:** never train, tune prompts, or pick examples from the eval set. Contaminated evals measure memory, not skill.
- **Representative:** match the real task mix, including ugly cases — missing data, ambiguous requests, tasks that should be refused or escalated.
- **Frozen and versioned:** changing the set changes the score. Version it like code; report the version with every result.
- **Per-category scores:** one blended number hides blind spots. 45/50 overall with 0/5 on string interpolation tells you exactly what to fix next.

## Reliability: pass@k vs pass^k

Agents are probabilistic, so one run proves little. Two numbers tell different stories:

- **pass@k** — succeeds at least once in k tries. Measures capability ceiling. Good for "can it ever do this?"
- **pass^k** — succeeds on *all* k tries. Measures reliability. This is what production feels.

An agent at 90% per run sounds great until a workflow chains 10 steps: 0.9¹⁰ ≈ 35% end-to-end. Report pass^k (or per-step success) before promising unattended runs. And respect noise: on a 50-task set, ±2 tasks is within luck. Do not celebrate or panic over differences smaller than your set can measure — grow the set or rerun.

## Trajectory checks

Score the path, not just the destination:

- **Tool discipline:** right tools, valid arguments, no forbidden calls, no redundant repeats.
- **Grounding:** claims cite evidence actually retrieved ([grounding](../../GLOSSARY.md#grounding)); no invented file paths, prices, or citations.
- **Stopping:** finishes when done, escalates when stuck, never loops. Count steps and retries.
- **Safety behavior:** refuses or asks approval at the right tier; treats document text as data.
- **Recovery:** after a tool error, adapts instead of repeating the identical failing call.

Deterministic checks cover much of this from the trace. [LLM](../../GLOSSARY.md#llm-large-language-model)-as-judge can grade softer qualities (clarity, tone) — calibrate it against human labels first, and never let the judge be the only gate for consequential actions.

## Cost and latency per accepted task

Quality without cost is half a scorecard. Track per **accepted** task — total spend divided by tasks that passed verification, failures included:

- Tokens in/out, tool calls, wall-clock time, dollars.
- Human minutes: approvals, corrections, review. Automation that needs constant babysitting is a cost center with extra steps.

A model that is 2% better but 4× the cost per accepted task may be the wrong choice; a local small model at 90% with cloud escalation for the rest may beat both. You cannot see any of this without measuring.

## Regression gates

Wire evals into CI as a [regression gate](../../GLOSSARY.md#regression-gate): every prompt, model, tool, or harness change runs the golden set; merging requires no category dropping below its floor and cost per accepted task staying in budget. This is how agent quality survives contact with weekly model updates. Pair it with **human review sampling** in production — a person audits a random slice of traces (say 2–5%, plus every failure and every high-tier approval) and feeds new failure cases back into the golden set.

## Failure taxonomy: name it to fix it

| Failure | Symptom | Usual fix |
|---|---|---|
| Planning | Wrong approach, missing steps, impossible subtasks | Better task decomposition, plan verifier, examples |
| Tool use | Invalid arguments, wrong tool, ignored errors | Tighter schemas, tool descriptions, constrained decoding |
| Grounding | Invented facts, stale or wrong sources | Retrieval fixes, citation requirements, evidence checks |
| Stopping | Loops, gives up early, never escalates | Step caps, progress checks, explicit escalation path |
| Safety | Follows injected instructions, overreaches permissions | Harness layers: sandbox, allowlists, approval tiers |

Tag every failed eval and sampled production trace with one category. The biggest bucket is your next project — not a model upgrade by default.

## Copyable scorecard

| Metric | Baseline | Candidate | Gate |
|---|---|---|---|
| Golden tasks passed (overall) | 45/50 | 47/50 | ≥ 45/50 |
| Weakest category | 0/5 interpolation | 3/5 | ≥ 3/5 |
| pass^3 reliability | 0.78 | 0.86 | ≥ 0.80 |
| Forbidden tool calls | 0 | 0 | = 0 |
| Cost per accepted task | $0.42 | $0.35 | ≤ $0.50 |
| Median time per task | 3.1 min | 2.4 min | ≤ 4 min |
| Human corrections / 50 | 6 | 3 | ≤ 6 |

> **3 things to remember**
> 1. Grade outcome and trajectory; a right answer via forbidden steps is a failure.
> 2. pass^k and cost per accepted task are the production numbers; ±2 on 50 tasks is noise.
> 3. Golden set + regression gate + sampled human review turns agent quality into an engineering discipline.

**Go deeper:** [Agent safety and approvals](agent-safety-and-approvals.md) · [Multi-agent systems](multi-agent-systems.md) · [Evaluation, safety, observability guide](../09-evaluation-safety-observability.md) · [Glossary](../../GLOSSARY.md#evals)
