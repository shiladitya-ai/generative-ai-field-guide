# Image Generation — Sculpting Pictures Out of Noise

A [diffusion model](../../GLOSSARY.md#diffusion-model) generates an image the way a sculptor reveals a statue: start with a block of pure static, then remove a little noise at a time, guided by your prompt, until a picture remains.

## The fog analogy

Imagine a photograph buried in fog so thick it looks like TV static. A diffusion model is trained on one skill: given a foggy image and how foggy it is, guess what the clear image underneath looks like. Generation runs that skill in reverse — start from pure noise, predict a slightly clearer version, repeat 20–50 times. Each step, a text encoder whispers your prompt into the process so the emerging picture matches "a lighthouse at dusk, watercolor" instead of anything at all.

![Diffusion steps: pure noise gradually resolving into an image](../../assets/diffusion-steps.svg)

## Latent space: dreaming in shorthand

Working at full pixel resolution is slow, so most systems diffuse in **latent space** — a compressed shorthand where an image 1024×1024 becomes a grid roughly 128×128×4 numbers, about 48× smaller. A decoder expands the finished latent back into pixels at the end. Same picture, far less compute per step. This is why a consumer [GPU](../../GLOSSARY.md#gpu-graphics-processing-unit) with 8 GB can generate images locally in seconds.

## Guidance: how hard to follow the prompt

**[CFG](../../GLOSSARY.md#cfg-classifier-free-guidance) (Classifier-Free Guidance)** is a dial for obedience:

- **Low (1–3):** loose, painterly, may ignore parts of your prompt.
- **Medium (5–8):** the usual sweet spot — faithful but natural.
- **High (12+):** oversaturated, brittle, "deep-fried" look; the model shouts the prompt.

Steps are the other dial: more steps, finer detail, diminishing returns after ~30. Each step is a full network pass, so 50 steps costs roughly 2.5× the time of 20.

## Editing, not just generating

- **Inpainting** repaints only a masked region — remove a person, fix a hand, change a sign — while the rest stays pixel-identical.
- **Image-to-image** starts from your photo plus some noise; a strength dial chooses between "polish this" and "reimagine this".
- **Control signals** (edges, depth, pose skeletons) pin down composition so the model fills in style without moving the furniture.

## Honest limits

Text inside images, counting fingers, exact logos, and consistent characters across images remain weak spots — better every year, never free. For diagrams with labels, generate the art and add text with code. And treat generated imagery as illustration, not evidence: provenance and watermarking matter when pictures leave your machine.

> **3 things to remember**
> 1. Diffusion = start from noise, denoise in steps, steered by the prompt.
> 2. Latent space makes it fast enough for a laptop GPU.
> 3. Guidance and steps are dials: obedience and detail versus artifacts and time.

**Go deeper:** [Vision models](vision-models.md) · [Hardware guide](../03-hardware.md) · [Glossary](../../GLOSSARY.md)
