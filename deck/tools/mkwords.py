"""assets/tr_<clip>.json (hyperframes transcribe, word level) -> transcript.json [{text,start,end,file}] with spelling fixes."""
import json, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIX = {"bag": "beg", "Back": "beg", "belakang": "beg", "cekok": "checkout", "flat": "floor", "kala": "color", "kala-kala": "kala-kala",
       "pijak.": "pijak.", "penama": "penama", "tax": "tak"}
out = []
for f in sorted(glob.glob(os.path.join(ROOT, "assets", "tr_*.json"))):
    clip = os.path.basename(f)[3:-5]
    d = json.load(open(f))
    for w in (d if isinstance(d, list) else d["words"]):
        t = FIX.get(w["text"], w["text"])
        if t:
            out.append(dict(text=t, start=round(w["start"], 2), end=round(w["end"], 2), file=clip))
json.dump(out, open(os.path.join(ROOT, "transcript.json"), "w"), ensure_ascii=False, indent=0)
print(len(out), "words")
