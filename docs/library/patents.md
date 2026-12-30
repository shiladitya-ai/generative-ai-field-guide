# Famous AI Patents — Synopses and a Watchlist

> **Ever-growing list.** This page grows as famous AI patents are verified and added.
> Last reviewed: **December 2026**. Entries marked *verified* were checked against
> the patent record; rows marked *to verify* are research candidates, not facts.
> This page is educational background, **not legal advice**. Patent status,
> ownership, and scope change; always check the live record before relying on it.

Most people meet AI breakthroughs as papers. Fewer notice that the same
breakthrough often also exists as a **patent** — a legal document with a
different job, a different audience, and a different clock. This page explains
the difference using the most famous example in modern AI, then keeps a
watchlist you can grow.

## Paper vs patent: "Attention Is All You Need"

**"Attention Is All You Need" is a paper**, published on arXiv as
[arXiv:1706.03762](https://arxiv.org/abs/1706.03762) in June 2017. It
introduced the [Transformer](../../GLOSSARY.md#transformer) architecture built
entirely on [attention](../../GLOSSARY.md#attention), and it is the document
engineers cite.

**Google also holds patents on the same invention.** The two verified entries
below are the headline ones. Note the timeline: the first patent's priority
date is **May 23, 2017 — about 20 days before the paper appeared on arXiv**.
That ordering is normal. Companies usually file first, then publish, so the
publication does not destroy the patent's novelty.

| | Paper | Patent |
| --- | --- | --- |
| Purpose | Share knowledge, claim scientific priority | Claim a legal right to exclude others |
| Audience | Researchers and engineers | Examiners, courts, competitors |
| Key section | Method, experiments, results | **Claims** — the legal boundary |
| Clock | Publication date | **Priority date** (first filing), then grant |
| Lifetime | Forever citable | ~20 years from filing, if fees are paid |
| What you may do | Read, cite, reimplement the ideas | Reading is free; *practising* the claims may need a licence |

## Verified entries

### US10452978B2 — Attention-based sequence transduction neural networks

- **Assignee:** Google LLC
- **Inventors:** the eight authors of "Attention Is All You Need"
- **Priority date:** May 23, 2017
- **Granted:** October 22, 2019
- **Status:** active (as of the December 2026 review)
- **Record:** https://patents.google.com/patent/US10452978B2/en

**Synopsis.** This is the patent counterpart of the Transformer paper. It
claims neural network architectures that transduce one sequence into another
(for example, translating a sentence) using attention mechanisms — the
encoder–decoder design the paper describes, where attention replaces
recurrence and convolution as the way positions in a sequence exchange
information. In plain terms: it is the legal twin of the architecture that
underlies modern [LLMs](../../GLOSSARY.md#llm-large-language-model), filed
just before the paper made the idea famous.

### US11886998B2 — Attention-based decoder-only sequence transduction neural networks

- **Assignee:** Google LLC
- **Priority date:** October 27, 2017
- **Granted:** January 30, 2024
- **Record:** https://patents.google.com/patent/US11886998B2/en

**Synopsis.** A later family member aimed at the **decoder-only** form of the
architecture — no separate encoder, just a stack of masked-attention layers
predicting the next token. That is the shape used by GPT-style generative
models. Its 2017 priority date with a 2024 grant shows how long patent
prosecution can run, and why a patent granted recently can still claim
priority from years earlier.

## Concepts you need before reading any patent

- **Claims vs description.** The long description and figures explain the
  invention; the numbered **claims** at the end define what is legally
  protected. A feature mentioned only in the description is not necessarily
  claimed. When people say "the patent covers X", they mean a claim reads on X.
- **Priority date.** The earliest filing date the patent is entitled to. It
  decides what counts as prior art against it, and it is why the Transformer
  patent (May 2017) predates the paper (June 2017) even though it was granted
  in 2019.
- **Continuation families.** One invention often becomes a *family* of related
  patents: continuations and divisionals filed later, sharing the original
  priority date but claiming different aspects (as the decoder-only patent
  above does relative to the original). Always check the family, not just one
  number.
- **Assignee vs inventors.** Inventors are the humans; the assignee (usually
  their employer) owns the rights. Assignments can change over time.
- **Expiry.** Utility patents generally last 20 years from the earliest
  non-provisional filing, subject to maintenance fees. Expired patents are
  free for anyone to practise.

## How to read a patent in 10 minutes

1. **Title and abstract** — one paragraph on what it is. Skim only; the
   abstract has no legal weight.
2. **Bibliographic data** — assignee, inventors, priority date, grant date,
   family members, legal status. This tells you who owns it and how old the
   rights are.
3. **Figures** — the drawings usually show the system architecture faster than
   the text. Start here to get the shape of the invention.
4. **Independent claims** — usually claims 1, and a few others that do not
   refer back to another claim. Read these slowly; they are the boundary.
   Dependent claims only narrow an independent claim.
5. **Description** — dip in only to resolve what a claim term means. It is
   written to support the claims, not to teach you the field.
6. **Citations and family** — what it cites (prior art) and what cites it
   (who built on it), plus continuations that may claim more.

## Watchlist

The ever-growing table. Add a row only after verifying it against the patent
record; until then, keep it in the *to verify* section with no invented
numbers.

| Number | Title | Assignee | Priority | Status | Why it matters |
| --- | --- | --- | --- | --- | --- |
| US10452978B2 | Attention-based sequence transduction neural networks | Google LLC | 2017-05-23 | Granted 2019-10-22, active | Patent twin of "Attention Is All You Need"; the Transformer itself |
| US11886998B2 | Attention-based decoder-only sequence transduction neural networks | Google LLC | 2017-10-27 | Granted 2024-01-30 | Decoder-only form — the GPT-style shape |

### Candidates to verify (research pending)

Named families worth researching next. **No numbers are listed because none
have been verified yet** — fill in the row only from the patent record.

| Candidate family | Why it is on the list | Status |
| --- | --- | --- |
| Dropout | Regularization technique from the deep-learning revival; widely used in training | Research pending |
| GAN (Generative Adversarial Networks) | The generator-vs-discriminator idea behind a generation of image models | Research pending |
| Word2vec | Word embeddings that made vector semantics mainstream | Research pending |

## Contributing a new entry

1. Find the patent record (Google Patents or the USPTO) and confirm number,
   title, assignee, priority date, and status from the record itself.
2. Write a three-to-five sentence synopsis in your own words: what it claims,
   and why an engineer should care.
3. Move the row from *candidates* to the watchlist, or add it directly with a
   verified record link.
4. Update the "last reviewed" date at the top.

**Go deeper:** [Glossary](../../GLOSSARY.md) ·
[Transformer](../../GLOSSARY.md#transformer) ·
[Attention](../../GLOSSARY.md#attention)
