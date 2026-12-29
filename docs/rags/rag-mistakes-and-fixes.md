# RAG Mistakes and Fixes — The Beginner's Seven

Most [RAG](../../GLOSSARY.md#rag-retrieval-augmented-generation) (Retrieval-Augmented Generation) systems fail in the same few ways. The good news: each failure has a recognizable symptom and a simple fix. Work through this list before blaming the model.

## 1. Bad chunks

**Symptom:** Answers quote half-sentences or mix two topics.
**Cause:** Documents were cut blindly — fixed sizes slicing through ideas.
**Fix:** Cut at natural boundaries (headings, paragraphs), keep one idea per chunk, add a little overlap. See [Chunking and embeddings](chunking-and-embeddings.md).

## 2. No citations

**Symptom:** Answers sound right but nobody can verify them.
**Cause:** The prompt never asked for sources, so the model improvises.
**Fix:** Instruct the model to cite the passage behind each claim — and to say "not in the documents" when the answer is absent. That one sentence prevents most confident nonsense.

## 3. Stale documents

**Symptom:** The AI quotes last year's policy with total confidence.
**Cause:** The library was indexed once and never refreshed.
**Fix:** Re-index on a schedule or when documents change. Show the document date in citations so staleness is visible.

## 4. Too many results

**Symptom:** Answers wander, blend unrelated passages, or contradict themselves.
**Cause:** Twenty chunks were stuffed into the prompt; the model drowned in noise.
**Fix:** Send fewer, better chunks — often 3 to 5. Quality of the top results beats quantity every time.

## 5. Keyword questions, meaning search only

**Symptom:** Searching an exact error code or product name finds nothing.
**Cause:** Meaning search is fuzzy by design; exact codes have little "meaning."
**Fix:** Combine both: **hybrid search** runs keyword search and meaning search together, then merges the results.

## 6. The answer is not in the documents

**Symptom:** Asked about something undocumented, the AI invents a policy.
**Cause:** The model would rather guess than admit the library is silent.
**Fix:** Set a similarity bar: if no chunk is close enough, answer "I don't have that in the documents" and offer a human handoff.

## 7. No evaluation

**Symptom:** Every tweak feels better; nobody knows if it actually is.
**Cause:** No test questions, so changes are judged by vibes.
**Fix:** Write 20 **golden questions** — real questions with known correct answers and source passages. After every change, check: did search find the right passage, and did the answer match? This tiny exam catches regressions early.

```mermaid
flowchart LR
    G["20 golden questions<br/>(known answers)"] --> T["Run after<br/>every change"]
    T --> R{"Right passage<br/>found?"}
    R -->|Yes| K["Keep the change"]
    R -->|No| F["Fix chunks, search,<br/>or prompt — then retest"]
    F --> T
```

> **3 things to remember**
> 1. Most RAG failures are search failures, not model failures.
> 2. Citations plus "not in the documents" stop confident nonsense.
> 3. Twenty golden questions turn guessing into measuring.

**Go deeper:** [How RAG works](how-rag-works.md) · [RAG, context, and memory guide](../06-rag-context-memory.md) · [Evaluation guide](../09-evaluation-safety-observability.md) · [Glossary](../../GLOSSARY.md)
