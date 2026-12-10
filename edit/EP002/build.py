# Generates index.html + compositions/*.html for EP002 (scenes 1-14, 0-44.2 s).
import json, pathlib, re, subprocess
R = pathlib.Path(__file__).parent
W, H, DUR = 1080, 1920, 44.2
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
CUTS = [0,2.0,4.0,7.5,13.3,15.2,17.0,21.4,27.85,29.9,31.9,35.0,37.6,41.3,44.2]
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

# s1 tiptoe hook
b1,j1=word("s1","t1","tip…",0.15,0.6,120,1130,80,rot=-8); b2,j2=word("s1","t2","tip…",0.75,0.6,420,1190,80,rot=4); b3,j3=word("s1","t3","tip…",1.35,0.6,720,1130,80,rot=-4)
b0='    <div id="s1-ttl" class="clip" data-start="0.05" data-duration="1.95" style="position:absolute;left:0;width:100%;top:820px;display:flex;justify-content:center"><div id="s1-ttl-in" class="sfx" style="font-size:84px;line-height:1">MIDNIGHT<br>SNACK RAID</div></div>\n'
j0='    tl.fromTo("#s1-ttl-in",{scale:2.2,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:0.22,ease:"back.out(2.2)"},0.05);'
hosts.append(cam("s1",0,2.0,"scene-01.jpg",1.18,1.05,"50% 55%",b0+b1+b2+b3,"",j0+"\n"+j1+"\n"+j2+"\n"+j3,ease="power1.out"))
# s2 plant: pats pocket
hosts.append(cam("s2",2.0,2.0,"scene-02.jpg",1.0,1.12,"50% 62%"))
# s3 ACCESS DENIED, red flash, BZZT
dn='    <div id="s3-dn" class="clip" data-start="0.1" data-duration="3.4" style="position:absolute;left:0;width:100%;top:300px;text-align:center"><div id="s3-dn-in" class="denied">ACCESS<br>DENIED</div></div>\n'
b,j=word("s3","bz","BZZT!",0.1,1.0,600,860,110,rot=8,color="#D7263D")
fl='    <div id="s3-fl" class="flash"></div>\n'
fj='    tl.fromTo("#s3-fl",{opacity:0},{opacity:0,keyframes:[{opacity:0.45,duration:0.12},{opacity:0,duration:0.25},{opacity:0.3,duration:0.12},{opacity:0,duration:0.25}]},0.1);\n    tl.fromTo("#s3-dn-in",{scale:0.4,opacity:0},{scale:1,opacity:1,duration:0.15,ease:"back.out(2.6)"},0.1);'
hosts.append(cam("s3",4.0,3.5,"scene-03.jpg",1.0,1.08,"50% 40%",fl+dn+b,".flash{position:absolute;inset:0;background:#D7263D;mix-blend-mode:multiply;opacity:0;} .denied{display:inline-block;font-family:'Archivo Black';font-size:96px;line-height:1;color:#fff;background:#D7263D;border:8px solid #1B1B1E;border-radius:20px;padding:14px 34px;}",fj+"\n"+j,shake=0.1))
# s4 Past Panko playback, JAN 1 label
lb='    <div id="s4-lb" class="clip" data-start="0.1" data-duration="5.7" style="position:absolute;left:150px;top:380px"><div id="s4-lb-in" class="rec">● REC · JAN 1</div></div>\n'
lj='    tl.fromTo("#s4-lb-in",{opacity:0,x:-40},{opacity:1,x:0,duration:0.2},0.1);'
hosts.append(cam("s4",7.5,5.8,"scene-04.jpg",1.0,1.1,"50% 30%",lb,".rec{font-family:'Archivo Black';font-size:52px;color:#fff;background:rgba(27,27,30,0.92);padding:8px 22px;border-radius:12px;} .rec::first-letter{color:#D7263D;}",lj))
# s5 Okay. New plan.
b,j=word("s5","plan","NEW PLAN.",0.2,1.5,230,1120,120,rot=-4)
hosts.append(cam("s5",13.3,1.9,"scene-05.jpg",1.25,1.12,"50% 35%",b,"",j,shake=0.2,ease="power3.out"))
# s6 disguise scan
b,j=word("s6","bb","*beep-boop*",0.3,1.3,140,1120,80,rot=-5,color="#2EC4B6")
hosts.append(cam("s6",15.2,1.8,"scene-06.jpg",1.06,1.0,"50% 30%",b,"",j))
# s7 Ziggy also banned (bubble carries the line)
hosts.append(cam("s7",17.0,4.4,"scene-07.jpg",1.0,1.12,"50% 35%"))
# s8 whale songs + cover stray lettering top-right
cv='    <div id="s8-cv" class="clip" data-start="0" data-duration="6.45" style="position:absolute;left:130px;top:880px"><div id="s8-cv-in" class="sfx" style="font-size:72px;color:#2EC4B6">♪ WHALE<br>&nbsp;SONGS ♪</div></div>\n'
cj='    tl.fromTo("#s8-cv-in",{scale:0.5,opacity:0},{scale:1,opacity:1,duration:0.2,ease:"back.out(2)"},1.5);\n    tl.to("#s8-cv-in",{rotation:4,yoyo:true,repeat:9,duration:0.3,ease:"sine.inOut"},1.7);'
hosts.append(cam("s8",21.4,6.45,"scene-08.jpg",1.0,1.08,"50% 40%",cv,"",cj,shake=1.6))
# s10 slump (story order: slump, then Pigeon plant)
hosts.append(cam("s10",27.85,2.05,"scene-10.jpg",1.0,1.06,"50% 45%"))
# s9 Pigeon watching
b,j=word("s9","coo","coo.",0.6,1.2,560,640,90,rot=6,color="#F7F7F2")
hosts.append(cam("s9",29.9,2.0,"scene-09.jpg",1.1,1.0,"35% 35%",b,"",j,ease="power2.out"))
# s11 dumpling reveal
gl='    <div id="s11-gl" class="glow"></div>\n'
hosts.append(cam("s11",31.9,3.1,"scene-11.jpg",1.15,1.0,"60% 45%",gl,".glow{position:absolute;inset:0;background:radial-gradient(circle at 75% 45%, rgba(255,214,90,0.7), rgba(255,170,40,0) 40%);mix-blend-mode:screen;opacity:0;}",'    tl.fromTo("#s11-gl",{opacity:0},{opacity:1,duration:0.5},0.1);',ease="power2.out"))
# s12 SNATCH
b,j=word("s12","sn","SNATCH!",0.35,1.6,200,960,120,rot=8)
hosts.append(cam("s12",35.0,2.6,"scene-12.jpg",1.0,1.1,"50% 35%",b,"",j,shake=0.35))
# s13 Shellby: smash zoom
hosts.append(cam("s13",37.6,3.7,"scene-13.jpg",1.0,1.18,"75% 30%",ease="power4.out"))
# s14 eye twitch, loops to s1
hosts.append(cam("s14",41.3,2.9,"scene-14.jpg",1.2,1.28,"45% 32%",extra_js='    tl.fromTo("#s14-img",{x:0},{x:0,keyframes:[{x:0,duration:0.6},{x:-6,duration:0.05},{x:6,duration:0.05},{x:0,duration:0.05},{x:0,duration:0.85},{x:-6,duration:0.05},{x:6,duration:0.05},{x:0,duration:0.05}]},0);'))

# speech bubbles = the caption track (rounded white, 4px black stroke, tail to the speaker)
L = {x["n"]: x for x in json.load(open(R/"../../voices/EP002/lines.json"))}
T = {x["n"]: x for x in json.load(open(R/"../../voices/EP002/timing.json"))}
#   n : (left, width, bottom_y, tail_base_x, tip_x, tip_y, font)
B = {1:(140,800,1360,540,640,1030,54), 2:(110,860,1360,540,540,1030,50), 3:(260,560,1360,540,540,1030,58), 4:(260,560,1360,540,540,1030,62),
     5:(90,900,1360,540,500,1030,50), 6:(260,560,1360,540,520,1030,58), 7:(80,920,1360,700,760,1030,48), 8:(300,480,1360,540,540,1030,62),
     9:(380,320,1360,540,540,1030,62), 10:(200,680,1360,640,720,1030,58), 11:(260,560,1360,760,820,1030,62), 12:(220,640,1360,540,520,1030,60)}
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

sfx = [("whoosh-cine",0.05,0.5),("wood-hit",0.15,0.25),("wood-hit",0.75,0.25),("wood-hit",1.35,0.25),("pop-1",2.3,0.3),
       ("buzzer-1",4.1,0.45),("tech-ui-error",4.3,0.4),("whoosh-1",7.5,0.35),("cc0-piano-sting",12.0,0.35),("impact-1",13.5,0.5),
       ("cc0-error-beep",15.5,0.35),("pixabay-sparkle",15.3,0.35),("reaction-ding-ding",17.1,0.35),("cc0-swell-short",23.0,0.4),("impact-1",23.0,0.45),
       ("reaction-boing",29.9,0.35),("pixabay-sparkle",31.95,0.6),("cc0-whoosh-reverse",34.9,0.5),("whoosh-2",35.3,0.5),
       ("cc0-dark-sting",37.6,0.55),("cc0-huh-voice",41.0,0.0),("whoosh-cine",44.0,0.0)]
sfx=[s for s in sfx if s[2]>0]
LANE2={("wood-hit",0.15),("wood-hit",1.35),("reaction-boing",29.9),("pixabay-sparkle",15.3),("tech-ui-error",4.3),("impact-1",23.0),("whoosh-2",35.3),("cc0-piano-sting",12.0)}
win=[]
for n in range(1,13):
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
