# Hybrid Search and Reranking — Two Librarians and a Judge

Meaning-based search is brilliant at paraphrases and terrible at exact strings. Ask about error code `ERR-4021` and a pure [semantic search](../../GLOSSARY.md#semantic-search) may return passages about errors in general — while the one chunk containing `ERR-4021` ranks below them, because a code has almost no "meaning" to embed.

The fix is to hire two librarians and a judge:

- **Dense search** (embeddings) finds passages with similar *meaning*.
- **Keyword search** ([BM25](../../GLOSSARY.md#bm25-best-matching-25)) finds passages with the exact *words* — names, IDs, codes, rare terms.
- A **reranker** reads the combined candidates carefully and picks the true best few.

![Diagram: dense and keyword search lists fused, then reranked to the final top passages](../../assets/hybrid-search.svg)

![Animation: two ranked lists merging and being reranked](../../assets/hybrid-search.gif)

## Why keyword search still wins sometimes

BM25 is the classic keyword ranking formula behind most search engines. It rewards chunks containing your query words, especially rare ones, and penalizes very long chunks. It knows nothing about synonyms — "refund" will not match "money back" — but for `ERR-4021`, a product name, or a person's name, exact match is exactly right. Dense search covers the synonym case. Together they cover both failure modes. That combination is [hybrid search](../../GLOSSARY.md#hybrid-search).

## Fusing two lists: RRF with real numbers

The two librarians return ranked lists with incomparable scores, so we fuse by *rank*, not score. The standard recipe is **RRF (Reciprocal Rank Fusion)**: each chunk earns `1 / (60 + rank)` from each list it appears in. Higher total wins.

Query: "How do I fix ERR-4021 during checkout?"

| Chunk | Dense rank | Keyword rank | RRF score |
|---|---|---|---|
| A: generic checkout errors | 1 | 4 | 1/61 + 1/64 = 0.0320 |
| B: the ERR-4021 runbook | 5 | 1 | 1/65 + 1/61 = 0.0318 |
| C: payment retries guide | 2 | — | 1/62 = 0.0161 |
| D: ERR-4021 changelog note | — | 2 | 1/62 = 0.0161 |

Chunks found by *both* librarians float to the top. Neither list alone had A and B as its top two — fusion gets both into the candidate pool, which is all the next stage needs.

## Reranking: the careful judge

Retrieval is fast and shallow: it compares precomputed vectors. A **cross-encoder reranker** is slow and deep: it reads the question and one chunk *together* and scores how well that chunk answers that question. Too slow for a million chunks, perfect for fifty.

The standard funnel:

1. Hybrid search returns the top **50** candidates in milliseconds.
2. The reranker scores all 50 pairs — still fast, because 50 is small.
3. The top **5** go into the prompt.

In the example above, the reranker reads chunk B and sees it literally resolves `ERR-4021` during checkout, so B jumps to first place where it belongs. [Reranking](../../GLOSSARY.md#reranking) is usually the single cheapest quality upgrade in a [RAG](../../GLOSSARY.md#rag-retrieval-augmented-generation) system: no re-indexing, just one extra model call on a short list.

```mermaid
flowchart LR
    Q["Question"] --> D["Dense search<br/>top 50"]
    Q --> K["Keyword BM25<br/>top 50"]
    D --> F["RRF fusion"]
    K --> F
    F --> R["Cross-encoder<br/>rerank top 50"]
    R --> T["Top 5<br/>into prompt"]
```

## When the question itself is the problem

Sometimes users ask vague, misspelled, or multi-part questions. Three helpers:

- **Query rewriting:** an [LLM](../../GLOSSARY.md#llm-large-language-model) cleans the question up first — expanding abbreviations, adding context from the chat history ("what about the second one?" becomes a standalone question).
- **Multi-query:** generate 3–4 phrasings of the question, search with each, fuse the results. More nets catch more fish.
- **[HyDE](../../GLOSSARY.md#hyde-hypothetical-document-embeddings)** (Hypothetical Document Embeddings): ask the model to *invent* a plausible answer paragraph, embed that, and search with it. A fake answer often sits closer to the real passage than the question does. Powerful, but it can also drift toward the model's imagination — measure it.

## Better chunks, better search

Two indexing tricks raise the ceiling before search even runs:

- **Contextual retrieval:** before embedding, prepend a one-line summary of where the chunk sits ("From the 2026 refund policy, section on opened items:"). Chunks stop being orphans that mention "it" and "the deadline" without saying whose.
- **Late chunking:** embed the whole document first, then split the resulting vectors into chunks, so each chunk's embedding carries awareness of its neighbors.

Both cost more at indexing time and pay back on every query.

> **3 things to remember**
> 1. Dense search understands meaning; BM25 nails exact names, IDs, and codes. Use both.
> 2. RRF fuses ranked lists by rank — chunks both librarians found rise to the top.
> 3. Rerank the top 50 down to 5 with a cross-encoder; it is the cheapest big quality win in RAG.

**Go deeper:** [Vector databases](vector-databases.md) · [RAG evaluation](rag-evaluation.md) · [RAG, context, and memory guide](../06-rag-context-memory.md) · [Glossary](../../GLOSSARY.md#hybrid-search)
