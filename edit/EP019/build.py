# Generates index.html + compositions/*.html for EP019 (scenes 1-8, 0-31.6 s).
import json, pathlib, re, subprocess
R = pathlib.Path(__file__).parent
W, H, DUR = 1080, 1920, 31.6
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
CUTS = [0,5.2,8.7,11.9,15.3,19.1,23.5,27.9,31.6]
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
# s1 hook: the deadline (flat: paw on the drawer)
b,j=badge("s1","DEADLINE: 5 PM",0.3,4.6); b=b.replace("top:270px","top:1680px")
hosts.append(cam("s1",0,5.2,"scene-01.jpg",1.12,1.0,"50% 40%",b,TCSS,j,ease="power2.out"))
# s2 two years of snacks
b,j=badge("s2","2 YEARS OF SNACKS",0.3,3.1); b=b.replace("top:270px","top:1700px")
hosts.append(cam25(scene,"s2",5.2,3.5,2,1.0,1.12,"50% 40%",-16,b,TCSS,j))
# s3 Ziggy horrified
hosts.append(cam25(scene,"s3",8.7,3.2,3,1.12,1.0,"50% 40%",14,shake=0.25,ease="power2.out"))
# s4 napkin bib
hosts.append(cam25(scene,"s4",11.9,3.4,4,1.0,1.14,"50% 35%",-10))
# s5 eating at speed (flat: flying wrappers drop out of the cut-out)
b,j=word("s5","nom","NOM NOM",0.3,3.4,330,1540,110,rot=6)
hosts.append(cam("s5",15.3,3.8,"scene-05.jpg",1.0,1.12,"50% 40%",b,"",j,shake=0.3))
# s6 Penny (flat: clipboard drops out of the cut-out)
hosts.append(cam("s6",19.1,4.4,"scene-06.jpg",1.0,1.1,"50% 35%"))
# s7 stuffed (flat: chair and desk)
b,j=badge("s7","CLEARED ✓",0.4,3.8); b=b.replace("top:270px","top:1700px")
hosts.append(cam("s7",23.5,4.4,"scene-07.jpg",1.1,1.0,"50% 40%",b,TCSS,j,ease="power2.out"))
# s8 Shellby and the hoover (flat: vacuum drops out)
hosts.append(cam("s8",27.9,3.7,"scene-08.jpg",1.0,1.1,"50% 45%"))

hosts.append(grade(scene, DUR, leaks=(5.2, 15.3, 23.5)))
# speech bubbles = the caption track (rounded white, 4px black stroke, tail to the speaker)
L = {x["n"]: x for x in json.load(open(R/"../../voices/EP019/lines.json"))}
T = {x["n"]: x for x in json.load(open(R/"../../voices/EP019/timing.json"))}
#   n : (left, width, bottom_y, tail_base_x, tip_x, tip_y, font)
B = {1:(110,860,1220,520,520,780,54), 2:(110,860,1230,560,540,780,54), 3:(110,860,1180,540,540,780,54), 4:(110,860,1260,540,540,880,56),
     5:(110,860,1380,520,520,900,54), 6:(110,860,1280,540,540,830,52), 7:(110,860,1180,560,560,800,54), 8:(110,860,320,600,620,385,54)}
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

sfx = [("tick-1",0.3,0.4),("cc0-cartoon-zip",5.25,0.35),("pop-2",5.6,0.3),("reaction-gasp",8.8,0.35),("cc0-whip-crack",12.0,0.3),
       ("pop-1",15.4,0.35),("pop-3",15.8,0.35),("pop-2",16.25,0.35),("wood-hit",19.25,0.35),("reaction-slide-whistle",23.6,0.3),("wood-sanding",28.0,0.25)]
LANE2=set((f,t) for i,(f,t,v) in enumerate(sfx) if i%2)
win=[]
for n in range(1,len(T)+1):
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
