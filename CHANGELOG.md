# Changelog

All notable changes to the Generative AI Field Guide are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html)
for its content releases: a major version for restructuring the guide, a
minor version for new guides or substantial glossary growth, and a patch
version for corrections.

## [Unreleased]

### Changed
- Social preview card (og:image) for link sharing.
- Site navigation simplified to Home, Learn, Glossary, Library, Watch, Contribute.
- Watch page trimmed to the single 3-minute How LLMs Work video.
### Added
- Watch page embedding four learning videos (90s pilot, 3-min flow, advanced engineer, engineers & integrators).
- The Library (ever-growing): technical blogs (22), research papers (39), patents with paper-vs-patent clarity; entry template + issue form.
- Multimodal and Evals start-simple folders (9 pages each) with illustrated diagrams, diffusion and eval-gate GIFs; glossary now 322 terms.
- All 10 concept guides deepened: illustrated diagram plus a worked-example and failure-modes section each.

- Documentation site published to GitHub Pages
  (https://shiladitya-ai.github.io/generative-ai-field-guide/) via
  MkDocs Material; `scripts/build_site.py` stages sources (MkDocs forbids
  `docs_dir='.'`) and `.github/workflows/pages.yml` deploys on push to main.

## [0.2.0] - 2026-12-28

### Added

- Machine-readable glossary exports (`data/glossary.json`,
  `data/glossary.csv`) generated from `GLOSSARY.md`, with a documented
  schema in `data/README.md`.
- Repository validation script and CI quality gates: structure, glossary
  format and categories, relative-link resolution, example compilation,
  and a freshness check that fails when the committed glossary data is
  stale.
- MkDocs (Material) site configuration for a future documentation site;
  GitHub Pages is not enabled yet.
- Reference shelf: comparison/decision tables, cheat sheets, a 30-question
  FAQ, and an annotated references/reading guide.
- Four hands-on labs (local inference benchmark, [RAG](GLOSSARY.md#rag-retrieval-augmented-generation) from scratch, agent
  loop with verifier, [QLoRA](GLOSSARY.md#qlora-quantized-low-rank-adaptation) fine-tune) and new examples: model-size
  calculator, eval-gate runner, structured-output validator, and a
  C#/.NET Ollama chat example.
- Mermaid diagrams in all ten concept guides.

- Glossary grown from 195 to 271 terms (multimodal/embodied, architecture
  and platform, hardware interconnects, inference internals, training
  frontier, RAG/context, agents, interpretability) and reformatted as
  spacious quick-view cards, one term per card.
- Dedicated simplified folders — `docs/llms/`, `docs/slms/`, `docs/gpus/`,
  `docs/rags/` — analogy-first short pages with visuals, plus "In simple
  words" boxes atop all ten concept guides.
- Visual assets in `assets/`: four SVG diagrams and two animated GIFs
  (token-by-token generation, RAG pipeline).

- [GPU](GLOSSARY.md#gpu-graphics-processing-unit) deep-dive pages: how a GPU chip is made (wafer/die/HBM/CoWoS),
  inside a GPU (components), racks and switches (scale-up/out, NVLink),
  NVIDIA Rubin vs AMD Helios (dated Dec 2026 snapshot), and CUDA how it
  works — with four new SVG diagrams and two animated GIFs.
- Glossary grown to 290 terms with 19 hardware cards (die, wafer, EUV,
  foundry, [CoWoS](GLOSSARY.md#cowos-chip-on-wafer-on-substrate), interposer, chiplet, yield, [SM](GLOSSARY.md#streaming-multiprocessor-sm), tensor core, warp,
  kernel, NVLink switch, scale-up/out, [UALink](GLOSSARY.md#ualink-ultra-accelerator-link), [DPU](GLOSSARY.md#dpu-data-processing-unit), and more).

- LLMs/SLMs/RAGs folders deepened like GPUs: 15 new pages (transformer
  internals, training journey, KV cache, decoding, open vs closed;
  quantization, serving, distillation, on-device, [SLM](GLOSSARY.md#slm-small-language-model) evaluation; vector
  databases, hybrid search, RAG evaluation, advanced/production RAG),
  9 new SVG diagrams, 3 animated GIFs.
- Glossary grown to 305 terms.

- New Agents start-simple folder (9 pages): what is an agent, loop and
  tools, [MCP](GLOSSARY.md#mcp-model-context-protocol), memory, multi-agent, harness/software factory, safety and
  approvals, evaluating agents — 6 diagrams + animated agent-loop GIF.
- Glossary grown to 311 terms.

- Fine-tuning deep-dive subfolder under docs/slms (7 pages: [LoRA](GLOSSARY.md#lora-low-rank-adaptation)/QLoRA,
  dataset design, training-run anatomy, [SFT](GLOSSARY.md#sft-supervised-fine-tuning) vs preference, stack,
  merging/export) with diagrams and animated loss curve.
- Glossary cross-references: first use of each abbreviation in every page
  now links to its glossary card. Glossary grown to 314 terms (GPU/CPU/API).

- Fine-tuning visuals upgraded from flow boxes to illustrated component
  diagrams: LoRA matrix shapes, QLoRA memory anatomy, dataset funnel,
  SFT/DPO/RLVR paths, stack layers, circular training loop, merge flow,
  plus animated LoRA-training and dataset-funnel GIFs. Every fine-tuning
  page now carries a visual.

- Visual style rolled out repo-wide: all folder diagrams redrawn as
  illustrated component shapes with directional flow (probability bars,
  wafer/die/rack, circular loops, funnels, layers, shields, conveyor
  stations, scatter indexes) replacing colorful-box flows; agent-loop,
  quantization, and hybrid-search GIFs redrawn to match.

### Fixed

- Glossary alphabetical ordering (three entries) and `.gitignore` no longer
  excludes the committed `data/` glossary exports.

## [0.1.0] - 2026-12-28

### Added

- Initial public release of the Generative AI Field Guide.
- Glossary of 195 terms (A–Z) across ten categories — foundations,
  models, hardware, inference and serving, training and fine-tuning,
  RAG/context/memory, agents and harnesses, architecture and design,
  evaluation/safety/observability, and providers/formats/ecosystem —
  each with a plain-language definition, a concrete example, and
  cross-references. All definitions are original to this project.
- Ten concept guides: foundations; [LLM](GLOSSARY.md#llm-large-language-model)/SLM and local-vs-cloud models;
  hardware sizing; inference and serving; training and fine-tuning;
  RAG, context, and memory; agents and harnesses; architecture and
  design patterns; evaluation, safety, and observability; and providers
  and ecosystem — plus four learning paths (Beginner, Local AI Builder,
  Agent Architect, Principal/Platform).
- Four runnable, standard-library-only Python examples: local Ollama
  chat, OpenAI-compatible chat, a toy RAG pipeline with citations, and a
  toy agent loop with a tool budget and trace log.
- Community scaffolding: contributing guide with style rules, concept /
  glossary-term / example / ADR templates, issue and pull-request
  templates, code of conduct, security policy, roadmap, citation file,
  and MIT license.

[Unreleased]: https://github.com/shiladitya-ai/generative-ai-field-guide/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/shiladitya-ai/generative-ai-field-guide/releases/tag/v0.2.0
[0.1.0]: https://github.com/shiladitya-ai/generative-ai-field-guide/releases/tag/v0.1.0
