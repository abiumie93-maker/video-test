"""assets/tr_<clip>.json (hyperframes transcribe, word level) -> transcript.json [{text,start,end,file}] with spelling fixes."""
import json, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIX = {"Ward": "Wad", "Anggerik.": "Anggerik.", "Jurul": "juru", "Israe,": "X-ray,", "Gad,": "guard,", "Dr.": "doktor", "Beus": "bius",
       "otot-ot": "OT,", "istri": "isteri", "BCN": "BSN", "Takafol.": "Takaful.", "Takafol": "Takaful", "perhargaan": "penghargaan",
       "Abang": "abang", "Prof": "Prof", "Prof,": "Prof,"}
SKIP = {("c1211_192843", 16.87), ("c1211_192843", 26.24)}   # "Minculkan", 2nd "pembedahan"
out = []
for f in sorted(glob.glob(os.path.join(ROOT, "assets", "tr_*.json"))):
    clip = os.path.basename(f)[3:-5]
    d = json.load(open(f))
    for w in (d if isinstance(d, list) else d["words"]):
        t = FIX.get(w["text"], w["text"])
        if any(clip == c and abs(w["start"] - t0) < .02 for c, t0 in SKIP):
            continue
        if t:
            out.append(dict(text=t, start=round(w["start"], 2), end=round(w["end"], 2), file=clip))
json.dump(out, open(os.path.join(ROOT, "transcript.json"), "w"), ensure_ascii=False, indent=0)
print(len(out), "words")
