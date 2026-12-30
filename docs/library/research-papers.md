# Research Papers & Publications — The Ever-Growing Canon

The wider timeline of AI research, organized by theme, with a one-paragraph synopsis per paper. This page is **ever-growing**: new landmark papers are added as they prove out, and older entries stay because modern systems still stand on them. For the short, annotated reading list — what to read first in each area — see [References](../references.md); this page is the fuller map behind it.

> **Reading strategy:** abstract + figures first, method second, appendices only when implementing. Read the limitations section — it is usually the most honest page in the paper. One paper a week, in theme order, beats skimming fifty.
>
> *Last reviewed: December 2026. arXiv links point to the canonical preprint.*

## Foundations

### Attention Is All You Need (2017)
[arXiv:1706.03762](https://arxiv.org/abs/1706.03762) — Introduces the [Transformer](../../GLOSSARY.md#transformer): stacked self-[attention](../../GLOSSARY.md#attention) and feed-forward blocks, no recurrence, no convolution. **Why it matters:** every modern LLM, vision model, and diffusion backbone descends from this one architecture paper.

### BERT: Pre-training of Deep Bidirectional Transformers (2018)
[arXiv:1810.04805](https://arxiv.org/abs/1810.04805) — Masked-language-model pretraining plus fine-tuning made one pretrained encoder state of the art across NLP tasks. **Why it matters:** proved the pretrain-then-adapt recipe the whole field still follows, and encoder models still power [embeddings](../../GLOSSARY.md#embedding) and rerankers today.

### Scaling Laws for Neural Language Models (2020)
[arXiv:2001.08361](https://arxiv.org/abs/2001.08361) — Loss falls as a smooth power law in parameters, data, and compute, predictably enough to plan training runs. **Why it matters:** turned model building from art into budgeting — and justified the frontier scale race.

### Language Models are Few-Shot Learners — GPT-3 (2020)
[arXiv:2005.14165](https://arxiv.org/abs/2005.14165) — A 175B model performs new tasks from a few examples in the prompt, with no weight updates. **Why it matters:** in-context learning made prompting a programming interface and launched the API era.

### Training Compute-Optimal Large Language Models — Chinchilla (2022)
[arXiv:2203.15556](https://arxiv.org/abs/2203.15556) — For a fixed compute budget, parameters and training tokens should scale together (~20 tokens per parameter); most large models were undertrained. **Why it matters:** corrected the scaling recipe — smaller models trained on more data win, which is why today's SLMs punch so far above their size.

## Reasoning & Alignment

### Chain-of-Thought Prompting Elicits Reasoning (2022)
[arXiv:2201.11903](https://arxiv.org/abs/2201.11903) — Asking for step-by-step reasoning before the answer sharply improves multi-step math and logic tasks. **Why it matters:** the ancestor of reasoning models and test-time compute; note the reasoning text is not a faithful audit trail.

### Training Language Models to Follow Instructions with Human Feedback — InstructGPT (2022)
[arXiv:2203.02155](https://arxiv.org/abs/2203.02155) — [SFT](../../GLOSSARY.md#sft-supervised-fine-tuning) on demonstrations, then [RLHF](../../GLOSSARY.md#rlhf-reinforcement-learning-from-human-feedback) against a learned reward model, turns a base model into an assistant. **Why it matters:** the base-to-instruct transformation every chat product depends on.

### Constitutional AI: Harmlessness from AI Feedback (2022)
[arXiv:2212.08073](https://arxiv.org/abs/2212.08073) — The model critiques and revises its own outputs against a written set of principles, generating preference data without human harm labels. **Why it matters:** RLAIF — alignment feedback that scales beyond human annotators, with the rules stated explicitly.

### Direct Preference Optimization — DPO (2023)
[arXiv:2305.18290](https://arxiv.org/abs/2305.18290) — Preference tuning as a simple classification loss on chosen/rejected pairs, no separate reward model or RL loop. **Why it matters:** made alignment a stable, cheap fine-tuning stage anyone can run after SFT.

### DeepSeekMath / GRPO (2024)
[arXiv:2402.03300](https://arxiv.org/abs/2402.03300) — Group Relative Policy Optimization scores a group of sampled answers against each other, dropping the value network from PPO. **Why it matters:** the RL recipe behind the open reasoning-model wave — cheaper, and pairs naturally with verifiable rewards.

## Efficient Models & Inference

### LoRA: Low-Rank Adaptation of Large Language Models (2021)
[arXiv:2106.09685](https://arxiv.org/abs/2106.09685) — Freeze the base model, train small low-rank [adapter](../../GLOSSARY.md#lora-low-rank-adaptation) matrices injected into attention projections. **Why it matters:** fine-tuning became a laptop-scale activity with swappable, composable task adapters.

### RoFormer / RoPE (2021)
[arXiv:2104.09864](https://arxiv.org/abs/2104.09864) — Rotary Position Embeddings encode position by rotating query/key vectors, so attention sees relative distance. **Why it matters:** the default positional scheme in modern LLMs, and the knob that context-extension methods turn.

### Switch Transformers (2021)
[arXiv:2101.03961](https://arxiv.org/abs/2101.03961) — Mixture-of-experts routing each token to one expert feed-forward network scales parameters without scaling per-token compute. **Why it matters:** the template for sparse models — huge total capacity, small active compute, new serving headaches.

### FlashAttention (2022)
[arXiv:2205.14135](https://arxiv.org/abs/2205.14135) — IO-aware exact attention tiled through on-chip SRAM with online softmax, never materializing the sequence×sequence matrix in HBM. **Why it matters:** faster training and inference and much longer contexts, from respecting the memory hierarchy.

### Speculative Decoding (2022)
[arXiv:2211.17192](https://arxiv.org/abs/2211.17192) — A small draft model proposes several tokens; the large model verifies them in one parallel pass, accepting a prefix. **Why it matters:** exact same output distribution, materially lower latency — free speed from spare compute.

### QLoRA (2023)
[arXiv:2305.14314](https://arxiv.org/abs/2305.14314) — [LoRA](../../GLOSSARY.md#lora-low-rank-adaptation) adapters on a 4-bit NF4-[quantized](../../GLOSSARY.md#quantization) frozen base with paged optimizers. **Why it matters:** fine-tuning multi-billion-parameter models on a single consumer GPU — the recipe behind most local fine-tuning, including this guide's labs.

### GQA: Grouped-Query Attention (2023)
[arXiv:2305.13245](https://arxiv.org/abs/2305.13245) — Multiple query heads share one key-value head, shrinking the [KV cache](../../GLOSSARY.md#kv-cache-key-value-cache) with negligible quality loss versus full multi-head attention. **Why it matters:** the reason long contexts fit in consumer VRAM; now the default attention layout.

### AWQ: Activation-aware Weight Quantization (2023)
[arXiv:2306.00978](https://arxiv.org/abs/2306.00978) — Protect the ~1% of weight channels that activations show are salient, quantize the rest to 4-bit. **Why it matters:** near-lossless 4-bit inference; since decode is bandwidth-bound, smaller weights directly mean faster tokens.

### PagedAttention / vLLM (2023)
[arXiv:2309.06180](https://arxiv.org/abs/2309.06180) — Manage the KV cache in fixed-size pages, OS-virtual-memory style, eliminating fragmentation and enabling prefix sharing. **Why it matters:** 2–4× serving throughput; the foundation of modern LLM serving stacks.

### Mixtral of Experts (2024)
[arXiv:2401.04088](https://arxiv.org/abs/2401.04088) — Open sparse mixture-of-experts: 8 experts per layer, 2 active per token, matching much larger dense models. **Why it matters:** proved MoE works in the open and reframed model-size comparisons around active parameters.

## RAG & Retrieval

### Retrieval-Augmented Generation — RAG (2020)
[arXiv:2005.11401](https://arxiv.org/abs/2005.11401) — Condition generation on documents retrieved from an external index, trained end to end. **Why it matters:** the original retrieve-then-generate architecture behind grounding, citations, and updatable knowledge.

### Dense Passage Retrieval — DPR (2020)
[arXiv:2004.04906](https://arxiv.org/abs/2004.04906) — Dual-encoder [embeddings](../../GLOSSARY.md#embedding) for questions and passages beat BM25 on open-domain QA. **Why it matters:** semantic search over embeddings became the default first stage of RAG pipelines.

### ColBERT (2020)
[arXiv:2004.12832](https://arxiv.org/abs/2004.12832) — Late interaction: keep per-token embeddings and score with MaxSim, getting cross-encoder quality at bi-encoder speed. **Why it matters:** the accuracy/storage tradeoff every serious retrieval system still negotiates.

### GraphRAG (2024)
[arXiv:2404.16130](https://arxiv.org/abs/2404.16130) — Build a knowledge graph over the corpus, cluster it into communities, and summarize hierarchically for global questions. **Why it matters:** answers "what are the main themes?" queries that chunk retrieval structurally cannot.

## Agents

### ReAct: Synergizing Reasoning and Acting (2022)
[arXiv:2210.03629](https://arxiv.org/abs/2210.03629) — Interleave reasoning traces with tool actions and observations in one loop. **Why it matters:** the conceptual template for [agent](../../GLOSSARY.md#agent) loops; production systems add the budgets, verifiers, and approvals the paper omits.

### Toolformer (2023)
[arXiv:2302.04761](https://arxiv.org/abs/2302.04761) — Models teach themselves when and how to call APIs by generating, executing, and filtering their own tool-use examples. **Why it matters:** tool use as a learned behavior, foreshadowing native function calling.

### SWE-bench (2023)
[arXiv:2310.06770](https://arxiv.org/abs/2310.06770) — 2,294 real GitHub issues with failing tests as the success criterion for coding agents. **Why it matters:** moved agent evaluation from toy tasks to verifiable, real-world work — the model for harness evals.

## Multimodal

### An Image is Worth 16×16 Words — ViT (2020)
[arXiv:2010.11929](https://arxiv.org/abs/2010.11929) — Cut images into patches, embed them as tokens, run a plain Transformer. **Why it matters:** one architecture for text and vision; the vision encoder inside today's VLMs.

### CLIP (2021)
[arXiv:2103.00020](https://arxiv.org/abs/2103.00020) — Contrastive training on 400M image-text pairs aligns both modalities in one embedding space. **Why it matters:** zero-shot classification, image search, and the alignment idea multimodal models still build on.

### Denoising Diffusion Probabilistic Models — DDPM (2020)
[arXiv:2006.11239](https://arxiv.org/abs/2006.11239) — Generate images by learning to reverse a gradual noising process, step by step. **Why it matters:** the [diffusion](../../GLOSSARY.md#diffusion-model) formulation behind modern image and video generation.

### Latent Diffusion / Stable Diffusion (2021)
[arXiv:2112.10752](https://arxiv.org/abs/2112.10752) — Run diffusion in a compressed latent space with cross-attention text conditioning instead of pixel space. **Why it matters:** made high-quality image generation cheap enough for consumer GPUs and open release.

### Whisper (2022)
[arXiv:2212.04356](https://arxiv.org/abs/2212.04356) — Weakly supervised training on 680k hours of web audio yields robust, multilingual speech recognition. **Why it matters:** the default open ASR model; scale and data diversity over architectural novelty.

## Open Models

### LLaMA (2023)
[arXiv:2302.13971](https://arxiv.org/abs/2302.13971) — Smaller models trained on far more tokens match much larger ones; weights released for research. **Why it matters:** the Chinchilla lesson applied in the open — it ignited the local/open model ecosystem.

### Llama 2 (2023)
[arXiv:2307.09288](https://arxiv.org/abs/2307.09288) — Open pretrained and RLHF-tuned chat models with a detailed safety and data recipe. **Why it matters:** a usable open assistant plus a public blueprint for alignment pipelines.

### Mistral 7B (2023)
[arXiv:2310.06825](https://arxiv.org/abs/2310.06825) — Sliding-window attention and GQA in a 7B model that beats larger contemporaries, Apache 2.0. **Why it matters:** efficiency engineering as competitive advantage in the open.

### DeepSeek-V3 (2024)
[arXiv:2412.19437](https://arxiv.org/abs/2412.19437) — 671B MoE (37B active) with multi-head latent attention and auxiliary-loss-free load balancing, trained at strikingly low reported cost. **Why it matters:** open frontier-class efficiency; MLA also compresses the KV cache, attacking the serving bottleneck.

## Evals

### Measuring Massive Multitask Language Understanding — MMLU (2020)
[arXiv:2009.03300](https://arxiv.org/abs/2009.03300) — 57 subjects of exam-style multiple-choice questions as a knowledge/reasoning [benchmark](../../GLOSSARY.md#benchmark). **Why it matters:** the headline number of the LLM era — and a lesson in benchmark saturation and contamination.

### Evaluating Large Language Models Trained on Code — Codex / HumanEval (2021)
[arXiv:2107.03374](https://arxiv.org/abs/2107.03374) — 164 hand-written programming problems scored by unit tests, introducing pass@k. **Why it matters:** execution-based evaluation — verify by running, not by judging — now standard for code and agents.

### HELM: Holistic Evaluation of Language Models (2022)
[arXiv:2211.09110](https://arxiv.org/abs/2211.09110) — Multi-metric evaluation across accuracy, calibration, robustness, fairness, bias, and efficiency on shared scenarios. **Why it matters:** the antidote to single-number leaderboards; evals as a dashboard, not a score.

---

**How this list grows:** a paper earns a slot when production systems or later research demonstrably stand on it — not on announcement. Suggest additions via the repo's issue templates with the arXiv link and one sentence on what it changed. Start with [References](../references.md) for the annotated core, then work outward from here.
