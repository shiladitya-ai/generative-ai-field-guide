# Fine-Tune an SLM

## Start with an analogy

A fresh [SLM](../../GLOSSARY.md#slm-small-language-model) is a smart new hire. It knows the field, but not your job. Fine-tuning is training week. You show it examples of your work, done your way. It comes back doing the job your way.

The real term is [fine-tuning](../../GLOSSARY.md#fine-tuning). You keep training the model, a little, on your examples.

## How it works, simply

1. **Collect examples.** Each one shows an input and the output you want. A few hundred good examples beat ten thousand sloppy ones.
2. **Train a small add-on.** Instead of changing the whole model, you train a small extra piece called an [adapter](../../GLOSSARY.md#adapter). The base model stays frozen.
3. **Test honestly.** Run the tuned model on cases it never saw. Compare with before.
4. **Ship it.** Merge the adapter in, shrink the file, run it locally like any SLM.

The popular recipe is [QLoRA](../../GLOSSARY.md#qlora-quantized-low-rank-adaptation). In plain words: squeeze the base model small so it fits your [GPU](../../GLOSSARY.md#gpu-graphics-processing-unit), then train only the tiny adapter on top. A laptop graphics card can do it.

```mermaid
flowchart LR
    A["Your examples<br/>input + wanted output"] --> B["Train small adapter<br/>base model frozen"]
    B --> C["Test on held-out cases<br/>never trained on"]
    C --> D{"Better than before?"}
    D -->|Yes| E["Merge, shrink, ship locally"]
    D -->|No| F["Fix examples, retry"]
    F --> A
```

## The golden rule

Keep a test set the model never trains on. This is your [golden dataset](../../GLOSSARY.md#golden-dataset). If test cases sneak into training, scores lie. That trap is called [dataset contamination](../../GLOSSARY.md#dataset-contamination). It is like giving a student the exam answers, then celebrating the grade.

Also check licenses. If a bigger model wrote your training examples, its license may limit what you can build. Open-license teachers keep you safe.

## Tiny example

A 4B model fixes simple code errors but writes messy explanations. You train an adapter on 500 tidy examples. Now its fixes come with clean, short reasons, in your format, every time. Same small model. New house style.

> **3 things to remember**
> 1. Fine-tuning is training week: examples in, specialist out.
> 2. QLoRA trains a tiny adapter, so a laptop GPU is enough.
> 3. Never train on your test set. Honest tests or no trust.

Deeper: [05 Training and Fine-Tuning](../05-training-and-fine-tuning.md) · [Lab 04](../../labs/04-qlora-fine-tune.md) · [Glossary](../../GLOSSARY.md)
