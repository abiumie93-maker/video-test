"""speech phrases (chunks joined over gaps < GAP) of a talk clip, each transcribed on its own -> assets/ph_<clip>.json
[{s, e, text}]: exact phrase bounds for cutting; words inside a phrase are spread by syllables (mkwords.py)."""
import json, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from align import chunks, ROOT
GAP = .32
clip, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
C = chunks(clip, a, b)
P = []
for s, e in C:
    if P and s - P[-1][1] < GAP:
        P[-1][1] = e
    else:
        P.append([s, e])
out_p = os.path.join(ROOT, "assets", f"ph_{clip}.json")
old = json.load(open(out_p)) if os.path.exists(out_p) else []
old = [p for p in old if not (a <= p["s"] < b)]
tmp = tempfile.mkdtemp()
for s, e in P:
    if e - s < .15:
        continue
    w = os.path.join(tmp, "a.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s - .05), "-t", str(e - s + .1), "-i", os.path.join(ROOT, "assets", f"a_{clip}.wav"),
                    "-ac", "1", "-ar", "16000", "-af", "adelay=600,apad=pad_dur=1", w], check=True)
    for f in ("transcript.json",):
        if os.path.exists(os.path.join(tmp, f)):
            os.remove(os.path.join(tmp, f))
    subprocess.run(["npx", "hyperframes@0.9.79", "transcribe", w, "--model", "medium", "--language", "ms"], capture_output=True)
    try:
        d = json.load(open(os.path.join(tmp, "transcript.json")))
        t = " ".join(x["text"] for x in (d if isinstance(d, list) else d["words"]))
    except Exception:
        t = "?"
    print(f"{s:7.2f}-{e:7.2f}  {t}", flush=True)
    old.append(dict(s=round(s, 2), e=round(e, 2), text=t))
old.sort(key=lambda p: p["s"])
json.dump(old, open(out_p, "w"), ensure_ascii=False, indent=0)
