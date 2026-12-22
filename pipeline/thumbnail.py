"""Brand-consistent, never-repeating thumbnails for Panko videos.

usage:
  python3 pipeline/thumbnail.py --video V001 --image art/EP001/gen/scene-01.png \
      --text "DON'T TOUCH IT" --hot TOUCH --format short|long [--out thumbnails/V001.jpg]

Every thumbnail = cut-out hero (big readable face/expression, white sticker outline, drop shadow)
+ one bold 2-4 word line (Luckiest Guy, thick black stroke, one hot word in the accent colour)
+ a vivid background style + one click-worthy accent element (burst, arrow or glow).
Layout, background style, accent colour and accent element rotate, and a new design is
rejected if it is perceptually too close (dHash) to any earlier thumbnail. History is kept in
thumbnails/registry.json so every upload is distinct while the brand stays the same.
"""
import argparse, json, math, random, subprocess, pathlib, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageChops

ROOT = pathlib.Path(__file__).resolve().parent.parent
REG = ROOT / "thumbnails" / "registry.json"
FONT = ROOT / "brand/fonts/luckiestguy-LuckiestGuy-Regular.ttf"
HF = ["node", "/root/.claude/skills/hyperframes/scripts/plugin-cli.mjs"]
INK = (27, 27, 30)
# brand palette first, then extended pops (all high-saturation, readable at 160 px)
ACCENTS = {"snack-orange": (255, 159, 28), "bamboo-green": (107, 191, 89), "blush-pink": (244, 120, 160),
           "electric-blue": (46, 196, 255), "sunshine": (255, 210, 63), "grape": (142, 92, 255), "cherry": (235, 59, 90)}
LAYOUTS = ["hero-right", "hero-left", "hero-bottom", "face-zoom"]
BGS = ["rays", "split", "tinted-scene", "halftone"]
EXTRAS = ["burst", "arrow", "glow"]


def load_reg():
    return json.loads(REG.read_text()) if REG.exists() else []


def dhash(img, n=16):
    g = img.convert("L").resize((n + 1, n), Image.LANCZOS)
    px = list(g.get_flattened_data()) if hasattr(g, 'get_flattened_data') else list(g.getdata())
    return "".join("1" if px[r * (n + 1) + c] > px[r * (n + 1) + c + 1] else "0" for r in range(n) for c in range(n))


def ham(a, b):
    return sum(x != y for x, y in zip(a, b))


def cutout(src: pathlib.Path) -> Image.Image:
    out = ROOT / "thumbnails" / "cache" / (src.stem + f"-{src.parent.parent.name}-{src.parent.name}-{int(src.stat().st_mtime)}-cut.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    if not out.exists():
        subprocess.run(HF + ["remove-background", str(src.resolve()), "-o", str(out)], check=True,
                       capture_output=True, cwd=ROOT / "edit/EP001-part1")
    return Image.open(out).convert("RGBA")


def sticker(cut: Image.Image, stroke=14) -> Image.Image:
    """White sticker outline + soft shadow around the cut-out (classic high-CTR look)."""
    cut = cut.copy(); cut.putalpha(cut.split()[3].point(lambda v: v if v > 24 else 0))  # drop faint background residue
    a = cut.split()[3].point(lambda v: 255 if v > 90 else 0)
    big = a.filter(ImageFilter.MaxFilter(stroke * 2 + 1))
    pad = stroke * 3
    W, H = cut.size[0] + pad * 2, cut.size[1] + pad * 2
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh.paste((0, 0, 0, 150), (pad + 10, pad + 16), big)
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    wh = Image.new("RGBA", cut.size, (255, 255, 255, 255)); wh.putalpha(big)
    out.alpha_composite(wh, (pad, pad))
    out.alpha_composite(cut, (pad, pad))
    return out


def background(style, W, H, accent, scene: Image.Image, rnd):
    dark = tuple(int(c * 0.35) for c in accent)
    if style == "rays":
        bg = Image.new("RGB", (W, H), dark); d = ImageDraw.Draw(bg)
        cx, cy = rnd.uniform(0.3, 0.7) * W, rnd.uniform(0.35, 0.6) * H
        for i in range(24):
            if i % 2: continue
            a0, a1 = i * 15 + 7, (i + 1) * 15 + 7  # offset so no ray edge forms a flat horizontal seam
            pts = [(cx, cy)] + [(cx + 3000 * math.cos(math.radians(a)), cy + 3000 * math.sin(math.radians(a))) for a in (a0, a1)]
            d.polygon(pts, fill=tuple(int(c * 0.7) for c in accent))
        glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).ellipse((cx - W * .35, cy - W * .35, cx + W * .35, cy + W * .35), fill=200)
        bg = Image.composite(Image.new("RGB", (W, H), accent), bg, glow.filter(ImageFilter.GaussianBlur(W * .12)))
    elif style == "split":
        other = list(ACCENTS.values())[(list(ACCENTS.values()).index(accent) + 3) % len(ACCENTS)]
        bg = Image.new("RGB", (W, H), accent); d = ImageDraw.Draw(bg)
        x = rnd.uniform(0.45, 0.6) * W
        d.polygon([(x - 0.18 * W, 0), (W, 0), (W, H), (x + 0.18 * W, H)], fill=other)
        d.line([(x - 0.18 * W, 0), (x + 0.18 * W, H)], fill=INK, width=18)
    elif style == "tinted-scene":
        s = scene.convert("RGB").resize((W, int(W * scene.height / scene.width))) if W / H > scene.width / scene.height \
            else scene.convert("RGB").resize((int(H * scene.width / scene.height), H))
        s = s.crop(((s.width - W) // 2, (s.height - H) // 2, (s.width - W) // 2 + W, (s.height - H) // 2 + H))
        s = ImageEnhance.Brightness(s.filter(ImageFilter.GaussianBlur(18))).enhance(0.55)
        bg = Image.blend(s, Image.new("RGB", (W, H), accent), 0.35)
    else:  # halftone
        bg = Image.new("RGB", (W, H), accent); d = ImageDraw.Draw(bg)
        step = max(W, H) // 40
        for y in range(0, H + step, step):
            for x in range(0, W + step, step):
                r = step * 0.42 * (0.35 + 0.65 * ((x / W + y / H) / 2))
                d.ellipse((x - r, y - r, x + r, y + r), fill=tuple(int(c * 0.78) for c in accent))
    # vignette for focus
    v = Image.new("L", (W, H), 0); ImageDraw.Draw(v).ellipse((-W * .2, -H * .2, W * 1.2, H * 1.2), fill=255)
    return Image.composite(bg, Image.new("RGB", (W, H), (0, 0, 0)), v.filter(ImageFilter.GaussianBlur(min(W, H) * .18))).convert("RGBA")


def fit(lines, w, h):
    size = 400
    while size > 40:
        f = ImageFont.truetype(str(FONT), size)
        if max(f.getlength(l) for l in lines) <= w and size * 1.05 * len(lines) <= h: return size
        size -= 6
    return size


def draw_text(canvas, text, hot, box, accent, rot):
    """Fit 1-2 lines into box (x, y, w, h); thick ink stroke; hot word in accent colour."""
    x, y, w, h = box
    words = text.upper().split()
    # try every 1-3 line split and keep the one that allows the biggest type (no orphan words)
    import itertools
    best = None
    for n in range(1, min(3, len(words)) + 1):
        for cuts in itertools.combinations(range(1, len(words)), n - 1):
            idx = (0,) + cuts + (len(words),)
            cand = [" ".join(words[idx[i]:idx[i + 1]]) for i in range(n)]
            sz = fit(cand, w, h)
            if best is None or sz > best[0]: best = (sz, cand)
    lines = best[1]
    size = 400
    while size > 40:
        f = ImageFont.truetype(str(FONT), size)
        widths = [f.getlength(l) for l in lines]
        if max(widths) <= w and size * 1.05 * len(lines) <= h: break
        size -= 6
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    stroke = max(6, size // 9)
    ty = y + (h - size * 1.05 * len(lines)) / 2
    for li, line in enumerate(lines):
        lx = x + (w - f.getlength(line)) / 2
        for word in line.split(" "):
            fill = accent if hot and word.strip("!?.,'").upper() == hot.strip("!?.,'").upper() else (255, 255, 255)
            d.text((lx + stroke * 0.6, ty + stroke * 0.9), word, font=f, fill=INK, stroke_width=stroke, stroke_fill=INK)  # drop
            d.text((lx, ty), word, font=f, fill=fill, stroke_width=stroke, stroke_fill=INK)
            lx += f.getlength(word + " ")
        ty += size * 1.05
    layer = layer.rotate(rot, resample=Image.BICUBIC, center=(x + w / 2, y + h / 2))
    canvas.alpha_composite(layer)


def extra(canvas, kind, accent, near, rnd):
    d = ImageDraw.Draw(canvas); cx, cy, r = near
    if kind == "burst":
        pts = []
        for i in range(28):
            rr = r * (1.0 if i % 2 == 0 else 0.62); a = math.radians(i * 360 / 28 + rnd.uniform(-4, 4))
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        d.polygon(pts, fill=(255, 225, 60, 255), outline=INK, width=8)
    elif kind == "arrow":
        L = r * 1.6; Wc, Hc = canvas.size; m = 40
        def ends(deg):
            a = math.radians(deg)
            return a, (cx + r * 1.1 * math.cos(a), cy + r * 1.1 * math.sin(a)), (cx + (r * 1.1 + L) * math.cos(a), cy + (r * 1.1 + L) * math.sin(a))
        fits = [ends(g) for g in (30, 150, 210, 330) if all(m <= q[0] <= Wc - m and m <= q[1] <= Hc - m for q in ends(g)[1:])]
        if not fits:  # no direction keeps the whole arrow on the canvas: use the glow ring instead
            return extra(canvas, "glow", accent, near, rnd)
        a, tip, tail = rnd.choice(fits)  # tip outside the cut-out so it stays visible; whole arrow on canvas
        d.line([tail, tip], fill=INK, width=int(r * .32)); d.line([tail, tip], fill=(235, 59, 90), width=int(r * .2))
        ah = r * .5
        for s in (-1, 1):
            b = a + s * math.radians(28)
            p = (tip[0] + ah * math.cos(b), tip[1] + ah * math.sin(b))
            d.line([tip, p], fill=INK, width=int(r * .32)); d.line([tip, p], fill=(235, 59, 90), width=int(r * .2))
    else:  # glow ring
        g = Image.new("RGBA", canvas.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        gd.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(*accent, 255), width=int(r * .18))
        canvas.alpha_composite(g.filter(ImageFilter.GaussianBlur(r * .08))); canvas.alpha_composite(g)


def build(a):
    reg = load_reg()
    W, H = (1280, 720) if a.format == "long" else (1080, 1920)
    scene = Image.open(a.image).convert("RGBA")
    cut = cutout(pathlib.Path(a.image))
    bbox = cut.split()[3].point(lambda v: 255 if v > 90 else 0).getbbox(); cut = cut.crop(bbox)
    reg = [r for r in reg if r["video"] != a.video or r["format"] != a.format]  # re-runs replace their own entry
    same = [r for r in reg if r["format"] == a.format and r["video"] != a.video]
    prev = same[-1] if same else None
    recent = same[-6:]
    combos = [(l, b, k, e) for l in LAYOUTS for b in BGS for k in ACCENTS for e in EXTRAS]
    rnd = random.Random(a.video)
    rnd.shuffle(combos)
    def fresh(c):  # no field repeats the immediately previous upload; no exact combo in the last 6
        if prev and (c[0] == prev["layout"] or c[1] == prev["bg"] or c[2] == prev["accent"] or c[3] == prev["extra"]): return False
        if len(same) > 1 and sum(c[i] == same[-2][f] for i, f in enumerate(("layout", "bg", "accent"))) >= 2: return False  # not too close to 2 back either
        return all(tuple(r[f] for f in ("layout", "bg", "accent", "extra")) != c for r in recent)
    for attempt, (layout, bgs, acc_name, ex) in enumerate([c for c in combos if fresh(c)]):
        accent = ACCENTS[acc_name]
        canvas = background(bgs, W, H, accent, scene, rnd)
        hero = cut
        if layout == "face-zoom":  # crop to head & shoulders for a huge readable face
            hero = cut.crop((0, 0, cut.width, int(cut.height * 0.62)))
        st = sticker(hero)
        if a.format == "long":
            hh = int(H * (1.18 if layout == "face-zoom" else 1.02)); hw = int(st.width * hh / st.height)
            if hw > W * 0.62: hw = int(W * 0.62); hh = int(st.height * hw / st.width)
            st = st.resize((hw, hh), Image.LANCZOS)
            if layout in ("hero-right", "face-zoom"):
                pos = (W - hw + int(hw * .04), H - hh + int(hh * .06)); tbox = (40, 60, W - hw - 30, H - 120)
            elif layout == "hero-left":
                pos = (-int(hw * .04), H - hh + int(hh * .06)); tbox = (hw - 10, 60, W - hw - 30, H - 120)
            else:
                hw2 = int(W * .55); st = st.resize((hw2, int(st.height * hw2 / st.width))); hw, hh = st.size
                pos = ((W - hw) // 2, H - int(hh * .78)); tbox = (60, 20, W - 120, int(H * .3))
        else:  # vertical cover: text in the safe band (y 288-1248)
            hw = int(W * (1.15 if layout == "face-zoom" else 1.0)); hh = int(st.height * hw / st.width)
            if hh > H * 0.62: hh = int(H * 0.62); hw = int(st.width * hh / st.height)
            st = st.resize((hw, hh), Image.LANCZOS)
            pos = ((W - hw) // 2 + (40 if layout == "hero-right" else -40 if layout == "hero-left" else 0), H - hh + 30)
            tbox = (90, 300, W - 220, min(560, pos[1] - 300 + 60))
        # accent element sits behind the hero, near the face or the prop
        near = (pos[0] + hw * (0.25 if layout == "hero-right" else 0.75), pos[1] + hh * 0.3, min(W, H) * 0.17)
        extra(canvas, ex, accent, near, rnd)
        canvas.alpha_composite(st, (int(pos[0]), int(pos[1])))
        # on accent-filled backgrounds the hot word needs a contrasting colour, or it vanishes
        # pick the accent that contrasts most with every background colour in play (split shows accent and accent+3)
        if bgs in ("halftone", "split", "rays", "tinted-scene"):
            vals = list(ACCENTS.values()); avoid = [accent] + ([vals[(vals.index(accent) + 3) % len(vals)]] if bgs == "split" else [])
            hot_col = max((c for c in vals if c not in avoid), key=lambda c: min(sum((x - y) ** 2 for x, y in zip(c, b)) for b in avoid))
        else:
            hot_col = accent
        draw_text(canvas, a.text, a.hot, tbox, hot_col, rnd.choice([-4, -3, 3, 4]))
        frame = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(frame).rectangle((0, 0, W - 1, H - 1), outline=INK, width=10)
        canvas.alpha_composite(frame)
        img = ImageEnhance.Color(canvas.convert("RGB")).enhance(1.12)
        h = dhash(img)
        close = [r["video"] for r in reg if r.get("format") == a.format and ham(h, r["dhash"]) < 40]
        if close and attempt < 30:
            continue
        out = pathlib.Path(a.out or ROOT / "thumbnails" / f"{a.video}-{a.format}.jpg"); out.parent.mkdir(parents=True, exist_ok=True)
        q = 92
        while True:
            img.save(out, "JPEG", quality=q, optimize=True)
            if out.stat().st_size < 1_900_000 or q < 60: break
            q -= 6
        reg.append({"video": a.video, "format": a.format, "file": str(out.relative_to(ROOT)), "text": a.text, "layout": layout,
                    "bg": bgs, "accent": acc_name, "extra": ex, "dhash": h, "source_image": str(pathlib.Path(a.image))})
        REG.parent.mkdir(exist_ok=True); REG.write_text(json.dumps(reg, indent=2))
        # 160-px preview: what a phone feed shows
        img.resize((160 if a.format == "long" else 90, 90 if a.format == "long" else 160)).save(out.with_suffix(".preview.png"))
        print(f"{out}  layout={layout} bg={bgs} accent={acc_name} extra={ex}")
        return
    sys.exit("no fresh design found")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--video", required=True); p.add_argument("--image", required=True)
    p.add_argument("--text", required=True); p.add_argument("--hot", default="")
    p.add_argument("--format", choices=["short", "long"], default="short"); p.add_argument("--out")
    build(p.parse_args())
