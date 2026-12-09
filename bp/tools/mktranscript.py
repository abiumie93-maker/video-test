"""Build transcript.json (word list with per-clip 'file') from whisper word timings of the used segments
(scratch words.tsv: clip, start, end, text) + manual fixes. Words whisper could not hear reliably are hand-placed."""
import json, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = [l.rstrip("\n").split("\t") for l in open(sys.argv[1]) if l.strip()]
FIX = {  # (clip, start) -> text  (None = drop: hallucination / unsure)
    ("c111125", 2.46): None, ("c111125", 3.00): None, ("c111125", 3.24): None,
    ("c111125", 5.26): "Korang", ("c111125", 11.95): "tekanan", ("c111125", 13.27): "Nurse", ("c111125", 14.38): "MA",
    ("c111125", 15.81): "Cik", ("c111125", 19.95): "cek.", ("c111125", 24.89): "Kenapa?", ("c111125", 27.77): None,
    ("c111125", 34.12): None, ("c111125", 34.65): None, ("c111125", 35.10): None, ("c111125", 35.63): None, ("c111125", 48.29): "go!", ("c111125", 178.72): "135/84.",
    ("c111546", 28.55): "Satu!", ("c111546", 47.66): "Dua!", ("c111546", 67.50): "Tiga!", ("c111546", 87.51): "Empat!",
    ("c111546", 87.77): None, ("c111546", 108.35): "Lima!", ("c111546", 128.57): None, ("c111546", 152.25): "Tujuh!",
    ("c111546", 175.17): "Lapan!", ("c111546", 175.39): None, ("c111546", 175.61): None, ("c111546", 198.08): None,
    ("c111546", 199.99): "Sembilan!", ("c111546", 226.46): None, ("c111546", 228.64): "Sepuluh!",
    ("c111546", 231.11): "10", ("c111834", 73.29): "164/92",
    ("c111834", 84.09): "dia", ("c111834", 87.58): "minit", ("c111834", 88.47): "minit,", ("c111834", 90.67): None,
    ("c111834", 92.78): None, ("c111834", 93.07): None, ("c111834", 93.56): None, ("c111834", 93.68): None, ("c111834", 93.80): None,
    ("c111834", 94.90): "tekanan darah,", ("c111834", 95.97): "dapat", ("c111834", 96.27): "tekanan darah",
    ("c111834", 123.26): "Dr.Beat", ("c111834", 123.56): None, ("c111834", 124.52): "Sinocare", ("c111834", 124.97): "GA-3",
    ("c111834", 125.37): None, ("c111834", 126.72): "glucometer", ("c111834", 128.07): "BP", ("c111834", 130.45): None,
    ("c111834", 130.62): None, ("c111834", 134.46): None, ("c111834", 134.63): "daripada video", ("c111834", 135.64): None, ("c111834", 144.48): "Approved!",
}
# words whisper missed/garbled: hand-placed (clip, start, end, text)
ADD = [("c111546", 128.47, 128.95, "Enam!"), ("c111125", 35.08, 35.37, "bacaan"), ("c111125", 35.37, 35.70, "tekanan"), ("c111125", 35.70, 36.0, "darah"),
       ("c111834", 14.95, 15.28, "Korang"), ("c111834", 15.28, 15.49, "rasa"), ("c111834", 15.49, 15.81, "berapa"),
       ("c111834", 15.81, 16.17, "tekanan"), ("c111834", 16.17, 16.56, "darah"), ("c111834", 16.56, 17.1, "saya?")]
skip_clip = {("c111834", lo) for lo in ()}
out = []
for c, a, b, t in rows:
    a, b = float(a), float(b)
    if c == "c111834" and 14.9 <= a < 17.2:      # garbled, replaced by ADD
        continue
    if c == "c111834" and a < 14.9:               # segment not used
        continue
    if c == "c111546" and (128.9 < a < 133.5 or 152.9 < a < 156 or 199.9 < a < 207.5):   # talk after counts 6/7/9: hand-placed (ADD2)
        continue
    k = (c, round(a, 2))
    if k in FIX:
        t = FIX[k]
        if t is None:
            continue
    out.append((c, a, b, t.strip('"*()')))
ADD2 = [(131.16, "korang"), (131.45, "tak"), (131.62, "like"), (131.85, "video"), (132.05, "ni,"), (132.22, "siap"), (132.42, "korang!"),
        (153.22, "Dah"), (153.42, "like"), (153.6, "dulu?"), (154.62, "Like"), (154.85, "sekarang!"),
        (200.45, "guys,"), (200.75, "satu"), (200.98, "lagi."), (202.62, "Tolong"), (202.95, "like!"), (204.3, "Tolong,"), (204.5, "saya"),
        (204.68, "buat"), (204.85, "video"), (205.0, "ni"), (205.1, "khas"), (205.25, "untuk"), (205.42, "korang."), (206.2, "Tolong"), (206.5, "like!")]
ADD += [("c111546", t, round(t + .2, 2), x) for t, x in ADD2] + [("c111546", 199.65, 200.4, "Sembilan!")]
out += ADD
out.sort(key=lambda r: (r[0], r[1]))
words = [dict(text=t, start=round(a, 3), end=round(b, 3), id=f"{c}_{a}_{i}", file=c) for i, (c, a, b, t) in enumerate(out)]
json.dump(words, open(os.path.join(ROOT, "transcript.json"), "w"), indent=0, ensure_ascii=False)
print(len(words), "words")
