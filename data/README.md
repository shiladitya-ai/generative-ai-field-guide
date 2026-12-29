# Glossary data exports

Machine-readable exports of [`../GLOSSARY.md`](../GLOSSARY.md), so other
tools — search indexes, flashcard decks, a future docs site, downstream
datasets — can consume the glossary without scraping Markdown prose.

**`GLOSSARY.md` is the single source of truth.** Never edit these files
by hand; edit the glossary, then regenerate:

```bash
python3 scripts/build_glossary_data.py
```

CI regenerates the exports on every push and pull request and fails if
the committed files differ, so a glossary change and its regenerated
data always land in the same commit.

## Files

| File | Format | Use it for |
|------|--------|------------|
| `glossary.json` | JSON array of entry objects | Apps, search, site generation |
| `glossary.csv` | CSV, one row per entry | Spreadsheets, quick analysis, imports |

## Schema

Each entry has exactly these fields, in glossary (alphabetical) order:

| Field | Type | Meaning |
|-------|------|---------|
| `term` | string | The term as written, e.g. `"KV Cache"`, `"[RAG](../GLOSSARY.md#rag-retrieval-augmented-generation)"` |
| `full_form_or_null` | string or `null` | Expanded form for acronyms, e.g. `"Key-Value Cache"`, `"Retrieval-Augmented Generation"`; `null` when the term needs no expansion. In CSV this is an empty cell. |
| `category` | string | One of the ten category tags below |
| `definition` | string | Plain-language definition, inline Markdown flattened to text |
| `example` | string | The entry's concrete example, flattened the same way |
| `see_also` | array of strings | Cross-referenced term names; in CSV, joined with `; ` |

Category tags: `foundations`, `models`, `hardware`, `inference`,
`training`, `rag-context-memory`, `agents`, `architecture`,
`evaluation-safety`, `providers-formats`. Their meanings are defined in
the category index at the top of `GLOSSARY.md`.

Example entry (verbatim from `glossary.json`):

```json
{
  "term": "RAG",
  "full_form_or_null": "Retrieval-Augmented Generation",
  "category": "rag-context-memory",
  "definition": "Retrieving relevant documents at query time and placing them in context so the model answers from sources rather than memory alone.",
  "example": "Embedding harness docs, retrieving top-5 chunks, and answering with citations.",
  "see_also": ["Chunking", "Grounding"]
}
```

## Licensing

Same as the rest of the repository: [MIT](../LICENSE). Attribution to
the Generative AI Field Guide community is appreciated when republishing
the dataset.
