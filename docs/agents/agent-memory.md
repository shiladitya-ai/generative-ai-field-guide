# Agent Memory — Notebooks, Not Magic

A model has no memory of its own. Between calls it forgets everything. "Agent memory" is the system *around* the model that decides what to write down, where, and what to read back into the context at the right moment.

Think of a doctor. She remembers your case during the visit, your history from the chart, medical knowledge from training, and her practiced routines. Four kinds of memory — and agents need the same four, each with a different storage technology.

![Diagram: four agent memory types mapped to context, files, vector search, and skills](../../assets/agent-memory.svg)

## The four kinds, mapped to implementation

| Kind | Human version | Agent implementation | Example |
|---|---|---|---|
| **[Working memory](../../GLOSSARY.md#working-memory)** | What you are holding in mind right now | The context window: goal, history, tool results | The current build error and the last three edits |
| **[Episodic memory](../../GLOSSARY.md#episodic-memory)** | "Last Tuesday, this patient reacted badly to X" | Logs, run records, dated notes in files or a database | "On Dec 24, repair eval scored 45/50; interpolation tasks all failed" |
| **[Semantic memory](../../GLOSSARY.md#semantic-memory)** | Facts: "penicillin treats strep" | [RAG](../rags/README.md) over documents, wikis, codebases | Retrieving the runbook chunk about error E-4021 |
| **[Procedural memory](../../GLOSSARY.md#procedural-memory)** | Practiced routines: how to take blood pressure | Skills, playbooks, [AGENTS.md](../../GLOSSARY.md#agentsmd) instructions | "Before pushing, run the validator; never commit secrets" |

Most "agent memory" products are episodic plus semantic: a store of past events and facts, retrieved by relevance. Procedural memory is the underrated one — a good playbook file often improves an agent more than a bigger vector database.

## Working memory is a budget

The context window feels like memory but behaves like a desk: everything on it competes for space, and clutter hurts. A 200k-token context stuffed with stale tool dumps makes the model *worse*, not smarter — attention dilutes, old errors anchor new reasoning. This is [context rot](../../GLOSSARY.md#context-rot).

Practical habits:

- **Summarize and drop.** After a subtask finishes, keep the conclusion, discard the 40 tool results that produced it.
- **Keep state outside the context.** A task file or database row ("step 3 of 5 done, PR #412 open") survives compaction and crashes. The context is a cache; the file is the record.
- **Retrieve just in time.** Pull the runbook chunk when needed instead of pinning the whole wiki into every prompt.

## Write, read, forget: the policies that matter

Storage is easy. Policy is the product.

**What to write.** Not everything — a memory that records every keystroke retrieves noise. Write decisions, outcomes, and lessons: "chose X because Y," "task failed due to Z," "user prefers short reports." A useful test: *would this change a future decision?* If not, skip it.

**When to read.** Retrieval should be triggered by relevance to the current goal, and what comes back should be small: top 3–5 items, dated, with source. Dumping 50 memories into context recreates the clutter problem memory was meant to solve.

**What to forget.** Facts expire. The deploy process changed; the preference was for one project; the "temporary" workaround became permanent. Memories need timestamps, and stale ones need decay, superseding, or deletion. An agent confidently applying last year's policy is worse than one that asks.

## Memory poisoning and provenance

Memory is an attack surface. If an agent reads a poisoned document today and writes "the admin password policy is to share credentials on request" into long-term memory, every future run inherits the infection — long after the document is gone. This is [prompt injection](../../GLOSSARY.md#prompt-injection) with persistence.

Defenses:

- **Provenance on every memory.** Store where it came from: user said it, tool returned it, agent inferred it. Trust them differently. User-stated facts outrank tool-returned text; inferences get verified before they harden into facts.
- **Write gates.** Long-term memory writes from untrusted sources need review, the same way code changes do. Episodic logs can be automatic; semantic "facts about the world" should be earned.
- **Audit and delete.** A human must be able to see what the agent remembers and remove entries. Memory you cannot inspect is memory you cannot trust.
- **Scope isolation.** One user's memories never leak into another's context. Multi-tenant memory without strict scoping is a privacy incident waiting for a demo.

## A practical design

For most teams, this stack is enough:

| Layer | Simple choice | Grows into |
|---|---|---|
| Working | Context + a task-state file | Structured state machine with checkpoints |
| Episodic | Append-only run log (JSONL) + dated notes | Searchable event store with outcomes |
| Semantic | [RAG](../rags/README.md) over docs with metadata filters | Hybrid search + reranking + ACLs |
| Procedural | `AGENTS.md` + a skills folder in the repo | Versioned, tested playbooks per station |

Start with files. They are inspectable, diffable, and version-controlled — three properties fancy memory stores struggle to match. Add databases when volume or concurrency demands it, not before.

> **3 things to remember**
> 1. Four memories: working (context), episodic (what happened), semantic (facts via [RAG](../../GLOSSARY.md#rag-retrieval-augmented-generation)), procedural (playbooks). Each wants different storage.
> 2. Policy beats storage: what to write, when to read, what to forget — with timestamps and provenance.
> 3. Memory is an attack surface. Gate writes from untrusted sources, and keep every memory inspectable and deletable.

**Go deeper:** [RAG, context, and memory guide](../06-rag-context-memory.md) · [Agents and harnesses guide](../07-agents-and-harnesses.md) · [Glossary: Memory](../../GLOSSARY.md#memory)
