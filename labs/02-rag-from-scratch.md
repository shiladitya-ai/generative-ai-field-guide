# Lab 02 — RAG from scratch

**Goal:** build a Retrieval-Augmented Generation ([RAG](../GLOSSARY.md#rag-retrieval-augmented-generation)) pipeline end to
end — chunk, embed, retrieve, rerank, ground, cite — and measure
retrieval quality with your own eyes before trusting any framework.

**Read first:** [06 RAG, context & memory](../docs/06-rag-context-memory.md).
Glossary: *embedding, chunking, vector database, hybrid search,
reranking, grounding*.

**Prerequisites:** Python 3.10+. Optional: Ollama with an embedding model
(`ollama pull nomic-embed-text`) and a chat model for the full loop.

**Time:** 60–90 minutes.

## Steps

1. **Run the toy first.**

   ```bash
   python3 examples/toy_rag.py
   ```

   It uses bag-of-words cosine similarity — no embeddings at all. Note
   what it retrieves and what it misses. Keyword overlap is the floor
   every real system must beat, and sometimes does not.

2. **Assemble a corpus.** Pick 10–20 short documents you know well:
   pages from this repo's `docs/`, your project READMEs, or notes.
   Write 10 questions whose answers live in exactly one document each.
   This question→document map is your **golden set**; without it,
   "retrieval feels good" is unfalsifiable.

3. **Chunk three ways.** Split the corpus at (a) ~200 tokens with 20%
   overlap, (b) ~800 tokens, (c) by heading/section. Keep chunk
   metadata: source file, heading, position. Chunking is where most
   RAG quality is won or lost.

4. **Embed and retrieve.** With Ollama running, embed every chunk via
   `nomic-embed-text` (`POST /api/embed`), embed each question, rank by
   cosine similarity, take top-5. Score: for how many questions is the
   correct document in the top-5? In top-1? Repeat per chunking
   strategy.

5. **Ground and cite.** Build the prompt: system instruction to answer
   **only** from the numbered sources and cite `[n]` per claim, then
   the retrieved chunks, then the question. Ask your chat model; check
   every citation actually supports its sentence. Then ask a question
   the corpus cannot answer — a grounded system says so instead of
   inventing.

6. **Break it on purpose.** Ask with synonyms the corpus never uses
   ("[VRAM](../GLOSSARY.md#vram-video-ram)" vs "video memory"), with typos, and with two-hop questions
   needing two documents. Record which failure is retrieval, which is
   generation. They have different fixes.

## Measurement table (fill in)

| Chunking | Correct doc in top-1 | Correct doc in top-5 | Citation accuracy | "I don't know" when unanswerable? |
|----------|----------------------|----------------------|-------------------|-----------------------------------|
| ~200 tok, 20% overlap | /10 | /10 | | |
| ~800 tok | /10 | /10 | | |
| By heading | /10 | /10 | | |
| Toy bag-of-words (step 1) | /10 | /10 | n/a | n/a |

## Expected observations

- Semantic embeddings beat bag-of-words on synonym questions and lose
  surprisingly often on exact identifiers (error codes, [API](../GLOSSARY.md#api-application-programming-interface) names) —
  which is why production systems use **hybrid search** (vector + [BM25](../GLOSSARY.md#bm25-best-matching-25)).
- Smaller chunks retrieve precisely but can sever the sentence that
  answers the question; overlap and heading-aware chunking mitigate.
- Citation instructions help, but models still miscite; verification
  (does chunk *n* contain the claim?) is a harness job, not a hope.

## Troubleshooting

- **Everything retrieves the same chunk:** embeddings not normalized, or
  one giant chunk dominates. Normalize vectors; cap chunk size.
- **Right document, wrong chunk:** increase overlap or retrieve top-10
  and rerank; check heading metadata is embedded with the text.
- **Model answers from memory, ignores sources:** strengthen the system
  prompt, put sources after the question, lower temperature.

## Stretch goals

- Add BM25 keyword scoring and fuse rankings (reciprocal rank fusion).
- Add a reranker pass over top-20 and re-measure top-1.
- Swap the embedding model; measure again. Embedding choice is a
  model decision, with the same eval discipline as Lab 04.
