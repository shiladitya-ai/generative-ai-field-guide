# RAG Evaluation — Grade the Librarian and the Writer Separately

A [RAG](../../GLOSSARY.md#rag-retrieval-augmented-generation) answer can be wrong in two completely different ways. The librarian fetched the wrong pages. Or the writer read the right pages and still made things up. If you only score final answers, you cannot tell which half to fix — so evaluation splits the system in two and grades each half on its own report card.

Think of a restaurant: bad food could mean bad ingredients arrived, or a good ingredient was cooked badly. You would not fix the chef for a delivery problem.

## Half 1: Did retrieval find the right chunks?

You need questions where you already know which chunks contain the answer. Then two numbers tell the story:

- **Recall@k:** of all questions, in what fraction did the correct chunk appear in the top *k* results? Recall@5 = 0.90 means the right page was in the top five for 90% of questions. This is your ceiling — the writer cannot cite a page it never saw.
- **MRR (Mean Reciprocal Rank):** how *high* did the correct chunk rank? Rank 1 scores 1, rank 2 scores 1/2, rank 4 scores 1/4; average over questions. MRR rewards putting the best chunk first, which matters because models pay most attention to the top of the prompt.

Worked mini-example: four questions, correct chunk ranks 1, 2, 4, and not found. Recall@5 = 3/4 = 0.75. MRR = (1 + 0.5 + 0.25 + 0) / 4 ≈ 0.44. Reading: retrieval usually finds it, but rarely first — a reranker would help more than a new embedding model.

## Half 2: Did the model answer faithfully?

- **Faithfulness (groundedness):** is every claim in the answer supported by the retrieved chunks? This is the anti-[hallucination](../../GLOSSARY.md#hallucination) metric, the heart of [grounding](../../GLOSSARY.md#grounding). An answer can be fluent, confident, and completely unfaithful.
- **Answer relevance:** does the answer actually address the question asked, or wander off into a related topic?
- **Context precision:** of the chunks you stuffed into the prompt, how many were actually useful? Low precision means noise is crowding the prompt — and noise costs tokens and attention.

These are usually scored by an [LLM-as-judge](../../GLOSSARY.md#llm-as-judge): a strong model reads question, chunks, and answer, and grades claim by claim. It is not perfect, but it scales to thousands of questions where human grading cannot. Spot-check the judge against human labels regularly.

Frameworks like **RAGAS** package exactly these ideas — faithfulness, answer relevance, context precision, context recall — into ready-made metrics, so you do not have to invent the grading rubric yourself.

## Building the golden set

Everything above depends on a [golden dataset](../../GLOSSARY.md#golden-dataset): questions with known-good answers and known source chunks. Practical recipe:

1. **Start with 50–200 questions.** Fewer is noise; more can come later. Cover the topics users actually ask about, plus edge cases: exact codes, multi-document questions, and questions your documents *cannot* answer (the correct behavior is "I don't know," not invention).
2. **Mine real questions** from support tickets, search logs, and chat transcripts where possible — real phrasing beats imagined phrasing.
3. **Use synthetic questions to scale:** ask a model to read a chunk and write questions it answers. This is fast and covers the corpus evenly — but a human must check a sample, because synthetic questions tend to be too easy and too similar to the chunk's wording.
4. **Record the source chunk** for each question. That one field unlocks recall@k and MRR.

## The regression gate: evaluation in CI

Evaluation is not a one-time report; it is a seatbelt. Wire the golden set into CI as a [regression gate](../../GLOSSARY.md#regression-gate): every change to chunking, embeddings, prompts, or models re-runs the set, and the build fails if scores drop beyond a small tolerance. RAG systems regress silently — a "better" embedding model can quietly break exact-code questions — and the gate is how you notice before users do.

## A worked scorecard

| Metric | Before | After hybrid + rerank | Reading |
|---|---|---|---|
| Recall@5 | 0.78 | 0.91 | Librarian finds the page far more often |
| MRR | 0.52 | 0.74 | And ranks it near the top |
| Faithfulness | 0.86 | 0.93 | Better chunks, fewer inventions |
| Answer relevance | 0.88 | 0.90 | Small gain |
| "I don't know" correct | 0.40 | 0.65 | Still the weakest spot — tune the prompt |

Read the scorecard like a diagnosis: retrieval metrics moved most, so the search upgrade worked; unanswerable questions remain weak, so the next fix is prompting and thresholds, not more search.

```mermaid
flowchart LR
    G["Golden set<br/>50-200 Q&A + sources"] --> R["Retrieval scores<br/>recall@k, MRR"]
    G --> A["Answer scores<br/>faithfulness, relevance"]
    R --> Gate["CI regression gate"]
    A --> Gate
    Gate --> Ship["Ship only if<br/>no regression"]
```

> **3 things to remember**
> 1. Grade retrieval and generation separately — recall@k/MRR for the librarian, faithfulness for the writer.
> 2. A golden set of 50–200 questions with known source chunks is the foundation; synthetic questions help, humans verify.
> 3. Put the scorecard in CI as a regression gate, or quality will drift silently.

**Go deeper:** [Hybrid search and reranking](hybrid-search-and-reranking.md) · [RAG mistakes and fixes](rag-mistakes-and-fixes.md) · [Evaluation, safety, and observability guide](../09-evaluation-safety-observability.md) · [Glossary](../../GLOSSARY.md#evals)
