# CPU vs GPU vs NPU — Who Does What?

Your computer has several kinds of "brains." Each is good at a different job. AI uses all of them, but not equally.

## The kitchen analogy, again

- **[CPU](../../GLOSSARY.md#cpu-central-processing-unit) (Central Processing Unit)** — one brilliant head chef. Handles anything, one complex job at a time. Runs your operating system, apps, and logic.
- **[GPU](../../GLOSSARY.md#gpu-graphics-processing-unit) (Graphics Processing Unit)** — 10,000 cooks chopping in parallel. Built for graphics; perfect for AI math.
- **[NPU](../../GLOSSARY.md#npu-neural-processing-unit) (Neural Processing Unit)** — a small specialist appliance, like a rice cooker. It does one AI job very efficiently, using little battery. Common in new laptops and phones.

```mermaid
flowchart TD
    T["A task arrives"] --> D{"What kind of work?"}
    D -->|"Logic, files, decisions"| CPU["CPU<br/>one fast, flexible core"]
    D -->|"Billions of repeated<br/>small calculations"| GPU["GPU<br/>thousands of small cores"]
    D -->|"Small AI job,<br/>battery matters"| NPU["NPU<br/>efficient specialist"]
```

## Simple comparison

| | CPU | GPU | NPU |
|---|---|---|---|
| Workers | A few strong cores | Thousands of small cores | Fixed AI circuits |
| Best at | Logic, variety | Big AI models | Small, always-on AI |
| Memory | Uses system RAM (Random Access Memory), often 16–64 GB | Own [VRAM](../../GLOSSARY.md#vram-video-ram) (Video RAM), often 8–24 GB | Shares system RAM |
| Power use | Medium | High | Very low |
| Example job | Running your apps and the agent's code | Chatting with a local [LLM](../../GLOSSARY.md#llm-large-language-model) (Large Language Model) | Blurring your webcam background |

## When does each one win?

**GPU wins** when you run a real language model locally. It is not close — often 10× to 50× faster than the CPU for generating text.

**CPU wins** for everything around the model: loading files, searching documents, running tools, deciding what to do next. An AI agent is mostly CPU work with GPU bursts.

**NPU wins** for tiny jobs that run all day: voice wake-words, photo cleanup, live captions. It sips battery instead of gulping it.

## The Apple twist: unified memory

On Apple Silicon Macs, the CPU and GPU share one pool of memory. This is called **unified memory**. There is no separate VRAM wall — a Mac with 32 GB of memory can hold a model that would never fit on an 8 GB graphics card. The trade-off: that shared memory is slower than dedicated GPU memory, so answers come out more slowly. Bigger desk, slower hands.

## A tiny example

You ask a local model a question. The CPU loads the app and your document. The GPU generates the answer, word-piece by word-piece. Meanwhile the NPU quietly cleans up your microphone audio. One question, three brains, each doing its best job.

> **3 things to remember**
> 1. CPU = flexible chef, GPU = 10,000 cooks, NPU = efficient appliance.
> 2. Language models belong on the GPU whenever possible.
> 3. Unified memory fits bigger models, but runs them slower.

**Go deeper:** [Hardware guide](../03-hardware.md) · [VRAM and model size](vram-and-model-size.md) · [Glossary](../../GLOSSARY.md)
