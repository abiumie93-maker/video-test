"""assets/tr_<clip>.json (hyperframes transcribe, word level) -> transcript.json [{text,start,end,file}] with spelling fixes.
Silent b-roll clips (whisper hallucinated "Terima kasih kerana menonton") are skipped."""
import json, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {"c261218_161527", "c261218_161701", "c261218_161749", "c261218_161857", "c261218_164114"}
FIX = {"GojoDoc": "GOOJODOQ", "VideoDoc": "GOOJODOQ", "half": "health", "sekatus": "seratus", "bihijau": "hijau",
       "berribu-ribu": "beribu-ribu", "AutoCut": "auto-cut", "anda": "andai", "bernampak": "nampak", "Kuning": "kuning",
       "sepuluh": "sembilan puluh", "persen.": "peratus."}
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
