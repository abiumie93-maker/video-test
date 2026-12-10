"""Build transcript.json (word timings for the one-word captions) from tools/words.tsv (whisper medium, per phrase),
with spelling fixes and hand-placed words where whisper misheard.  python3 tools/mktranscript.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIP = "c000133"
FIX = {"kudulu": "epidural", "bagian": "bahagian", "dokter": "doktor", "ujung": "hujung", "kebahagiaan.": "kebas-kebas.",
       "setak": "start", "teramal": "Tramal", "pesan": "order", "was": "wife", "suakan": "suapkan", "KBG": "KPJ", "Sarban.": "Seremban.",
       "Dokternya": "Doktornya", "jururawatnya": "nursenya", "bawa": "apa", "beroperasi,": "operasi,", "Semut-semutlah.": "semut-semut!",
       "sedarlah": "sedar!", "menggigil": "menggigil..."}
# (from, to) source windows whose words are replaced by ADD
DROP = [(3.3, 4.7), (48.3, 49.6), (51.3, 52.7), (87.4, 87.9), (41.4, 41.5)]
ADD = [(3.40, "operate"), (4.05, "kaki."),
       (48.42, "Dia"), (48.62, "akan"), (48.85, "rasa"), (49.10, "panas!"),
       (51.78, "dia"), (51.95, "akan"), (52.15, "rasa"), (52.64, "kebas-kebas,"),
       (87.47, "doktor"), (87.81, "bius"), (41.42, "dalam")]
words = []
for ln in open(os.path.join(ROOT, "tools", "words.tsv")):
    c, a, b, t = ln.rstrip("\n").split("\t")
    a, b = float(a), float(b)
    if any(x <= a < y for x, y in DROP):
        continue
    words.append((a, b, FIX.get(t, t)))
words += [(a, a + .2, t) for a, t in ADD]
words.sort()
out = [dict(text=t, start=round(a, 2), end=round(b, 2), id=f"{CLIP}_{a:.2f}_{i}", file=CLIP) for i, (a, b, t) in enumerate(words)]
json.dump(out, open(os.path.join(ROOT, "transcript.json"), "w"), indent=0, ensure_ascii=False)
print(len(out), "words")
