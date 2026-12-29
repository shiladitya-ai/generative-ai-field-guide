# SFT vs Preference Tuning vs RLVR

## Start with an analogy

Teaching a junior engineer has stages. First: "here is how we write a fix — copy this shape." That is [SFT (Supervised Fine-Tuning)](../../../GLOSSARY.md#sft-supervised-fine-tuning).

Later: "both fixes work, but this one is cleaner — prefer this." That is preference tuning.

Later still: "here are 500 broken builds; keep trying until the tests pass." That is learning from verifiable outcomes — [RLVR (Reinforcement Learning with Verifiable Rewards)](../../../GLOSSARY.md#rlvr-reinforcement-learning-with-verifiable-rewards).

Each stage teaches something the previous one cannot. Each is also easier to get wrong.

## The three stages compared

| | [SFT](../../../GLOSSARY.md#sft-supervised-fine-tuning) | Preference ([DPO](../../../GLOSSARY.md#dpo-direct-preference-optimization)) | [RLVR](../../../GLOSSARY.md#rlvr-reinforcement-learning-with-verifiable-rewards) |
|---|---|---|---|
| Data | Input → ideal output pairs | Input → chosen vs rejected output | Tasks + an automatic checker |
| Teaches | Format, skill, house style | Taste, tone, ranking judgment | Reasoning that reaches correct answers |
| Signal | "Imitate this" | "Prefer this over that" | "This passed / this failed" |
| Cost | Lowest; one training pass | Low–medium; pairs + reference model | Highest; generate many attempts, grade each |
| Typical data size | 1k–10k pairs | 1k–20k preference pairs | 1k+ tasks with verifiers |
| Main risk | Memorizing style without skill | Collapsing diversity, length gaming | Reward hacking, training instability |

## SFT: the workhorse

For an [SLM (Small Language Model)](../../../GLOSSARY.md#slm-small-language-model) specialist, SFT does 80% of the job. It fixes format, teaches the task shape, and installs domain habits. Everything in [Dataset design](dataset-design.md) and [Training run anatomy](training-run-anatomy.md) is SFT machinery.

Its limit: SFT only shows good examples. The model never sees "this plausible-looking answer is wrong," so near-miss errors survive.

## Preference tuning: teaching taste

[DPO (Direct Preference Optimization)](../../../GLOSSARY.md#dpo-direct-preference-optimization) is the practical favorite. You give pairs — chosen and rejected answers to the same prompt — and training nudges the model toward chosen, away from rejected, while a frozen reference copy keeps it from drifting too far. No separate reward model, no [RLHF (Reinforcement Learning from Human Feedback)](../../../GLOSSARY.md#rlhf-reinforcement-learning-from-human-feedback) machinery.

Where pairs come from:

- Your SFT model's own outputs, graded by tests or a judge: passing vs failing repairs make natural pairs.
- Human edits: original draft rejected, edited version chosen.
- A stronger model's answer chosen, the small model's answer rejected — carefully, or you teach imitation of a style it cannot sustain.

Watch for degenerate lessons: DPO can learn "longer is better" or "always hedge" if your pairs accidentally correlate. Balance length and style across chosen/rejected.

## Rejection sampling: the cheap middle

[RFT (Rejection Sampling Fine-Tuning)](../../../GLOSSARY.md#rft-rejection-sampling-fine-tuning): sample the current model many times per task, keep only attempts that pass the verifier, SFT on those. It is SFT with self-generated, verified data. Simple, stable, and often most of RLVR's benefit for code and math tasks. If you have a checker, try this before full RL.

## RLVR: learning from checkers

When correctness is machine-checkable — tests pass, answer matches, [JSON (JavaScript Object Notation)](../../../GLOSSARY.md#json-schema) validates, proof verifies — the model can practice at scale and learn from outcomes. Algorithms like [GRPO (Group Relative Policy Optimization)](../../../GLOSSARY.md#grpo-group-relative-policy-optimization) sample a group of attempts per task and reinforce the better-than-average ones.

This is how reasoning models are sharpened. It is also the most expensive and finicky stage: generation dominates cost, and a leaky checker teaches cheating. **Reward hacking** is real — models find the loophole in your verifier (deleting the failing test "passes" the suite) faster than they find the intended skill. Your verifier is now part of the curriculum; audit it like one.

For a laptop-scale [SLM](../../../GLOSSARY.md#slm-small-language-model), RLVR is usually a later chapter. SFT + rejection sampling gets most specialists to their gate.

## Order of operations for an SLM

1. **Baseline first.** Measure the base model on the frozen gate. Know the gap you are closing.
2. **SFT** on verified examples. Re-measure. Most format and skill gains land here.
3. **Rejection sampling** if a verifier exists: harvest the model's own passing attempts, SFT again.
4. **DPO** if taste errors remain — right shape, wrong judgment — and you can build clean pairs.
5. **RLVR** only when the gate still fails on reasoning and the checker is trustworthy.

Skip stages freely. A repair station that hits its gate after SFT is done; extra stages are risk without reward. And never let a later stage train on the golden set — [contamination](../../../GLOSSARY.md#dataset-contamination) ruins every stage equally.

## A worked progression

Repair station, 50 held-out tasks. Base 4B model: 31/50, messy format. After SFT on 2,000 verified examples: 44/50, clean JSON. Rejection sampling adds the model's own passing repairs: 46/50. DPO pairs from passing vs failing attempts: 47/50, fewer degenerate stub fixes. Gate was 45/50 — already passed at rejection sampling. The DPO step was optional polish, and RLVR was never needed. That is the normal shape: big SFT jump, smaller verified-data jump, taste polish, stop.

> **3 things to remember**
> 1. SFT teaches skill and format; preference tuning teaches taste; RLVR teaches verifiable reasoning.
> 2. Rejection sampling is the cheap, stable middle when you have a checker.
> 3. Every stage is judged on the same frozen gate. Stop when the gate passes.

![Three teaching paths from a base model: SFT imitate, DPO prefer, RLVR reward verified success](../../../assets/sft-dpo-rlvr.svg)

Deeper: [The fine-tuning stack](finetuning-stack.md) · [Distillation and teacher data](../distillation-and-teacher-data.md) · [Glossary](../../../GLOSSARY.md)
