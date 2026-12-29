# Vector Databases — The Library of Meaning

A normal database finds rows by exact values: "show orders where status = shipped." A **vector database** finds passages by *meaning*: "show chunks that talk about returning opened items," even if none of them uses your exact words.

Think of a city map. Every chunk of your documents gets coordinates — its [embedding](../../GLOSSARY.md#embedding), a list of numbers capturing what it means. Similar meanings land in the same neighborhood. A question also gets coordinates, and the database answers: "here are the nearest neighbors." That nearest-neighbor lookup, done over millions of points in milliseconds, is the whole trick.

![Diagram: chunks as points on a meaning map, HNSW graph shortcuts to the nearest neighbors](../../assets/vector-index.svg)

## What is actually stored

Each record usually holds three things together:

| Piece | Example | Why it matters |
|---|---|---|
| **Vector** | 1,024 numbers | The meaning coordinates used for search |
| **Text** | "Opened items may be returned within 14 days…" | What gets pasted into the prompt |
| **Metadata** | source file, page, team, date, permissions | Filtering, citations, freshness, access control |

The vector alone is useless to a human — you cannot read 1,024 numbers. The text is what the model reads. The metadata is what keeps the system honest: it lets you cite the source, drop stale documents, and hide chunks a user may not see.

## Exact search vs approximate search

**Exact search** compares your question against every single vector. With 10,000 chunks that is instant. With 100 million, it is far too slow for a chat reply.

**Approximate nearest neighbor ([ANN](../../GLOSSARY.md#ann-approximate-nearest-neighbor))** search takes shortcuts. It may occasionally miss the true closest chunk, but it returns *nearly* the best matches in a few milliseconds. In [RAG](../../GLOSSARY.md#rag-retrieval-augmented-generation), that trade is almost always worth it: the reranker and the model only need the right passages *in* the candidate list, not a mathematically perfect ranking.

The most common shortcut structure is [HNSW](../../GLOSSARY.md#hnsw-hierarchical-navigable-small-world) (Hierarchical Navigable Small World). Picture a road network over the meaning map:

- A few **highways** connect far-apart regions, so a search can cross the map in a few hops.
- **Local streets** connect nearby points, so the search can fine-tune once it is in the right neighborhood.

A query enters on a highway, hops toward its target region, then walks local streets to the closest points. Instead of checking millions of vectors, it checks hundreds. Similarity itself is usually [cosine similarity](../../GLOSSARY.md#cosine-similarity) — comparing the *direction* of two vectors, not their length.

```mermaid
flowchart LR
    Q["Question<br/>embedding"] --> H["Highway layer<br/>few long hops"]
    H --> L["Local layer<br/>short hops"]
    L --> N["Nearest chunks<br/>+ text + metadata"]
```

## Filters and permissions

Real questions come with rules: "only the HR handbook," "only documents updated this year," "only what this employee may see." Those are **metadata filters**, applied during or right after the vector search.

Access control deserves special care. If a salary document's chunk reaches the prompt, the model may quote it — no matter what your instructions say. So permissions (often called ACLs, access control lists) must filter chunks *before* they reach the model, ideally inside the search itself. Filtering after retrieval also wastes slots: ask for 10 chunks, remove 8 forbidden ones, and the model sees only 2.

## The usual suspects (positioning, not ranking)

| Tool | Simple positioning |
|---|---|
| **pgvector** | Vector search inside PostgreSQL — great if your data already lives there |
| **Qdrant** | Dedicated open-source vector database, strong filtering |
| **Weaviate** | Dedicated database with built-in hybrid search and modules |
| **Milvus** | Built for very large, distributed collections |
| **FAISS** | A library, not a database — fast index math you embed in your own app |
| **Chroma** | Lightweight, developer-friendly, popular for prototypes and local apps |

Pick by fit — where your data lives, how big it will grow, who operates it — not by leaderboard. All of them implement the same core idea above.

## Sizing math you can do on a napkin

Vectors are the bulk of storage. The formula is simple:

```
chunks × dimensions × bytes per number
1,000,000 × 1,024 × 4 bytes = about 4 GB of raw vectors
```

Add the HNSW graph links, the text, and metadata, and budget roughly **2× that** in RAM for a comfortable index — about 8 GB in this example. Two levers shrink it: fewer dimensions (a 384-dimension embedding model cuts storage by ~60%) and quantization of vectors (storing each number in 1 byte instead of 4). Both trade a little recall for a lot of space, so measure before and after.

## Build and update costs

Building an HNSW index means inserting every vector and wiring its graph links — minutes for a million chunks, longer for tens of millions. Updates are the sneaky part: editing one document means deleting its old chunks and inserting new ones, and heavy churn can bloat the graph until a rebuild restores speed. Plan for incremental updates daily and a full re-index when you change embedding models — vectors from two different models live on different maps and cannot be mixed.

> **3 things to remember**
> 1. A vector database stores vector + text + metadata; search runs on the vector, answers come from the text.
> 2. HNSW graph shortcuts make approximate search over millions of chunks take milliseconds.
> 3. Filter by metadata and permissions *before* chunks reach the model — and budget ~2× the raw vector math in RAM.

**Go deeper:** [Chunking and embeddings](chunking-and-embeddings.md) · [Hybrid search and reranking](hybrid-search-and-reranking.md) · [RAG, context, and memory guide](../06-rag-context-memory.md) · [Glossary](../../GLOSSARY.md#vector-database)
