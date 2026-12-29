# How RAG Works — Five Simple Steps


![Animation: the RAG pipeline, documents to cited answer](../../assets/rag-pipeline.gif)

**[RAG](../../GLOSSARY.md#rag-retrieval-augmented-generation) (Retrieval-Augmented Generation)** sounds complex. It is really just a librarian and a writer working together. The librarian finds the right pages. The writer turns them into an answer.

![RAG as an open-book exam: find the page, then answer](../../assets/rag-open-book.svg)

## The five steps

**Step 1 — Collect documents.** Gather what the AI may look up: handbooks, manuals, wikis, PDFs, web pages. This is your "book" for the open-book exam.

**Step 2 — Cut into chunks.** Split each document into small passages, called **chunks** — often a paragraph or two. Searching whole books is clumsy; searching passages is precise.

**Step 3 — Turn chunks into embeddings.** An **embedding** is a list of numbers that captures a passage's meaning. Passages about similar topics get similar numbers. Think of each chunk getting coordinates on a giant map of meaning. The coordinates are stored in a **vector database** — a library built for this map.

**Step 4 — Search by meaning.** Your question gets coordinates too. The system finds the chunks whose coordinates sit closest — the passages most likely to contain your answer. This is **semantic search**: matching meaning, not just keywords.

**Step 5 — Answer with citations.** The best passages are pasted into the prompt with your question. The model answers from those passages and cites them, like footnotes.

```mermaid
flowchart LR
    D["1. Documents"] --> C["2. Chunks<br/>(small passages)"]
    C --> E["3. Embeddings<br/>(meaning coordinates)"]
    Q["Your question"] --> S["4. Search by meaning"]
    E --> S
    S --> A["5. Answer<br/>with citations"]
```

Steps 1–3 happen once, ahead of time. Steps 4–5 happen for every question, in about a second.

## A tiny worked example

Your team handbook says: *"Opened items may be returned within 14 days with a receipt."*

1. The handbook is collected.
2. That sentence lands in a chunk about returns.
3. The chunk gets meaning-coordinates near "refund," "return," and "receipt."
4. You ask, "Can I return something I opened?" Your question lands near the same spot, so the returns chunk is found.
5. The model answers: "Yes — within 14 days, with a receipt [Handbook, Returns]."

Notice: your question never used the word "receipt," yet the right passage was found. That is meaning search doing its job.

> **3 things to remember**
> 1. Librarian finds pages; writer answers. That is all RAG is.
> 2. Chunks + embeddings make documents searchable by meaning.
> 3. Citations let humans verify every answer.

**Go deeper:** [Chunking and embeddings](chunking-and-embeddings.md) · [RAG, context, and memory guide](../06-rag-context-memory.md) · [Glossary](../../GLOSSARY.md)
