"""transcript.json [{text,start,end,file}] for the White Tomato talk clips.
whisper.cpp spread words evenly (drift up to 4 s), so: phrase bounds from energy (tools/phr.py -> assets/ph_<clip>.json, each
phrase transcribed alone), the text below written from those + the full transcripts with spelling fixed (OxyEnergy,
White Tomato, cecair, Mall, supplement), and the words spread over each phrase's speech chunks (tools/align.py)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from align import align, ROOT
PH = {
 "wa": {
  (11.93, 18.82): "Berita baik kepada peminat-peminat OxyEnergy. Sekarang OxyEnergy dah ada produk baru. Baru tak barulah. Sebenarnya saya yang baru tahu.",
  (19.40, 19.99): "Kita sekarang ini",
  (20.00, 25.98): "OxyEnergy sekarang ini dah ada produk White Tomato sendiri. Yang ini campuran dengan delima dan juga Vitamin C.",
  (26.35, 28.55): "So dekat sini dia ada rasa White Tomato,",
  (28.93, 31.21): "campur Vitamin C, campur dengan Mixed Berry Blend.",
  (31.61, 32.95): "So kita cuba rasa sekejap. Bismillah.",
  (35.94, 36.31): "Mmm,",
  (36.65, 37.08): "sedapnya!",
  (37.51, 39.55): "Dan ramai yang cakap kalau minum sejuk lagi sedap.",
  (43.81, 48.14): "So dalam ni ada White Tomato, ada Vitamin C, ada Mixed Berry,",
  (49.23, 51.00): "ada Mixed Berry Blend, ada",
  (51.52, 53.02): "pomegranate, pomegranate iaitu delima,",
  (53.03, 54.08): "dan juga dia ada",
  (56.80, 59.82): "dan juga dia ada Niacinamide yang mana semua bahan-bahan",
  (60.03, 62.73): "yang mana semua bahan-bahan ni membantu untuk",
  (64.24, 65.08): "kelembapan kulit,",
  (66.19, 68.25): "tona, membantu untuk, membantu untuk",
  (72.60, 77.26): "membantu untuk masalah kulit yang tak sekata dan juga membantu sunblock daripada dalam.",
  (77.68, 80.34): "So sunscreen kita pakai kat luar, yang ni adalah daripada dalam.",
  (80.71, 83.55): "So kalau korang nak amalkan, amalkan sebelum raya, insyaAllah",
  (83.92, 86.69): "selepas 2 bulan korang akan nampak perubahan yang lebih baik.",
  (90.67, 91.86): "So kalau korang nak raya tahun ni,",
  (92.89, 100.29): "raya tahun ni mesti nak nampak lebih berseri kan? So korang amalkan OxyEnergy ni satu hari satu sachet selama sebulan,",
  (105.69, 106.83): "Raya tinggal lagi dua bulan ya.",
  (110.11, 116.30): "Raya tinggal lagi dua bulan setengah aje lagi. Korang mesti nak kulit yang berseri kan? Jangan lupa amalkan OxyEnergy White Tomato ni sekarang.",
  (116.66, 118.78): "Dapatkan package dengan Collagen.",
  (119.12, 121.87): "So semua package ni dia membantu untuk pencerahan.",
  (130.12, 138.09): "Semua yang ada di depan korang ni membantu untuk pencerahan kulit daripada dalam, dan juga membantu kulit yang tak sekata, dan juga membantu kelembapan kulit",
  (138.43, 138.95): "daripada dalam.",
  (139.32, 141.69): "So kalau korang nak amalkan, korang amalkan satu",
  (142.03, 143.20): "sachet satu. Itu saja.",
  (144.58, 146.65): "Kalau korang nak amalkan, pastikan korang amalkan ni.",
  (148.35, 152.09): "Pastikan korang amalkan White Tomato satu hari sekali selepas sarapan.",
  (156.23, 159.05): "Jangan lupa dapatkan OxyEnergy White Tomato korang sekarang!",
 },
 "wb": {
  (12.89, 15.87): "Khalid, saya dah beli dah White Tomato.",
  (16.43, 20.80): "Khalid, saya dah beli dah OxyEnergy White Tomato. Tapi kenapa dalam bentuk serbuk, eh?",
  (21.23, 22.85): "So sekarang ni saya nak tunjukkan korang",
  (23.21, 26.27): "White Tomato yang original, dia bukan dalam bentuk serbuk, okey?",
  (30.75, 35.48): "Sekarang ni saya nak tunjukkan korang White Tomato yang original, dia dalam bentuk apa sebenarnya? Korang tengok betul-betul.",
  (38.61, 42.28): "White Tomato yang original, dia hanya dalam bentuk cecair",
  (42.95, 44.24): "yang OxyEnergy punya.",
  (46.68, 47.47): "So kalau korang beli",
  (48.67, 50.44): "yang bukan cecair yang macam ni,",
  (50.84, 52.34): "bermakna korang dah kena tipu.",
  (53.23, 53.87): "So hati-hati,",
  (54.49, 57.92): "sebab sekarang ni White Tomato ni dia tengah trending. So bila tengah trending,",
  (58.24, 58.88): "ramai seller,",
  (59.67, 62.14): "ramai seller-seller yang akan cuba menipu korang.",
  (62.57, 66.41): "So pastikan duit yang korang spend untuk kesihatan, ataupun",
  (67.04, 72.16): "duit yang korang spend untuk kesihatan, terutamanya benda-benda yang masuk badan macam ni, pastikan korang dapatkan yang original.",
  (72.57, 73.41): "Kalau korang nak pasti,",
  (74.17, 75.77): "kalau korang nak tahu dia original ataupun tak,",
  (76.12, 84.17): "dekat TikTok korang akan tengok kat situ ada tulis Mall. Yang mana ada tulis Mall, yang itu sahaja yang authorised. Ataupun yang itu sahaja yang original.",
  (85.76, 87.61): "Ataupun korang tengok dekat beg kuning yang saya letak ni,",
  (87.97, 90.10): "yang ini memang original daripada OxyEnergy.",
  (90.52, 92.48): "So pastikan korang dapatkan yang original supaya",
  (93.19, 96.95): "korang tak kena tipu dan juga supaya badan korang tak",
  (97.47, 99.73): "supaya badan korang tak mudarat disebabkan",
  (100.08, 100.95): "pengambilan-pengambilan",
  (101.77, 104.28): "supplement yang tak original. So hati-hati guys.",
  (105.43, 107.62): "Kalau korang nak dapatkan OxyEnergy ni, korang check dekat",
  (107.95, 108.39): "beg kuning.",
 }}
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
