# Dataset Design: The Real Product

## Start with an analogy

Training is an oven. The dataset is the ingredients. A great oven cannot save spoiled food, and a cheap oven does fine with fresh ingredients.

Most fine-tuning failures are dataset failures wearing a training costume. This page is how to cook the ingredients right.

![Dataset funnel: generate wide, dedupe, verify, balance, with held-out eval locked away](../../../assets/dataset-funnel.svg)

![Animated dataset funnel filtering examples down to a verified training set](../../../assets/dataset-funnel.gif)

## What one example looks like

Modern fine-tuning data is conversations, rendered through the model's [chat template](../../../GLOSSARY.md#chat-template) — the exact markers the model saw in its own instruction training. Use the wrong template and quality quietly drops.

One training row, conceptually:

```json
{"messages": [
  {"role": "system", "content": "You repair C# build breaks. Reply with JSON only."},
  {"role": "user", "content": "File: Program.cs\nError: CS1002 ; expected\n<code>..."},
  {"role": "assistant", "content": "{\"root_cause\": \"Missing semicolon\", \"patched_file_content\": \"...\"}"}
]}
```

Three rules hide in that example:

1. **The assistant reply is exactly what production needs.** Same schema, same terseness. The model learns to imitate, so imitate-worthy output only.
2. **Loss usually applies to the assistant tokens only.** The model is graded on its answer, not on re-reading your question. This is called completion-only training.
3. **The system prompt matches production.** Train with the prompt you will serve with, or with a few variants so it does not become brittle.

## Quality beats quantity, with numbers

| Goal | Examples that often suffice | What matters most |
|---|---|---|
| Format / style | 200–500 | Perfect consistency |
| One narrow skill | 1,000–3,000 | Coverage of cases, verified answers |
| Broad assistant behavior | 10,000+ | Diversity, human review |
| Reasoning traces | 5,000–50,000 | Correct final answers, clean traces |

The famous lesson from the LIMA paper: 1,000 carefully curated examples beat 50,000 noisy ones for alignment. For an [SLM (Small Language Model)](../../../GLOSSARY.md#slm-small-language-model) specialist, 2,000 verified examples is a serious dataset. 20,000 unverified ones is a liability.

## Coverage: build a seed matrix

Random examples cluster around easy cases. Instead, list the dimensions of your task and fill the grid deliberately:

- **Task types** — for code repair: syntax, type errors, null references, async misuse, string interpolation…
- **Difficulty** — trivial, typical, nasty edge case.
- **Input shapes** — short/long, clean/messy, with/without extra context.
- **Failure you are fixing** — measured weaknesses of the base model get extra rows.

If your eval shows string-interpolation repairs at 0/5, that cell of the matrix gets 150 examples, not 15. Let measurements aim the data. This is [data curation](../../../GLOSSARY.md#data-curation) as engineering, not vibes.

## Cleaning: dedupe, balance, decontaminate

- **[Deduplication](../../../GLOSSARY.md#deduplication).** Near-identical rows teach memorization and waste epochs. Hash exact matches; check fuzzy similarity on inputs.
- **Balance.** If 80% of answers are one class ("no defect found"), the model learns to always say that. Cap any single pattern.
- **Length sanity.** A few giant examples dominate token count. Truncate or drop outliers beyond your training sequence length.
- **[Contamination](../../../GLOSSARY.md#dataset-contamination) is the cardinal sin.** Your [golden dataset](../../../GLOSSARY.md#golden-dataset) — the held-out test set — must never appear in training, even paraphrased. Split first, generate second, and keep a frozen copy with a date on it.

## Synthetic data from a teacher

Hand-writing 2,000 examples is slow. A bigger [teacher model](../../../GLOSSARY.md#teacher-model) can generate them — if you verify. The safe recipe, expanded in [Distillation and teacher data](../distillation-and-teacher-data.md):

1. Generate candidates with varied seeds from your matrix.
2. **Verify deterministically where possible** — code compiles, tests pass, JSON parses against the schema, the patch actually fixes the break.
3. Filter with rules and a second model; spot-check by hand.
4. Check the teacher's license. Closed-model terms may forbid training competing models on their outputs. Open-weight teachers under Apache 2.0 or MIT keep a published model clean.

Unverified [synthetic data](../../../GLOSSARY.md#synthetic-data) teaches the teacher's mistakes at scale. Verified synthetic data is how small teams build big datasets.

## Common poisons

| Poison | Symptom after training |
|---|---|
| Inconsistent format (sometimes JSON, sometimes prose) | Random format at serving time |
| Wrong answers that look confident | Fluent, wrong, harder to detect |
| Only easy examples | Great demo, fails real inputs |
| Test set leaked into training | Inflated score, real-world collapse |
| One dominant template phrasing | Brittle to reworded prompts |
| Truncated answers (cut mid-JSON) | Model learns to stop mid-structure |

## Write a dataset card

One short file beside the data: source, license, row count, split sizes, generation method, verification method, known gaps, date. Future-you will not remember. Reviewers and users of a published model will ask. This is the [model card](../../../GLOSSARY.md#model-card) habit, applied one step earlier.

> **3 things to remember**
> 1. 2,000 verified examples beat 20,000 noisy ones. Quality is the multiplier.
> 2. Fill a seed matrix aimed at measured weaknesses; dedupe, balance, decontaminate.
> 3. Split the golden test set first and freeze it. Contaminated scores are lies.

Deeper: [Training run anatomy](training-run-anatomy.md) · [Evaluating an SLM](../evaluating-an-slm.md) · [Glossary](../../../GLOSSARY.md)
