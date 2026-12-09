"""Free local image generation: FLUX.2 [klein] 4B (Apache 2.0) via stable-diffusion.cpp on CPU.
usage: gen.py OUT.png "prompt" [--ref a.png --ref b.png] [--w 576 --h 1024 --steps 4 --seed 1]"""
import argparse, time, os
from PIL import Image
from stable_diffusion_cpp import StableDiffusion
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models")
ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("prompt")
ap.add_argument("--ref", action="append", default=[]); ap.add_argument("--w", type=int, default=576); ap.add_argument("--h", type=int, default=1024)
ap.add_argument("--steps", type=int, default=4); ap.add_argument("--seed", type=int, default=1)
a = ap.parse_args()
t = time.time()
sd = StableDiffusion(diffusion_model_path=f"{M}/flux-2-klein-4b-Q8_0.gguf", llm_path=f"{M}/Qwen3-4B-Q8_0.gguf",
                     vae_path=f"{M}/split_files/vae/flux2-vae.safetensors", n_threads=os.cpu_count(), diffusion_flash_attn=True, verbose=False)
print(f"loaded in {time.time()-t:.0f}s", flush=True); t = time.time()
refs = [Image.open(r).convert("RGB") for r in a.ref]
img = sd.generate_image(prompt=a.prompt, ref_images=refs or None, width=a.w, height=a.h, cfg_scale=1.0,
                        sample_method="euler", sample_steps=a.steps, seed=a.seed)[0]
img.save(a.out); print(f"generated {a.out} in {time.time()-t:.0f}s", flush=True)
