"""assets/tr_<clip>.json (npx hyperframes transcribe, word level) -> transcript.json [{text,start,end,file}].
FIX maps misheard words.  python3 tools/mkwords.py [--show clip...]"""
import json, glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIX = {"race": "fun", "sambangan": "semangat", "sawat-sawat": "semangat", 
       "perapa,": "paling", "bad": "beg"}
out = []
for f in sorted(glob.glob(os.path.join(ROOT, "assets", "tr_*.json"))):
    clip = os.path.basename(f)[3:-5]
    d = json.load(open(f))
    for w in (d if isinstance(d, list) else d["words"]):
        t = w["text"].strip()
        if not t: continue
        out.append(dict(text=FIX.get(t, t), start=round(w["start"], 2), end=round(w["end"], 2), file=clip))
json.dump(out, open(os.path.join(ROOT, "transcript.json"), "w"), ensure_ascii=False, indent=0)
if "--show" in sys.argv:
    for c in sys.argv[sys.argv.index("--show") + 1:]:
        print(" ".join(f'{w["text"]}[{w["start"]}]' for w in out if w["file"] == c))
