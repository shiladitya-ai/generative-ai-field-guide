# Assets — diagrams and animations

Simple visuals used across the field guide. SVG diagrams are hand-authored
text (easy to review in a pull request); GIFs are generated animations.

| File | Shows | Used in |
|---|---|---|
| `llm-next-token.svg` | How an LLM predicts the next token | docs/llms |
| `llm-token-loop.gif` | Animated token-by-token generation | docs/llms/how-llms-work |
| `slm-on-laptop.svg` | Why a small model on your laptop wins | docs/slms |
| `gpu-chip-journey.svg` / `.gif` | Sand to rack: how a GPU chip is made | docs/gpus/how-a-gpu-chip-is-made |
| `gpu-die-components.svg` | Inside a GPU die: SM tiles, L2, HBM stacks | docs/gpus/inside-a-gpu |
| `rack-anatomy.svg` | AI rack anatomy: trays, switches, power, cooling | docs/gpus/racks-and-switches |
| `cuda-flow.svg` / `cuda-kernel.gif` | CUDA host-to-kernel flow; thread blocks lighting up | docs/gpus/cuda-how-it-works |
| `gpu-vram-desk.svg` | VRAM as desk size | docs/gpus |
| `rag-open-book.svg` | RAG as an open-book exam | docs/rags |
| `rag-pipeline.gif` | Animated RAG pipeline | docs/rags/how-rag-works |

Style: dark background, large labels, full-form acronyms, one idea per
image. Keep new visuals in this style.
