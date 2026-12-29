# Evaluating Multimodal — When the Model Mis-Sees

Text models fail in words. Multimodal models also fail in *perception*: reading 8 as 3, missing the footnote, counting five chairs as four. [Evals](../../GLOSSARY.md#evals) must test the eyes and ears, not just the brain.

## The eye-chart analogy

An eye test does not ask "can you see?" It measures acuity at sizes, contrasts, and distances — because vision fails gradually and specifically. Multimodal evaluation is the same: slice by resolution, document type, chart type, accent, and noise level, or the average score will hide exactly the failures your users hit.

## Benchmarks: useful, gameable

Public suites cover chart QA, document understanding, [OCR](../../GLOSSARY.md#ocr-optical-character-recognition), spatial reasoning, audio understanding, and video QA. Use them to shortlist models, never to ship one:

- Scores saturate and leak into training data; a 2-point lead may be memorization.
- Benchmark images are clean; your scans are crooked, your screenshots are dark-mode, your audio has a barking dog.
- A single number averages away the slice you care about. Always ask for per-category results.

## Signature failure modes

| Failure | Example | Defense |
|---|---|---|
| Digit misread | Invoice total 1,380 read as 1,330 | OCR cross-check; arithmetic validation |
| Small-print miss | Footnote changes the meaning | Higher resolution; crop-and-zoom pass |
| Chart misjudgment | Bar values estimated from heights | Extract data table; ask for axis values first |
| Counting errors | "How many people?" off by two | Mark-and-count prompting; don't trust exact counts |
| Spatial confusion | Left/right, above/below swapped | Grounding coordinates; verify with a second view |
| Audio hallucination | Transcript invents words in silence | Voice-activity detection; confidence thresholds |
| Temporal slips | Events in wrong order in video | Timestamped answers; higher frame sampling |

Note the pattern: the model rarely says "I can't see that." It answers fluently from a misperception — [hallucination](../../GLOSSARY.md#hallucination) with eyes. Design checks that do not rely on the model's own confidence.

## Golden sets with images

Build a [golden dataset](../../GLOSSARY.md#golden-dataset) from your real inputs:

1. **Collect 100–300 real items** — actual invoices, screenshots, photos, clips — including the ugly ones.
2. **Label expected outputs** field by field, with locations where they matter. Keep an "unanswerable / illegible" category; abstaining correctly is a pass.
3. **Score deterministically where possible** (exact field match, numeric tolerance), [LLM-as-judge](../../GLOSSARY.md#llm-as-judge) only for genuinely open-ended answers — and show the judge the image too.
4. **Slice the report** by document type, resolution, and source; gate releases on the worst slice you serve, not the average — a [regression gate](../../GLOSSARY.md#regression-gate), same as text.
5. **Freeze it.** New failures from production get added as new cases; the set only grows.

> **3 things to remember**
> 1. Test perception separately from reasoning; slice by input quality and type.
> 2. Models mis-see fluently — validate numbers and locations with code.
> 3. A frozen golden set of your real images beats any public benchmark.

**Go deeper:** [Evaluation, safety, observability](../09-evaluation-safety-observability.md) · [RAG evaluation](../rags/rag-evaluation.md) · [Glossary](../../GLOSSARY.md)
