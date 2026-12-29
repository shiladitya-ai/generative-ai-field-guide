# Video Models — Images With a Clock

Video is images plus time, and time is expensive. A [multimodal model](../../GLOSSARY.md#multimodal-model) that watches video must pay for every frame it looks at — so the whole craft is choosing which frames deserve tokens.

## The flipbook analogy

A video is a flipbook: 24–60 still pages per second. Reading every page of a one-minute clip at photo prices would cost over a million [tokens](../../GLOSSARY.md#token). So video models cheat, intelligently:

- **Sample frames** — often 1 frame per second, sometimes keyframes only when the scene changes.
- **Shrink each frame** — lower resolution than a standalone photo.
- **Compress across time** — neighboring frames are mostly identical, so temporal pooling merges their tokens, keeping what moved.

![Video frames sampled and compressed into temporal tokens](../../assets/video-frames.svg)

## The cost math

Take a 60-second clip, sampled at 1 fps, each frame ~300 tokens after compression:

- 60 frames × 300 tokens = **18,000 tokens** — about 36 pages of text, for one minute.
- At 4 fps for fast action: ~72,000 tokens.
- A one-hour meeting at 1 fps: over a million tokens — beyond most [context windows](../../GLOSSARY.md#context-window), so you chunk, summarize hierarchically, or search first and watch only the relevant minutes.

Audio usually rides along as its own token stream, and the transcript alone often answers the question at 1% of the cost. Watch the pictures only when the answer is visual: "when does the warning light turn red?" not "what was decided?"

## Understanding vs generation

**Understanding** (video in, text out) powers search inside recordings, sports and security analysis, and meeting intelligence. Its failure modes are temporal: miscounting repetitions, confusing before/after, missing a brief event between sampled frames.

**Generation** (text in, video out) extends [diffusion](image-generation.md) across time: denoise a whole clip at once so frames agree with each other. Costs are brutal — seconds of video can take minutes of [GPU](../../GLOSSARY.md#gpu-graphics-processing-unit) time — and physics (hands, liquids, text) still breaks in ways a single image never would.

## Practical patterns

- **Search, then watch:** embed frames or transcript chunks, retrieve the 30 seconds that matter, spend tokens there.
- **Two passes:** cheap low-fps scan to find candidate moments, expensive high-fps look to confirm.
- **Ask for timestamps** in answers so a human can jump to the evidence — [grounding](../../GLOSSARY.md#grounding) in time, not just space.

> **3 things to remember**
> 1. Video cost = frames × tokens per frame; sampling strategy is the budget.
> 2. Transcript first, pictures when the question is truly visual.
> 3. Temporal errors (order, count, brief events) are the signature failure mode.

**Go deeper:** [Vision models](vision-models.md) · [Multimodal RAG](multimodal-rag.md) · [Glossary](../../GLOSSARY.md)
