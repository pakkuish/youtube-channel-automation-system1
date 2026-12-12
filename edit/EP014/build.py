# Generates index.html + compositions/*.html for EP014 (scenes 1-8, 0-32.4 s).
import json, pathlib, re, subprocess
R = pathlib.Path(__file__).parent
W, H, DUR = 1080, 1920, 32.4
INK, ORANGE = "#1B1B1E", "#FF9F1C"

def scene(cid, start, dur, body, css, js):
    (R/"compositions"/f"{cid}.html").write_text(f"""<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:hidden; background:{INK}; }}
    #root > .clip {{ z-index:5; }}
    .bg {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; object-fit:cover; }}
    .sfx {{ position:absolute; font-family:'Archivo Black'; color:{ORANGE}; -webkit-text-stroke:6px {INK}; paint-order:stroke fill;
           text-shadow:0 8px 0 {INK}; letter-spacing:0.02em; white-space:nowrap; }}
    {css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}" data-layout-allow-overflow>
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
""")
    return f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{start}" data-duration="{round(dur,3)}" data-track-index="0" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>'

import sys; sys.path.insert(0, str(R.parent.parent/'pipeline'))
from cinema import cam25, grade, make_grain
make_grain(R/'assets/img')
hosts = []
CUTS = [0,3.6,7.6,11.6,15.6,20.0,24.2,28.4,32.4]
def cam(cid, start, dur, img, z0, z1, origin, extra_body="", extra_css="", extra_js="", shake=None, ease="sine.inOut"):
    js = f'    tl.fromTo("#{cid}-cam",{{scale:{z0},transformOrigin:"{origin}"}},{{scale:{z1},duration:{dur},ease:"{ease}"}},0);'
    if shake is not None:
        js += f'\n    tl.fromTo("#{cid}-cam",{{x:0,y:0}},{{x:0,y:0,keyframes:[{{x:-14,y:7,duration:0.035}},{{x:12,y:-5,duration:0.035}},{{x:-7,y:3,duration:0.035}},{{x:0,y:0,duration:0.035}}]}},{shake});'
    return scene(cid, start, dur, f'    <div id="{cid}-cam" class="cam"><img id="{cid}-img" class="bg" src="assets/img/{img}" alt=""></div>\n' + extra_body,
                 ".cam{position:absolute;inset:0;} " + extra_css, js + ("\n" + extra_js if extra_js else ""))
def word(cid, wid, text, t, d, left, top, size, rot=-6, color=None):
    c = f"color:{color};" if color else ""
    return (f'    <div id="{cid}-{wid}" class="clip" data-start="{t}" data-duration="{d}" style="position:absolute;left:{left}px;top:{top}px"><div id="{cid}-{wid}-in" class="sfx" style="font-size:{size}px;{c}">{text}</div></div>\n',
            f'    tl.fromTo("#{cid}-{wid}-in",{{scale:2.2,opacity:0,rotation:{rot-6}}},{{scale:1,opacity:1,rotation:{rot},duration:0.16,ease:"back.out(2.4)"}},{t});\n    tl.to("#{cid}-{wid}-in",{{opacity:0,duration:0.12}},{round(t+d-0.12,2)});')
TCSS=".badge{font-family:'Archivo Black';font-size:62px;color:#fff;background:#D7263D;border:8px solid #1B1B1E;border-radius:24px;padding:10px 34px;white-space:nowrap;}"
def badge(cid,text,t,d):
    return (f'    <div id="{cid}-bd" class="clip" data-start="{t}" data-duration="{d}" style="position:absolute;left:0;width:100%;top:270px;display:flex;justify-content:center"><div id="{cid}-bd-in" class="badge">{text}</div></div>\n',
            f'    tl.fromTo("#{cid}-bd-in",{{scale:2.2,opacity:0,rotation:-6}},{{scale:1,opacity:1,rotation:-3,duration:0.22,ease:"back.out(2.2)"}},{t});\n    tl.to("#{cid}-bd-in",{{opacity:0,duration:0.15}},{round(t+d-0.15,2)});')
GLOW=".glow{position:absolute;inset:0;background:radial-gradient(circle at 50% 78%, rgba(255,214,90,0.6), rgba(255,170,40,0) 40%);mix-blend-mode:screen;opacity:0;}"
# s1 hook: the empty fridge
b,j=badge("s1","CHEESE: GONE",0.6,2.9); b=b.replace("top:270px","top:1520px")
hosts.append(cam25(scene,"s1",0,3.6,1,1.12,1.0,"50% 35%",18,b,TCSS,j,ease="power2.out"))
# s2 detective Panko
b,j=badge("s2","SUSPECTS: 3",0.8,3.0); b=b.replace("top:270px","top:1500px")
hosts.append(cam25(scene,"s2",3.6,4.0,2,1.0,1.12,"40% 30%",-20,b,TCSS,j))
# s3 Ziggy, too innocent
b,j=word("s3","cr","*crumbs*",0.5,3.0,600,1500,80,rot=6,color="#FFD23F")
hosts.append(cam25(scene,"s3",7.6,4.0,3,1.0,1.12,"50% 35%",20,b,"",j))
# s4 Penny hiding something
b,j=word("s4","ns","NOTHING!",0.4,3.2,400,1500,96,rot=6,color="#D7263D")
hosts.append(cam25(scene,"s4",11.6,4.0,4,1.0,1.12,"45% 35%",-18,b,"",j,shake=0.4))
# s5 Mr. Shellby and the grater (flat: the grater doesn't survive the cut-out)
b,j=word("s5","sc","*scrape*",0.6,3.4,120,1520,84,rot=-6,color="#F7F7F2")
hosts.append(cam("s5",15.6,4.4,"scene-05.jpg",1.0,1.12,"45% 35%",b,"",j))
# s6 furious Panko
b,j=word("s6","gl","GUILTY!",0.3,3.4,560,1500,100,rot=6,color="#D7263D")
hosts.append(cam25(scene,"s6",20.0,4.2,6,1.12,1.0,"45% 35%",-16,b,"",j,shake=0.2,ease="power2.out"))
# s7 the surprise toastie (flat: toastie and plate move together)
b,j=badge("s7","SURPRISE!",0.15,3.6)
hosts.append(cam("s7",24.2,4.2,"scene-07.jpg",1.12,1.0,"50% 55%",b,TCSS,j,ease="power2.out"))
# s8 best crime ever
b,j=word("s8","aw","*aww*",0.9,3.0,90,1500,96,rot=-6,color="#2EC4B6")
hosts.append(cam25(scene,"s8",28.4,4.0,8,1.0,1.12,"45% 40%",16,b,"",j))

hosts.append(grade(scene, DUR, leaks=(3.6, 24.2, 28.4)))
# speech bubbles = the caption track (rounded white, 4px black stroke, tail to the speaker)
L = {x["n"]: x for x in json.load(open(R/"../../voices/EP014/lines.json"))}
T = {x["n"]: x for x in json.load(open(R/"../../voices/EP014/timing.json"))}
#   n : (left, width, bottom_y, tail_base_x, tip_x, tip_y, font)
B = {1:(110,860,1290,570,570,700,54), 2:(110,860,1290,540,540,680,54), 3:(110,860,1290,570,570,640,56), 4:(110,860,1290,480,480,670,52),
     5:(110,860,1290,510,510,840,54), 6:(110,860,1290,540,540,840,54), 7:(110,860,1820,300,40,1560,56), 8:(110,860,1290,480,480,870,58)}
grp, gjs = [], []
for n,(lx,bw,by,bx,tx,ty,fs) in B.items():
    a = round(T[n]["placed"]-0.08,2); b = round(T[n]["placed"]+T[n]["dur"]+0.25,2)
    b = min(b, min(c for c in CUTS if c > T[n]['placed']+0.05))
    if n+1 in T: b = min(b, round(T[n+1]['placed']-0.1,2))
    d = round(b-a,2); text = re.sub(r"\s*\[[^\]]*\]\s*"," ",L[n]["text"]).strip().strip('"').replace('" "',' ').replace('"','')
    g = f"b{n}"
    poly = f"M{bx-34},{by-60} L{tx},{ty} L{bx+34},{by-60}"
    grp.append(f"""    <div id="{g}" class="clip grp" data-start="{a}" data-duration="{d}">
      <div id="{g}-in" class="pop" style="transform-origin:{bx}px {by}px">
        <svg class="tail" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><path d="{poly}" fill="#fff" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/></svg>
        <div class="bub" style="left:{lx}px;width:{bw}px;bottom:{H-by}px;font-size:{fs}px">{text}</div>
      </div>
    </div>""")
    gjs.append(f'    tl.fromTo("#{g}-in",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.16,ease:"back.out(2.4)"}},{a});')
    gjs.append(f'    tl.to("#{g}-in",{{opacity:0,duration:0.1,ease:"power2.in"}},{round(a+d-0.1,2)});')
(R/"compositions"/"bubbles.html").write_text(f"""<template>
  <style>
    #root {{ position:absolute; inset:0; pointer-events:none; }}
    .grp, .pop {{ position:absolute; inset:0; }}
    .bub {{ position:absolute; background:#fff; border:5px solid {INK}; border-radius:44px; padding:22px 30px; color:{INK};
           font-family:'Nunito'; font-weight:900; line-height:1.12; text-align:center; box-shadow:0 10px 0 rgba(27,27,30,0.25); }}
    .tail {{ position:absolute; left:0; top:0; }}
  </style>
  <div id="root" data-composition-id="bubbles" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
{chr(10).join(grp)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join(gjs)}
    window.__timelines["bubbles"] = tl;
  </script>
</template>
""")
hosts.append(f'      <div id="bubbles" data-composition-id="bubbles" data-composition-src="compositions/bubbles.html" data-start="0" data-duration="{DUR}" data-track-index="3" data-track-kind="captions" data-width="{W}" data-height="{H}"></div>')

sfx = [("cc0-violin-sad",0.4,0.3),("cc0-piano-sting",3.7,0.3),("cc0-paper-flip",11.7,0.35),("wood-sanding",16.2,0.25),
       ("cc0-vinyl-scratch",20.05,0.35),("reaction-drum-roll",22.6,0.25),("cc0-tada",24.25,0.35),("cc0-group-ooh",29.3,0.3)]
LANE2=set((f,t) for i,(f,t,v) in enumerate(sfx) if i%2)
win=[]
for n in range(1,9):
    a=T[n]["placed"]-0.12; b=T[n]["placed"]+T[n]["dur"]+0.1
    if win and a-win[-1][1]<0.6: win[-1][1]=b
    else: win.append([a,b])
pts=[{"t":0,"v":1}]
for a,b in win:
    pts+= [{"t":round(a-0.15,2),"v":1},{"t":round(a,2),"v":0.4},{"t":round(b,2),"v":0.4},{"t":round(b+0.3,2),"v":1}]
pts.sort(key=lambda p:p["t"])
auto=json.dumps({"version":1,"lanes":[{"target":"volume","points":pts}]}).replace('"','&quot;')
aud = [f'      <audio id="vo" class="clip" src="assets/audio/vo.wav" data-start="0" data-duration="{DUR}" data-track-index="10" data-volume="1"></audio>',
       f'      <audio id="music" class="clip" src="assets/audio/music.mp3" data-start="0" data-duration="{DUR}" data-track-index="11" data-volume="0.3" data-fade-out="1.2" data-automation="{auto}"></audio>']
for i,(f,t,v) in enumerate(sfx):
    ext = "wav"
    lane = 13 if (f,t) in LANE2 else 12
    fd = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(R/f"assets/audio/{f}.{ext}")],capture_output=True,text=True).stdout)
    aud.append(f'      <audio id="fx{i:02d}" class="clip" src="assets/audio/{f}.{ext}" data-start="{t}" data-duration="{round(min(fd,DUR-t,1.6),3)}" data-track-index="{lane}" data-volume="{v}"></audio>')

(R/"index.html").write_text(f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:{INK}; }}
      #root {{ position:relative; width:100%; height:100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}">
{chr(10).join(hosts)}
{chr(10).join(aud)}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
print("built")
