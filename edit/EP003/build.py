# Generates index.html + compositions/*.html for EP003 (scenes 1-11, 0-37.7 s).
import json, pathlib, re, subprocess
R = pathlib.Path(__file__).parent
W, H, DUR = 1080, 1920, 37.7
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
CUTS = [0,3.25,6.0,11.65,13.6,17.6,19.9,24.0,27.0,30.9,35.2,37.7]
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

# s1 hook: countdown label + red display
b0='    <div id="s1-tm" class="clip" data-start="0.05" data-duration="3.15" style="position:absolute;left:0;width:100%;top:130px;display:flex;justify-content:center"><div id="s1-tm-in" class="timer">⏱ 0:60</div></div>\n'
j0='    tl.fromTo("#s1-tm-in",{scale:2.2,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:0.22,ease:"back.out(2.2)"},0.05);\n    tl.to("#s1-tm-in",{scale:1.08,yoyo:true,repeat:5,duration:0.25,ease:"sine.inOut"},0.4);'
TCSS=".timer{font-family:'Archivo Black';font-size:110px;color:#fff;background:#D7263D;border:8px solid #1B1B1E;border-radius:24px;padding:10px 36px;}"
hosts.append(cam("s1",0,3.25,"scene-01.jpg",1.2,1.06,"45% 45%",b0,TCSS,j0,ease="power1.out"))
# s2 frantic taps (cord plant visible)
b1,j1=word("s2","t1","tap",0.25,0.5,600,700,80,rot=-8); b2,j2=word("s2","t2","tap",0.95,0.5,700,820,80,rot=6); b3,j3=word("s2","t3","TAP!",1.65,0.8,620,940,100,rot=-4)
hosts.append(cam("s2",3.25,2.75,"scene-02.jpg",1.0,1.08,"40% 70%",b1+b2+b3,"",j1+"\n"+j2+"\n"+j3))
# s3 pep talk, sparkles
gl='    <div id="s3-gl" class="glow"></div>\n'
hosts.append(cam("s3",6.0,5.65,"scene-03.jpg",1.0,1.1,"50% 40%",gl,".glow{position:absolute;inset:0;background:radial-gradient(circle at 50% 35%, rgba(255,214,90,0.55), rgba(255,170,40,0) 45%);mix-blend-mode:screen;opacity:0;}",'    tl.fromTo("#s3-gl",{opacity:0},{opacity:1,duration:0.6},0.2);'))
# s4 Okay. New plan.
b,j=word("s4","plan","NEW PLAN.",0.15,1.6,200,170,120,rot=-4)
hosts.append(cam("s4",11.65,1.95,"scene-04.jpg",1.25,1.12,"50% 35%",b,"",j,shake=0.15,ease="power3.out"))
# s5 rain dance, drum hits
ws=[word("s5",f"d{i}",w,0.2+i*0.75,0.6,x,y,90,rot=r) for i,(w,x,y,r) in enumerate([("BONK",120,700,-8),("BONK",640,780,6),("BONK",160,900,-4),("BONK!",600,980,8),("BONK!!",250,1080,-6)])]
hosts.append(cam("s5",13.6,4.0,"scene-05.jpg",1.0,1.1,"50% 50%","".join(w[0] for w in ws),"","\n".join(w[1] for w in ws),shake=3.2))
# s6 Pigeon steals the biscuit
b,j=word("s6","coo","coo.",0.7,1.3,140,430,90,rot=6,color="#F7F7F2")
hosts.append(cam("s6",17.6,2.3,"scene-06.jpg",1.12,1.0,"45% 40%",b,"",j,ease="power2.out"))
# s7 ransom note
hosts.append(cam("s7",19.9,4.1,"scene-07.jpg",1.0,1.1,"60% 45%"))
# s8 slumped silence
hosts.append(cam("s8",24.0,3.0,"scene-08.jpg",1.06,1.18,"45% 35%",ease="sine.inOut"))
# s9 Shellby plugs it in
b,j=word("s9","clk","*click*",1.6,1.3,560,1000,90,rot=-6,color="#2EC4B6")
hosts.append(cam("s9",27.0,3.9,"scene-09.jpg",1.0,1.12,"30% 60%",b,"",j))
# s10 paper storm, Shellby unbothered
b,j=word("s10","wh","WHIRRR",0.1,1.4,150,560,100,rot=-6)
hosts.append(cam("s10",30.9,4.3,"scene-10.jpg",1.0,1.1,"50% 35%",b,"",j,shake=0.1))
# s11 last page = the ransom note
hosts.append(cam("s11",35.2,2.5,"scene-11.jpg",1.18,1.26,"50% 45%"))

# speech bubbles = the caption track (rounded white, 4px black stroke, tail to the speaker)
L = {x["n"]: x for x in json.load(open(R/"../../voices/EP003/lines.json"))}
T = {x["n"]: x for x in json.load(open(R/"../../voices/EP003/timing.json"))}
#   n : (left, width, bottom_y, tail_base_x, tip_x, tip_y, font)
B = {1:(110,860,1360,820,1066,1250,52), 2:(160,760,1360,540,540,1030,56), 3:(90,900,1360,540,540,1030,48), 4:(260,560,1360,540,540,1030,62),
     5:(110,860,1360,540,620,1030,54), 6:(260,560,1360,400,320,1030,62), 7:(260,560,1360,700,1066,1250,62), 8:(220,640,1360,600,620,1030,58)}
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

sfx = [("whoosh-cine",0.0,0.45),("alarm-bell",0.2,0.3),("tech-ui-error",3.5,0.4),("tech-ui-error",4.2,0.4),("tech-ui-error",4.9,0.45),
       ("pixabay-sparkle",6.3,0.4),("cc0-piano-sting",11.6,0.4),("wood-hit",13.8,0.4),("wood-hit",14.55,0.4),("wood-hit",15.3,0.4),("wood-hit",16.05,0.45),("wood-hit",16.8,0.5),
       ("reaction-boing",17.7,0.35),("cc0-cartoon-zip",18.6,0.45),("cc0-dark-sting",19.95,0.45),("tick-1",25.0,0.3),("tick-1",26.0,0.3),
       ("cc0-riser-short",27.3,0.35),("tech-ui-confirm",28.6,0.45),("cc0-paper-riffle",30.95,0.5),("ding-1",31.0,0.35),("cc0-paper-flip",35.25,0.45),
       ("reaction-fail-trombone",36.95,0.0)]
sfx=[s for s in sfx if s[2]>0]
LANE2={("alarm-bell",0.2),("tech-ui-error",4.2),("wood-hit",14.55),("wood-hit",16.05),("cc0-cartoon-zip",18.6),("ding-1",31.0),("tick-1",26.0)}
win=[]
for n in range(1,9):
    a=T[n]["placed"]-0.12; b=T[n]["placed"]+T[n]["dur"]+0.1
    if win and a-win[-1][1]<0.6: win[-1][1]=b
    else: win.append([a,b])
pts=[{"t":0,"v":1}]
for a,b in win:
    pts+= [{"t":round(a-0.15,2),"v":1},{"t":round(a,2),"v":0.4},{"t":round(b,2),"v":0.4},{"t":round(b+0.3,2),"v":1}]
auto=json.dumps({"version":1,"lanes":[{"target":"volume","points":pts}]}).replace('"','&quot;')
aud = [f'      <audio id="vo" class="clip" src="assets/audio/vo.wav" data-start="0" data-duration="{DUR}" data-track-index="10" data-volume="1"></audio>',
       f'      <audio id="music" class="clip" src="assets/audio/music.mp3" data-start="0" data-duration="{DUR}" data-track-index="11" data-volume="0.3" data-fade-out="1.2" data-automation="{auto}"></audio>']
for i,(f,t,v) in enumerate(sfx):
    ext = "mp3" if f.startswith("pixabay") else "wav"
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
