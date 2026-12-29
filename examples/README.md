# Examples

Small, dependency-free Python examples. Each file's docstring says what
concept it teaches and how to run it. Standard library only — no `pip install`.

| File | Concept | Needs |
|------|---------|-------|
| [`ollama_chat.py`](ollama_chat.py) | Local inference via Ollama; [TTFT](../GLOSSARY.md#ttft-time-to-first-token)/tok/s from response fields ([04](../docs/04-inference-and-serving.md)) | Ollama running locally with a pulled model |
| [`openai_compatible_chat.py`](openai_compatible_chat.py) | One client for cloud providers, aggregators, and local servers via the OpenAI-compatible [API](../GLOSSARY.md#api-application-programming-interface) ([10](../docs/10-providers-and-ecosystem.md)) | Base URL + model (+ API key for cloud) in environment variables |
| [`toy_rag.py`](toy_rag.py) | Retrieval-Augmented Generation ([RAG](../GLOSSARY.md#rag-retrieval-augmented-generation)) pipeline: chunk → retrieve → grounded prompt with citations ([06](../docs/06-rag-context-memory.md)) | Nothing — runs offline |
| [`agent_loop.py`](agent_loop.py) | Agent loop with tool registry, step budget, validation, trace log ([07](../docs/07-agents-and-harnesses.md)) | Nothing — runs offline |

```bash
python3 examples/toy_rag.py
python3 examples/agent_loop.py
OLLAMA_MODEL=qwen3:4b python3 examples/ollama_chat.py "What is a KV cache?"
OPENAI_BASE_URL=https://api.example.com/v1 OPENAI_MODEL=some-model OPENAI_API_KEY=... \
  python3 examples/openai_compatible_chat.py "Hello"
```

Never hardcode API keys in code or commit them; use environment variables.
Contributing a new example? Use `templates/example-template.md`.

## More examples

| File | Concept | Needs |
|------|---------|-------|
| [`model_size_calculator.py`](model_size_calculator.py) | Will it fit? Weights (params × bits/weight) + KV-cache estimate vs [GPU](../GLOSSARY.md#gpu-graphics-processing-unit)/unified-memory sizes ([03](../docs/03-hardware.md)) | Nothing — runs offline |
| [`eval_gate.py`](eval_gate.py) | Regression-gate scorecard: quality, safety, latency, cost vs thresholds; exit 0 = ship, 1 = hold ([09](../docs/09-evaluation-safety-observability.md)) | Nothing — demo data built in, or your JSON |
| [`structured_output.py`](structured_output.py) | Schema-constrained tool calls: validator, prose-leak/type/missing-field failures, repair loop ([07](../docs/07-agents-and-harnesses.md)) | Nothing — runs offline |
| [`csharp-ollama-chat/`](csharp-ollama-chat/README.md) | Local chat from C#/.NET: `HttpClient` + `System.Text.Json`, zero NuGet deps, TTFT/tok/s ([04](../docs/04-inference-and-serving.md)) | .NET 8+ SDK, Ollama running |

```bash
python3 examples/model_size_calculator.py --params 4b --quant q4_k_m --context 16384
python3 examples/eval_gate.py            # demo scorecard; try --demo-fail
python3 examples/structured_output.py
```

Ready to measure instead of just run? See the hands-on [labs](../labs/README.md).
