# Contributing to Generative AI Field Guide

Thank you for helping build an open, vendor-neutral field guide to generative AI.
Contributions of all sizes are welcome — a single glossary term is a great
first pull request (PR).

## Ways to contribute

| Contribution | Where | Template |
|--------------|-------|----------|
| Glossary term | `GLOSSARY.md` | `templates/glossary-term-template.md` |
| Concept / doc section | `docs/` | `templates/concept-template.md` |
| Runnable example | `examples/` | `templates/example-template.md` |
| Architecture decision record (ADR) | your fork / `docs/` | `templates/adr-template.md` |
| Correction | anywhere | Issue template: Correction |

## Style guide (the house rules)

1. **Original writing only.** Definitions in your own words. Never copy text
   from blogs, docs, glossaries, or model outputs you don't have rights to.
   Quote sparingly with attribution; link instead of reproducing.
2. **Every concept needs a concrete example.** Numbers, a scenario, or code.
   "X is important" without an example will be sent back.
3. **Expand acronyms on first use** in each file:
   "Retrieval-Augmented Generation ([RAG](GLOSSARY.md#rag-retrieval-augmented-generation))", then RAG.
4. **Beginner-friendly, principal-depth.** Define terms, then go deep:
   trade-offs, failure modes, measurements.
5. **Vendor-neutral.** Compare categories; illustrative product names are
   fine, endorsements and stale pricing/rankings are not. Date any
   time-sensitive claim and cite the source.
6. **Cite sources** for factual claims: papers, specs, official docs.
7. **Diagrams:** Mermaid preferred, full-form labels
   (`VRAM["Video RAM ([VRAM](GLOSSARY.md#vram-video-ram))"]`), alt-text explanation in prose.
8. **Examples:** standard library only where possible, deterministic,
   secrets via environment variables only, docstring with run instructions.
   Paste real output you actually ran.
9. **Cross-link:** glossary terms, sibling docs, and examples.
10. **No secrets, ever** — no [API](GLOSSARY.md#api-application-programming-interface) keys, tokens, or private data in code,
    issues, or PRs. If one slips in, rotate it immediately and tell a maintainer.

## Workflow

1. Open an issue first for large changes (new doc, restructure) using the
   issue templates; small fixes can go straight to PR.
2. Fork, branch (`add-term-quantization`, `fix-rag-typo`), write, self-review
   against the checklist below.
3. Open a PR; fill in the PR template. Maintainers review for accuracy,
   originality, and style — expect questions, that's the process working.

## PR checklist

- [ ] Original wording; sources cited; nothing copied
- [ ] Concrete example included
- [ ] Acronyms expanded on first use
- [ ] Glossary/doc/example cross-links added
- [ ] Examples actually run; output pasted
- [ ] No secrets, no stale pricing/ranking claims
- [ ] Markdown renders (headings, tables, Mermaid) — preview it

## Good first issues

Look for the `good first issue` label: typically one glossary term, one
example, a diagram for an existing doc, or a correction. New contributors:
claim the issue with a comment so work isn't duplicated.

By contributing, you agree your contributions are licensed under the
project's MIT License (see `LICENSE`) and that you follow the
[Code of Conduct](CODE_OF_CONDUCT.md).
