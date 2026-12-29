# Evals & Safety — The Simple Guide

**Evals** are tests for AI behavior. They answer one question with evidence instead of vibes: *is this model, prompt, or agent actually good enough — and did my last change make it better or worse?*

![Evals hub: seatbelts and dashboard around an AI system](../../assets/evals-hub.svg)

## The one-picture idea

Think of a car.

- **Seatbelts and brakes** are safety evals: red-teaming, guardrails, refusal checks. They limit the damage when something goes wrong.
- **The dashboard** is observability: speed, fuel, warning lights. Traces, cost, latency, drift.
- **The driving test** is your golden dataset: a fixed set of cases the system must pass before it carries passengers.
- **The road test** is online evaluation: shadow mode, canaries, A/B tests with real users, carefully.

A demo is a car rolling downhill once, on a sunny day, with the founder driving. Evals are how you find out whether it stops in the rain, with a stranger driving, on a Tuesday.

## Why "it looked good in the demo" fails

AI systems are probabilistic. The same prompt can produce a great answer at 9:00 and a confident fabrication at 9:01. Three consequences:

1. **One example proves nothing.** You need dozens to hundreds of cases, scored the same way every time.
2. **Every change is a trade.** A prompt tweak that fixes tone can break tool calling. Only a regression suite notices.
3. **Users find the edges.** Real inputs are messier, longer, and occasionally hostile. Safety testing assumes that on purpose.

## Map of this folder

| Page | Question it answers |
|---|---|
| [What to evaluate](what-to-evaluate.md) | Capability, regression, safety, cost — what belongs on the scorecard? |
| [Golden datasets](golden-datasets.md) | How do I build 50–500 cases I can trust? |
| [Scoring methods](scoring-methods.md) | Exact match, verifier, rubric, judge, human — which scorer when? |
| [LLM-as-judge](llm-as-judge.md) | How do I use a model to grade, without fooling myself? |
| [Red-teaming and safety](red-teaming-and-safety.md) | How do I attack my own system before users do? |
| [Observability and tracing](observability-and-tracing.md) | What happened inside that run, and what did it cost? |
| [Evals in CI](evals-in-ci.md) | How do gates block bad changes automatically? |
| [Online evaluation](online-evaluation.md) | Shadow, canary, A/B — testing with real traffic safely |

## A tiny example

Your support agent answers 20 hand-picked questions beautifully in a demo. Your golden set has 200 real tickets, including 30 angry ones, 20 with missing order numbers, and 10 trying to extract a refund policy exception. Score: 71% resolved correctly, 4% hallucinated a policy, median cost $0.03 per ticket. Now you have something to improve — and a number that must not drop when you swap models next month.

> **3 things to remember**
> 1. Evals turn "seems good" into a number you can defend.
> 2. Seatbelts (safety) plus dashboard (observability) plus driving test (golden set) — you need all three.
> 3. If a change is not measured, it is a guess, however confident it feels.

**Go deeper:** [Evaluation, safety, and observability](../09-evaluation-safety-observability.md) · [Agents: evaluating agents](../agents/evaluating-agents.md) · [Glossary](../../GLOSSARY.md)
