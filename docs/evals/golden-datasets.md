# Golden Datasets

A [golden dataset](../../GLOSSARY.md#golden-dataset) is your driving test: a fixed, versioned set of cases with known-good expected behavior, run the same way on every change. It is the single highest-leverage artifact in an eval program.

![Golden set: coverage matrix of cases with held-out lock](../../assets/golden-set.svg)

## The one-picture idea

Think of a pilot's checkride. Not random flying — a scripted set of maneuvers, including the scary ones: engine failure, crosswind landing, instrument approach. Passing once is not the point. Passing the *same* checkride after every aircraft change is.

## How many cases?

- **50 cases** catch gross breakage. A ±2-case swing is noise (±4%), so treat small deltas as inconclusive.
- **200 cases** give usable per-category signal. This is the sweet spot for most product evals.
- **500+ cases** for high-stakes or many-category systems, and for detecting 1–2% regressions.

Quality beats quantity. Fifty real, well-labeled cases from production beat 5,000 synthetic ones that all resemble each other.

## Build with a coverage matrix

List the dimensions your system must handle, then fill cells deliberately:

| Dimension | Example values |
|---|---|
| Task type | answer, extract, summarize, tool call, refuse |
| Difficulty | easy, typical, hard, adversarial |
| Input shape | short, long, messy, multilingual, missing data |
| Risk | normal, [PII](../../GLOSSARY.md#pii-personally-identifiable-information) present, policy edge, injection attempt |

Aim for at least 5 cases per important cell. The empty cells are where production incidents come from. Include **unanswerable** cases too: the correct behavior is "I don't know / escalate," and systems that never practice it will hallucinate instead.

## Where cases come from

1. **Production logs** (sanitized): the real distribution, including the weird stuff.
2. **Support tickets / user complaints:** failures users already paid for.
3. **Synthetic generation:** a teacher model drafts cases; humans verify. Fast coverage, but check for sameness.
4. **Red-team finds:** every successful attack becomes a permanent case.

Each case needs: input, expected behavior (exact answer, rubric, or verifier), category tags, and a note on *why* it exists. Future you will thank present you.

## Contamination: the silent killer

[Dataset contamination](../../GLOSSARY.md#dataset-contamination) means eval cases leaked into training or prompt examples. The score then measures memorization, not ability. Rules:

- Held-out means held out: never train, fine-tune, or few-shot on golden cases.
- If a case is used to fix a prompt, retire it from the gate set or accept it now measures that fix.
- Keep a small **private** slice that nobody tunes against, for honest spot checks.

## Version it like code

Store the dataset in git with a version tag (`golden-v14`). Every eval report names the dataset version, model, prompt version, and decoding settings. When cases change, scores across versions are not comparable — say so in the report instead of quietly moving the goalposts. Add cases freely; remove them rarely and with a written reason.

## A tiny example

A [RAG](../../GLOSSARY.md#rag-retrieval-augmented-generation) team has 200 golden questions. A chunking change lifts overall score 84% → 87%, but the "policy edge" cell drops 90% → 70% (6 of 20 cases). The aggregate says ship; the matrix says the change broke exactly the answers legal cares about. They fix the chunker, keep the gain, and add 10 more policy cases.

> **3 things to remember**
> 1. 50 cases to start, ~200 for signal, per-category scores always.
> 2. Coverage matrix first: empty cells are future incidents.
> 3. Held-out means never trained on — contamination turns evals into theater.

**Go deeper:** [Scoring methods](scoring-methods.md) · [Evals in CI](evals-in-ci.md) · [Evaluation, safety, and observability](../09-evaluation-safety-observability.md)
