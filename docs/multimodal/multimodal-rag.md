# Multimodal RAG — Searching Pictures and Words Together

Classic [RAG](../../GLOSSARY.md#rag-retrieval-augmented-generation) searches text. But the answer often lives in a diagram, a product photo, a chart, or a scanned page. Multimodal RAG makes those searchable too — by putting images and text into the same [embedding](../../GLOSSARY.md#embedding) space, so a question can retrieve a picture and a picture can retrieve its manual page.

## The shared-map analogy

Imagine a map where every item — paragraph, photo, chart, audio clip — is a pin placed by meaning. "Red valve leaking" the sentence and a photo of a red valve leaking sit near each other, because a joint encoder (CLIP-style, see [Vision models](vision-models.md)) was trained to place matching image–text pairs close together. Search becomes: drop a pin for the query, take the nearest neighbors, whatever their modality.

## Three ways to index an image

| Approach | How | Strength | Weakness |
|---|---|---|---|
| Caption, then embed text | A [VLM](../../GLOSSARY.md#vlm-vision-language-model) describes each image; index the description | Reuses your whole text RAG stack | Caption drops detail nobody asked about yet |
| Embed the image directly | Joint image–text encoder, vectors in one [vector database](../../GLOSSARY.md#vector-database) | Finds visual similarity captions miss | Weaker on text-in-image and exact terms |
| Both, plus [OCR](../../GLOSSARY.md#ocr-optical-character-recognition) text | Caption + image vector + extracted text, fused | Best recall; each covers the others' blind spots | More indexing cost and moving parts |

For documents, a fourth pattern often wins: embed the **page image** itself (no OCR, no chunking) and let a VLM read the retrieved pages. Layout, tables, and charts survive intact. This is sometimes called visual document retrieval.

## Late interaction: matching piece by piece

Single-vector search compresses a whole page into one point — fine for topics, lossy for details. **Late interaction** keeps many small vectors per item (per token, per image patch) and scores a match by summing each query piece's best counterpart. It is how text systems like ColBERT work, and the same trick applied to page patches retrieves the exact table cell region a question needs. Cost: storage grows 10–50× versus one vector per item, so it suits high-value corpora, not everything.

## A practical recipe

1. Ingest pages/photos; store the original image, an OCR text layer, and a short VLM caption.
2. Index caption + OCR as text, image as a joint-embedding vector.
3. Retrieve with [hybrid search](../../GLOSSARY.md#hybrid-search): keyword for exact codes, dense for meaning, image vector for visual similarity.
4. [Rerank](../../GLOSSARY.md#reranking) the top candidates, then hand the winning **images themselves** (not just captions) to the answering model, with citations to page numbers.
5. Evaluate retrieval and answers separately — see [Evaluating multimodal](evaluating-multimodal.md).

> **3 things to remember**
> 1. Joint embeddings put images and text on one meaning-map.
> 2. Caption + OCR + image vector together beat any single index.
> 3. Answer from the retrieved image itself, and cite the page.

**Go deeper:** [RAG folder](../rags/README.md) · [Hybrid search and reranking](../rags/hybrid-search-and-reranking.md) · [Glossary](../../GLOSSARY.md)
