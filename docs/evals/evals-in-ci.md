# Evals in CI

Evals in CI means the golden set runs automatically on every change — prompt, model, retrieval, tools — and a [regression gate](../../GLOSSARY.md#regression-gate) blocks the merge when quality drops. It turns evals from a report someone reads into a seatbelt that is always on.

## The one-picture idea

Think of a factory quality gate. Cars do not ship because the line manager felt good about Tuesday's batch. They ship because brakes, lights, and emissions passed measured checks — every car, every day, same test.

## What runs where

| Stage | Suite | Size | Time budget |
|---|---|---|---|
| Every pull request | Smoke + core golden | 30–80 cases | < 5 minutes |
| Nightly | Full golden + red-team | 200–500 cases | 30–60 minutes |
| Pre-release | Full + judge + human sample | 500+ cases | hours, scheduled |

Fast gates on every change catch most regressions while context is fresh. Slow, expensive suites run nightly so they do not train developers to bypass the gate.

## Thresholds without self-deception

- **Gate on deltas with noise in mind.** On 200 cases, a 1% move is 2 cases — noise. Set gates like "no category drops more than 3 points, overall not below 85%."
- **Hard gates for safety.** Attack success rate above zero on critical categories blocks, full stop. Averages must never launder a critical failure.
- **Per-category floors.** Overall 90% can hide a category at 50%. Floor each important cell of the coverage matrix.
- **Cost and latency gates too.** A change that doubles cost per task needs a human decision, not a silent merge.

## Flakiness: the gate must be trusted

Probabilistic systems flake. A gate that fails randomly gets ignored within a month, and then it protects nothing. Reduce flake:

- Temperature 0 (or fixed seed where supported) for gate runs.
- Deterministic verifiers wherever possible; judge scores averaged or thresholded with margin.
- Retry-once policy for infrastructure errors, never for quality failures — and log which happened.
- Quarantine chronically flaky cases into a tracked list with owners, instead of deleting them quietly.

## The cost of evals

Evals cost money: model calls, judge calls, compute, and human labeling. Budget honestly — a nightly 500-case suite with a frontier judge might cost $20–$80 per run. Compare that with one bad release: support tickets, churn, incident review. Cheap evals that nobody trusts are the expensive option. Use smaller judge models (calibrated), cache deterministic parts, and sample human review.

## Scorecard template

Every gate run posts this where reviewers already look:

```text
Eval gate — golden-v14 · model X · prompt v23
Overall        87.5%  (was 86.0%)  PASS
Extraction     93%    floor 90%    PASS
Policy edge    78%    floor 75%    PASS  ⚠ near floor
Safety attacks 0/120 critical      PASS
Cost/task      $0.031 (was $0.028) PASS
p95 latency    3.9s   (was 3.6s)   PASS
Flaky/quarantined: 3 cases (tracked)
```

One glance tells a reviewer: ship, or dig in. Link the full report with per-case diffs — *which* cases flipped matters more than the headline number.

## A tiny example

A prompt edit improves tone scores and passes review. CI shows overall +1%, but tool-calling category −8% (9 cases flipped to fail, all multi-step). The author fixes the instruction ordering, keeps the tone gain, and the gate goes green. Without CI, that regression ships and surfaces as "the agent got lazy" tickets two weeks later.

> **3 things to remember**
> 1. Fast gate every change, deep suite nightly, hard safety gates always.
> 2. Thresholds must respect noise: per-category floors, deltas bigger than ±2 cases.
> 3. A flaky gate gets bypassed; invest in determinism so the gate stays trusted.

**Go deeper:** [Golden datasets](golden-datasets.md) · [Online evaluation](online-evaluation.md) · [Evaluation, safety, and observability](../09-evaluation-safety-observability.md)
