#!/usr/bin/env python3
"""Chat via any OpenAI-compatible API: cloud provider, aggregator, or local server.

Concept taught: provider portability (docs/10-providers-and-ecosystem.md) —
the same client code works against frontier labs, inference aggregators,
and local servers (Ollama, llama.cpp, vLLM, LM Studio) by changing only
environment variables. Keys come from the environment, never from code.

Run (cloud/aggregator):
    OPENAI_BASE_URL=https://api.example.com/v1 \
    OPENAI_MODEL=some-model OPENAI_API_KEY=... \
    python3 examples/openai_compatible_chat.py "Hello"

Run (local Ollama's OpenAI-compatible endpoint, no key needed):
    OPENAI_BASE_URL=http://localhost:11434/v1 OPENAI_MODEL=qwen3:4b \
    python3 examples/openai_compatible_chat.py "What is quantization?"
"""

import json
import os
import sys
import urllib.request

BASE_URL = os.environ.get("OPENAI_BASE_URL", "http://localhost:11434/v1").rstrip("/")
MODEL = os.environ.get("OPENAI_MODEL", "qwen3:4b")
API_KEY = os.environ.get("OPENAI_API_KEY", "")  # empty is fine for local servers


def chat(prompt: str) -> dict:
    payload = {
        "model": MODEL,
        "temperature": 0.1,
        "max_tokens": 512,
        "messages": [
            {"role": "system", "content": "Answer concisely and accurately."},
            {"role": "user", "content": prompt},
        ],
    }
    headers = {"Content-Type": "application/json"}
    if API_KEY:
        headers["Authorization"] = f"Bearer {API_KEY}"
    req = urllib.request.Request(
        f"{BASE_URL}/chat/completions",
        data=json.dumps(payload).encode(),
        headers=headers,
    )
    with urllib.request.urlopen(req, timeout=300) as resp:
        return json.loads(resp.read())


def main() -> int:
    prompt = " ".join(sys.argv[1:]) or "What is quantization, in one sentence?"
    try:
        result = chat(prompt)
    except Exception as exc:
        print(f"Request to {BASE_URL} (model={MODEL}) failed: {exc}")
        print("Check OPENAI_BASE_URL / OPENAI_MODEL / OPENAI_API_KEY.")
        return 1
    print(result["choices"][0]["message"]["content"].strip())
    usage = result.get("usage") or {}
    if usage:
        print(f"\n[usage: {usage}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
