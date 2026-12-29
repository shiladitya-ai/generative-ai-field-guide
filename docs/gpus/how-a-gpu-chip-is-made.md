# How a GPU Chip Is Made — Sand to Supercomputer

A [GPU](../../GLOSSARY.md#gpu-graphics-processing-unit) (Graphics Processing Unit) starts as sand. It ends as the brain of an AI data center. In between is one of the most complex factories humans have ever built.

Think of it like baking one giant, perfect cake. Except the cake has billions of tiny switches. And one speck of dust can ruin it.

![Animation: the GPU chip journey, sand to rack](../../assets/gpu-chip-journey.gif)

![Diagram: sand to silicon to wafer to die to package to rack](../../assets/gpu-chip-journey.svg)

## Step 1: Sand becomes silicon

Sand is mostly silicon dioxide. Refine it, melt it, and grow one huge, perfect crystal. This crystal is called an **ingot**. It looks like a shiny metal sausage, about 30 cm (12 inches) across.

Slice the ingot into thin discs. Each disc is a **wafer** — 300 mm wide, under a millimeter thick. Polish it until it is flatter than a mirror. One wafer will become dozens of GPU chips.

## Step 2: Design the chip (before any factory)

First, engineers design the chip on computers. This uses **EDA** (Electronic Design Automation) software. They draw billions of transistors — tiny on/off switches — and simulate the design for years before anything is built.

The finished design becomes a set of **masks**. A mask is like a stencil. Each mask prints one layer of the chip. A modern GPU needs 80+ masks, one per layer.

## Step 3: The fab prints the chip

The wafer goes to a **fab** (fabrication plant, or foundry). For NVIDIA's big AI [GPUs](../../GLOSSARY.md#gpu-graphics-processing-unit), that is usually **TSMC** in Taiwan.

Inside the fab, machines repeat the same dance 1,000+ times:

- **Lithography** shines light through a mask to print a pattern. The newest machines use **EUV** (Extreme Ultraviolet) light, made by one company: **ASML**. Each EUV machine costs roughly as much as a passenger jet.
- **Deposition** adds a thin layer of material.
- **Etch** carves material away.
- **Implant** shoots atoms into the silicon to change how it conducts electricity.

One wafer spends about **three months** in the fab. The air inside is far cleaner than a hospital operating room. A single dust particle can kill a chip.

## Step 4: Test, sort, and cut

Finished wafers are tested while still whole. Each chip site is probed: does it work? How fast can it run?

This is **yield** — the share of chips that work. And **binning** — sorting working chips by speed and quality. The best chips become the flagship product. Slightly weaker ones become cheaper models. Dead ones are scrapped.

Then the wafer is diced — cut with a saw or laser into individual chips. Each chip is a **die** (plural: dies). A die is the actual silicon brain. Everything else is packaging and support.

There is a size limit: one exposure of the lithography machine can print at most about 858 mm². This is the **reticle limit**. The biggest AI GPUs want to be bigger than that. The fix: print **two dies** and join them so closely they act as one. NVIDIA's Blackwell and Rubin GPUs do exactly this.

## Step 5: HBM — memory made separately

A GPU die alone is useless. It needs memory right next to it — very fast memory. That is **[HBM](../../GLOSSARY.md#hbm-high-bandwidth-memory)** (High Bandwidth Memory).

HBM is made in different factories, by memory makers: **SK hynix**, **Samsung**, and **Micron**. DRAM (Dynamic Random Access Memory) dies are ground paper-thin and stacked 8 to 16 high, like a tiny apartment tower. Vertical wires called **TSVs** (Through-Silicon Vias) connect the floors. Each finished stack is one HBM cube.

## Step 6: Advanced packaging — the wedding

Now the GPU dies and HBM stacks are married on one base. This step is called **advanced packaging**. TSMC's version is **[CoWoS](../../GLOSSARY.md#cowos-chip-on-wafer-on-substrate)** (Chip-on-Wafer-on-Substrate).

The dies and HBM stacks sit side by side on a silicon **interposer** — a flat silicon plate full of microscopic wires. Tiny solder balls called **microbumps** connect everything. The interposer sits on a **substrate**, which connects to the outside world.

Why so close? Distance is delay. HBM millimeters from the die can feed it terabytes per second. Memory on the other side of a circuit board cannot. See [memory bandwidth](../../GLOSSARY.md#memory-bandwidth) for why this matters.

## Step 7: Board, server, rack

The packaged chip goes onto a board or module, with power circuits and connectors. Boards go into servers. Servers stack into **racks** — tall cabinets full of GPUs. That is the end of the journey: sand to supercomputer. The rack story continues in [Racks and switches](racks-and-switches.md).

```mermaid
flowchart LR
    S["Sand"] --> I["Silicon ingot<br/>(one perfect crystal)"]
    I --> W["300 mm wafer<br/>(thin sliced disc)"]
    W --> F["Fab: EUV printing<br/>1,000+ steps, ~3 months"]
    F --> D["Dies<br/>(tested, binned, diced)"]
    H["HBM stacks<br/>(memory towers)"] --> P["CoWoS packaging<br/>(dies + HBM on interposer)"]
    D --> P
    P --> B["Board / module"]
    B --> R["Server rack"]
```

## Why AI GPUs are expensive and scarce

Three bottlenecks stack up:

1. **Yield.** Big dies catch more defects. Two giant dies per GPU means two chances to fail.
2. **CoWoS capacity.** Only so many packaging lines exist. Everyone queues for them.
3. **HBM supply.** Each GPU needs many HBM stacks. Memory makers can only stack so fast.

When any one is short, finished GPUs are short — no matter how many wafers the fab prints.

## Practical contrast: your laptop vs a Rubin package

| | Laptop RTX GPU | Rubin AI package |
|---|---|---|
| Dies | One small die | Two huge dies joined as one |
| Memory | GDDR chips on the board, centimeters away | HBM4 stacks millimeters away on the interposer |
| Memory size | 8 GB on a typical laptop | Hundreds of GB per GPU |
| Made for | Games + local AI | Training and serving giant models |
| Cooling | A small fan | Liquid cooling in a data center |

Same family tree. Wildly different scale. Your laptop GPU skipped the CoWoS wedding — its memory sits on the board instead. That is cheaper, and plenty for an [SLM](../../GLOSSARY.md#slm-small-language-model) (Small Language Model). See [VRAM and model size](vram-and-model-size.md).

> **3 things to remember**
> 1. A die is the silicon brain; HBM is its memory; packaging marries them millimeters apart.
> 2. Two dies beat the reticle limit — that is how Blackwell and Rubin get so big.
> 3. Yield, CoWoS, and HBM supply decide how many AI GPUs exist.

**Go deeper:** [Inside a GPU](inside-a-gpu.md) · [Racks and switches](racks-and-switches.md) · [Hardware guide](../03-hardware.md) · [Glossary](../../GLOSSARY.md)

**Sources:** [How Are GPUs Made? — TensorCore](https://tensorcore.si/how-are-gpus-made/) · [How a GPU Is Made: From Wafer to HBM Package and Accelerator Board — Safeguard](https://safeguard.sh/resources/blog/how-a-gpu-is-made-from-wafer-to-hbm-package-and-accelerator-board)
