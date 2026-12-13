"""assets/tr_<clip>.json (hyperframes transcribe, word level) -> transcript.json [{text,start,end,file}] with spelling fixes."""
import json, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIX = {"bag": "beg", "Back": "beg", "bad": "beg", "cooling": "kuning", "belakang": "beg", "cekok": "checkout", "tax": "tak",
       "liposi": "Lipo-C", "liposir": "Lipo-C", "lipos": "Lipo-C", "sece": "sachet", "cc": "sachet", "suplimen": "supplement",
       "sublimen": "supplement", "penyarapan": "penyerapan", "mersera": "mesra", "dokter": "doktor", "Doa": "Doakan", "akan": "akan",
       "Aprove!": "Approved!", "improve": "improved", "cita": "cipta"}
out = []
for f in sorted(glob.glob(os.path.join(ROOT, "assets", "tr_*.json"))):
    clip = os.path.basename(f)[3:-5]
    d = json.load(open(f))
    for w in (d if isinstance(d, list) else d["words"]):
        t = FIX.get(w["text"], w["text"])
        if len(t) > 1 and t[0] == "C" and t[1].islower() and out and out[-1]["text"].lower() == "vitamin":
            t = "C " + t[1:]                       # whisper glued "vitamin C" to the next word ("Cbadan")
        if clip == "c1213_181542" and t == "akan" and abs(w["start"] - 98.40) < .05:
            continue                               # "Doa akan" -> "Doakan"
        if t:
            out.append(dict(text=t, start=round(w["start"], 2), end=round(w["end"], 2), file=clip))
json.dump(out, open(os.path.join(ROOT, "transcript.json"), "w"), ensure_ascii=False, indent=0)
print(len(out), "words")
