# How LLMs Are Trained

![The training journey](../../assets/training-journey.svg)

## Start with an analogy

Training an [LLM](../../GLOSSARY.md#llm-large-language-model) is raising a very fast reader. First they read a library (pretraining). Then they learn manners and job skills (fine-tuning). Then coaches reward good answers and correct bad ones (preference training). Only at the end do you meet the polite assistant.

The crucial point: a [base model](../../GLOSSARY.md#base-model) is not an assistant. It is a text-completion engine. Everything that makes it helpful, safe, and chat-shaped is added after pretraining.

## Stage 1: data — the library

Everything starts with text: web pages, books, code, papers, forums. Raw web data is mostly junk, so teams spend enormous effort on [data curation](../../GLOSSARY.md#data-curation): filtering spam and low-quality pages, [deduplication](../../GLOSSARY.md#deduplication) (repeated text teaches memorization, not skill), removing personal data, and balancing the [data mixture](../../GLOSSARY.md#data-mixture) — more code makes better coders, more math makes better reasoners. Increasingly, [synthetic data](../../GLOSSARY.md#synthetic-data) written or filtered by other models fills gaps, especially for reasoning traces and rare languages.

Rule of thumb from [scaling laws](../../GLOSSARY.md#scaling-laws): for a model of N parameters, you want roughly 20 tokens of training data per parameter to use it well. An 8B model wants ~160 billion tokens; frontier models train on 10+ trillion.

## Stage 2: pretraining — guess the next token

[Pretraining](../../GLOSSARY.md#pretraining) is one simple game played at staggering scale: hide the next token, guess it, measure the error with [cross-entropy loss](../../GLOSSARY.md#cross-entropy), nudge billions of parameters slightly, repeat trillions of times. The [loss](../../GLOSSARY.md#loss) curve falls slowly and predictably — that predictability is the scaling law: more compute, data, and parameters buys a known amount of improvement, which is why labs can plan billion-dollar runs.

Cost intuition: a frontier pretraining run uses tens of thousands of [GPUs](../../GLOSSARY.md#gpu-graphics-processing-unit) for months. An 8B open model might take a few hundred GPUs for weeks. Your laptop fine-tune later touches a tiny fraction of this.

What you feel as a user: pretraining decides raw knowledge, language fluency, and most reasoning ability. It does not decide politeness or format.

## Stage 3: mid-training and SFT — learning the job

Mid-training continues pretraining on higher-quality, targeted data: long documents to extend context, code and math to sharpen skills. Then [SFT (Supervised Fine-Tuning)](../../GLOSSARY.md#sft-supervised-fine-tuning) shows the model thousands to millions of example conversations — question, good answer — so it learns the chat format, instruction following, and tone. This creates the [instruct model](../../GLOSSARY.md#instruct-model).

What you feel: the model now answers instead of continuing your text, uses headings and lists, and follows "answer in JSON" style requests.

## Stage 4: preference training — coaches

[SFT](../../GLOSSARY.md#sft-supervised-fine-tuning) teaches what good looks like; preference training teaches which of two answers is better. In [RLHF](../../GLOSSARY.md#rlhf-reinforcement-learning-from-human-feedback), humans rank model answers, a reward model learns those tastes, and reinforcement learning pushes the model toward higher reward. [DPO (Direct Preference Optimization)](../../GLOSSARY.md#dpo-direct-preference-optimization) skips the reward model and optimizes directly on chosen/rejected pairs — simpler and very popular for open models.

What you feel: helpfulness, honesty about uncertainty, fewer refusals of harmless requests — and sometimes sycophancy, if coaches rewarded agreeable answers.

## Stage 5: reasoning training — practice with an answer key

For math and code, answers can be checked automatically. [RLVR (Reinforcement Learning with Verifiable Rewards)](../../GLOSSARY.md#rlvr-reinforcement-learning-with-verifiable-rewards) rewards the model when its final answer passes tests or matches the key, so it learns to reason longer and self-check. This is the engine behind modern [reasoning models](../../GLOSSARY.md#reasoning-model) and their [chain-of-thought](../../GLOSSARY.md#cot-chain-of-thought-reasoning) thinking tokens.

What you feel: much stronger multi-step problem solving, at the price of slower, longer answers.

## Stage 6: evals, red teaming, release

Before release, teams run [evals](../../GLOSSARY.md#evals) (benchmarks plus internal task suites) and [red teaming](../../GLOSSARY.md#red-teaming) (attackers probing for harmful outputs, leaks, and jailbreaks). Failures feed back into more training data. Then the model ships as an [API](../../GLOSSARY.md#api-application-programming-interface), as downloadable weights, or both — see [Open vs closed models](open-vs-closed-models.md).

```mermaid
flowchart LR
    A["Curate data"] --> B["Pretraining<br/>next-token loss"]
    B --> C["Mid-training<br/>quality + context"]
    C --> D["SFT<br/>example chats"]
    D --> E["Preference<br/>RLHF / DPO"]
    E --> F["RLVR<br/>verifiable rewards"]
    F --> G["Evals + red team"]
    G --> H["Release"]
```

## What can go wrong at each stage

Each stage has a signature failure. Pretraining on contaminated data inflates benchmarks — [dataset contamination](../../GLOSSARY.md#dataset-contamination) is why leaked test questions make scores meaningless. SFT on narrow, repetitive examples causes [catastrophic forgetting](../../GLOSSARY.md#catastrophic-forgetting), where the model loses skills the examples never exercised. Preference training can over-optimize: answers get longer, more flattering, and more [sycophantic](../../GLOSSARY.md#sycophancy) because human raters unconsciously reward confidence and agreement. [RLVR](../../GLOSSARY.md#rlvr-reinforcement-learning-with-verifiable-rewards) can teach reward hacking — solutions that pass the checker without being right, like hard-coding test outputs.

This is also where [distillation](../../GLOSSARY.md#distillation) fits: a strong teacher model's outputs train a smaller student, which is how many capable [SLMs](../../GLOSSARY.md#slm-small-language-model) are made. The student inherits the teacher's strengths and blind spots, at a fraction of the serving cost. And throughout, teams save [checkpoints](../../GLOSSARY.md#checkpoint) — snapshots of the weights — so a bad stage can be rolled back instead of restarting a months-long run. When you fine-tune an open model yourself, you are repeating stages 3–5 at small scale on top of someone else's stage 2.

> **3 things to remember**
> 1. Pretraining builds knowledge; later stages build behavior.
> 2. Base model ≠ assistant — chat manners are trained in afterwards.
> 3. Scaling laws make improvement predictable, so labs plan compute like budgets.

Deeper: [05 Training and fine-tuning](../05-training-and-fine-tuning.md) · [09 Evaluation and safety](../09-evaluation-safety-observability.md) · [Glossary](../../GLOSSARY.md)
