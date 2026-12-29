# 06 · RAG, Context, and Memory


> **In simple words:** [RAG](../GLOSSARY.md#rag-retrieval-augmented-generation) is an open-book exam. Instead of memorizing your documents, the model looks up the right pages and answers with citations.

> Terms in **bold** are defined in the [Glossary](../GLOSSARY.md).

**Retrieval-Augmented Generation (RAG)** grounds a model in your documents:
retrieve relevant passages, put them in the prompt, require answers from them
with citations. It beats fine-tuning for facts that change; fine-tuning
([05](05-training-and-fine-tuning.md)) teaches *behavior*, RAG supplies *knowledge*.

![RAG pipeline: chunk, embed, hybrid retrieve, rerank, grounded answer with citations](../assets/guide-rag.svg)

## The pipeline end to end

```mermaid
flowchart LR
    Docs["Documents"] --> Chunk["Chunk (split with overlap)"]
    Chunk --> Embed["Embed each chunk"]
    Embed --> Index["Vector index"]
    Q["User question"] --> QEmbed["Embed question"]
    QEmbed --> Retrieve["Retrieve top-k chunks"]
    Index --> Retrieve
    Retrieve --> Rerank["Rerank candidates"]
    Rerank --> Ground["Grounded prompt + citations"]
    Ground --> LLM["Model answers from sources"]
```

1. **Chunking**: split documents into passages (e.g. 300–800 tokens, 10–15%
   overlap; respect headings/code structure). Too big = diluted relevance;
   too small = lost context. Example: chunk a runbook by section, not by
   arbitrary character count.
2. **Embedding**: vector per chunk ([01](01-foundations.md)). Pick an
   embedding model; changing it later means re-indexing everything.
3. **Indexing**: store vectors + metadata (source, date, permissions) in a
   **vector database** or library.
4. **Retrieval**: embed the question, fetch top-k nearest chunks.
   **Hybrid search** combines vector similarity with keyword search
   ([BM25](../GLOSSARY.md#bm25-best-matching-25)) — keywords win on exact identifiers like `CS8803` or error codes,
   vectors win on paraphrase. Production systems usually use both.
5. **Reranking**: a cross-encoder **reranker** re-scores top candidates
   against the question; big precision gain, small cost.
6. **Grounding**: prompt says "answer only from sources; cite [1], [2];
   say 'not in sources' otherwise." Then verify citations exist.

## Vector store options (categories, not endorsements)

| Option type | Examples | Choose when |
|-------------|----------|-------------|
| Embedded library | FAISS, sqlite-vec, LanceDB | Local app, ≤ millions of vectors |
| Dedicated vector DB | Qdrant, Weaviate, Milvus, pgvector (in PostgreSQL) | Filtering, scale, multi-tenancy |
| Cloud search service | Azure AI Search, OpenSearch, Elasticsearch | Enterprise hybrid search + compliance |

## Context engineering

The **context window** is your scarcest resource; **context engineering** is
deciding what earns a place in it: system contract, retrieved passages,
conversation history, tool results, memory. Techniques:

- **Compaction/summarization**: replace old turns with a faithful summary.
- **Just-in-time retrieval**: fetch files/docs via tools instead of preloading.
- **Structured state**: keep task state (plan, findings, budgets) as data,
  re-rendered into each prompt — not buried in chat history.
- **Prompt caching**: providers/runtimes cache repeated prompt prefixes
  (system prompt + tools) so you don't pay full prefill each turn.
  **Semantic caching** reuses answers for near-duplicate questions — powerful,
  dangerous if freshness matters.

Example: an agent reviewing a repo loads the diff + 5 retrieved convention
docs (~6K tokens), not the whole repo (2M tokens) — cheaper, faster, and
usually *more* accurate because signal-to-noise is higher.

## Memory types for agents

| Type | Lifetime | Example |
|------|----------|---------|
| Working memory | One task/run | Current plan, tool results in context |
| Episodic memory | Across runs | "Last repair of task-017 failed on interpolation" (trace log) |
| Semantic memory | Durable knowledge | Indexed docs, conventions, glossaries (RAG) |
| Procedural memory | Durable behavior | Skills/playbooks, station contracts, prompt packs |

Memory is a liability as well as an asset: stale or poisoned memories
mislead future runs. Version it, expire it, and let users inspect/delete it.

## Failure modes and evals

| Failure | Symptom | Fix / measure |
|---------|---------|---------------|
| Retrieval miss | Answer ignores the right doc | Recall@k on labeled questions; hybrid search |
| Chunk too coarse | Irrelevant text crowds context | Smaller/structure-aware chunks; rerank |
| Hallucinated citation | Cites [3] that doesn't support claim | Citation verification; groundedness eval |
| Stale index | Answers from deleted docs | Incremental indexing, tombstones, freshness stamps |
| Permission leak | Retrieves docs user can't see | Metadata filters enforced *before* retrieval |
| Prompt injection via doc | Retrieved text instructs the model | Untrusted-data fencing ([09](09-evaluation-safety-observability.md)) |

Evaluate retrieval and generation separately: if recall@5 is 10/10 but answers
are wrong, your prompt/model is the problem, not your index.

## Worked example

Question: *"What was our Phase 1 repair score and its blind spot?"*
Chunks from results docs are embedded and indexed. Hybrid retrieval returns
the results summary (vector match) plus the exact "45/50" line (keyword
match). Reranker puts the summary first. Grounded prompt includes both chunks
as [1] [2]. Model answers: *"45/50 (90%); string-interpolation tasks scored
0/5 [1]."* — correct, cited, and reproducible. Run `examples/toy_rag.py` to
see chunk → retrieve → grounded prompt with zero dependencies.

## Worked example and failure modes

Your docs corpus is 40,000 chunks. A question about "error E-4021" needs exact-match retrieval: BM25 ranks the error page #1, dense search ranks a paraphrase page #1, reciprocal-rank fusion merges both lists, and a cross-encoder reranks the top 50 down to 5. Recall@5 measured on 100 golden questions is 0.92; faithfulness checks show 3% of answers add unsupported claims. Fixing chunking (splitting tables mid-row) lifts recall to 0.96 — bigger than any model swap.

Evaluate the two halves separately: retrieval (recall@k, MRR) and generation (faithfulness, citation accuracy). Teams that only score final answers cannot tell whether to fix chunking or prompting, so they guess. A 100-question golden set with known source chunks pays for itself the first time it stops a model swap that would have changed nothing — the bug was in the index all along.

| Symptom | Cause | Fix |
|---|---|---|
| Right doc exists, never retrieved | Chunking/embedding mismatch | Smaller chunks; hybrid search; test recall@k |
| Answer cites wrong chunk | Reranker absent; too many chunks | Rerank top-50→5; cite chunk IDs |
| Stale answers after doc update | Index not refreshed / deletes ignored | Incremental ingestion with delete reconciliation |
| Permission leak via retrieval | ACLs applied after generation | Filter by ACL at query time, before the prompt |

**Next:** [07 Agents and Harnesses](07-agents-and-harnesses.md)
