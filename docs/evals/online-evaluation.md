# Online Evaluation

Online evaluation tests changes with real traffic, in controlled doses. Offline evals prove a change *should* help; online evals prove it *does* help, for real users, without breaking trust on the way.

## The one-picture idea

Think of a new recipe in a restaurant. First the kitchen tastes it (offline). Then one table gets it free and the chef watches (shadow/canary). Then it goes on the menu for a week against the old dish (A/B). Only then does it replace the classic.

## The rollout ladder

| Stage | What happens | Users affected |
|---|---|---|
| **Shadow** | New system runs on copies of live requests; outputs logged, never shown | None |
| **Canary** | Small slice (1–5%) gets the new system for real | A few, watched closely |
| **A/B test** | Traffic split between old and new; metrics compared statistically | Half, by design |
| **Full rollout** | New system becomes default; old kept for rollback | Everyone |

[Shadow deployment](../../GLOSSARY.md#shadow-deployment) is the safest first step: real input distribution, zero user risk, direct output comparison. It cannot measure user reaction — for that you need a [canary deployment](../../GLOSSARY.md#canary-deployment) with guardrails and a kill switch.

## Guardrail metrics: decide the abort line first

Before any canary, write down the numbers that trigger automatic rollback:

- Error rate or tool-failure rate above baseline + threshold
- Refusal rate spike, or safety classifier hits
- p95 [latency](../../GLOSSARY.md#latency) or cost per task beyond budget
- Thumbs-down / escalation rate step change

Deciding during an incident is negotiating with yourself. Decide before, automate the rollback, and review after.

## User feedback signals, honestly weighted

- **Explicit:** thumbs up/down, ratings, "report" clicks. Sparse and biased (angry users vote more), but direct.
- **Implicit:** acceptance without edits, copy-paste of output, follow-up corrections, session abandonment, escalation to human. Abundant, but ambiguous — silence can mean satisfaction or surrender.
- **Outcome:** ticket resolved, code merged, purchase completed. The signal that pays salaries; instrument it even if it arrives days later.

Combine them: implicit for volume, explicit for direction, outcome for truth. And keep sampling real conversations for human review — metrics tell you *that* something changed, transcripts tell you *what*.

## A/B tests without fooling yourself

- One change per test, or you will not know what worked.
- Pre-register the primary metric and minimum sample size. Peeking daily and stopping when it looks good manufactures false wins.
- Watch segment effects: overall +2% can hide −10% for your largest enterprise customer or one language.
- Novelty effects fade; run long enough to see week-two behavior, not just launch curiosity.

## Closing the loop

Every online surprise becomes offline armor: failed conversations (sanitized) join the golden set, new attack patterns join the red-team suite, drift alerts get tuned. Online evaluation that does not feed the golden dataset is just watching; the loop is what makes the system compound quality.

## A tiny example

A cheaper model passes offline gates at 87% vs 88%. Shadow mode on live traffic shows its answers diverge mostly on long, messy tickets — a slice the golden set under-weighted. Canary at 2% confirms: resolution rate −6% on long tickets, cost −55%. Decision: route short tickets to the cheap model, long ones to the strong model, add 40 long-ticket cases to the golden set. Neither offline nor online alone would have found that split.

> **3 things to remember**
> 1. Shadow first, canary small, A/B with pre-registered metrics, rollback always ready.
> 2. Guardrail abort lines are decided before launch and automated.
> 3. Feed every online failure back into the golden set — that loop is the product.

**Go deeper:** [What to evaluate](what-to-evaluate.md) · [Observability and tracing](observability-and-tracing.md) · [Evaluation, safety, and observability](../09-evaluation-safety-observability.md)
