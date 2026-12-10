"""Add licence-ledger rows for one finished episode: images (last seed per scene from generation-log),
music (ghost-editor manifest) and every SFX file used in edit/<EP>/build.py.
usage: python3 pipeline/ledger_add.py EP003 V003 keeping-fit"""
import csv, json, re, sys, pathlib, datetime
ROOT = pathlib.Path(__file__).resolve().parent.parent
EP, VID, MUS = sys.argv[1:4]
GE = pathlib.Path("/root/.claude/skills/ghost-editor/library")
led = ROOT/"templates/asset-ledger.csv"
have = {r["asset_id"] for r in csv.DictReader(open(led))}
today = datetime.date.today().isoformat(); rows = []
seeds = {}
for l in open(ROOT/f"art/{EP}/scenes/generation-log.jsonl"):
    d = json.loads(l); seeds[d["scene"]] = d["seed"]
for n in sorted(seeds):
    if (ROOT/f"art/{EP}/scenes/scene-{n:02d}.png").exists():
        rows.append([f"IMG-{EP}-S{n:02d}",VID,"image",f"FLUX.2 [klein] 4B local generation (seed {seeds[n]}), prompt in package §4","https://huggingface.co/black-forest-labs/FLUX.2-klein-4B","Apache-2.0 model; output owned by channel","no","","yes","low",f"art/{EP}/scenes/generation-log.jsonl","claude",today])
mm = json.load(open(GE/"music/manifest.json"))[MUS]
rows.append([f"MUS-{EP}-{MUS.replace('-','').upper()}",VID,"music",mm["source"],mm.get("url",mm["source"]),mm.get("licence","Mixkit Free Music licence (commercial OK, no attribution)"),"no","","yes","low (Mixkit tracks not registered in Content ID)",f"edit/{EP}/assets/audio/music.mp3","claude",today])
sm = json.load(open(GE/"sfx/manifest.json")); byfile = {v["file"].rsplit(".",1)[0]: v for v in sm.values()}
used = sorted(set(re.findall(r'\("([a-z0-9-]+)",\s*[\d.]+,\s*(?!0\.0\))[\d.]+\)', (ROOT/f"edit/{EP}/build.py").read_text().split("sfx = [",1)[1].split("]",1)[0])))
for f in used:
    if f.startswith("pixabay"):
        src, lic = "Pixabay sparkle (bundled with HyperFrames media-use)|https://pixabay.com/sound-effects/", "Pixabay Content License (commercial OK, no attribution)"
    else:
        v = byfile[f]; src = v["source"]+"|"+v["source"]; lic = v.get("licence") or ("CC0 1.0" if f.startswith("cc0") else "Mixkit Free SFX licence (commercial OK, no redistribution as-is)")
    s, u = src.split("|",1)
    rows.append([f"SFX-{EP}-{f.upper()}",VID,"sfx",s,u,lic,"no","","yes","low",f"edit/{EP}/assets/audio","claude",today])
new = [r for r in rows if r[0] not in have]
with open(led,"a",newline="") as fh: csv.writer(fh).writerows(new)
print(f"added {len(new)} rows ({len(rows)-len(new)} already present)")
