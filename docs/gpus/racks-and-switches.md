# Racks and Switches — When 72 GPUs Act Like One

One [GPU](../../GLOSSARY.md#gpu-graphics-processing-unit) is a city of workshops (see [Inside a GPU](inside-a-gpu.md)). But the biggest AI models do not fit in one city. They need a whole country of [GPUs](../../GLOSSARY.md#gpu-graphics-processing-unit), talking constantly.

That talking happens at two speeds. Learning those two speeds explains almost every AI data-center design.

Think of an office building. Inside one floor, people shout across the room — instant. Between buildings, they send mail — slower, and it costs more. GPUs have the same two worlds.

## Scale-up vs scale-out

**Scale-up** means making one tight group bigger. GPUs inside the group talk over [NVLink](../../GLOSSARY.md#nvlink), NVIDIA's fast GPU-to-GPU highway. AMD's equivalent fabric is Infinity Fabric. Scale-up is the shouting-across-the-room world: huge bandwidth, tiny delay.

**Scale-out** means connecting many groups together. This uses normal networking: **Ethernet** or [InfiniBand](../../GLOSSARY.md#infiniband), through network switches. Scale-out is the mail-between-buildings world: still fast, but slower and more expensive per byte.

The design rule is simple: keep the chattiest work inside scale-up. Cross to scale-out only when you must.

## Anatomy of an AI rack

A **rack** is a tall cabinet, about the height of a door. A modern AI rack is not a pile of separate servers. It is one machine, sliced into trays:

- **[Compute](../../GLOSSARY.md#compute-flop) trays** hold the GPUs and their host [CPUs](../../GLOSSARY.md#cpu-central-processing-unit) (Central Processing Units). Each tray is like one server drawer.
- **Switch trays** hold the NVLink switch chips. They are the building's phone exchange — see below.
- **Power shelves and a busbar** feed electricity. A busbar is a thick copper bar running up the rack, like a water main for power. AI racks draw so much current that normal cables would be absurd.
- **Liquid cooling** carries heat away. Cold plates sit on the hot chips; warm water flows to a **CDU** (Coolant Distribution Unit), which hands the heat to the building. Air alone cannot cool a rack this dense.
- **Management** controllers watch temperatures, power, and health, and let operators reboot a tray without touching it.

![Diagram: AI rack anatomy — compute trays, switch trays, power, liquid cooling](../../assets/rack-anatomy.svg)

## The NVLink switch: everyone talks to everyone

Without a switch, GPU A can only talk to the GPUs it is wired to. With an **NVLink switch**, every GPU can talk to every other GPU in the rack, all at once, at full speed. Engineers call this **non-blocking**: no traffic jam at the exchange, even when everyone calls at the same time.

Why does that matter? Splitting one model across GPUs — [tensor parallelism](../../GLOSSARY.md#tensor-parallelism) — makes GPUs swap partial results many times per token. That only works if every swap is fast. The switch is what lets 72 GPUs behave like one giant GPU with one giant memory.

Scale-out switches do the same job one level up, between racks, over Ethernet or InfiniBand. Each server also has a **NIC** (Network Interface Card) for that network. Some systems use a **[DPU](../../GLOSSARY.md#dpu-data-processing-unit)** (Data Processing Unit) — a small computer on the network card that handles networking, storage, and security, so the main [CPU](../../GLOSSARY.md#cpu-central-processing-unit) and GPUs do not have to.

And the **CPU**? It is the host and conductor. It loads the model, runs the operating system, feeds work to the GPUs, and handles everything that is not giant parallel math. GPUs are the orchestra; the CPU holds the baton.

```mermaid
flowchart TD
    subgraph RACK["One rack = scale-up domain"]
        G["72 GPUs<br/>(compute trays)"] <--> SW["NVLink switch trays<br/>(every GPU to every GPU)"]
        CPU["Host CPUs<br/>(conductors)"] --> G
    end
    RACK --> NIC["NIC / DPU<br/>(network card)"]
    NIC --> NET["Scale-out network<br/>Ethernet or InfiniBand switches"]
    NET --> R2["More racks"]
```

## Worked example: NVIDIA Vera Rubin NVL72

NVIDIA's Vera Rubin NVL72 is a reference rack design. One rack contains:

- **72 Rubin GPUs** — the AI engines.
- **36 Vera CPUs** — the hosts, one per two GPUs.
- **9 NVLink switch trays**, each with 4 switch chips — 36 switch chips total, wiring every GPU to every other.
- **216 TB/s** of total NVLink bandwidth inside the rack. For scale: that moves the entire contents of a large laptop drive in a blink, thousands of times over.
- **Liquid cooling** throughout, and a rack power budget up to about **227 kW** ([TDP](../../GLOSSARY.md#tdp-thermal-design-power), Thermal Design Power) — roughly the electricity of a few hundred homes, in one cabinet.

Practical payoff: a model far too big for one GPU spreads across all 72. Because the switch makes them act like one, the model trains and answers as if it lived on a single enormous chip.

## What breaks at rack scale

- **Power.** 227 kW needs serious electrical feeds. Many buildings simply cannot supply many such racks.
- **Cooling.** Heat that dense must leave by water. A cooling failure throttles or stops the rack — see [thermal throttling](../../GLOSSARY.md#thermal-throttling).
- **Cables.** Thousands of copper cables are heavy, costly, and failure-prone. Newer designs use cableless trays that plug straight into a midplane, like drawers into a cabinet.
- **One slow member.** In tightly coupled work, every GPU waits for the slowest. One sick tray can drag down the whole rack.

Your laptop is the opposite extreme: one GPU, one CPU, no switch, no rack. Scale-up of exactly one. That is fine — an [SLM](../../GLOSSARY.md#slm-small-language-model) (Small Language Model) fits in one city. Racks exist for models that need a country.

> **3 things to remember**
> 1. Scale-up (NVLink, inside the rack) is shouting across the room; scale-out (Ethernet/InfiniBand) is mail between buildings.
> 2. The NVLink switch lets every GPU talk to every GPU at full speed — that is what makes a rack act like one giant GPU.
> 3. At rack scale, power and cooling are the real limits, not chips.

**Go deeper:** [Inside a GPU](inside-a-gpu.md) · [How a GPU chip is made](how-a-gpu-chip-is-made.md) · [Hardware guide](../03-hardware.md) · [Architecture and design patterns](../08-architecture-and-design-patterns.md) · [Glossary](../../GLOSSARY.md)

**Sources:** [NVIDIA Vera Rubin NVL72](https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72) · [Vera Rubin NVL72 AI Factory — System Hardware (NVIDIA docs)](https://docs.nvidia.com/reference-architectures/vera-rubin-nvl72-ai-factory/system-hardware)
