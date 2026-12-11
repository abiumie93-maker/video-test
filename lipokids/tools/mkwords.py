"""assets/w_<clip>.json (whisper.cpp -ml 1 -sow -oj) -> transcript.json [{text,start,end,file}], words merged.
FIX maps misheard words; python3 tools/mkwords.py [--show clip...]"""
import json, glob, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIX = {"LiPo": "Lipo", "lepokis": "Lipo-Kids", "lepokit": "Lipo-Kids", "lepokit?": "Lipo-Kids?", "leporkit": "Lipo-Kids",
       "Leporkit?": "Lipo-Kids?", "Leporkit.": "Lipo-Kids.", "lepukis": "Lipo-Kids", "Leopard": "Lipo", "lipo-case": "Lipo-Kids",
       "sici": "sachet", "sece": "sachet", "kunil": "kuning", "Bay": "beg", "nutrin": "nutrien", "masin": "masa", "piah": "Pia",
       "Rokali,": "brokoli,", "Kids,": "Kids,", "sehat": "sihat"}
out = []
for f in sorted(glob.glob(os.path.join(ROOT, "assets", "w_*.json"))):
    clip = os.path.basename(f)[2:-5]
    segs = json.load(open(f))["transcription"]
    for s in segs:
        t = s["text"]
        a, b = s["offsets"]["from"] / 1000, s["offsets"]["to"] / 1000
        if not t.strip() or re.fullmatch(r"\s*\[.*\]\s*", t):
            continue
        if out and out[-1]["file"] == clip and not t.startswith(" ") and out[-1]["end"] >= a - .02:
            out[-1]["text"] += t.strip(); out[-1]["end"] = b
        else:
            out.append(dict(text=t.strip(), start=round(a, 2), end=round(b, 2), file=clip))
for w in out:
    w["text"] = FIX.get((w["file"], w["text"]), FIX.get(w["text"], w["text"]))
json.dump(out, open(os.path.join(ROOT, "transcript.json"), "w"), ensure_ascii=False, indent=0)
if "--show" in sys.argv:
    for c in sys.argv[sys.argv.index("--show") + 1:]:
        ws = [w for w in out if w["file"] == c]
        line, t0 = [], None
        for w in ws:
            if t0 is None: t0 = w["start"]
            line.append(f'{w["text"]}')
            if w["text"].endswith((".", "?", "!")) or len(line) >= 14:
                print(f'{c} {t0:6.2f}-{w["end"]:6.2f} ' + " ".join(line)); line, t0 = [], None
        if line: print(f'{c} {t0:6.2f}-{ws[-1]["end"]:6.2f} ' + " ".join(line))
        print()
