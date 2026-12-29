# Vision Models — How an Image Becomes Tokens

A [vision-language model (VLM)](../../GLOSSARY.md#vlm-vision-language-model) does not "see" a photo the way you do. It chops the photo into a grid of small tiles, turns each tile into a [token](../../GLOSSARY.md#token), and reads the tiles like words in a sentence.

## The mosaic analogy

Imagine describing a mosaic to someone over the phone, tile by tile: "top-left: blue sky; next: blue sky; next: edge of a roof…" That is roughly what a [vision encoder](../../GLOSSARY.md#vision-encoder) does. The image is cut into patches — commonly 14×14 or 16×16 pixels each — every patch is [embedded](../../GLOSSARY.md#embedding) into a vector, position information is added so the model knows which tile sat where, and the resulting token sequence is handed to the language model alongside your question.

![Vision patches: an image grid becoming a sequence of tokens](../../assets/vision-patches.svg)

Two famous ancestors made this work:

- **[ViT](../../GLOSSARY.md#vit-vision-transformer) (Vision Transformer)** showed a plain transformer over image patches could match specialized vision networks.
- **CLIP** trained image and text encoders together on hundreds of millions of image–caption pairs, so matching images and words land near each other in vector space. That shared space is what makes text-to-image search possible.

## The token math

Patch count grows with the *square* of resolution. Double the width and height, quadruple the tokens:

| Image size | Patches (16px) | After merging 2×2 | Feel |
|---|---|---|---|
| 336×336 | 441 | ~110 | Thumbnail; big objects only |
| 768×768 | 2,304 | ~576 | Readable slides and charts |
| 1024×1024 | 4,096 | ~1,024 | Photos, documents |
| 2048×1536 | 12,288 | ~3,072 | Dense pages, small print |

Most providers merge or pool patches before the language model, so billed tokens are lower than raw patches — but the direction never changes: **resolution is money and latency**. Practical rules:

- Downscale photos of objects aggressively; keep resolution for documents, charts, and screenshots.
- Crop to the region that matters instead of sending the whole 4K screen.
- Ten medium images usually beat one giant image for multi-page documents — each gets its own budget.

## OCR vs VLM

[OCR (Optical Character Recognition)](../../GLOSSARY.md#ocr-optical-character-recognition) extracts characters. A VLM understands layout, charts, handwriting, and intent — but can [hallucinate](../../GLOSSARY.md#hallucination) digits with total confidence.

| Job | Better tool |
|---|---|
| Extract every word from 10,000 scanned pages | OCR — cheap, exact, searchable |
| "What does this chart say about Q3?" | VLM — needs layout + reasoning |
| Read a total from an invoice | OCR + parser, VLM as fallback |
| Describe a photo for a blind user | VLM |
| Find the submit button on a screenshot | VLM with [grounding](../../GLOSSARY.md#grounding) (see [Document and screen AI](document-and-screen-ai.md)) |

The robust pattern is both: OCR for the text layer, VLM for meaning, and a cross-check when numbers matter.

> **3 things to remember**
> 1. Images become patch tokens; token count grows with resolution squared.
> 2. Crop and downscale deliberately — resolution is your biggest cost lever.
> 3. OCR extracts, VLM understands; combine them when exactness matters.

**Go deeper:** [Document and screen AI](document-and-screen-ai.md) · [Models guide](../02-models-llm-slm-local-cloud.md) · [Glossary](../../GLOSSARY.md)
