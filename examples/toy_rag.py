#!/usr/bin/env python3
"""Toy Retrieval-Augmented Generation (RAG) with zero dependencies.

Concept taught: the RAG pipeline (docs/06-rag-context-memory.md) —
chunk documents, retrieve the most relevant chunks for a question, and
assemble a grounded prompt that requires citations. Retrieval here is
bag-of-words cosine similarity; production systems swap in embedding
vectors + hybrid keyword search + a reranker, but the shape is identical.

Run:
    python3 examples/toy_rag.py
    python3 examples/toy_rag.py "how fast is a 4B model on a laptop GPU?"
"""

import math
import re
import sys
from collections import Counter

DOCUMENTS = {
    "hardware-notes": (
        "A 4B model quantized to Q4_K_M uses about 2.5 GB of weights. On an 8GB "
        "laptop GPU with 16K context it measured roughly 80 tokens per second. "
        "Token generation speed is limited by memory bandwidth, not compute."
    ),
    "repair-results": (
        "The build-break repair station scored 45 of 50 golden tasks with a local "
        "4B model. String-interpolation tasks scored 0 of 5, a systematic blind "
        "spot that became the fine-tuning target."
    ),
    "rag-notes": (
        "Retrieval-Augmented Generation grounds answers in retrieved documents. "
        "Hybrid search combines vector similarity with keyword matching, and a "
        "reranker improves precision before the grounded prompt is assembled."
    ),
    "agent-notes": (
        "An agent harness enforces policy, budgets, approvals, and deterministic "
        "verifiers around the model. Agents propose; deterministic systems decide."
    ),
}


def chunk(text: str, size: int = 40, overlap: int = 8) -> list[str]:
    """Split text into word chunks with overlap (production: token-aware)."""
    words = text.split()
    step = max(1, size - overlap)
    return [" ".join(words[i : i + size]) for i in range(0, len(words), step)]


def vectorize(text: str) -> Counter:
    return Counter(re.findall(r"[a-z0-9]+", text.lower()))


def cosine(a: Counter, b: Counter) -> float:
    shared = set(a) & set(b)
    dot = sum(a[t] * b[t] for t in shared)
    norm = math.sqrt(sum(v * v for v in a.values())) * math.sqrt(
        sum(v * v for v in b.values())
    )
    return dot / norm if norm else 0.0


def retrieve(question: str, top_k: int = 2) -> list[tuple[float, str, str]]:
    q = vectorize(question)
    scored = []
    for source, text in DOCUMENTS.items():
        for piece in chunk(text):
            scored.append((cosine(q, vectorize(piece)), source, piece))
    return sorted(scored, reverse=True)[:top_k]


def grounded_prompt(question: str, hits: list[tuple[float, str, str]]) -> str:
    sources = "\n".join(
        f"[{i}] ({source}) {piece}" for i, (_, source, piece) in enumerate(hits, 1)
    )
    return (
        "Answer ONLY from the sources below. Cite sources like [1]. "
        "If the sources do not contain the answer, say so.\n\n"
        f"Sources:\n{sources}\n\nQuestion: {question}\nAnswer:"
    )


def main() -> int:
    question = " ".join(sys.argv[1:]) or "What was the repair score and its blind spot?"
    hits = retrieve(question)
    print(f"Question: {question}\n")
    print("Retrieved chunks (score, source):")
    for score, source, _ in hits:
        print(f"  {score:.3f}  {source}")
    print("\n--- Grounded prompt (send this to any model) ---")
    print(grounded_prompt(question, hits))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
