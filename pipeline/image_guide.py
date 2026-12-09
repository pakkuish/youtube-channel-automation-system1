"""Build a ChatGPT image guide for one Panko episode: python3 pipeline/image_guide.py episodes/EP002-smart-fridge"""
import re, sys, pathlib
EP=pathlib.Path(sys.argv[1]); pkg=(EP/"package.md").read_text()
TITLE=pkg.splitlines()[0].lstrip("# ").strip()
LOCK=("Panko, an original young adult cartoon panda character: round pear-shaped body about 3.5 heads tall with a soft cream belly, a mop of curly dark-brown hair on top of his head, a small peach-coloured sticking plaster on his right ear, thick black eyebrows, oval black eye patches, big glossy brown eyes, small black nose, wearing an oversized bamboo-green zip-up hoodie with white drawstrings and a front pocket, and plain green-and-white high-top sneakers")
STYLE="stylized 3D animated feature-film look, soft rounded shapes, subsurface-scattered fur, warm cinematic lighting, shallow depth of field, vibrant saturated palette, expressive cartoon proportions, clean comic-book framing"
NEG="No text, no speech bubbles, no logos, no watermark, no extra limbs, no realistic animals, no human characters, no brand names."
sec=pkg.split("## 4. Image Prompts",1)[1].split("## 5. Video Prompts",1)[0]
prompts=[(int(a),b) for a,b in re.findall(r"^(\d+)\. `(.*)`$",sec,re.M)]
tbl=pkg.split("## 2. Scene Breakdown",1)[1].split("## 3. Dialogue",1)[0]
scenes={int(m[0]):m for m in re.findall(r"^\| (\d+) \| ([\d.–]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|",tbl,re.M)}
dialogue=pkg.split("## 3. Dialogue",1)[1].split("```")[1].strip()
def refs(p):
    return ", ".join(r for r,k in (("ref-panko.png","[LOCK]"),("ref-ziggy.png","Ziggy"),("ref-shellby.png","Mr. Shellby"),("ref-penny.png","Penny"),("ref-pigeon.png","pigeon")) if k in p) or "none (no characters)"
o=[]
o.append(f"# {TITLE}: Script + ChatGPT Image Guide\nShort, 9:16 vertical. Topic and script approved through the weekly plan; images are made in ChatGPT (Plus) until OpenAI API credit is added.\n\n## Part A: The script\n```\n"+dialogue+"\n```\n\n### Scene list (what each picture shows)\n| # | Time | Shot | What happens |\n|---|---|---|---|\n")
for i in sorted(scenes):
    s=scenes[i]; o.append(f"| {i} | {s[1]} s | {s[2].strip()} | {s[4].strip()} |\n")
def ref_block(name, fname, desc, check=""):
    return f"\n**{name} → save as `{fname}`**{(' (check: '+check+')') if check else ''}\n```\nCreate a vertical 2:3 image. {desc} Full-body character design reference: standing facing the camera, whole body visible, centred, plain light grey background, even soft studio lighting. {STYLE}. {NEG}\n```\n"
o.append("\n## Part B: Making the images in ChatGPT\nCharacter references to attach: `art/references/ref-panko.png`, `ref-ziggy.png`, `ref-shellby.png`, `ref-penny.png`, `ref-pigeon.png` (from your cast sheet v2).\n")
o.append(f"\n### The {len(prompts)} scenes\nFor each scene: **start a new chat**, **attach the reference images listed**, paste the prompt, and save the result as `scene-NN.png`.\n- If Panko drifts off-model, reply: *\"Keep Panko exactly like the attached reference: same curly brown hair, plaster on the right ear, eye patches and green zip hoodie.\"*\n- No text or speech bubbles in the images. Captions and bubbles are added in the edit.\n- Two or three tries per scene is normal. Keep the best one.\n")
for i,p in prompts:
    full=p.replace("[LOCK]",LOCK).replace("[STYLE]",STYLE)
    s=scenes[i]
    o.append(f"\n**Scene {i:02d}** · {s[1]} s · {s[4].strip()}\nAttach: {refs(p)}\n```\nCreate a vertical 9:16 image. Use the attached reference image(s) for the characters' exact designs. {full}. {NEG}\n```\n")
o.append("\n## Part C — Send them back\nUpload the images here in the chat, **named as above** (`scene-01.png` onwards). For each one I'll:\n1. Check it against the design markers and flag anything off-model.\n2. Log it in the asset ledger (tool: ChatGPT image generation, plan: ChatGPT Plus, date, prompt).\n3. Put it into the edit: animated comic panels in HyperFrames, timed to the recorded voice-over.\n")
t="".join(o); (EP/"chatgpt-image-guide.md").write_text(t)
print(len(prompts),"scene prompts,", t.count("```")//2, "code blocks")
