"""Split each scene into a 2.5D pair for cinematic parallax (free, CPU only):
  fg-NN.png  1080x1920 RGBA cut-out of the character(s)
  bg-NN.jpg  1080x1920 background plate with the character painted out
usage: python3 pipeline/layers.py art/EP012/scenes edit/EP012/assets/img [scene numbers...]
The cut-out uses HyperFrames' local background remover; the hole is filled with OpenCV inpainting
and softened, and the edit keeps the background slightly defocused, so the fill never reads as a copy.
"""
import sys, pathlib, subprocess
import numpy as np, cv2
from PIL import Image, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent
HF = ["node", "/root/.claude/skills/hyperframes/scripts/plugin-cli.mjs"]
W, H = 1080, 1920


def split(png: pathlib.Path, dst: pathlib.Path):
    n = png.stem.split("-")[1]
    fg_out, bg_out = dst / f"fg-{n}.png", dst / f"bg-{n}.jpg"
    if fg_out.exists() and bg_out.exists() and fg_out.stat().st_mtime > png.stat().st_mtime:
        return
    cut = dst / f".cut-{n}.png"
    subprocess.run(HF + ["remove-background", str(png.resolve()), "-o", str(cut.resolve())], check=True,
                   capture_output=True, cwd=ROOT / "edit/EP001-part1")
    src = Image.open(png).convert("RGB").resize((W, H), Image.LANCZOS)
    fg = Image.open(cut).convert("RGBA").resize((W, H), Image.LANCZOS)
    # clean alpha: drop specks, slightly feather the edge
    a = np.array(fg.split()[3])
    a[a < 30] = 0
    n_lab, lab, stats, _ = cv2.connectedComponentsWithStats((a > 0).astype(np.uint8), 8)
    keep = np.zeros_like(a, bool)
    for i in range(1, n_lab):
        if stats[i, cv2.CC_STAT_AREA] > 4000: keep |= lab == i
    a = np.where(keep, a, 0).astype(np.uint8)
    # make the inside of the character fully opaque (white shirts, open mouths, semi-transparent patches):
    # fill enclosed holes in the silhouette, erode it a little, and set alpha to 255 there; edges stay soft
    sil = (a > 30).astype(np.uint8)
    low = 1 - sil
    n_h, lab_h, st_h, _ = cv2.connectedComponentsWithStats(low, 4)
    for k in range(1, n_h):
        x, y, w, h, area = st_h[k]
        if x > 0 and y > 0 and x + w < W and y + h < H and area < 60000:
            sil[lab_h == k] = 1
    core = cv2.erode(sil, np.ones((9, 9), np.uint8))
    a = np.where(core > 0, 255, np.where(sil > 0, np.maximum(a, 1), 0)).astype(np.uint8)
    a = cv2.GaussianBlur(a, (3, 3), 0)
    fg = Image.merge("RGBA", (*src.split(), Image.fromarray(a)))
    fg.save(fg_out)
    # background plate: paint the character out at half resolution, then soften the patch
    m = cv2.dilate((a > 20).astype(np.uint8) * 255, np.ones((41, 41), np.uint8))
    small = cv2.resize(np.array(src)[:, :, ::-1], (W // 2, H // 2), interpolation=cv2.INTER_AREA)
    ms = cv2.resize(m, (W // 2, H // 2), interpolation=cv2.INTER_NEAREST)
    fill = cv2.inpaint(small, ms, 12, cv2.INPAINT_TELEA)
    fill = cv2.resize(fill, (W, H), interpolation=cv2.INTER_CUBIC)
    fill = cv2.GaussianBlur(fill, (0, 0), 9)
    mf = cv2.GaussianBlur(m, (0, 0), 12).astype(np.float32)[..., None] / 255.0
    bg = (np.array(src)[:, :, ::-1] * (1 - mf) + fill * mf).astype(np.uint8)
    cv2.imwrite(str(bg_out), bg, [cv2.IMWRITE_JPEG_QUALITY, 92])
    cut.unlink(missing_ok=True)
    print("layered", png.name)


if __name__ == "__main__":
    src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); dst.mkdir(parents=True, exist_ok=True)
    only = set(sys.argv[3:])
    for p in sorted(src.glob("scene-*.png")):
        if only and p.stem.split("-")[1] not in only: continue
        split(p, dst)
