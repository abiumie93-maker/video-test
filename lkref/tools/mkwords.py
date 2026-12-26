"""assets/tr_<clip>.json (hyperframes transcribe, word level) -> transcript.json [{text,start,end,file}] with spelling fixes.
Silent b-roll clips (whisper hallucinated "Terima kasih kerana menonton") are skipped."""
import json, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {"lv26"}
FIX = {"entiti": "ETT", "sese-se7": "7", "jagitan": "jangkitan", "hukuman": "", "SPO2-nya": "SpO2-nya", "lipo": "Lipo", "kids": "Kids",
       "kids.": "Kids.", "kids,": "Kids,", "lepokit": "Lipo Kids", "keajian,": "kajian,", "batu,": "batuk,", "sesema,": "selsema,",
       "Cdan": "C dan", "Edan": "E dan", "tumiri,": "turmeric,", "Leopard": "Lipo", "punya": "kuning", "ihtiar": "ikhtiar", "aktiviti,": "antibiotik,"}
# word fixes at one moment only (clip, source second) -> text
FIXAT = {}
# words the transcriber dropped: (clip, text, start, end)
EXTRA = []
out = []
for f in sorted(glob.glob(os.path.join(ROOT, "assets", "tr_*.json"))):
    clip = os.path.basename(f)[3:-5]
    if clip in SKIP:
        continue
    d = json.load(open(f))
    for w in (d if isinstance(d, list) else d["words"]):
        t = FIXAT.get((clip, round(w["start"], 1)), FIX.get(w["text"], w["text"]))
        if not t:
            continue
        out.append(dict(text=t, start=round(w["start"], 2), end=round(w["end"], 2), file=clip))
out += [dict(text=t, start=a, end=b, file=c) for c, t, a, b in EXTRA]
json.dump(out, open(os.path.join(ROOT, "transcript.json"), "w"), ensure_ascii=False, indent=0)
print(len(out), "words")
