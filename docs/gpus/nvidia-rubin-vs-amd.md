# NVIDIA Rubin vs AMD Helios: The Rack Is the Computer

> **Snapshot, not a promise:** specs below are **as of Dec 2026, vendor-claimed — verify before buying.** Both systems were announced for 2026 deployment. Numbers come from the vendors and early coverage, not independent measurement. Links to sources are at the end.

## The story in simple words

Five years ago, you bought a **[GPU](../../GLOSSARY.md#gpu-graphics-processing-unit) chip** and put it in a server.

That world is gone.

Today, NVIDIA and AMD both sell you a **whole rack**. One tall cabinet. Inside it: 72 [GPUs](../../GLOSSARY.md#gpu-graphics-processing-unit), dozens of [CPUs](../../GLOSSARY.md#cpu-central-processing-unit), fast switches, network cards, and liquid cooling pipes. The rack acts like **one giant computer** with one giant memory.

The old way was hiring one brilliant cook. The new way is buying a whole restaurant kitchen, already wired together.

So the real contest is no longer "whose chip is faster?" It is: **whose kitchen is better, and whose recipes (software) can your team actually cook with?**

```mermaid
flowchart LR
    subgraph NV["NVIDIA Vera Rubin NVL72 rack"]
        R1["72 Rubin GPUs<br/>288 GB HBM4 each"]
        C1["36 Vera CPUs<br/>Arm, up to 1.5 TB RAM each"]
        S1["NVLink 6 switches<br/>3 TB/s per GPU"]
    end
    subgraph AMD["AMD Helios rack"]
        R2["72 Instinct MI455X GPUs<br/>432 GB HBM4 each"]
        C2["EPYC Venice CPUs<br/>x86 server chips"]
        S2["UALink over Ethernet<br/>open standard fabric"]
    end
    NV --> Q{"Same question for both:<br/>tokens per second,<br/>per watt, per dollar?"}
    AMD --> Q
```

## NVIDIA Vera Rubin NVL72

**Rubin** is NVIDIA's GPU generation after Blackwell. **Vera** is its matching [CPU](../../GLOSSARY.md#cpu-central-processing-unit). **NVL72** means 72 GPUs linked by NVLink in one rack.

- **72 Rubin GPUs.** Each GPU is built from **2 dies** (two silicon pieces working as one chip). Each holds **288 GB of HBM4** memory — [HBM](../../GLOSSARY.md#hbm-high-bandwidth-memory) means [High Bandwidth Memory](../../GLOSSARY.md#hbm-high-bandwidth-memory), memory stacked right next to the chip for speed. Bandwidth is about **19.2 TB/s** per GPU. In NVIDIA's NVFP4 format (a 4-bit number format for AI), each GPU claims **50 PFLOPS** for inference and **35 PFLOPS** for training. A PFLOP is a thousand trillion math operations per second.
- **36 Vera CPUs.** Each has **88 Olympus Arm cores** and up to **1.5 TB of LPDDR5X** system memory. The CPU is the manager: it runs your code, prepares data, and tells the GPUs what to do.
- **[NVLink](../../GLOSSARY.md#nvlink) 6 fabric.** Every GPU talks to every other GPU at **3 TB/s**. Across the rack, that is **216 TB/s** of total GPU-to-GPU bandwidth. This is why the rack feels like one computer: no GPU waits long for another GPU's data.
- **9 switch trays** hold the NVLink switches that route all that traffic.
- **ConnectX-9 network cards (NICs)** connect the rack to other racks. **BlueField-4 DPUs** (Data Processing Units) handle networking and storage chores so CPUs and GPUs don't have to.
- **Liquid cooling.** A rack like this draws power like a small building floor. Air fans cannot keep up, so coolant flows through cold plates on the chips.
- **[CUDA](../../GLOSSARY.md#cuda) software.** This is NVIDIA's deepest moat. Almost every AI framework, library, and engineer already speaks CUDA. See [how CUDA works](cuda-how-it-works.md).

**Practical example:** a frontier lab training a giant model, or serving millions of chat users, picks Rubin because the whole stack — chips, switches, CUDA libraries, support — arrives as one tested machine.

## AMD Helios

**Helios** is AMD's answer: an open **reference design** that partners build and sell. Its GPU is the **Instinct MI455X**. Its CPU is the 6th-generation **EPYC "Venice"** server chip.

- **72 Instinct MI455X GPUs.** Each holds **432 GB of HBM4** — half again as much memory per GPU as Rubin. AMD claims about **23.3 TB/s** of memory bandwidth and roughly **40 PFLOPS** in FP4. Treat these as claims until independent benchmarks land.
- **EPYC Venice CPUs.** Familiar x86 server processors. If your team already runs AMD servers, this feels like home.
- **[UALink](../../GLOSSARY.md#ualink-ultra-accelerator-link) over Ethernet scale-up.** UALink is an **open standard** for linking GPUs inside a rack — not owned by one vendor. AMD claims around **260 TB/s** of total fabric bandwidth. The bet: open standards let many vendors compete, so prices fall and second sources exist.
- **Pensando Vulcano network cards** connect racks together.
- **[ROCm](../../GLOSSARY.md#rocm) open software.** AMD's answer to CUDA. It is open source and improving fast, but the ecosystem — libraries, tuned kernels, engineer familiarity — is still smaller than CUDA's.
- **Reference design.** AMD designs the blueprint; partners manufacture and support the racks. More choice, but quality and support vary by partner.

**Practical example:** a cloud provider serving a huge [MoE (Mixture of Experts)](../../GLOSSARY.md#moe-mixture-of-experts) model with a very [long context](../../GLOSSARY.md#long-context) picks Helios because 432 GB per GPU means fewer GPUs per model copy — and because an open fabric gives them a second supplier to negotiate with.

## Side by side

| Question | NVIDIA Vera Rubin NVL72 | AMD Helios |
|---|---|---|
| GPUs per rack | 72 Rubin (2 dies each) | 72 Instinct MI455X |
| Memory per GPU | 288 GB HBM4 | 432 GB HBM4 |
| Memory bandwidth per GPU | ~19.2 TB/s | ~23.3 TB/s (AMD-claimed) |
| Total rack GPU memory | ~20.7 TB | ~31.1 TB |
| CPU | 36 Vera, 88 Arm cores each, up to 1.5 TB RAM | EPYC Venice (x86) |
| Scale-up fabric | NVLink 6, proprietary, 216 TB/s rack total | UALink over Ethernet, open standard, ~260 TB/s claimed |
| Software | CUDA — largest ecosystem | ROCm — open source, smaller ecosystem |
| Who builds it | NVIDIA designs; partners sell systems | AMD reference design; partners build |
| Maturity | Cableless tray design, shipping track record from Blackwell racks | Newer; flyover-cable era ending, partner systems ramping |
| Cooling / power | Liquid cooling required; very high rack power | Liquid cooling required; very high rack power — compare measured watts, not brochures |

Note **memory**: Helios packs ~50% more HBM per rack. For giant [MoE](../../GLOSSARY.md#moe-mixture-of-experts) models and million-token contexts, that can mean fewer GPUs per model copy — usually lower cost per answer, if the software can use it well.

## Who picks which?

**Pick NVIDIA Rubin when:**

- Your team and code are already CUDA-shaped. Porting cost is real money.
- You train frontier models and need the most proven, integrated stack today.
- You want one throat to choke: one vendor accountable for the whole rack.

**Pick AMD Helios when:**

- Your workload is memory-bound: huge models, long context, big [KV](../../GLOSSARY.md#kv-cache-key-value-cache) caches.
- You want an open fabric and a second source, so one vendor cannot set your price.
- Your stack is already ROCm-friendly, or you use frameworks that hide the difference.

**Either way, measure these yourself:**

1. **Tokens per second per watt.** Electricity is a permanent bill. Vendor tokens-per-second claims are usually **modeled, not measured**, and often assume perfect batching you will never see.
2. **Tokens per dollar**, including the rack, networking, cooling, and the engineers to run it.
3. **Porting cost.** Weeks of engineer time to move kernels, debug numerics, and re-tune. This line item kills more business cases than chip specs.

## And the others?

Google's **[TPU](../../GLOSSARY.md#tpu-tensor-processing-unit) (Tensor Processing Unit)** pods power its own models and cloud. Intel's **Gaudi** line targets inference value. Every hyperscaler — Microsoft, Amazon, Meta — also builds **custom silicon** for its own workloads. The pattern is the same everywhere: the rack, the fabric, and the software matter as much as the chip. See the [hardware deep guide](../03-hardware.md) and [providers guide](../10-providers-and-ecosystem.md).

## 3 things to remember

> 1. **The rack is the computer now.** 72 GPUs, CPUs, switches, and cooling arrive as one machine.
> 2. **NVIDIA sells integration + CUDA. AMD sells memory + open standards.** That is the real trade.
> 3. **Vendor numbers are claims.** Measure tokens per watt and per dollar on your own workload before believing anyone.

## Sources

- NVIDIA, Vera Rubin NVL72: https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72
- TechStrong Semi, AMD Helios vs Vera Rubin analysis: https://techstrongsemi.com/article/amd-helios-reaches-parity-with-vera-rubin-nvl72-can-open-standards-outflank-nvidia

**Next:** [How CUDA works](cuda-how-it-works.md) · [VRAM and model size](vram-and-model-size.md) · [Choosing a GPU](choosing-a-gpu.md)
