# Distillation and Teacher Data: A Big Model Teaches a Small One

## Start with an analogy

A master chef cannot move into your kitchen. But she can write down thousands of recipes, with notes on every decision. Train on those, and your small kitchen cooks surprisingly like hers — for the dishes she taught. That is [distillation](../../GLOSSARY.md#distillation).

![Teacher model generates examples; student SLM trains on the verified ones](../../assets/distillation.svg)

## The basic recipe

1. Pick a **[teacher model](../../GLOSSARY.md#teacher-model)** — bigger, smarter, maybe in the cloud.
2. Ask it to produce [synthetic data](../../GLOSSARY.md#synthetic-data): questions, answers, code fixes, reviews, tool calls.
3. **Filter and verify** every example.
4. [Fine-tune](../../GLOSSARY.md#fine-tuning) the small student on what survives.
5. Evaluate on held-out tasks the student never saw.

The student does not copy the teacher's brain. It copies the teacher's *behavior* on the tasks you showed it. Narrow task, narrow teaching, excellent student. That is why a 4B model can beat a general giant at one job.

## Filtering is where quality is made

Raw teacher output contains confident mistakes. The filter is the product:

- **Deterministic checks first.** Code must compile and pass tests. JSON must match the schema. Math answers must check out. A [deterministic verifier](../../GLOSSARY.md#deterministic-verifier) cannot be flattered.
- **Deduplicate.** Ten thousand near-identical examples teach one thing ten thousand times.
- **Balance the mix.** If 90% of examples are one category, the student becomes a specialist whether you wanted that or not.
- **Keep the rejects.** They show you where the teacher — and your task design — is weak.

Expect to throw away a lot. Keeping 1,000 verified examples beats training on 10,000 unverified ones.

## The license caution (read this before generating)

[Licensing of model outputs](../../GLOSSARY.md#licensing-of-model-outputs) is a real constraint, not fine print:

- Many **closed-model** terms forbid using outputs to train competing models. Distilling a closed frontier model into your published [SLM](../../GLOSSARY.md#slm-small-language-model) can violate those terms.
- **Open-weight teachers** under permissive licenses (Apache 2.0, MIT) are the safer path: the license travels with the model, and distillation is generally allowed. Still read the exact license and the hosting provider's terms.
- Employer tools are not personal teachers. Keep work accounts and personal projects separate.

When in doubt: open-weight teacher, permissive license, documented in your dataset card.

## How much data?

For a narrow skill, hundreds to a few thousand high-quality examples move the needle. Quality and coverage beat raw count. A useful pattern: generate broadly across a **seed matrix** (task type × difficulty × style), verify hard, then look at what categories are thin and generate more there. Stop when held-out scores stop improving — more of the same data then just memorizes.

## Contamination: do not teach the exam

[Dataset contamination](../../GLOSSARY.md#dataset-contamination) is training on your test set. Scores soar; the model learned nothing general. The discipline:

- Split tasks into **train** and **held-out eval** before generating anything.
- Never train on held-out tasks, their answers, or near-duplicates.
- Keep a [golden dataset](../../GLOSSARY.md#golden-dataset) frozen, so scores stay comparable across versions.

## Worked mini example: teach a 4B model build-break repair

Goal: given a broken C# file and compiler errors, output the root cause and a fixed file.

1. **Generate tasks.** A script creates 50 broken projects across 10 break categories — these become the held-out golden set. Locked away.
2. **Teacher data.** An open-weight teacher generates *different* broken files plus fixes. Each fix is verified by actually running the build. Only green builds survive.
3. **Train.** Fine-tune the 4B student ([QLoRA](../../GLOSSARY.md#qlora-quantized-low-rank-adaptation) fits on an 8 GB laptop [GPU](../../GLOSSARY.md#gpu-graphics-processing-unit)) on ~2,000 verified examples in the exact output format the tool expects.
4. **Gate.** Run the frozen 50 golden tasks. Ship only if the student matches or beats the base model's score — and fixes the category the base model scored 0/5 on.

Notice what made this work: verification by compiler, format matched to the tool, and an exam the student never studied.

## Write a dataset card

Record where the data came from while you still remember: teacher model and license, provider terms checked, generation date, seed matrix, filters applied, keep/reject counts, and which tasks were held out. Six months later, when someone asks "can we publish this model?", the card answers in one page. It also makes your result reproducible — another person can rebuild a similar dataset and check your gate scores.

> **3 things to remember**
> 1. Distillation copies behavior on taught tasks — narrow task, strong student.
> 2. Verification is the product: compile it, test it, schema-check it, or throw it away.
> 3. Check the teacher's license, and never train on your held-out exam.

Deeper: [05 Training and Fine-Tuning](../05-training-and-fine-tuning.md) · [09 Evaluation, Safety, Observability](../09-evaluation-safety-observability.md) · [Glossary](../../GLOSSARY.md)
