"""assets/tr_<clip>.json (hyperframes transcribe, word level) -> transcript.json [{text,start,end,file}] with spelling fixes.
Silent b-roll clips (whisper hallucinated "Terima kasih kerana menonton") are skipped."""
import json, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {"c261222_154520", "c261222_155437", "c261222_161118"}
FIX = {"seletip": "selotip", "seletip,": "selotip,", "sellotip": "selotip", "sellotip,": "selotip,", "sepelekat": "pelekat",
       "istri": "isteri", "bag": "beg", "approve!": "approved!", "Aproof,": "approved!", "pertik?": "penting?",
       "taca": "touch-up", "cekak!": "check out!", "sambil": "sampai", "zemin,": "seminit,", "seter": "settle",
       "gas": "guys", "muda": "mudah", "kombo": "combo", "lalu": "lepas", "pelapis": "pembalut"}
out = []
for f in sorted(glob.glob(os.path.join(ROOT, "assets", "tr_*.json"))):
    clip = os.path.basename(f)[3:-5]
    if clip in SKIP:
        continue
    d = json.load(open(f))
    for w in (d if isinstance(d, list) else d["words"]):
        t = FIX.get(w["text"], w["text"])
        out.append(dict(text=t, start=round(w["start"], 2), end=round(w["end"], 2), file=clip))
json.dump(out, open(os.path.join(ROOT, "transcript.json"), "w"), ensure_ascii=False, indent=0)
print(len(out), "words")
