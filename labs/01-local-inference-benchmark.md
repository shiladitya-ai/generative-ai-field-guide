# Lab 01 — Local inference benchmark

**Goal:** measure time-to-first-token ([TTFT](../GLOSSARY.md#ttft-time-to-first-token)) and decode tokens/second
(tok/s) for a local model across context lengths and quantizations, and
check predicted memory ([model size calculator](../examples/model_size_calculator.py))
against reality.

**Read first:** [03 Hardware](../docs/03-hardware.md),
[04 Inference & serving](../docs/04-inference-and-serving.md).
Glossary: *[KV](../GLOSSARY.md#kv-cache-key-value-cache) cache, prefill, quantization, memory bandwidth*.

**Prerequisites:** [Ollama](https://ollama.com) installed; ~5 GB disk.
A [GPU](../GLOSSARY.md#gpu-graphics-processing-unit) is ideal but CPU-only works (expect single-digit tok/s — that is
also a measurement).

**Time:** 45–60 minutes.

## Steps

1. **Predict.** Before downloading anything, estimate the footprint of a
   4B model at Q4_K_M, 16K context:

   ```bash
   python3 examples/model_size_calculator.py --params 4b --quant q4_k_m --context 16384
   ```

   Write the predicted total in the table below.

2. **Pull and run.**

   ```bash
   ollama pull qwen3:4b
   OLLAMA_MODEL=qwen3:4b python3 examples/ollama_chat.py "Explain a KV cache in three sentences."
   ```

   Record TTFT/prefill and tok/s from the timing line. Run it **three
   times**: the first run includes model loading; report the median of
   runs 2–3, and say so. Cold vs warm is a real effect — measure both.

3. **Vary context.** Repeat with a long prompt (paste ~4,000 words of any
   text, ask for a summary) and compare prefill time. Then, if your
   engine allows, raise/lower `num_ctx` (8K vs 16K vs 32K) and watch
   [VRAM](../GLOSSARY.md#vram-video-ram) (`nvidia-smi` on NVIDIA, Activity Monitor on macOS, Task Manager
   on Windows). The KV cache term in the calculator should track what
   you see.

4. **Vary quantization.** Pull a second quantization of the same family
   if available (e.g. a Q8_0 or Q3 variant tag) and repeat step 2.
   Compare tok/s, memory, and answer quality on the same prompt.

5. **Thinking on/off (reasoning models).** If your model supports a
   thinking mode, run the same question both ways. Record TTFT and total
   tokens. You are measuring the latency price of reasoning tokens.

## Measurement table (fill in)

| Configuration | Predicted GB | Observed VRAM/RAM | TTFT (warm) | Decode tok/s | Notes |
|---------------|--------------|-------------------|-------------|--------------|-------|
| 4B Q4_K_M, 16K, short prompt | | | | | |
| Same, long prompt (~4K words) | | | | | |
| Same, 32K context | | | | | |
| Alternate quantization | | | | | |
| Thinking on (if supported) | | | | | |

## Expected observations

- Decode tok/s is roughly **memory-bandwidth-bound**: smaller
  quantization → faster decode, near-linearly, until quality drops.
- TTFT grows with **prompt length** (prefill), not with answer length.
- VRAM ≈ weights + KV cache + overhead; the calculator should land
  within ~10–15%. If it does not, your engine's defaults (context,
  batch, KV precision) differ from the stated assumptions — find which.
- First-run latency is dominated by model load; never benchmark cold
  and call it inference speed.

## Troubleshooting

- **Model spills to [CPU](../GLOSSARY.md#cpu-central-processing-unit) / very slow:** context or quantization too big
  for VRAM. Lower `num_ctx`, pick a smaller quant, re-check with the
  calculator.
- **tok/s far below reviews:** check the model is fully on GPU
  (`ollama ps` shows processor split), close other GPU consumers, and
  confirm you are not measuring the cold run.
- **Out of memory at long context:** that is the KV cache term. Halve
  context or enable KV-cache quantization if your engine supports it.

## Stretch goals

- Benchmark the same model through llama.cpp directly and compare.
- Add a second model (embedding model) alongside and measure the
  headroom the calculator promised.
- Plot tok/s vs quantization bpw; find your hardware's knee.
