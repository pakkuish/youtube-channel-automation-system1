"""Cinematic helpers shared by every edit/<EP>/build.py (import after defining scene/cam).
cam25(): 2.5D parallax camera on a scene split by pipeline/layers.py (fg-NN.png over bg-NN.jpg).
grade(): one full-frame overlay composition with vignette, 12 fps film grain and warm light leaks.
Grain tiles (grain-0..3.png) are made once per edit by make_grain(); all motion is deterministic."""
import numpy as np
from PIL import Image

def make_grain(img_dir):
    rng = np.random.default_rng(7)
    for i in range(4):
        p = img_dir / f"grain-{i}.png"
        if not p.exists():
            Image.fromarray(rng.normal(128, 40, (256, 256)).clip(0, 255).astype(np.uint8), "L").convert("RGB").save(p)

def cam25(scene, cid, start, dur, n, z0, z1, origin, dx=18, extra_body="", extra_css="", extra_js="", shake=None, ease="sine.inOut"):
    """fg moves the full z0->z1 push plus dx px of drift; bg moves a third as much the other way, defocused."""
    bz0, bz1 = 1.04 + (z0 - 1) / 3, 1.04 + (z1 - 1) / 3
    body = (f'    <div id="{cid}-cam" class="cam">\n'
            f'      <img id="{cid}-bg" class="bg" style="filter:blur(3px) brightness(0.94)" src="assets/img/bg-{n:02d}.jpg" alt="">\n'
            f'      <img id="{cid}-fg" class="bg" src="assets/img/fg-{n:02d}.png" alt="">\n    </div>\n' + extra_body)
    js = (f'    tl.fromTo("#{cid}-bg",{{scale:{bz0:.3f},x:{dx/2},transformOrigin:"{origin}"}},{{scale:{bz1:.3f},x:{-dx/2},duration:{dur},ease:"{ease}"}},0);\n'
          f'    tl.fromTo("#{cid}-fg",{{scale:{z0},x:{-dx/2},transformOrigin:"{origin}"}},{{scale:{z1},x:{dx/2},duration:{dur},ease:"{ease}"}},0);')
    if shake is not None:
        js += f'\n    tl.fromTo("#{cid}-cam",{{x:0,y:0}},{{x:0,y:0,keyframes:[{{x:-14,y:7,duration:0.035}},{{x:12,y:-5,duration:0.035}},{{x:-7,y:3,duration:0.035}},{{x:0,y:0,duration:0.035}}]}},{shake});'
    return scene(cid, start, dur, body, ".cam{position:absolute;inset:0;} " + extra_css, js + ("\n" + extra_js if extra_js else ""))

def grade(scene, dur, leaks=(), W=1080, H=1920):
    """Vignette + grain + light leaks at the given times (seconds). Returns the host div."""
    frames = int(dur * 12)
    sets = "\n".join(f'    tl.set("#gr",{{backgroundImage:"url(assets/img/grain-{i % 4}.png)",backgroundPosition:"{(i*97)%256}px {(i*53)%256}px"}},{i/12:.3f});' for i in range(frames))
    lk = "\n".join(f'    tl.fromTo("#lk",{{opacity:0,x:{-200 + 140*k}}},{{opacity:0.55,x:{-60 + 140*k},duration:0.14,ease:"power2.out"}},{t});\n'
                   f'    tl.to("#lk",{{opacity:0,x:{80 + 140*k},duration:0.32,ease:"power2.in"}},{t+0.14:.2f});' for k, t in enumerate(leaks))
    body = ('    <div id="vg" style="position:absolute;inset:0;background:radial-gradient(ellipse 75% 62% at 50% 46%, rgba(0,0,0,0) 55%, rgba(10,6,4,0.5) 100%);"></div>\n'
            '    <div id="gr" style="position:absolute;inset:0;opacity:0.07;mix-blend-mode:overlay;background-repeat:repeat;"></div>\n'
            '    <div id="lk" style="position:absolute;inset:-200px;opacity:0;mix-blend-mode:screen;background:radial-gradient(circle at 30% 40%, rgba(255,170,70,0.9), rgba(255,90,40,0.35) 35%, rgba(0,0,0,0) 62%);"></div>\n')
    scene("grade", 0, dur, body, "#root{background:transparent !important;pointer-events:none;}", sets + "\n" + lk)
    return f'      <div id="grade" data-composition-id="grade" data-composition-src="compositions/grade.html" data-start="0" data-duration="{dur}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>'
