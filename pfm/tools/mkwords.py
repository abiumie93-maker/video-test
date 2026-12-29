"""transcript.json [{text,start,end,file}] for the Republika Isey Myakie Men talk clips (fridge hook 094026, kitchen review
094158, table review 094645). Phrase bounds from energy (tools/align.py chunks), text by windowed transcription, hand-fixed
(Isey Myakie as on the label, Republika, alpha, peti ais, 36 jam), words spread by syllables."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from align import align, ROOT
A, B, C = "c261229_094026", "c261229_094158", "c261229_094645"
PH = {
 A: {
  (0.85, 1.91): "Oh, haus lah.",
  (2.54, 4.17): "Kita tengok apa menu ada.",
  (11.90, 12.60): "Ini.",
  (15.26, 16.77): "Uish, macam sedapnya ni.",
  (18.70, 19.97): "Kita cuba minum ni ya.",
 },
 B: {
  (9.07, 9.45): "Ho!",
  (11.87, 13.47): "Isey Myakie Men.",
  (14.33, 20.19): "Yang ini Republika Exclusive Perfume. Memang ramai gila lelaki-lelaki",
  (20.52, 25.83): "jantan kat luar sana, alpha kat luar sana yang pakai Republika ni, yang Isey Myakie.",
  (25.94, 26.89): "So saya pun try.",
  (27.42, 31.52): "Dan saya rasa bau dia memang ke arah lelaki-lelaki jantan.",
  (32.03, 36.77): "So dulu saya memang tak suka bau-bau yang macam ni, bau-bau yang sangat-sangat lelaki ni.",
  (37.10, 39.71): "Tapi sekarang ni semenjak kita dah beralih,",
  (40.31, 46.12): "beralih tahun ni, kita dah semakin suka perfume-perfume yang lebih kelakian macam ni.",
  (46.65, 52.58): "So perfume ni dia memang diinspirasikan untuk lelaki-lelaki alpha kat luar sana. Dan memang perfume",
  (52.66, 55.37): "ni bila korang pakai, insyaAllah projection dia",
  (55.84, 59.95): "dan longevity dia akan bertahan lebih daripada 5 jam. Itu yang for sure.",
  (60.36, 61.44): "So yang ni kalau korang dapat",
  (61.55, 65.88): "perfume ni, korang kena letak dalam peti ais sekurang-kurangnya 36 jam.",
  (66.32, 71.89): "Kenapa korang rasa kena letak perfume baru yang beli, perfume yang korang baru beli?",
  (72.26, 73.15): "Kenapa korang rasa",
  (73.31, 77.26): "kita kena letak perfume yang baru korang beli dekat dalam peti ais? Siapa tahu, cuba drop komen.",
 },
 C: {
  (19.26, 19.82): "Ho!",
  (20.83, 21.13): "Memang sedap.",
  (22.87, 24.06): "Republika daripada",
  (26.34, 28.87): "Exclusive Republika Perfume daripada",
  (30.49, 34.80): "memang sedap perfume daripada Isey Myakie, Exclusive Republika",
  (35.39, 35.78): "Perfume ni.",
  (36.60, 41.82): "So kalau korang memang lelaki-lelaki alpha kat luar sana yang mencari perfume yang harga berbaloi,",
  (43.45, 45.10): "korang boleh dapatkan Isey Myakie.",
  (45.60, 46.07): "Memang sedap.",
  (48.49, 50.66): "Untuk lelaki alpha sahaja.",
 },
}
out = []
for clip, ph in PH.items():
    for (a, b), t in ph.items():
        for w, s, e in align(clip, a - .02, b + .02, t):
            out.append(dict(text=w, start=s, end=e, file=clip))
out.sort(key=lambda w: (w["file"], w["start"]))
json.dump(out, open(os.path.join(ROOT, "transcript.json"), "w"), ensure_ascii=False, indent=0)
if __name__ == "__main__" and "-v" in sys.argv:
    for clip in PH:
        print("=====", clip)
        print("  ".join(f"{w['text']}|{w['start']:.2f}" for w in out if w["file"] == clip))
print(len(out), "words")
