"""Upscale an episode's scene PNGs (576x1024) to 1080x1920 JPGs for the edit.
usage: python3 pipeline/prep_imgs.py art/EP003/scenes edit/EP003/assets/img"""
import sys, pathlib
from PIL import Image, ImageFilter
src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); dst.mkdir(parents=True, exist_ok=True)
for p in sorted(src.glob("scene-*.png")):
    o = dst/(p.stem+".jpg")
    if o.exists() and o.stat().st_mtime > p.stat().st_mtime: continue
    Image.open(p).convert("RGB").resize((1080,1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2)).save(o, quality=92)
    print("prepped", o.name)
