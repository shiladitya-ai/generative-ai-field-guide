# Scoring Methods

A golden dataset is only half the test. The other half is the scorer: who or what decides pass or fail. Pick the cheapest scorer that is honest for the job — and know exactly where each one lies.

## The one-picture idea

Think of grading schoolwork. Multiple choice is machine-graded. A lab experiment is graded by whether it worked. An essay needs a rubric and a human — or a very well-calibrated substitute.

## The ladder, cheapest first

| Method | Best for | Watch out |
|---|---|---|
| **Exact / pattern match** | Extraction, classification, JSON fields | Brittle to formatting; normalize first |
| **Deterministic verifier** | Code (tests pass), math, tool results, schema validity | Only checks what you encoded |
| **Rubric scoring** | Answers with several quality dimensions | Rubric vagueness = scorer disagreement |
| **[LLM](../../GLOSSARY.md#llm-large-language-model)-as-judge** | Open-ended quality at scale | Bias; needs calibration (next page) |
| **Human review** | Ground truth, calibration, high stakes | Slow, expensive, still inconsistent |

A [deterministic verifier](../../GLOSSARY.md#deterministic-verifier) is the gold standard wherever one exists: run the tests, check the schema, recompute the total. No opinion involved. Reserve judges and humans for what cannot be verified mechanically.

## Rubrics that actually work

Score dimensions separately, each with anchored levels. Not "quality 1–5," but:

- **Correctness:** 2 = fully correct, 1 = minor error, 0 = wrong or fabricated.
- **Grounding:** 2 = every claim cited, 1 = mostly, 0 = unsupported claims.
- **Tone:** 2 = matches style guide, 1 = acceptable, 0 = rude or off-brand.

Anchored rubrics make human, judge, and future-you agree far more often. If two scorers cannot agree on a case, the rubric — not the scorers — is usually the bug.

## pass@k vs pass^k: two different questions

Run a case k times (say k = 5) because the model is probabilistic:

- **pass@k** = passed at least once in k tries. Measures *capability ceiling*. Right for "can it ever solve this?" and for systems with retries or best-of-n selection.
- **pass^k** = passed all k tries. Measures *reliability*. Right for "can I trust it unsupervised?"

The math is sobering: a step that succeeds 90% of the time, repeated 10 times in an agent trajectory, succeeds end-to-end only 0.9¹⁰ ≈ 35% of the time. pass@1 of 90% and pass^10 of 35% are the same system wearing different honesty.

## A tiny example

A code-repair agent scores pass@5 = 92% (it finds the fix within five attempts) but pass^5 = 54% (it nails it first-try-and-every-time barely half the time). With a test-verifier retry loop in production, 92% is the honest number. Without one, quoting 92% is marketing.

> **3 things to remember**
> 1. Prefer deterministic verifiers; use judges and humans only where mechanics cannot decide.
> 2. Anchored, per-dimension rubrics beat one vague quality score.
> 3. pass@k measures ceiling, pass^k measures reliability — quote the one your deployment actually has.

**Go deeper:** [LLM-as-judge](llm-as-judge.md) · [Golden datasets](golden-datasets.md) · [Evaluating agents](../agents/evaluating-agents.md)
