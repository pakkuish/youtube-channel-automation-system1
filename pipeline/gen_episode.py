"""Generate every scene image of a Panko episode for free, locally:
FLUX.2 [klein] 4B (Apache 2.0) via stable-diffusion.cpp on CPU, with the owner's
cast-sheet crops as reference images for character consistency.
usage: /home/user/tools/imggen/venv/bin/python pipeline/gen_episode.py episodes/EP002-smart-fridge art/EP002/scenes
Skips scenes that already exist; writes a log next to the images."""
import re, sys, os, time, json, pathlib
from PIL import Image
EP, OUT = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
M = "/home/user/tools/imggen/models"; REF = pathlib.Path(__file__).resolve().parent.parent/"art/references"
LOCK = ("Panko, an original young adult cartoon panda character: round pear-shaped body about 3.5 heads tall with a soft cream belly, a mop of curly dark-brown hair on top of his head, a small peach-coloured sticking plaster on his right ear, thick black eyebrows, oval black eye patches, big glossy brown eyes, small black nose, wearing an oversized bamboo-green zip-up hoodie with white drawstrings and a front pocket, and plain green-and-white high-top sneakers")
STYLE = "stylized 3D animated feature-film look, soft rounded shapes, subsurface-scattered fur, warm cinematic lighting, shallow depth of field, vibrant saturated palette, expressive cartoon proportions, clean comic-book framing"
import json as _j, sys as _s, pathlib as _p
SEEDS = {}
for _sf in (_p.Path(_s.argv[2]).parent / "seeds.json", _p.Path(_s.argv[2]) / "seeds.json"):  # art/<EP>/seeds.json, then art/<EP>/scenes/seeds.json
    if _sf.exists(): SEEDS.update(_j.loads(_sf.read_text()))
NEG = "No text, no letters, no speech bubbles, no logos, no watermark, no extra limbs, no realistic animals, no human characters."
pkg = (EP/"package.md").read_text()
sec = pkg.split("## 4. Image Prompts",1)[1].split("## 5.",1)[0]
prompts = [(int(a),b) for a,b in re.findall(r"^(\d+)\. `(.*)`$", sec, re.M)]
if all((OUT/f"scene-{n:02d}.png").exists() for n,_ in prompts): sys.exit(0)   # finished episode: skip without loading the model
from stable_diffusion_cpp import StableDiffusion
def refs(p):
    r = [f for f,k in (("ref-panko.png","[LOCK]"),("ref-ziggy.png","Ziggy"),("ref-shellby.png","Mr. Shellby"),("ref-penny.png","Penny"),("ref-pigeon.png","pigeon")) if k in p]
    return [Image.open(REF/f).convert("RGB") for f in r[:2]], r[:2]   # max 2 refs (each adds a lot of CPU time)
sd = StableDiffusion(diffusion_model_path=f"{M}/flux-2-klein-4b-Q8_0.gguf", llm_path=f"{M}/Qwen3-4B-Q8_0.gguf",
                     vae_path=f"{M}/split_files/vae/flux2-vae.safetensors", n_threads=os.cpu_count(), diffusion_flash_attn=True, verbose=False)
log = OUT/"generation-log.jsonl"
for n, p in prompts:
    out = OUT/f"scene-{n:02d}.png"
    if out.exists(): continue
    imgs, names = refs(p)
    lead = "Use the reference image(s) for the characters' exact designs. " if imgs else ""
    full = f"{lead}{p.replace('[LOCK]', LOCK).replace('[STYLE]', STYLE)}. Vertical 9:16 composition. {NEG}"
    t = time.time()
    img = sd.generate_image(prompt=full, ref_images=imgs or None, width=576, height=1024, cfg_scale=1.0,
                            sample_method="euler", sample_steps=4, seed=SEEDS.get(str(n), 1000+n))[0]
    img.save(out)
    with log.open("a") as f:
        f.write(json.dumps({"scene": n, "file": out.name, "seconds": round(time.time()-t), "seed": SEEDS.get(str(n), 1000+n), "refs": names,
                            "model": "FLUX.2-klein-4B Q8_0 GGUF (Apache-2.0)", "text_encoder": "Qwen3-4B Q8_0 (Apache-2.0)",
                            "prompt": full, "at": time.strftime("%Y-%m-%dT%H:%M:%S")})+"\n")
    print(f"scene {n:02d} done in {time.time()-t:.0f}s", flush=True)
print("ALL DONE", flush=True)
