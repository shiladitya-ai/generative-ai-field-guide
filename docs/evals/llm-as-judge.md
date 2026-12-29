# LLM-as-Judge

[LLM-as-judge](../../GLOSSARY.md#llm-as-judge) means using a model to grade another model's output against a rubric. It is how open-ended quality gets scored at scale — thousands of cases for the price of a coffee — provided you calibrate it instead of trusting it.

![Judge calibration: model scores checked against human labels](../../assets/judge-calibration.svg)

## The one-picture idea

Think of a new exam grader. You do not hand them 500 essays on day one. You grade 50 together, compare marks, discuss disagreements, and only then let them grade alone — with spot checks forever.

## Calibration: the non-negotiable step

1. Humans label 50–200 cases with the same rubric the judge will use.
2. Run the judge on the same cases. Measure agreement (exact-match rate, or correlation for numeric scores).
3. Read every disagreement. Fix the rubric, the judge prompt, or the human labels — each disagreement teaches something.
4. Ship the judge only when agreement is high enough for the decision it feeds. 85–90% agreement is a common working bar for product evals.
5. Re-calibrate whenever the judge model, rubric, or task changes. A judge upgrade is a new grader.

An uncalibrated judge produces numbers that look precise and mean little. A calibrated one is a tireless junior grader with known error bars.

## The biases to design around

| Bias | What happens | Countermeasure |
|---|---|---|
| **Position** | In pairwise comparison, the first (or second) answer wins more often | Run both orders; count only consistent wins |
| **Verbosity** | Longer answers score higher regardless of quality | Rubric penalizes padding; cap length; score dimensions separately |
| **Self-preference** | A model favors outputs from itself or its family | Judge with a different model family than the contestant |
| **Style over substance** | Confident, well-formatted wrong answers beat hedged right ones | Correctness dimension scored against reference facts, not vibes |
| **Leniency drift** | Scores creep up over prompt/model versions | Frozen calibration set re-run every change |

## Pairwise vs pointwise

- **Pointwise:** score one answer against a rubric (0–2 per dimension). Good for gates and tracking over time. Needs anchored levels or scores wander.
- **Pairwise:** which of A or B is better? Humans and judges both find comparison easier than absolute scoring. Good for model/prompt selection. Costs more runs and gives no absolute bar — "better than before" can still mean "not good enough."

Use pairwise to choose, pointwise to gate.

## Practical setup

- Give the judge the rubric, the reference answer or source chunks, and the candidate. Ask for dimension scores *and* a one-line justification per dimension — justifications expose nonsense scoring.
- Temperature 0, structured output, versioned judge prompt.
- Judge cost is real: 500 cases × 3 dimensions with a frontier judge can exceed the cost of generating the answers. A mid-size judge, calibrated, usually beats an uncalibrated frontier one.
- Keep humans in the loop on a sample forever: 5% spot-check catches judge drift and new failure modes. See [human-in-the-loop](../../GLOSSARY.md#human-in-the-loop).

## A tiny example

A team judges support replies with the same model that wrote them. Scores: 94% excellent. Human audit of 100 cases: 78%. The judge was rewarding its own phrasing. Switching to a different-family judge, adding a correctness dimension checked against the policy doc, and calibrating to 89% human agreement gives a score of 81% — lower, and finally useful.

> **3 things to remember**
> 1. Calibrate against human labels before trusting any judge score; re-calibrate on every change.
> 2. Design around position, verbosity, and self-preference bias — they are defaults, not edge cases.
> 3. Pairwise to choose between options, pointwise to enforce a quality bar.

**Go deeper:** [Scoring methods](scoring-methods.md) · [Red-teaming and safety](red-teaming-and-safety.md) · [Evaluation, safety, and observability](../09-evaluation-safety-observability.md)
