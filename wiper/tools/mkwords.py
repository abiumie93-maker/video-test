"""assets/tr_<clip>.json (hyperframes transcribe, word level) -> transcript.json [{text,start,end,file}] with spelling fixes.
Silent b-roll clips (whisper hallucinated "Terima kasih kerana menonton") are skipped."""
import json, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {"c251110_173444", "c251110_173453", "c251110_173458", "c251110_173642", "c251110_174021", "c251110_174155",
        "c251110_174259", "c251110_174402", "c261116_193115", "c261119_123412", "c261222_225314", "c261222_225320"}
FIX = {"Azia": "Axia", "Azia,": "Axia,", "Azia.": "Axia.", "Wash": "wife", "Wife": "wife", "produal": "Perodua",
       "protobersona.": "Proton Persona.", "persona,": "Persona,", "persona": "Persona", "Persona": "Persona", "Kabir": "beg",
       "Kuling": "kuning", "Bay": "beg", "Kuning": "kuning", "bag": "beg", "beli": "beg", "sirap": "spray", "Lomok": "memang",
       "Setel": "settle", "Aproof.": "approved!", "APROVE!": "approved!", "Approved!": "approved!", "approve": "approved!",
       "baca": "buat", "clip": "klip", "tolong": "tolak", "terjabut": "tercabut", "proton": "Proton", "persona.": "Persona.",
       "geridaku,": "cermin,"}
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
