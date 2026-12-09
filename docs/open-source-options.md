# Open-Source Options for Images and Video (checked 2026-12-08)

> **IN USE since 2026-12-09 (owner: "find the open source which generates images for free"):** **FLUX.2 [klein] 4B** (Apache 2.0, Black Forest Labs), quantised Q8_0 GGUF, with Qwen3-4B as text encoder (Apache 2.0) and the FLUX.2 VAE (Apache 2.0), run with **stable-diffusion.cpp** on the session's CPU. Cost: **$0**. It takes reference images (the cast-sheet crops) for character consistency.
> - Setup: `/home/user/tools/imggen` (venv + models, ~9 GB; re-downloadable from Hugging Face: `leejet/FLUX.2-klein-4B-GGUF`, `unsloth/Qwen3-4B-GGUF`, `Comfy-Org/flux2-klein-4B` vae).
> - Run a whole episode: `pipeline/gen_episode.py <episode dir> <output dir>` (log of prompt, seed, model and licence per image → ledger).
> - **Speed:** ~15 min per 576×1024 image on 4 CPU cores (a 14-scene Short ≈ 3.5 h, unattended). With any NVIDIA GPU, the same model runs in seconds per image.
> - Test result (EP002 scene 10): on-model (curly hair, ear plaster, hoodie, deadpan); minor fake lettering on props, which is removed or covered in the edit.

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
