# RAG (Retrieval-Augmented Generation) — The Simple Guide

**[RAG](../../GLOSSARY.md#rag-retrieval-augmented-generation)** means **Retrieval-Augmented Generation**. In plain words: before the AI answers, it looks things up in your documents — then answers using what it found.

## The exam analogy

Imagine two students taking a test.

- The first student memorized everything months ago. Smart, but their memory is frozen, sometimes fuzzy, and they never saw your company's private notes.
- The second student takes an **open-book exam**. For each question, they flip to the right page, read it, and answer from the book.

A plain AI model is the first student. RAG turns it into the second one. That one change fixes three big problems: the model can use **your private documents**, it can use **fresh information** added yesterday, and it can **show its sources** so you can check the answer.

```mermaid
flowchart LR
    Q["Your question"] --> S["Search your<br/>documents"]
    S --> P["Best matching<br/>passages"]
    P --> M["AI model reads<br/>passages + question"]
    M --> A["Answer<br/>with citations"]
```

## Why people love RAG

- **No retraining.** Add a document, and the AI can use it minutes later. No expensive training run.
- **Fewer made-up facts.** When the answer must come from a found page, the model invents less. This is called **grounding**.
- **Checkable answers.** Citations point to the exact passage, like footnotes in an essay.

RAG is not magic, though. If the search finds the wrong pages, the answer will be wrong too — confidently. The pages in this folder show how to get the search right.

## Map of this folder

| Page | Question it answers |
|---|---|
| [How RAG works](how-rag-works.md) | What are the five steps, in plain language? |
| [Chunking and embeddings](chunking-and-embeddings.md) | How do documents become searchable? |
| [RAG mistakes and fixes](rag-mistakes-and-fixes.md) | Why is my RAG answering badly — and how do I fix it? |
| [Vector databases](vector-databases.md) | [HNSW](../../GLOSSARY.md#hnsw-hierarchical-navigable-small-world)/ANN, metadata filters, sizing math |
| [Hybrid search and reranking](hybrid-search-and-reranking.md) | [BM25](../../GLOSSARY.md#bm25-best-matching-25) + dense + RRF + cross-encoder judge |
| [RAG evaluation](rag-evaluation.md) | Recall@k, faithfulness, golden sets, CI gates |
| [Advanced RAG](advanced-rag.md) | [GraphRAG](../../GLOSSARY.md#graphrag), agentic RAG, when not to use RAG |
| [RAG in production](rag-in-production.md) | Ingestion, freshness, ACLs, observability |

## A tiny example

You ask: "What is our refund policy for opened items?" Without RAG, the model guesses a generic policy. With RAG, it searches your policy handbook, finds the opened-items paragraph, and answers from it — with a citation to that paragraph. Same model. Better exam rules.

> **3 things to remember**
> 1. RAG = look it up first, then answer. An open-book exam.
> 2. It gives the model your documents, fresh facts, and citations.
> 3. Bad search means bad answers — retrieval quality is everything.

**Go deeper:** [RAG, context, and memory guide](../06-rag-context-memory.md) · [Glossary](../../GLOSSARY.md)
