# Chunking and Embeddings — Cutting the Book into Cards

Two quiet steps decide whether [RAG](../../GLOSSARY.md#rag-retrieval-augmented-generation) (Retrieval-Augmented Generation) works: how you cut documents up, and how you label the pieces. Get these right and search feels smart. Get them wrong and even a great model answers from the wrong pages.

## Chunking: cutting a book into index cards

Imagine preparing for an open-book exam by cutting the book into index cards. Each card should hold one complete idea.

- **Cards too big** (whole chapters): the right sentence is buried in noise. The model gets distracted, and answers get vague.
- **Cards too small** (single lines): ideas get torn in half. "It must be returned within 14 days" — *what* must? The card no longer says.
- **Cards just right** (a paragraph or a short section): one idea, complete, easy to find.

A common trick is **overlap**: neighboring cards share a sentence or two, like overlapping roof tiles, so no idea falls into the crack between cards.

## Embeddings: coordinates on a map of meaning

An **embedding** turns text into a list of numbers — coordinates on a giant map where meaning is location.

- "Refund policy" and "money back for returns" land close together.
- "Refund policy" and "banana bread recipe" land far apart.

Search then becomes simple geography: find the cards nearest to your question's coordinates. The model that draws this map is called an **embedding model**. It is small and fast compared with a chat model, and it only does this one job.

```mermaid
flowchart LR
    B["Book<br/>(your documents)"] --> C["Index cards<br/>(chunks, one idea each)"]
    C --> M["Map of meaning<br/>(embeddings)"]
    Q["Question"] --> N["Find nearest cards"]
    M --> N
    N --> A["Cards go to the<br/>model for the answer"]
```

## Chunk size trade-offs

| Chunk size | Good | Bad |
|---|---|---|
| Small (~100 words) | Precise matches | Ideas torn apart, missing context |
| Medium (~300–500 words) | Balanced; a good default | Needs tuning per document type |
| Large (~1,000+ words) | Full context preserved | Noise drowns the key sentence |

There is no universal best size. Manuals with short sections like smaller chunks. Stories and arguments need bigger ones. Start medium, then test with real questions.

## A tiny example

A support article explains password resets in four paragraphs: request a link, check spam, link expires in one hour, contact support. Cut as one chunk, a question about expiry retrieves all four paragraphs — fine. Cut per paragraph, the expiry question retrieves exactly the right card — better. Cut per sentence, "It expires in one hour" loses what "it" is — broken.

> **3 things to remember**
> 1. One chunk = one complete idea, like a good index card.
> 2. Embeddings are meaning-coordinates; search finds the nearest cards.
> 3. Start with medium chunks and overlap, then tune with real questions.

**Go deeper:** [How RAG works](how-rag-works.md) · [RAG, context, and memory guide](../06-rag-context-memory.md) · [Glossary](../../GLOSSARY.md)
