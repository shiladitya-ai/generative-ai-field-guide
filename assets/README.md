# Assets — diagrams and animations

Simple visuals used across the field guide. SVG diagrams are hand-authored
text (easy to review in a pull request); GIFs are generated animations.

| File | Shows | Used in |
|---|---|---|
| `llm-next-token.svg` | How an [LLM](../GLOSSARY.md#llm-large-language-model) predicts the next token | docs/llms |
| `llm-token-loop.gif` | Animated token-by-token generation | docs/llms/how-llms-work |
| `slm-on-laptop.svg` | Why a small model on your laptop wins | docs/slms |
| `gpu-chip-journey.svg` / `.gif` | Sand to rack: how a [GPU](../GLOSSARY.md#gpu-graphics-processing-unit) chip is made | docs/gpus/how-a-gpu-chip-is-made |
| `gpu-die-components.svg` | Inside a GPU die: [SM](../GLOSSARY.md#streaming-multiprocessor-sm) tiles, L2, [HBM](../GLOSSARY.md#hbm-high-bandwidth-memory) stacks | docs/gpus/inside-a-gpu |
| `rack-anatomy.svg` | AI rack anatomy: trays, switches, power, cooling | docs/gpus/racks-and-switches |
| `cuda-flow.svg` / `cuda-kernel.gif` | CUDA host-to-kernel flow; thread blocks lighting up | docs/gpus/cuda-how-it-works |
| `transformer-components.svg` / `attention-flow.gif` | Inside a transformer; attention looking back | docs/llms/inside-a-transformer |
| `training-journey.svg` / `kv-cache.svg` | LLM training stages; prefill/decode/KV cache | docs/llms |
| `quantization-bits.svg` / `quantization.gif` | Bits per weight; model shrinking to fit [VRAM](../GLOSSARY.md#vram-video-ram) | docs/slms/quantization-deep-dive |
| `slm-serving-stack.svg` / `distillation.svg` | Local serving stack; teacher to student | docs/slms |
| `vector-index.svg` / `hybrid-search.svg` / `hybrid-search.gif` | Vector index; hybrid search + reranking | docs/rags |
| `rag-production.svg` | Production [RAG](../GLOSSARY.md#rag-retrieval-augmented-generation) pipeline | docs/rags/rag-in-production |
| `agent-loop.svg` / `agent-loop.gif` | Agent loop goal-plan-act-observe-verify | docs/agents/agent-loop-and-tools |
| `mcp-stack.svg` / `agent-memory.svg` | [MCP](../GLOSSARY.md#mcp-model-context-protocol) host-client-server; four memory kinds | docs/agents |
| `multi-agent.svg` / `software-factory.svg` / `agent-safety.svg` | Multi-agent, factory stations, safety layers | docs/agents |
| `lora-adapter.svg` / `dataset-recipe.svg` | [LoRA](../GLOSSARY.md#lora-low-rank-adaptation)/QLoRA adapter; dataset recipe | docs/slms/finetuning |
| `training-loop.svg` / `training-loss.gif` / `export-pipeline.svg` | Training run; loss curve; merge/export | docs/slms/finetuning |
| `lora-matrices.svg` / `qlora-memory.svg` / `lora-training.gif` | LoRA matrix shapes; memory anatomy bars; adapter learning animation | docs/slms/finetuning/lora-and-qlora |
| `dataset-funnel.svg` / `dataset-funnel.gif` | Dataset funnel with locked held-out eval | docs/slms/finetuning/dataset-design |
| `sft-dpo-rlvr.svg` / `finetuning-stack-layers.svg` | Three teaching paths; stack layers | docs/slms/finetuning |
| `training-loop-circle.svg` / `merge-export-flow.svg` | Circular training loop; merge/quantize/serve flow | docs/slms/finetuning |
| `gpu-vram-desk.svg` | VRAM as desk size | docs/gpus |
| `rag-open-book.svg` | RAG as an open-book exam | docs/rags |
| `rag-pipeline.gif` | Animated RAG pipeline | docs/rags/how-rag-works |

Style: dark background, large labels, full-form acronyms, one idea per
image. Keep new visuals in this style.

| `multimodal-hub.svg`, `vision-patches.svg`, `audio-tokens.svg`, `diffusion-steps.svg`, `video-frames.svg` | Multimodal folder diagrams |
| `evals-hub.svg`, `golden-set.svg`, `judge-calibration.svg`, `red-team.svg`, `trace-waterfall.svg` | Evals folder diagrams |
| `guide-*.svg` (10) | Illustrated diagram for each numbered concept guide |
| `diffusion.gif` | Noise becoming an image, step by step |
| `eval-gate.gif` | Eval score rising to clear the release gate |
