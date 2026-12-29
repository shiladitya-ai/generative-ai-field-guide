# 04 · Inference and Serving


> **In simple words:** Inference is just running the model. Serving is running it reliably for many people at once, and measuring speed honestly.

> Terms in **bold** are defined in the [Glossary](../GLOSSARY.md).

**Inference** is running a trained model to get outputs. **Serving** is
exposing it reliably ([API](../GLOSSARY.md#api-application-programming-interface) (Application Programming Interface), queueing,
batching, metrics) to callers.

```mermaid
flowchart LR
    P["Prompt<br/>(system + user + tools)"] --> PRE["Prefill<br/>(parallel prompt processing)"]
    PRE --> KV["KV cache<br/>(Key-Value cache)"]
    KV --> DEC["Decode<br/>(one token at a time)"]
    DEC --> S["Sampling<br/>(temperature / top-p / top-k)"]
    S --> OUT["Streamed tokens<br/>(TTFT = Time To First Token)"]
    S -->|"schema-constrained"| JSON["Structured output<br/>(JSON tool call)"]
    DEC -->|"next token"| KV
```

![Inference serving: prefill, decode, batching, KV cache, and latency metrics](../assets/guide-inference.svg)

## Inference engines and runtimes

| Tool | What it is | Best for |
|------|-----------|----------|
| **llama.cpp** | C/C++ engine; [GGUF](../GLOSSARY.md#gguf) format; [CPU](../GLOSSARY.md#cpu-central-processing-unit)/GPU/Metal/Vulkan | Maximum portability, embedding in apps |
| **Ollama** | Friendly wrapper over llama.cpp + model registry + HTTP API | Local dev: `ollama run <model>` |
| **LM Studio** | Desktop GUI (Graphical User Interface) over llama.cpp/MLX | Exploring models interactively |
| **[vLLM](../GLOSSARY.md#vllm)** | High-throughput server; [PagedAttention](../GLOSSARY.md#pagedattention); continuous batching | Serving many concurrent users on [GPUs](../GLOSSARY.md#gpu-graphics-processing-unit) |
| **[TGI](../GLOSSARY.md#tgi-text-generation-inference)** (Text Generation Inference) | Hugging Face serving stack | Hugging Face ecosystem deployments |
| **[MLX](../GLOSSARY.md#mlx)** | Apple Silicon framework + `mlx-lm` | Mac-native inference and fine-tuning |
| **[ONNX](../GLOSSARY.md#onnx-open-neural-network-exchange) Runtime / TensorRT-LLM** | Optimized graph compilers/runtimes | Production latency-critical serving |

Example choice: prototype with Ollama; embed llama.cpp when shipping a desktop
app; move to vLLM when 50 concurrent users share one [GPU](../GLOSSARY.md#gpu-graphics-processing-unit).

## Quantization: smaller weights, tiny quality cost

**Quantization** stores weights in fewer bits. 16-bit → 4-bit shrinks a model
~4× with usually small quality loss; below 4-bit, quality falls faster.

| Format | Where | Notes |
|--------|-------|-------|
| **GGUF** | llama.cpp/Ollama/LM Studio | Single-file format; levels like Q4_K_M, Q5_K_M, Q8_0 |
| **[AWQ](../GLOSSARY.md#awq-activation-aware-weight-quantization)** (Activation-aware Weight Quantization) | vLLM etc. | 4-bit, protects salient weights |
| **[GPTQ](../GLOSSARY.md#gptq)** | GPU servers | Older 4-bit post-training method |
| **[FP8](../GLOSSARY.md#fp8-8-bit-floating-point) / [INT8](../GLOSSARY.md#int8)** | Datacenter GPUs | Near-lossless, needs hardware support |
| **MLX quant** | Apple Silicon | 4/8-bit for unified memory |

Reading a name: `Q4_K_M` ≈ 4-bit, K-quant scheme, Medium variant. Rule of
thumb: Q4_K_M for tight [VRAM](../GLOSSARY.md#vram-video-ram) (Video RAM), Q5/Q6 when you have headroom, Q8
when quality matters more than size. Always eval *your* task at the chosen
quantization — a code-repair model can lose more from quantization than a
chat model does.

## Sampling parameters

The model outputs probabilities; **sampling** picks the next token.

| Parameter | Effect | Example setting |
|-----------|--------|-----------------|
| **Temperature** | Randomness: 0 = greedy/deterministic-ish | 0–0.2 for tools/code; 0.7–1.0 for brainstorming |
| **[Top-p](../GLOSSARY.md#top-p-nucleus-sampling)** (nucleus) | Only consider tokens covering p of probability mass | 0.9 |
| **[Top-k](../GLOSSARY.md#top-k)** | Only consider k most likely tokens | 40 |
| **Max tokens** | Hard cap on output length | 1,024 for a tool call; prevents runaway verbosity |
| **Stop sequences** | Strings that end generation | `"\n\n"` for single-paragraph answers |
| **Seed** | Reproducibility where supported | Fixed seed in evals |

## Structured output and constrained decoding

When software consumes the output, require a schema. **Constrained decoding**
masks invalid tokens during generation so output *cannot* violate a JSON
(JavaScript Object Notation) schema or grammar — far stronger than asking
nicely in the prompt.

Example: a repair station requires
`{"root_cause": string, "patched_file_content": string}`. With schema-constrained
decoding a small model can hit 3/3 valid tool JSON where free-form prompting
scored 0/3 — then a deterministic verifier (does it compile?) decides acceptance.

## Batching, streaming, and the metrics that matter

- **Streaming**: send tokens as generated (Server-Sent Events). Perceived
  latency drops even if total time is identical.
- **Continuous batching** (vLLM): new requests join the running batch each
  step; throughput multiplies under concurrency.
- **[TTFT](../GLOSSARY.md#ttft-time-to-first-token)** (Time To First Token): prompt processing + queueing. Dominated by
  prompt length (prefill) — long "thinking" modes inflate it.
- **Tok/s** (tokens per second): decode speed; bandwidth-bound ([03](03-hardware.md)).
- **Measure honestly**: report median + p95, state context length, quantization,
  temperature, and whether thinking was on. A tok/s number without those is marketing.

## Serving APIs

The de-facto standard is the **OpenAI-compatible API**: `POST /v1/chat/completions`
with `messages`, `model`, `temperature`, `tools`. Ollama, llama.cpp server,
vLLM, LM Studio, and most cloud providers/aggregators speak it — so code
written against it ports between local and cloud by changing base URL + key.
See `examples/openai_compatible_chat.py`.

## Worked example: local Ollama + curl

```bash
ollama pull qwen3:4b          # download a 4B-class open-weight SLM
ollama serve                  # if not already running; API on :11434

curl http://localhost:11434/api/chat -d '{
  "model": "qwen3:4b",
  "stream": false,
  "options": {"temperature": 0.1, "num_ctx": 16384, "num_predict": 256},
  "messages": [
    {"role": "system", "content": "Answer in one sentence."},
    {"role": "user", "content": "What is a KV cache?"}
  ]
}'
```

Read the response fields: `eval_count` (tokens generated) ÷
`eval_duration` (nanoseconds) = your real tok/s on your hardware.
Then run `examples/ollama_chat.py` for the same call from Python.

## Worked example and failure modes

A chat service sees 20 requests/second, averaging 800 input and 200 output tokens. Prefill is compute-heavy and parallel; decode is one token per step per request, so continuous batching packs ~32 concurrent decodes into each step. If TTFT p95 is 900ms and decode runs 45 tok/s per request, a 200-token answer finishes in ~5.3s. The fix that matters most is usually prefix caching: a shared 600-token system prompt stops being re-prefilled on every request.

Measure like a user, not a benchmark: TTFT, inter-token latency, and end-to-end p95 under realistic concurrency, with prompt and output lengths stated. A single-user tok/s number tells you almost nothing about a loaded service. Also load-test the failure path — queue limits, timeouts, and graceful degradation when the KV cache fills — because that is the behavior your users meet on your worst day, not your best.

| Symptom | Cause | Fix |
|---|---|---|
| TTFT spikes under load | Prefill queueing behind decodes | Chunked prefill; separate prefill/decode pools |
| Throughput fine, users unhappy | Optimizing tok/s, not p95 latency | SLOs on TTFT + inter-token latency |
| OOM at high concurrency | KV cache per request × batch | PagedAttention; cap concurrency/context |
| Streaming stalls then dumps | Buffering in proxy/client | Flush per token; disable response buffering |

**Next:** [05 Training and Fine-Tuning](05-training-and-fine-tuning.md)
