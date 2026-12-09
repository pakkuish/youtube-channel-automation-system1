"""Voice-over for one episode: ElevenLabs v3 per line (saved character voices), trimmed and placed on the
script's timeline (never overlapping), mixed to -14 LUFS.
usage: python3 pipeline/voiceover.py episodes/EP002-smart-fridge EP002"""
import json, re, sys, subprocess, urllib.request, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
EP, ID = pathlib.Path(sys.argv[1]), sys.argv[2]
V = ROOT/"voices"/ID; (V/"lines").mkdir(parents=True, exist_ok=True); (V/"trimmed").mkdir(exist_ok=True)
ids = json.loads((ROOT/"voices/voice-ids.json").read_text())
SPK = {"PANKO":"panko","PAST PANKO":"panko","ZIGGY":"ziggy","MR. SHELLBY":"shellby","SHELLBY":"shellby","PENNY":"penny","BEEP":"beep","FRIDGE":"beep","NARRATOR":"panko"}
pkg = (EP/"package.md").read_text()
sec = pkg.split("## 6. Voice-over Script",1)[1].split("```",2)[1]
def dur(f): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(f)],capture_output=True,text=True).stdout)
lines=[]
for raw in sec.strip().splitlines():
    m = re.match(r"\[(\d\d):(\d\d\.\d)–(\d\d):(\d\d\.\d)\] ([A-Z. ]+?)(?: \(([^)]*)\))?(?: \[([^\]]*)\])?: ?(.*)$", raw.strip())
    if not m: print("skip:", raw[:60]); continue
    spk=m[5].strip(); tag=m[7]; text=" ".join(re.findall(r'"([^"]*)"', m[8]))
    t=((f"[{tag}] " if tag else "")+text); t=re.sub(r"\[pause [\d.]+\]","...",t).strip()
    if not text.strip(): continue
    lines.append({"n":len(lines)+1,"start":int(m[1])*60+float(m[2]),"speaker":spk,"text":t})
for L in lines:
    f=V/"lines"/f"{L['n']:02d}-{SPK[L['speaker']]}.mp3"; L["file"]=str(f)
    if not f.exists():
        req=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{ids[SPK[L['speaker']]]['voice_id']}?output_format=mp3_44100_128",
            data=json.dumps({"text":L["text"],"model_id":"eleven_v3"}).encode(),method="POST",headers={"xi-api-key":"proxy-injected","Content-Type":"application/json"})
        with urllib.request.urlopen(req,timeout=180) as r: f.write_bytes(r.read())
flt="silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
t=0.0; ins=[]; parts=[]
for i,L in enumerate(lines):
    out=V/"trimmed"/(pathlib.Path(L["file"]).stem+".wav")
    subprocess.run(["ffmpeg","-v","error","-y","-i",L["file"],"-af",flt,"-ar","44100","-ac","1",str(out)],check=True)
    d=dur(out); s=max(L["start"], t+(0.15 if i else 0)); t=s+d
    L.update(placed=round(s,2), dur=round(d,2)); ins+=["-i",str(out)]; ms=int(s*1000); parts.append(f"[{i}]adelay={ms}|{ms}[a{i}]")
    print(f"{L['n']:02d} {L['speaker']:<11} plan {L['start']:5.1f} placed {s:5.1f} len {d:4.1f}  {L['text'][:50]}")
total=t+0.8
mix=";".join(parts)+";"+"".join(f"[a{i}]" for i in range(len(lines)))+f"amix=inputs={len(lines)}:normalize=0:duration=longest,apad=whole_dur={total},loudnorm=I=-14:TP=-1:LRA=11[out]"
subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",mix,"-map","[out]","-ar","48000","-ac","2",str(V/f"{ID}_vo.wav")],check=True)
(V/"lines.json").write_text(json.dumps(lines,indent=2))
print(f"total {total:.1f}s -> {V/(ID+'_vo.wav')}")
