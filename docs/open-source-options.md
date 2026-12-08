# Open-Source Options for Images and Video (checked 2026-12-08)

Sources were mostly third-party roundups, so **verify each licence on the official model card before commercial use**. Only permissive licences (Apache 2.0 / MIT) are on the shortlist, because the channel is monetised.

## Shortlist
| Need | Model | Licence | GPU (VRAM) | Fit for Panko |
|---|---|---|---|---|
| Model sheet + scene images | **Qwen-Image-Edit 2511** | Apache 2.0 | ~24 GB+ (less with quantised builds) | Takes several reference images per call, with improved character consistency and LoRA support. The best open match for our "send the model sheet with every scene" method |
| Base text-to-image | Qwen-Image-2512 | Apache 2.0 | ~24 GB+ | Top open-weight model on public arenas; strong text rendering (useful for comic lettering tests) |
| Fast drafts / thumbnails | FLUX.2 [klein] 4B | Apache 2.0 | ~13 GB | Sub-second on consumer GPUs; good for many cheap drafts |
| Fast drafts (alt) | Z-Image-Turbo | Apache 2.0 | ~16 GB | Fast, but editing is "planned" only, so it can't do reference work yet |
| Image-to-video | **Wan 2.2 (TI2V 5B)** | Apache 2.0 | ~24 GB at 720p | Animates approved keyframes for the AI-VIDEO shots |
| Image-to-video (high quality) | Wan 2.2 14B I2V | Apache 2.0 | ~80 GB (cloud GPU) | Better motion; rent a large GPU just for batches |

**Not shortlisted:**
- **FLUX.2 [dev]:** licence restrictions on commercial self-hosting.
- **LTX-2.x:** community licence, which is free below $10M revenue but not Apache; re-check if we ever use it.
- **HunyuanImage 3.0:** 80B and has licence conditions.

## The consistency method with open models
1. Generate the model sheet with Qwen-Image-Edit, then curate it and get owner approval.
2. **Train a small Panko LoRA** (about 20–40 approved images, ~1 hour on a rented GPU). The LoRA "teaches" the model Panko's exact design: ear notch, teardrop patches, three-hair tuft, hoodie. It's the strongest consistency tool available, and it isn't possible with the OpenAI API.
3. Every scene = LoRA + 1–3 reference images + the CHARACTER LOCK text, run in **ComfyUI** as a saved workflow, so the pipeline can call it automatically.

## Where to run it (no GPU on the cloud session)
| Option | Cost | Notes |
|---|---|---|
| Your own PC with an NVIDIA GPU (≥ 16–24 GB, e.g. RTX 4090/5090) | Electricity only | Best long-term. ComfyUI installed locally; this session can use it if the folder is shared through Claude's Remote Control |
| Rented cloud GPU by the hour (RunPod, Vast.ai and similar) | ~$0.40–0.80/h (24 GB), ~$2–3/h (80 GB), approx. | Start it, render a batch, shut it down. A 40-image episode batch takes well under an hour |
| Hosted open models, pay per image (fal.ai, Replicate and similar) | Cents per image | No setup and same models, but it's an API service again (not self-hosted) |

## Open source vs. the OpenAI image API
| | Open source (Qwen-Image-Edit + LoRA, Wan 2.2) | OpenAI image API |
|---|---|---|
| Character consistency | **Best possible with a trained LoRA** | Good (reference images only) |
| Cost per episode | ~$0–2 (own GPU) / ~$1–3 (rented) | ~$2–8 (est.) |
| Setup effort | High: GPU, ComfyUI, LoRA training | Low: an API key |
| Prompt adherence and polish | Very good, more tuning needed | Excellent out of the box |
| Content rules | Ours (still follow compliance.md) | OpenAI's usage policies |
| Video | Wan 2.2 included | Not included (separate tool needed) |
