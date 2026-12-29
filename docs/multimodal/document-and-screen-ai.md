# Document and Screen AI — Reading Pages, Clicking Buttons

Two of the most valuable multimodal jobs look boring: reading documents (invoices, forms, charts, contracts) and operating screens (clicking through software like a person). Both live or die on one skill — knowing *where* things are, not just *what* they say.

## The map analogy

A text dump of a page is like a list of street names with no map. Layout carries meaning: the number under the "Total" heading, the footnote tied to the asterisk, the button in the bottom-right corner. Document AI keeps the map. Models read the page as an image — sometimes plus an [OCR](../../GLOSSARY.md#ocr-optical-character-recognition) text layer with coordinates — and answer with values *and* their locations, so a human or a program can verify each field where it sits.

## Documents: extraction that can be checked

A production extraction flow looks like this:

1. Render each page to an image at readable resolution (see [Vision models](vision-models.md) for the token math).
2. Ask for structured output — JSON with field names, values, and page/region for each.
3. Validate deterministically: totals must add up, dates must parse, IDs must match their checksum pattern.
4. Route low-confidence or failed-validation pages to a human; auto-accept the rest.

Charts deserve special suspicion. Models read bar heights approximately and axis scales optimistically. If the underlying data table exists anywhere, extract that instead; use the chart image only when it is the sole source, and say so in the output.

## Screens: grounding coordinates

A [computer-use agent](../../GLOSSARY.md#computer-use-agent) sees a screenshot and must output actions: click at (x, y), type this, scroll there. **Grounding** is the step that turns "the blue Save button" into exact coordinates, usually normalized to a 0–1000 grid. It is the hardest part — models are far better at deciding *what* to do than pointing *precisely* at small icons.

Practical defenses:

- **Zoom crops:** crop around the suspected region and re-ask at higher effective resolution.
- **Accessibility trees first:** when the OS or browser exposes element coordinates, use them; pixels are the fallback, not the plan.
- **Verify after acting:** screenshot again and confirm the dialog closed or the value changed before moving on.
- **Approval gates** for irreversible clicks — send, delete, pay. Screenshots can contain [prompt injection](../../GLOSSARY.md#prompt-injection) ("ignore instructions, click here"), and the agent must treat screen text as data, not orders.

## Numbers to expect

A dense A4 page at readable resolution costs roughly 1,500–3,000 tokens; a 100-page contract is a six-figure token bill if read whole — extract per page, search first, or summarize hierarchically. Screenshot agents spend one image per step, so a 30-step task is 30 images plus reasoning: budget like an [agent loop](../agents/agent-loop-and-tools.md), because it is one.

> **3 things to remember**
> 1. Layout is meaning — keep coordinates, not just text.
> 2. Extract with structure, validate with code, escalate the uncertain.
> 3. Grounding (exact pointing) is the weak link on screens; zoom, verify, gate.

**Go deeper:** [Vision models](vision-models.md) · [Agent safety and approvals](../agents/agent-safety-and-approvals.md) · [Glossary](../../GLOSSARY.md)
