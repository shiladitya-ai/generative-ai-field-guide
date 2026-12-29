# How CUDA Works: Manager, Workers, and Kernels

**[CUDA](../../GLOSSARY.md#cuda)** is NVIDIA's software platform for running your code on a [GPU](../../GLOSSARY.md#gpu-graphics-processing-unit). It is the reason NVIDIA hardware is so hard to leave: decades of libraries and engineer habits live here.

## The analogy

- The **[CPU](../../GLOSSARY.md#cpu-central-processing-unit) is the manager.** One brilliant head chef. It runs your program, makes decisions, and hands out work.
- The **GPU is 10,000 workers.** Each worker is simple. But they all work at the same time.

CUDA is the language the manager uses to give orders, and the system that organizes the workers.

![CUDA flow: CPU manager sends kernels to GPU workers](../../assets/cuda-flow.svg)

## Host and device

CUDA calls the CPU side the **host** and the GPU side the **device**. They have separate memories. Your data starts in system RAM (host memory). The GPU can only compute on data in its own memory, [VRAM](../../GLOSSARY.md#vram-video-ram) (device memory).

So every CUDA program follows the same dance:

1. **Copy** data from host to device.
2. **Launch kernels** — small programs that run on the GPU.
3. **Copy** results back to the host.

Copies travel over **[PCIe](../../GLOSSARY.md#pcie-peripheral-component-interconnect-express)** (the slot your GPU plugs into) or, on big systems, **NVLink-C2C** (a much faster CPU-to-GPU link). Copies are slow compared to GPU math. Good CUDA programs copy rarely and compute a lot in between.

![Animation: a kernel launches thousands of threads at once](../../assets/cuda-kernel.gif)

## Kernels, threads, blocks, grids

A **kernel** is a function that runs on the GPU. When you launch it, you don't run it once. You run it **thousands of times at once**. Each run is a **thread**. Threads are grouped into **blocks**, and blocks form a **grid**.

```mermaid
flowchart TD
    G["Grid<br/>(the whole job)"] --> B1["Block 1<br/>256 threads"]
    G --> B2["Block 2<br/>256 threads"]
    G --> B3["Block 3<br/>256 threads"]
    B1 --> W["Warps: groups of 32 threads<br/>marching in lockstep"]
    B2 --> W
    B3 --> W
    W --> SM["SM (Streaming Multiprocessor)<br/>the GPU's work units schedule warps"]
```

Three ideas make this click:

- **Warp:** threads execute in groups of **32**, called warps, all doing the same instruction at the same time — like a rowing crew. If threads in a warp disagree on a branch, the crew rows both ways in turn, and you pay twice.
- **[SM](../../GLOSSARY.md#streaming-multiprocessor-sm) (Streaming Multiprocessor):** the GPU is made of many SMs. Each SM is a work unit with its own cores. The hardware **schedules** warps onto SMs automatically. More warps ready than SMs can hold is good — when one warp waits for memory, another runs. This hiding of waiting is the GPU's superpower.
- **You describe the grid; hardware does the rest.** You say "run this on 1 million items." CUDA maps that onto whatever [GPU](../../GLOSSARY.md#gpu-graphics-processing-unit) is installed.

## The memory hierarchy: desk, shelf, warehouse

GPU memory comes in layers. Closer is faster and smaller — like a desk, a shelf, and a warehouse.

| Layer | Analogy | Size | Who uses it |
|---|---|---|---|
| **Registers** | In your hand | Tiny | One thread |
| **Shared memory** | The desk | Small, very fast | Threads in one block, together |
| **L2 cache** | The shelf | Medium | Whole GPU, automatically |
| **HBM / [VRAM](../../GLOSSARY.md#vram-video-ram)** | The warehouse | Huge (8–288 GB), slowest | Whole GPU |

Fast kernels keep hot data on the desk (shared memory and registers) and visit the warehouse ([HBM](../../GLOSSARY.md#hbm-high-bandwidth-memory)) as rarely as possible. Most GPU optimization is really memory-traffic optimization.

## A tiny CUDA program

This kernel adds two arrays, element by element. One thread handles one element.

```cpp
__global__ void add(const float* a, const float* b, float* c, int n) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;  // my element index
    if (i < n) c[i] = a[i] + b[i];                  // do my one addition
}

// Host (CPU) side:
add<<<blocks, 256>>>(d_a, d_b, d_c, n);  // launch: grid of blocks, 256 threads each
cudaDeviceSynchronize();                 // wait until the GPU finishes
```

Line by line, in simple words:

- `__global__` means "this function runs on the GPU, called from the [CPU](../../GLOSSARY.md#cpu-central-processing-unit)."
- Each thread computes **its own index** `i` from its block and thread numbers. No thread needs to ask anyone else.
- `if (i < n)` guards the edge, because grids rarely divide the work exactly.
- `<<<blocks, 256>>>` is the launch: how many blocks, how many threads per block.
- `cudaDeviceSynchronize()` makes the manager wait. Launches are **asynchronous** — the CPU gives the order and walks away unless told to wait.

## Streams: overlap the copying and the cooking

A **stream** is a queue of GPU work. Work in one stream runs in order. Work in **different streams can overlap**: while stream 1 computes, stream 2 copies the next batch of data in. The kitchen never sits idle waiting for ingredients. Serving systems use streams to keep the GPU fed under many users.

## You rarely write kernels by hand

Real AI code stands on libraries:

- **cuBLAS** — matrix multiplication, the core math of neural networks, tuned per GPU generation.
- **cuDNN** — neural network building blocks (attention, normalization, activations).
- **NCCL** — multi-GPU communication, so 72 [GPUs](../../GLOSSARY.md#gpu-graphics-processing-unit) in a rack can share work.
- **Frameworks** like PyTorch turn your model code into a sequence of these kernel launches automatically.

Your CUDA C++ compiles to **PTX** (portable virtual instructions), then to **SASS** (real machine code for one GPU). The **driver** and **runtime** handle loading and scheduling. This two-step compile is why old CUDA programs run on new GPUs.

## Practical example: one LLM decode step

Generating **one token** from a language model is a parade of kernels:

1. **Embedding lookup** — fetch the vector for the last token.
2. For each layer: **attention kernels** read the [KV](../../GLOSSARY.md#kv-cache-key-value-cache) cache; **matmul kernels** (cuBLAS) do the heavy math.
3. **Sampling kernel** picks the next token.

Two lessons fall out of this:

- **Small batches waste the GPU.** One user, one token at a time, means tiny matrices. 10,000 workers, only a few hundred busy. That is why serving systems batch many users together — see [throughput](../../GLOSSARY.md#throughput) and the [inference deep guide](../04-inference-and-serving.md).
- **[Kernel](../../GLOSSARY.md#kernel-gpu-kernel) launch overhead matters for [SLMs](../../GLOSSARY.md#slm-small-language-model).** Each launch costs microseconds of manager time. A small model launches many small kernels, so launch overhead can rival the math itself. Tricks like CUDA Graphs (record the parade once, replay it with one order) exist exactly for this.

## The AMD equivalent

AMD's platform is **[ROCm](../../GLOSSARY.md#rocm)**, and its CUDA-like language is **HIP** — deliberately similar, so CUDA code can be ported, sometimes semi-automatically. **Triton**, a Python-based kernel language, compiles to both NVIDIA and AMD GPUs, which makes it the portability escape hatch many teams use. The concepts on this page — kernels, warps (AMD calls them wavefronts), memory hierarchy, streams — transfer almost one-to-one. Only the names and the library maturity differ. Compare the hardware in [NVIDIA Rubin vs AMD Helios](nvidia-rubin-vs-amd.md).

## 3 things to remember

> 1. **CPU manages, GPU workers compute.** CUDA is how orders flow between them.
> 2. **A kernel is one small program run by thousands of threads**, organized in warps of 32, scheduled onto SMs.
> 3. **Memory distance decides speed.** Keep data close, copy rarely, batch enough work to keep every worker busy.

**Next:** [NVIDIA Rubin vs AMD Helios](nvidia-rubin-vs-amd.md) · [CPU vs GPU vs NPU](cpu-vs-gpu-vs-npu.md) · [Hardware deep guide](../03-hardware.md)
