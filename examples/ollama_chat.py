#!/usr/bin/env python3
"""Chat with a local model served by Ollama.

Concept taught: local inference (docs/04-inference-and-serving.md) — calling
a model on your own hardware over HTTP, and reading honest performance
numbers (tokens generated / eval duration = tokens per second).

Run:
    ollama pull qwen3:4b        # any model you have pulled
    ollama serve                # if not already running
    python3 examples/ollama_chat.py "What is a KV cache?"
    OLLAMA_MODEL=llama3.1:8b OLLAMA_HOST=http://localhost:11434 \
        python3 examples/ollama_chat.py "Explain attention in one sentence."
"""

import json
import os
import sys
import urllib.request

HOST = os.environ.get("OLLAMA_HOST", "http://localhost:11434")
MODEL = os.environ.get("OLLAMA_MODEL", "qwen3:4b")


def chat(prompt: str) -> dict:
    payload = {
        "model": MODEL,
        "stream": False,
        "options": {"temperature": 0.1, "num_ctx": 16384, "num_predict": 512},
        "messages": [
            {"role": "system", "content": "Answer concisely and accurately."},
            {"role": "user", "content": prompt},
        ],
    }
    req = urllib.request.Request(
        f"{HOST}/api/chat",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=300) as resp:
        return json.loads(resp.read())


def main() -> int:
    prompt = " ".join(sys.argv[1:]) or "What is a KV cache, in one sentence?"
    try:
        result = chat(prompt)
    except Exception as exc:  # connection refused, model not pulled, ...
        print(f"Could not reach Ollama at {HOST} (model={MODEL}): {exc}")
        print("Start it with `ollama serve` and pull a model, e.g. `ollama pull qwen3:4b`.")
        return 1
    print(result["message"]["content"].strip())
    tokens = result.get("eval_count", 0)
    seconds = result.get("eval_duration", 0) / 1e9
    if tokens and seconds:
        print(f"\n[{tokens} tokens in {seconds:.2f}s = {tokens / seconds:.1f} tok/s on your hardware]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
