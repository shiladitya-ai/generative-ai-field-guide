# The Fine-Tuning Stack: Tools Without the Hype

## Start with an analogy

Fine-tuning tools are kitchen appliances over the same stove. The stove is [CUDA](../../../GLOSSARY.md#cuda) plus PyTorch. Appliances differ in how much they automate and how much they hide.

Knowing the layers tells you where a failure lives — and it is usually a lower layer than the error message suggests.

## The layers, bottom to top

| Layer | What it is | What breaks |
|---|---|---|
| [GPU](../../../GLOSSARY.md#gpu-graphics-processing-unit) + driver | NVIDIA card, recent driver | Old driver vs new [CUDA](../../../GLOSSARY.md#cuda) runtime |
| CUDA toolkit / runtime | NVIDIA's GPU computing platform | `torch.cuda.is_available()` returns False |
| PyTorch | The tensor/autograd engine everything sits on | CPU-only build installed by accident |
| bitsandbytes | 4-bit/8-bit quantization for [QLoRA](../../../GLOSSARY.md#qlora-quantized-low-rank-adaptation) | Platform support gaps, version pins |
| PEFT + Transformers | Hugging Face adapter + model libraries | [API](../../../GLOSSARY.md#api-application-programming-interface) changes between versions |
| TRL | Trainers: [SFT](../../../GLOSSARY.md#sft-supervised-fine-tuning), [DPO](../../../GLOSSARY.md#dpo-direct-preference-optimization), [GRPO](../../../GLOSSARY.md#grpo-group-relative-policy-optimization) | Config fields renamed across releases |
| Your framework | Unsloth / Axolotl / LLaMA-Factory… | Opinionated defaults you did not read |

Rule: pin versions that are known to work together, in a fresh virtual environment per project. "Latest everything" is how weekends die.

## The frameworks, compared without ranking

| Tool | Shape | Strength | Watch out |
|---|---|---|---|
| **Unsloth** | Python library, notebook-friendly | Fast kernels, low memory, great laptop [QLoRA](../../../GLOSSARY.md#qlora-quantized-low-rank-adaptation) | Linux/WSL2-first; some features lag newest models |
| **TRL** | Hugging Face trainer library | SFT/DPO/GRPO in one place, close to PEFT | You assemble more pieces yourself |
| **Axolotl** | YAML config-driven | Reproducible runs, many model families | Config surface is large; debugging is config archaeology |
| **LLaMA-Factory** | Config + web UI | Broad method coverage, friendly UI | UI hides knobs you eventually need |
| **torchtune** | PyTorch-native recipes | Clean code, no magic | Smaller recipe catalog |

Choosing by goal:

- **First laptop fine-tune, learn the moving parts** → Unsloth or plain TRL + PEFT.
- **Repeatable team runs, config in git** → Axolotl or LLaMA-Factory.
- **DPO/GRPO after SFT** → TRL (or your framework's equivalent trainer).
- **Reading source to understand** → torchtune or TRL.

All of them produce the same artifact: a [LoRA (Low-Rank Adaptation)](../../../GLOSSARY.md#lora-low-rank-adaptation) [adapter](../../../GLOSSARY.md#adapter) folder. Your dataset and gate matter more than the logo.

## Windows reality check

Training stacks are Linux-first. On a Windows machine you have three honest options:

1. **WSL2 (Windows Subsystem for Linux) with Ubuntu** — the standard path. NVIDIA drivers on the Windows side expose the GPU to Linux. Most tools just work here. Keep data on the Linux filesystem for speed.
2. **Native Windows Python** — possible for PyTorch + PEFT + TRL; bitsandbytes and [FlashAttention](../../../GLOSSARY.md#flashattention) support is patchier. Expect to compile or substitute pieces.
3. **Rent a cloud GPU by the hour** — sensible for a one-off bigger run; your dataset and adapter are small files to move.

Serving is the opposite: [Ollama](../../../GLOSSARY.md#ollama) and [llama.cpp](../../../GLOSSARY.md#llamacpp) are happy natively on Windows. Train in WSL2, serve anywhere.

## Install pitfalls that actually bite

- **CPU-only PyTorch.** `pip install torch` without the CUDA index URL can silently install a [CPU](../../../GLOSSARY.md#cpu-central-processing-unit) build. Symptom: training "works" at 100× slower. Check `torch.cuda.is_available()` before anything else.
- **torchvision mismatch.** A torchvision built for a different torch version throws import errors that look unrelated. Install them as a matched pair, or uninstall torchvision if you do not need vision.
- **CUDA version vs driver.** The driver sets the ceiling. A wheel built for a newer CUDA than your driver supports will not see the GPU.
- **bitsandbytes on new [GPUs](../../../GLOSSARY.md#gpu-graphics-processing-unit).** Very new architectures (Blackwell-class laptop cards) may need a recent bitsandbytes or a source build. If 4-bit loading fails, this is suspect number one.
- **GGUF export needs a compiler.** Converting to [GGUF](../../../GLOSSARY.md#gguf) uses llama.cpp tooling; building it needs cmake and a C++ compiler. Install them before export day, not during. See [Merging and export](merging-and-export.md).
- **Disk space.** Base model ~8 GB, checkpoints ~130 MB per adapter save (gigabytes if you save full merged copies), datasets small. Budget 50 GB free and clean checkpoints.

## A sane first environment

```text
WSL2 Ubuntu
Python 3.12 venv (one per project)
torch (CUDA build, verified) + transformers + peft + trl + bitsandbytes
datasets + accelerate
llama.cpp built once, for GGUF export
```

Verify in order: GPU visible → 4-bit base loads → 20-step smoke train → adapter saves and reloads → tiny export. Each step green before the next. That sequence, from [Training run anatomy](training-run-anatomy.md), saves more time than any framework choice.

> **3 things to remember**
> 1. The stack is layers: driver → CUDA → PyTorch → quantization → PEFT/TRL → framework. Debug downward.
> 2. Train in WSL2 on Windows; serve natively with Ollama. Pin matched versions.
> 3. Verify `torch.cuda.is_available()` first. Half of all "slow training" is a CPU build.

![Fine-tuning stack layers from driver and GPU up to framework and training script](../../../assets/finetuning-stack-layers.svg)

Deeper: [Merging and export](merging-and-export.md) · [Serving an SLM](../serving-an-slm.md) · [Glossary](../../../GLOSSARY.md)
