"""assets/tr_<clip>.json (hyperframes transcribe, word level) -> transcript.json [{text,start,end,file}] with spelling fixes.
Silent b-roll clips (whisper hallucinated "Terima kasih kerana menonton") are skipped."""
import json, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = set()
FIX = {"liposi": "Lipo-C", "lepasi": "Lipo-C", "light": "Lipo-C", "posi.": "", "posi": "", "Narinam,": "Narinar,",
       "narina": "Narinar", "bakut": "barcode", "orin": "oren", "Detiru": "ditiru", "detiru": "ditiru", "detiru,": "ditiru,",
       "tes": "test", "scan": "scam", "FG": "EFGEE", "Pak": "beg", "Kuning.": "kuning.", "teripu": "tertipu",
       "improve": "improved", "busier": "beza", "Improve": "Improved", "Kut,": "", "kala,": "", "lekat,": "",
       "liposy": "Lipo-C", "liposy,": "Lipo-C,", "Liposy": "Lipo-C", "liposid": "Lipo-C", "Narina": "Narinar", "Narina.": "Narinar.",
       "pgmall.com": "@pgmail.com", "gmail.com": "@gmail.com", "perintip": "printed", "bag": "beg", "bodoh": "", "betullah": ""}
# word fixes at one moment only (clip, source second) -> text
FIXAT = {("c261223_003158", 156.4): "pekat", ("c261223_003158", 161.8): "pekat.", ("c261223_003158", 56.9): "rasa,",
         ("c261223_003158", 117.1): "Lipo-C", ("c261223_003158", 55.5): "", ("c261223_003158", 72.9): "amalkan",
         ("c261223_023708", 42.1): "", ("c261223_023708", 48.5): ""}
# words the transcriber dropped: (clip, text, start, end)
EXTRA = [("c261223_023708", "mengarut.", 124.55, 124.9)]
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
