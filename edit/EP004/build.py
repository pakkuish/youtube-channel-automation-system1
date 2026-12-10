# Generates index.html + compositions/*.html for EP004 (scenes 1-11, 0-54.0 s).
import json, pathlib, re, subprocess
R = pathlib.Path(__file__).parent
W, H, DUR = 1080, 1920, 54.0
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

hosts = []
CUTS = [0,3.6,7.4,10.3,17.0,23.3,29.3,35.3,40.0,46.0,51.3,54.0]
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
# s1 hook: the last biscuit glowing, title badge
b,j=badge("s1","THE LAST BISCUIT",0.05,3.4); b=b.replace('class="badge"','class="badge" style="font-size:52px"')
hosts.append(cam("s1",0,3.6,"scene-01.jpg",1.1,1.0,"50% 70%",b+'    <div id="s1-gl" class="glow"></div>\n',TCSS+GLOW,j+'\n    tl.fromTo("#s1-gl",{opacity:0.3},{opacity:1,duration:1.2,yoyo:true,repeat:1},0.1);',ease="power1.out"))
# s2 Ziggy reaches, lid slam
b,j=word("s2","cl","CLANG!",0.7,1.2,520,470,120,rot=-6)
hosts.append(cam("s2",3.6,3.8,"scene-02.jpg",1.0,1.12,"35% 45%",b,"",j,shake=0.7,ease="power2.out"))
# s3 Okay. New plan. (vent rattles behind)
b,j=word("s3","rt","*rattle*",1.8,1.0,40,330,66,rot=-8,color="#F7F7F2")
hosts.append(cam("s3",7.4,2.9,"scene-03.jpg",1.25,1.1,"50% 35%",b,"",j,ease="power3.out"))
# s4 security montage
b,j=badge("s4","SECURITY SYSTEM: ON",0.3,6.2)
d=[word("s4",f"j{i}","jingle",0.9+i*1.5,0.9,x,y,74,rot=r,color="#FFD23F") for i,(x,y,r) in enumerate([(90,640,-8),(640,760,6),(180,980,-4),(620,1100,8)])]
hosts.append(cam("s4",10.3,6.7,"scene-04.jpg",1.3,1.02,"30% 40%",b+"".join(x[0] for x in d),TCSS,j+"\n"+"\n".join(x[1] for x in d),ease="sine.inOut"))
# s5 Ziggy tangled
b,j=word("s5","jj","JINGLE JANGLE",0.5,1.4,140,520,84,rot=-6,color="#FFD23F")
hosts.append(cam("s5",17.0,6.3,"scene-05.jpg",1.0,1.12,"35% 55%",b,"",j,shake=0.5))
# s6 Penny with ruler
b,j=word("s6","bo","boing",3.7,1.0,640,1440,84,rot=8)
hosts.append(cam("s6",23.3,6.0,"scene-06.jpg",1.0,1.1,"50% 35%",b,"",j))
# s7 Shellby walks through
hosts.append(cam("s7",29.3,6.0,"scene-07.jpg",1.06,1.0,"25% 50%"))
# s8 guard pose, slow blink, silence
b,j=word("s8","sec","SECURE.",0.6,3.6,300,330,110,rot=-4,color="#F7F7F2")
hosts.append(cam("s8",35.3,4.7,"scene-08.jpg",1.0,1.12,"50% 30%",b,"",j))
# s9 the Pigeon heist
w=[word("s9","f1","FLAP",0.15,0.8,600,520,90,rot=8),word("s9","f2","FLAP",0.7,0.8,640,660,90,rot=-6),word("s9","ck","clink",1.4,0.9,560,1500,80,rot=6,color="#2EC4B6"),word("s9","coo","coo.",2.6,2.4,90,330,90,rot=-6,color="#F7F7F2")]
hosts.append(cam("s9",40.0,6.0,"scene-09.jpg",1.15,1.0,"40% 40%","".join(x[0] for x in w),"","\n".join(x[1] for x in w),shake=0.15,ease="power2.out"))
# s10 crumbs
hosts.append(cam("s10",46.0,5.3,"scene-10.jpg",1.0,1.15,"50% 72%",shake=0.4))
# s11 lost (loops back to the tin)
hosts.append(cam("s11",51.3,2.7,"scene-11.jpg",1.0,1.12,"55% 60%"))

# speech bubbles = the caption track (rounded white, 4px black stroke, tail to the speaker)
L = {x["n"]: x for x in json.load(open(R/"../../voices/EP004/lines.json"))}
T = {x["n"]: x for x in json.load(open(R/"../../voices/EP004/timing.json"))}
#   n : (left, width, bottom_y, tail_base_x, tip_x, tip_y, font)
B = {1:(210,660,1290,540,560,1030,60), 2:(110,860,1290,380,380,1000,58), 3:(210,660,1290,540,600,1040,60), 4:(110,860,1290,400,400,1010,56),
     5:(110,860,1290,540,560,1000,52), 6:(260,560,1290,300,250,960,60), 7:(110,860,1290,820,1066,1250,52), 8:(310,460,1290,540,560,1030,62)}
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
hosts.append(f'      <div id="bubbles" data-composition-id="bubbles" data-composition-src="compositions/bubbles.html" data-start="0" data-duration="{DUR}" data-track-index="1" data-track-kind="captions" data-width="{W}" data-height="{H}"></div>')

sfx = [("whoosh-cine",0.0,0.4),("cc0-group-ooh",0.15,0.35),("cc0-metal-clang",4.3,0.5),("cc0-piano-sting",7.6,0.35),("click-1",9.2,0.3),("click-1",9.45,0.3),
       ("whoosh-1",10.3,0.4),("reaction-ding-ding",11.2,0.3),("reaction-ding-ding",12.7,0.3),("reaction-ding-ding",14.2,0.3),("reaction-ding-ding",15.7,0.3),
       ("whoosh-2",17.0,0.35),("reaction-ding-ding",17.5,0.45),("reaction-ding-ding",18.3,0.35),("reaction-boing",27.0,0.35),("cc0-whoosh-reverse",29.4,0.35),
       ("whoosh-2",40.15,0.45),("whoosh-3",40.7,0.4),("ding-1",41.4,0.35),("reaction-fail-trombone",46.4,0.4),("cc0-violin-sad",51.4,0.3)]
LANE2=set((f,t) for i,(f,t,v) in enumerate(sfx) if i%2)
win=[]
for n in range(1,9):
    a=T[n]["placed"]-0.12; b=T[n]["placed"]+T[n]["dur"]+0.1
    if win and a-win[-1][1]<0.6: win[-1][1]=b
    else: win.append([a,b])
pts=[{"t":0,"v":1}]
for a,b in win:
    pts+= [{"t":round(a-0.15,2),"v":1},{"t":round(a,2),"v":0.4},{"t":round(b,2),"v":0.4},{"t":round(b+0.3,2),"v":1}]
pts+= [{"t":38.6,"v":1},{"t":39.4,"v":0.0},{"t":40.1,"v":0.0},{"t":40.4,"v":1}]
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
