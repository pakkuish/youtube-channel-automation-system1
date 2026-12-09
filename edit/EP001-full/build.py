# Generates index.html + compositions/*.html for EP001 FULL (scenes 1-17, 0-59.9 s).
import json, pathlib, re, subprocess
R = pathlib.Path(__file__).parent
W, H, DUR = 1080, 1920, 59.9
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
# s1 0-2.0 hook: tight on the glare, title slams in
hosts.append(scene("s1", 0, 2.0,
 """    <div id="s1-cam" class="cam"><img id="s1-img" class="bg" src="assets/img/scene-01.jpg" alt=""></div>
    <div id="s1-title" class="clip" data-start="0.12" data-duration="1.88"><div id="s1-title-in" class="sfx title">DON'T TOUCH<br>MY LASAGNA</div></div>""",
 """.cam{position:absolute;inset:0;} #s1-title{position:absolute;left:0;width:100%;top:880px;text-align:center;}
    .title{position:relative;font-size:74px;line-height:1.0;}""",
 """    tl.fromTo("#s1-cam",{scale:1.16,transformOrigin:"55% 38%"},{scale:1.06,duration:2.0,ease:"power2.out"},0);
    tl.fromTo("#s1-title-in",{scale:2.2,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:0.22,ease:"back.out(2.2)"},0.12);
    tl.fromTo("#s1-cam",{x:0},{x:0,keyframes:[{x:-10,duration:0.04},{x:9,duration:0.04},{x:-5,duration:0.04},{x:0,duration:0.04}]},0.33);"""))
# s2 2.0-4.6 peel: push to the tray, golden glow, crinkle
hosts.append(scene("s2", 2.0, 2.6,
 """    <div id="s2-cam" class="cam"><img id="s2-img" class="bg" src="assets/img/scene-02.jpg" alt=""></div>
    <div id="s2-glow" class="glow"></div>
    <div id="s2-crk" class="clip" data-start="0.1" data-duration="1.6"><div id="s2-crk-in" class="sfx" style="font-size:78px">*crinkle*</div></div>""",
 """.cam{position:absolute;inset:0;} .glow{position:absolute;inset:0;background:radial-gradient(circle at 42% 60%, rgba(255,200,80,0.55), rgba(255,170,40,0) 45%);mix-blend-mode:screen;opacity:0;}
    #s2-crk{position:absolute;left:560px;top:880px;}""",
 """    tl.fromTo("#s2-cam",{scale:1.0,transformOrigin:"45% 62%"},{scale:1.12,duration:2.6,ease:"sine.inOut"},0);
    tl.fromTo("#s2-glow",{opacity:0},{opacity:1,duration:0.6,ease:"power2.out"},0.15);
    tl.to("#s2-glow",{opacity:0.6,duration:1.2,ease:"sine.inOut"},0.8);
    tl.fromTo("#s2-crk-in",{scale:0.3,opacity:0,rotation:8},{scale:1,opacity:1,rotation:6,duration:0.18,ease:"back.out(2.5)"},0.1);
    tl.to("#s2-crk-in",{opacity:0,duration:0.15},1.5);"""))
# s3 4.6-7.5 slam
hosts.append(scene("s3", 4.6, 2.9,
 """    <div id="s3-cam" class="cam"><img id="s3-img" class="bg" src="assets/img/scene-03.jpg" alt=""></div>
    <div id="s3-slam" class="clip" data-start="0.12" data-duration="1.3"><div id="s3-slam-in" class="sfx" style="font-size:132px">SLAM!</div></div>""",
 """.cam{position:absolute;inset:0;} #s3-slam{position:absolute;left:470px;top:1010px;}""",
 """    tl.fromTo("#s3-cam",{scale:1.0,transformOrigin:"60% 50%"},{scale:1.07,duration:2.9,ease:"sine.out"},0);
    tl.fromTo("#s3-cam",{x:0,y:0},{x:0,y:0,keyframes:[{x:-16,y:8,duration:0.035},{x:14,y:-6,duration:0.035},{x:-9,y:4,duration:0.035},{x:5,y:-2,duration:0.035},{x:0,y:0,duration:0.035}]},0.12);
    tl.fromTo("#s3-slam-in",{scale:2.6,opacity:0,rotation:-14},{scale:1,opacity:1,rotation:-8,duration:0.14,ease:"power4.out"},0.12);
    tl.to("#s3-slam-in",{opacity:0,y:-20,duration:0.2,ease:"power2.in"},1.08);"""))
# s4 7.5-14.9 the four-panel exchange: one framed panel at a time over the blurred page
panels = [(1,0.0,2.15,439),(2,2.15,5.1,429),(3,5.1,5.9,443),(4,5.9,7.4,443)]
body = ['    <div id="s4-bg" class="dots"></div>']
js = ['    tl.fromTo("#s4-bg",{scale:1.0},{scale:1.05,duration:7.4,ease:"none"},0);']
for k,a,b,h in panels:
    body.append(f'    <div id="s4-p{k}" class="clip panel" data-start="{a}" data-duration="{round(b-a,3)}"><div id="s4-p{k}-in" class="card" style="height:{h+24}px;top:{915-(h+24)//2}px"><img src="assets/img/s04-p{k}.jpg" alt=""></div></div>')
    dx = 1100 if k%2 else -1100
    js.append(f'    tl.fromTo("#s4-p{k}-in",{{x:{dx if k>1 else 0},scale:{1 if k>1 else 0.9},opacity:{1 if k>1 else 0}}},{{x:0,scale:1,opacity:1,duration:0.22,ease:"power3.out"}},{a});')
    js.append(f'    tl.fromTo("#s4-p{k}-in img",{{scale:1.0}},{{scale:1.06,duration:{round(b-a,3)},ease:"sine.inOut"}},{a});')
hosts.append(scene("s4", 7.5, 7.4, "\n".join(body),
 """.dots{position:absolute;left:-60px;top:-60px;width:1200px;height:2040px;background-color:#1B1B1E;
      background-image:radial-gradient(circle at 50% 45%, rgba(255,159,28,0.22), rgba(255,159,28,0) 60%), radial-gradient(rgba(247,247,242,0.13) 3.5px, transparent 4px);
      background-size:100% 100%, 26px 26px;}
    .panel{position:absolute;inset:0;} .card{position:absolute;left:28px;width:1024px;background:#F7F7F2;border:6px solid #1B1B1E;padding:6px;box-shadow:0 18px 0 rgba(0,0,0,0.35);overflow:hidden;}
    .card img{display:block;width:1000px;height:auto;}""", "\n".join(js)))
# s5 14.9-17.7 the reveal
hosts.append(scene("s5", 14.9, 2.8,
 """    <div id="s5-cam" class="cam"><img id="s5-img" class="bg" src="assets/img/scene-05.jpg" alt=""></div>
    <div id="s5-glow" class="glow"></div>
    <div id="s5-rays" class="rays"></div>""",
 """.cam{position:absolute;inset:0;} .glow{position:absolute;inset:0;background:radial-gradient(circle at 55% 68%, rgba(255,214,90,0.75), rgba(255,170,40,0) 50%);mix-blend-mode:screen;opacity:0;}
    .rays{position:absolute;left:-460px;top:-310px;width:2000px;height:2000px;background:repeating-conic-gradient(from 0deg at 50% 50%, rgba(255,230,150,0.22) 0deg 7deg, rgba(255,230,150,0) 7deg 22deg);mix-blend-mode:screen;opacity:0;
      -webkit-mask-image:radial-gradient(circle at 50% 50%, #000 8%, transparent 48%);mask-image:radial-gradient(circle at 50% 50%, #000 8%, transparent 48%);}""",
 """    tl.fromTo("#s5-cam",{scale:1.14,transformOrigin:"50% 70%"},{scale:1.0,duration:0.5,ease:"power3.out"},0);
    tl.to("#s5-cam",{scale:1.05,duration:2.3,ease:"sine.inOut"},0.5);
    tl.fromTo("#s5-glow",{opacity:0},{opacity:1,duration:0.35,ease:"power2.out"},0.05);
    tl.fromTo("#s5-rays",{opacity:0,rotation:0},{opacity:1,rotation:24,duration:2.8,ease:"none"},0.05);"""))
# s6 17.7-25.8 secret mission: wide on Ziggy, TOP SECRET stamp, punch-in on Panko at 21.6
hosts.append(scene("s6", 17.7, 8.1,
 """    <div id="s6-cam" class="cam"><img id="s6-img" class="bg" src="assets/img/scene-06.jpg" alt=""></div>
    <div id="s6-stamp" class="clip" data-start="2.4" data-duration="1.5"><div id="s6-stamp-in" class="stamp">TOP SECRET</div></div>""",
 """.cam{position:absolute;inset:0;} #s6-stamp{position:absolute;left:0;width:100%;top:1080px;text-align:center;}
    .stamp{display:inline-block;font-family:'Archivo Black';font-size:92px;color:#D7263D;border:10px solid #D7263D;border-radius:18px;padding:4px 30px;background:rgba(247,247,242,0.82);}""",
 """    tl.fromTo("#s6-cam",{scale:1.0,transformOrigin:"35% 45%"},{scale:1.07,duration:3.9,ease:"sine.inOut"},0);
    tl.fromTo("#s6-stamp-in",{scale:2.4,opacity:0,rotation:-4},{scale:1,opacity:1,rotation:-12,duration:0.12,ease:"power4.in"},2.4);
    tl.to("#s6-stamp-in",{opacity:0,duration:0.15},1.35+2.4-0.2);
    tl.set("#s6-cam",{scale:1.2,transformOrigin:"760px 700px"},3.9);
    tl.to("#s6-cam",{scale:1.26,duration:4.2,ease:"sine.inOut"},3.9);"""))

# ---- scenes 7-17 (25.8-59.9 s) ----
CUTS = [0,2.0,4.6,7.5,14.9,17.7,25.8,27.4,30.7,36.7,37.9,40.2,46.0,48.0,49.5,53.1,57.7,59.9]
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
# s7 25.8-27.4 "can I have a share?" -> GASP
hosts.append(cam("s7",25.8,1.6,"scene-07.jpg",1.0,1.1,"50% 40%"))
# s8 27.4-30.7 Shellby behind him, steam
b,j = word("s8","gasp","*GASP*",0.0,0.8,560,1300,110)
b2,j2 = word("s8","hiss","*hiss*",1.1,1.4,120,1250,70,rot=-8)
hosts.append(cam("s8",27.4,3.3,"scene-08.jpg",1.12,1.02,"60% 35%",b+b2,"",j+"\n"+j2,ease="power2.out"))
# s9 30.7-36.7 forced grin (office composite)
hosts.append(cam("s9",30.7,6.0,"scene-09.jpg",1.0,1.12,"45% 35%"))
# s10 36.7-37.9 "Okay. New plan." ECU punch
b,j = word("s10","plan","NEW PLAN.",0.15,1.0,250,1250,120,rot=-4)
hosts.append(cam("s10",36.7,1.2,"scene-10.jpg",1.25,1.15,"50% 40%",b,"",j,shake=0.1,ease="power3.out"))
# s11 37.9-40.2 desk fortress, slow rotate-zoom
hosts.append(cam("s11",37.9,2.3,"scene-11.jpg",1.18,1.0,"50% 50%",ease="power2.out"))
# s12 40.2-46.0 smoke alarm: red flash + shake + "NEVER."
b1,j1 = word("s12","never","NEVER.",5.05,0.75,300,1350,150,rot=-5,color="#D7263D")
flash = '    <div id="s12-flash" class="flash"></div>\n'
fj = '    tl.fromTo("#s12-flash",{opacity:0},{opacity:0,keyframes:[' + ",".join(['{opacity:0.35,duration:0.25},{opacity:0,duration:0.25}']*10) + ']},0.15);'
hosts.append(cam("s12",40.2,5.8,"scene-12.jpg",1.15,1.0,"50% 15%",flash+b1,".flash{position:absolute;inset:0;background:#D7263D;mix-blend-mode:multiply;opacity:0;}",fj+"\n"+j1,shake=5.05,ease="power1.inOut"))
# s13 46.0-48.0 heroic slow-mo carry
hosts.append(cam("s13",46.0,2.0,"scene-13.jpg",1.0,1.08,"50% 45%"))
# s14 48.0-49.5 slow blink to camera (static hold, tiny push)
hosts.append(cam("s14",48.0,1.5,"scene-14.jpg",1.06,1.08,"45% 30%"))
# s15 49.5-53.1 THUNK giant tray
b,j = word("s15","thunk","THUNK!",0.05,1.0,240,1060,130,rot=6)
hosts.append(cam("s15",49.5,3.6,"scene-15.jpg",1.1,1.0,"50% 60%",b,"",j,shake=0.05,ease="power3.out"))
# s16 53.1-57.7 corner piece -> the Pigeon snatches it
b,j = word("s16","snatch","SNATCH!",2.6,1.9,180,330,110,rot=8)
hosts.append(cam("s16",53.1,4.6,"scene-16.jpg",1.0,1.1,"55% 35%",b,"",j,shake=2.75))
# s17 57.7-59.9 matches #1: pan from Panko to Ziggy (wide image 1356 px)
hosts.append(scene("s17",57.7,2.2,'    <div id="s17-cam" class="cam"><img id="s17-img" src="assets/img/scene-17.jpg" alt="" style="position:absolute;left:0;top:0;height:1920px;width:1356px"></div>',
 ".cam{position:absolute;inset:0;}",'    tl.fromTo("#s17-img",{x:0},{x:-276,duration:2.2,ease:"sine.inOut"},0);'))

# speech bubbles = the caption track (rounded white, 4px black stroke, tail to the speaker)
L = {x["n"]: x for x in json.load(open(R/"../../voices/EP001/lines.json"))}
T = {x["n"]: x for x in json.load(open(R/"../../voices/EP001/timing.json"))}
#   n : (left, width, bottom_y, tail_base_x, tip_x, tip_y, font)
B = {1:(380,508,540,520,340,520,52),
     2:(400,488,650,760,830,730,58), 3:(120,420,650,280,320,730,60),
     4:(400,488,650,760,830,730,58), 5:(120,420,650,280,320,730,60),
     6:(400,488,650,760,830,730,58), 7:(120,520,650,300,320,730,58),
     8:(120,560,520,420,430,640,58),
     9:(120,620,560,300,250,640,52),
     10:(120,480,560,460,600,660,58), 11:(120,620,560,460,600,660,50),
     12:(360,560,520,700,760,640,56), 13:(480,420,420,820,860,520,58), 14:(360,560,420,740,800,520,56),
     15:(110,700,520,360,380,640,54), 16:(180,740,520,700,760,640,52), 17:(120,560,1500,420,460,1560,62),
     18:(110,820,1460,540,560,1540,48), 19:(260,480,1460,520,500,1540,64), 20:(180,740,560,640,700,680,52),
     21:(80,700,560,320,300,680,52), 22:(420,520,520,780,840,640,58)}
grp, gjs = [], []
for n,(lx,bw,by,bx,tx,ty,fs) in B.items():
    if n in (17,19): continue  # shown as big effect words instead
    a = round(T[n]["placed"]-0.08,2); b = round(T[n]["placed"]+T[n]["dur"]+0.25,2)
    if n in (2,4,6,8,10): pass
    nxt = {1:7.5, 3:9.65, 5:12.6, 6:13.4, 7:14.9, 8:17.7, 9:21.6, 10:22.33}.get(n)  # never cross a cut / next bubble
    if nxt: b = min(b, nxt)
    b = min(b, min(c for c in CUTS if c > T[n]['placed']+0.05))
    if n+1 in T: b = min(b, round(T[n+1]['placed']-0.1,2))
    d = round(b-a,2); text = re.sub(r"\s*\[[^\]]*\]\s*"," ",L[n]["text"]).strip().strip('"').replace('" "',' ').replace('"','')
    g = f"b{n}"
    poly = f"M{bx-30},{by-6} L{tx},{ty} L{bx+30},{by-6}"
    grp.append(f"""    <div id="{g}" class="clip grp" data-start="{a}" data-duration="{d}">
      <div id="{g}-in" class="pop" style="transform-origin:{bx}px {by}px">
        <div class="bub" style="left:{lx}px;width:{bw}px;bottom:{H-by}px;font-size:{fs}px">{text}</div>
        <svg class="tail" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><path d="{poly}" fill="#fff" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/></svg>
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

# audio: VO (clock), music bed, effects (one lane, two where they overlap)
sfx = [("whoosh-cine",0.12,0.55),("cc0-paper-riffle",2.08,0.7),("pixabay-sparkle",2.2,0.45),("cc0-metal-clang",4.72,0.8),
       ("whoosh-1",7.5,0.35),("whoosh-2",9.65,0.35),("whoosh-3",12.6,0.3),("send-swoosh",13.4,0.4),
       ("cc0-swell-short",13.3,0.45),("pixabay-sparkle",14.93,0.6),("wood-hit",20.12,0.9),("whoosh-cine",21.58,0.4),
       ("pop-1",25.9,0.4),("reaction-gasp",27.35,0.75),("cc0-piano-sting",27.5,0.35),("reaction-ding-ding",36.72,0.5),
       ("whoosh-1",37.9,0.4),("alarm-bell",40.45,0.3),("impact-1",45.2,0.55),("reaction-applause-short",46.0,0.35),
       ("wood-hit",49.55,0.9),("cc0-whoosh-reverse",55.8,0.6),("reaction-boing",56.1,0.45),("whoosh-2",57.7,0.35)]
win=[]
for n in range(1,23):
    a=T[n]["placed"]-0.12; b=T[n]["placed"]+T[n]["dur"]+0.1
    if win and a-win[-1][1]<0.6: win[-1][1]=b
    else: win.append([a,b])
pts=[{"t":0,"v":1}]
for a,b in win:
    pts+= [{"t":round(a-0.15,2),"v":1},{"t":round(a,2),"v":0.4},{"t":round(b,2),"v":0.4},{"t":round(b+0.3,2),"v":1}]
auto=json.dumps({"version":1,"lanes":[{"target":"volume","points":pts}]}).replace('"','&quot;')
aud = [f'      <audio id="vo" class="clip" src="assets/audio/vo.wav" data-start="0" data-duration="{DUR}" data-track-index="10" data-volume="1"></audio>',
       f'      <audio id="music" class="clip" src="assets/audio/music-comical.mp3" data-start="0" data-duration="{DUR}" data-track-index="11" data-volume="0.3" data-fade-out="1.2" data-automation="{auto}"></audio>']
for i,(f,t,v) in enumerate(sfx):
    ext = "mp3" if f.startswith("pixabay") else "wav"
    lane = 13 if (f,t) in (("pixabay-sparkle",2.2),("cc0-swell-short",13.3),("send-swoosh",13.4),("cc0-piano-sting",27.5),("reaction-boing",56.1)) else 12
    if f in ("send-swoosh","reaction-applause-short"): lane=14
    fd = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(R/f"assets/audio/{f}.{ext}")],capture_output=True,text=True).stdout)
    aud.append(f'      <audio id="fx{i:02d}" class="clip" src="assets/audio/{f}.{ext}" data-start="{t}" data-duration="{round(min(fd,DUR-t,(2.0 if f=='reaction-applause-short' else 99)),3)}" data-track-index="{lane}" data-volume="{v}"></audio>')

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
