"""Animate one still scene into a short video clip with Wan2.2 TI2V-5B (Apache-2.0), CPU, via stable-diffusion.cpp.
usage: gen_clip.py <scene.png> <out.mp4> "<motion prompt>" [--frames 25] [--w 352] [--h 640] [--steps 12] [--cfg 1.0] [--seed 1]
The still (from FLUX) is the first frame, so characters stay on-model; Wan2.2 adds the motion."""
import argparse, json, pathlib, subprocess, tempfile, time
from PIL import Image
from stable_diffusion_cpp import StableDiffusion

M = pathlib.Path("/home/user/tools/imggen/models/wan")
NEG = ("static, frozen, still image, blurry, distorted face, extra limbs, deformed paws, morphing, flicker, "
       "text, watermark, logo, subtitles, humans, people")
STYLE = "stylized 3D animated feature-film cartoon, smooth natural character animation, stable camera"

p = argparse.ArgumentParser()
p.add_argument("image"); p.add_argument("out"); p.add_argument("prompt")
p.add_argument("--frames", type=int, default=25); p.add_argument("--w", type=int, default=352); p.add_argument("--h", type=int, default=640)
p.add_argument("--steps", type=int, default=12); p.add_argument("--cfg", type=float, default=1.0); p.add_argument("--seed", type=int, default=1)
p.add_argument("--fps", type=int, default=24)
a = p.parse_args()

t0 = time.time()
sd = StableDiffusion(diffusion_model_path=str(M / "Wan2.2-TI2V-5B-Q4_K_M.gguf"), t5xxl_path=str(M / "umt5-xxl-encoder-Q4_K_M.gguf"),
                     vae_path=str(M / "wan2.2_vae.safetensors"), n_threads=4, diffusion_flash_attn=True, enable_mmap=True, vae_conv_direct=True, verbose=False)
init = Image.open(a.image).convert("RGB").resize((a.w, a.h), Image.LANCZOS)
frames = sd.generate_video(prompt=f"{a.prompt}. {STYLE}", negative_prompt=NEG, init_image=init, width=a.w, height=a.h,
                           video_frames=a.frames, sample_steps=a.steps, cfg_scale=a.cfg, flow_shift=5.0, seed=a.seed, vae_tiling=True, vae_tile_size="12x12", vae_tile_overlap=0.25)
with tempfile.TemporaryDirectory() as d:
    for i, f in enumerate(frames):
        f.save(f"{d}/{i:04d}.png")
    pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(a.fps), "-i", f"{d}/%04d.png", "-c:v", "libx264", "-crf", "16",
                    "-pix_fmt", "yuv420p", a.out], check=True)
secs = round(time.time() - t0)
log = pathlib.Path(a.out).parent / "clip-log.jsonl"
with open(log, "a") as fh:
    fh.write(json.dumps({"out": a.out, "image": a.image, "prompt": a.prompt, "model": "Wan2.2-TI2V-5B-Q4_K_M (Apache-2.0)",
                         "frames": a.frames, "size": [a.w, a.h], "steps": a.steps, "cfg": a.cfg, "seed": a.seed, "secs": secs}) + "\n")
print(f"done {a.out} {len(frames)} frames in {secs}s")
