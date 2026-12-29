# C# + Ollama: local chat from .NET

A minimal console program that chats with a **local** model through
[Ollama](https://ollama.com)'s HTTP [API](../../GLOSSARY.md#api-application-programming-interface) — `HttpClient` and
`System.Text.Json` only, **zero NuGet dependencies**, .NET 8+.

Concept: local inference and serving
([docs/04-inference-and-serving.md](../../docs/04-inference-and-serving.md)).
The Python twin is [`../ollama_chat.py`](../ollama_chat.py); same wire
protocol, same timing fields, different language. That portability is the
point: the model server is a local HTTP service, your app is just a client.

## Prerequisites

- [.NET SDK 8+](https://dotnet.microsoft.com/download) (`dotnet --version`)
- Ollama running locally with a model pulled:

```bash
ollama serve            # if not already running as a service
ollama pull qwen3:4b    # ~2.5 GB; any chat model works
```

## Run

From this folder:

```bash
dotnet new console -n CsharpOllamaChat -o . --force   # once: creates the .csproj
dotnet run -- "What is a KV cache?"
```

> `dotnet new` will not overwrite `Program.cs` if you pass `--force` only
> when prompted about the project file; if it does replace `Program.cs`,
> restore it from this repo (`git checkout -- Program.cs`) and re-run.

Configure via environment variables:

```powershell
# PowerShell
$env:OLLAMA_MODEL = "qwen3:4b"; $env:OLLAMA_HOST = "http://localhost:11434"
dotnet run -- "Explain quantization to a C# developer."
```

```bash
# bash
OLLAMA_MODEL=qwen3:4b dotnet run -- "Explain quantization to a C# developer."
```

Expected output: the model's answer, then a timing line such as
`[prompt 42 tok, prefill 380 ms, generated 120 tok at 76.4 tok/s]`.

## What the code teaches

- **Chat shape** — `messages` with `system`/`user` roles is the same
  contract cloud providers use; local vs cloud is a base-URL decision
  (see [docs/02](../../docs/02-models-llm-slm-local-cloud.md)).
- **Sampling + context options** — `temperature 0.2` for factual answers;
  `num_ctx 16384` sizes the [KV](../../GLOSSARY.md#kv-cache-key-value-cache) cache explicitly instead of accepting a
  silent default (memory math: [`../model_size_calculator.py`](../model_size_calculator.py)).
- **Honest metrics** — Ollama returns nanosecond timings; the program
  derives prefill latency (≈ time-to-first-token) and decode tok/s,
  the two numbers every local-inference claim should report.
- **Failure honesty** — if Ollama is down, you get the exact next command,
  not a stack trace.

## Stretch ideas

- Set `"stream": true` and print tokens as they arrive (newline-delimited JSON).
- Add a JSON-schema `format` field and validate the reply with
  `System.Text.Json` — the .NET version of
  [`../structured_output.py`](../structured_output.py).
- Point `OLLAMA_HOST` at another machine on your LAN and feel the
  latency difference between local and remote inference.
