# Advanced RAG — When Plain Search Is Not Enough

Plain [RAG](../../GLOSSARY.md#rag-retrieval-augmented-generation) — embed, search, stuff top chunks into the prompt — handles most question-answering well. But some questions break it: "How are these two projects connected?" needs relationships, not passages. "Compare pricing across all regions" needs many lookups, not one. This page tours the upgrades, and ends with the most advanced skill of all: knowing when *not* to use RAG.

## GraphRAG: search the relationships

[GraphRAG](../../GLOSSARY.md#graphrag) first extracts entities and relationships from your documents — people, products, teams, and how they connect — and builds a knowledge graph. Questions then search the graph as well as the text.

It shines on global questions no single chunk can answer: "What are the main themes across 10,000 support tickets?" or "Which teams depend on the payments service?" The cost is real: building the graph takes many [LLM](../../GLOSSARY.md#llm-large-language-model) calls up front, and keeping it fresh as documents change is ongoing work. Reach for it when relationships *are* the question, not as a default.

## Agentic RAG: search as a tool the model drives

In plain RAG, one search happens before the model speaks. In **agentic RAG**, search is a tool the model can call repeatedly: search, read, notice a gap, search again with a better query, compare sources, then answer. It is the difference between a librarian who fetches once and a researcher who follows leads.

This wins on multi-hop questions — "Who manages the author of the doc that replaced the old onboarding guide?" — where each answer unlocks the next search. The trade-offs: more model calls (cost and [latency](../../GLOSSARY.md#latency)), and a new failure mode where the agent loops or wanders. Cap the number of searches and log every step.

## Multimodal RAG: pages are not just text

Real documents contain tables, charts, screenshots, and scanned pages. **Multimodal RAG** indexes those too: page images embedded by a vision model, tables kept as structured rows, diagrams described or embedded directly. A question about "the spike in the Q3 chart" can then retrieve the chart itself, and a [multimodal model](../../GLOSSARY.md#multimodal-model) reads it. If your corpus is PDFs full of tables, this is often worth more than any search tuning.

## Parent-child retrieval: search small, read big

Small chunks search precisely but read poorly — a two-sentence chunk may lack the context that makes it meaningful. Big chunks read well but search blurriely. [Parent-child retrieval](../../GLOSSARY.md#parent-child-retrieval) (small-to-big) splits the difference: search over small child chunks, then hand the model the larger parent section each child came from. Precision at search time, context at reading time.

## Self-checking RAG: grade your own homework

- **Self-RAG:** the model decides whether it even needs retrieval, then critiques whether the retrieved chunks support its draft, re-searching if not.
- **Corrective RAG:** a grader scores retrieved chunks; if they look irrelevant, the system rewrites the query or falls back to web search instead of answering from junk.

Both add model calls in exchange for fewer confident wrong answers — worth it when a wrong answer is expensive, overkill for a casual FAQ bot.

## Long context vs RAG

Modern models accept huge prompts — whole books in one [context window](../../GLOSSARY.md#context-window). So why retrieve at all? Sometimes you should not: if the corpus is one 200-page manual and questions are few, paste it in and skip the infrastructure. But long context has limits: cost grows with every token on every query, attention fades in the middle of giant prompts ([lost in the middle](../../GLOSSARY.md#lost-in-the-middle)), and permissions, freshness, and citations get harder. RAG pays a fixed indexing cost to keep each prompt small, fresh, and checkable.

## When NOT to use RAG

- **The knowledge is tiny and stable** — put it in the prompt or fine-tune.
- **The task is transformation, not lookup** — summarizing *this* document, rewriting *this* email. The input is already in hand.
- **Answers need exact computation** — totals, joins, counts. Use a database query or code, then let the model explain the result.
- **The model must learn a behavior or style**, not facts — that is [fine-tuning](../../GLOSSARY.md#fine-tuning) territory. RAG teaches facts; fine-tuning teaches habits.

## Decision table

| Your situation | Reach for |
|---|---|
| Standard docs Q&A | Plain RAG + hybrid search + reranking |
| Relationship / theme questions across a corpus | GraphRAG |
| Multi-hop questions needing follow-up searches | [Agentic RAG](../../GLOSSARY.md#agentic-rag) |
| Tables, charts, scanned PDFs | Multimodal RAG |
| Precise hits but answers lack context | Parent-child retrieval |
| Wrong answers are costly | Self-RAG / corrective RAG + evaluation gate |
| One small, stable document | Long context, no RAG |
| Exact numbers and aggregation | Database / code tools, not RAG |

> **3 things to remember**
> 1. Each advanced flavor fixes one specific plain-RAG weakness — adopt for a diagnosed problem, not for fashion.
> 2. Agentic and self-checking RAG trade cost and latency for fewer wrong answers; cap and log the loops.
> 3. Sometimes the right answer is no RAG: small stable knowledge, transformation tasks, and exact computation belong elsewhere.

**Go deeper:** [RAG evaluation](rag-evaluation.md) · [RAG in production](rag-in-production.md) · [Agents and harnesses guide](../07-agents-and-harnesses.md) · [Glossary](../../GLOSSARY.md#graphrag)
