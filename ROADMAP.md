# Roadmap

Direction, not promises. Dates are intentionally omitted; milestones ship
when their quality bar is met. Propose changes via issue.

## v0.1 — Glossary + docs (released 2026-12-28)
- [x] Glossary of AI terms with examples (`GLOSSARY.md`)
- [x] Ten core docs: foundations → providers (`docs/`)
- [x] Runnable standard-library examples (`examples/`)
- [x] Contribution templates and community files

## v0.2 — Depth, diagrams, trust infrastructure (released 2026-12-28)
- [x] Diagram pass: all ten guides carry a full-form Mermaid diagram
- [x] Reference shelf: comparisons, cheat sheets, FAQ, annotated references
- [x] Machine-readable glossary (`data/glossary.json` / `.csv`) with
  regeneration script
- [x] Validation + CI quality gates (glossary format/order, link checker,
  stale-data freshness, example compilation)
- [x] MkDocs site configuration (search, learning-path nav) — Pages not
  yet enabled
- [x] Five start-simple folders (LLMs, SLMs + fine-tuning, GPUs, RAGs,
  Agents) — 52 visual, analogy-first pages
- [x] Illustrated component diagrams + animated GIFs across all folders
- [x] Glossary grown to 314 quick-view cards, cross-linked from every page
- [x] Static site published with glossary term lookup (GitHub Pages, MkDocs search)
- [ ] Deepen each concept guide with more worked examples and failure modes

## v0.3 — Labs + benchmarks
- [x] Hands-on labs: local inference, [RAG](GLOSSARY.md#rag-retrieval-augmented-generation), agent loop, [QLoRA](GLOSSARY.md#qlora-quantized-low-rank-adaptation) fine-tune
- [ ] Reproducible benchmark recipes (hardware, quantization, context stated)
- [ ] Eval starter kits: golden-set templates and gate scorecards

## Community (ongoing)
- [ ] `good first issue` pipeline for new contributors
- [ ] Translations of glossary and core docs
- [ ] Guest concept deep-dives with worked examples
- [ ] Periodic freshness review: retire stale claims, date provider notes

## Non-goals
- Vendor rankings, pricing tables, or "best model" leaderboards that stale.
- Copied definitions from other glossaries or documentation.
- Hype without measurement: every claim earns an example or an eval.
