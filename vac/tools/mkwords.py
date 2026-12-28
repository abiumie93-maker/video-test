"""transcript.json [{text,start,end,file}] for the Hetch vacuum talk clips (vc story, va setup, vb result, vd result+price).
Outdoor wind + vacuum noise: phrase bounds from energy (tools/phr.py -> assets/ph_<clip>.json), text from the full-clip
transcripts (tr/, hand-fixed: Hetch, bau busuk, kulat, hujan, RM280, beg kuning), words spread by syllables (tools/align.py)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from align import align, ROOT
PH = {
 "vc": {
  (0.88, 3.57): "Aduh, kereta saya bau busuk guys, jadi balik.",
  (4.21, 6.99): "So saya ingat kereta ni dah okay, rupa-rupanya jadi balik.",
  (7.33, 8.47): "So saya letak kereta dekat bawah",
  (9.05, 11.08): "tempat yang sentiasa hujan, sekarang ni musim kan.",
  (11.65, 14.34): "So bila saya perasan, masuk dalam kereta bau busuk sangat.",
  (15.03, 19.01): "Sebab dah lama. Lepas tu bila buka bawah ni, sini dah basah, tengok ni.",
  (19.60, 20.52): "Dah naik kulat.",
  (21.60, 22.14): "Bila tekan,",
  (22.62, 23.01): "basah",
  (23.84, 24.60): "tangan saya.",
  (30.03, 32.69): "Sedih, tapi kita kena cuci juga sebab bau dah busuk sangat.",
  (33.10, 34.16): "Nasib baiklah saya ada",
  (34.92, 38.25): "Hetch vacuum ni, yang ni memang boleh guna untuk dry dengan clean.",
  (39.48, 40.16): "Dry dengan wet.",
  (40.35, 40.93): "So kita try pakai.",
  (41.20, 42.24): "Saya dah pakai tadi",
  (42.58, 43.77): "sebelah sana, memang",
  (44.40, 47.66): "air dia memang coklat, korang boleh tengok gambar kat situ. Jadi yang ni kita akan cuba.",
 },
 "va": {
  (0.19, 2.38): "Kalau korang nak pakai untuk yang wet,",
  (2.78, 3.47): "korang pakai kepala macam ni.",
  (4.07, 6.07): "Yang kepala, bahagian dalam tu korang buang.",
  (6.40, 6.81): "Keluarkan.",
  (7.36, 8.10): "So masukkan je.",
  (9.91, 11.01): "So dia akan jadi macam ni lah bentuk dia.",
  (12.32, 14.15): "Nah, dah jadi bentuk macam ni. Kita on sajalah.",
 },
 "vb": {
  (19.07, 20.21): "Kita tengok hasil dia.",
  (21.24, 22.06): "Dapatan kita.",
  (25.41, 26.64): "Nampak tak?",
  (28.59, 31.56): "Ini adalah air daripada air hujan,",
  (32.06, 37.43): "air hujan yang masuk dalam kereta saya. Saya pun tak tahu dia masuk ikut celah mana. Hari tu kan dah selesai lah.",
  (38.20, 39.93): "Tapi alang-alang tu kita deep clean terus lah.",
  (41.64, 42.39): "What do you say guys?",
  (47.50, 49.24): "Kita deep clean sekali.",
  (57.54, 60.81): "So sedutan dia memang kuat gila.",
  (61.00, 62.01): "So kalau korang nak pakai,",
  (62.46, 63.36): "korang boleh pakai,",
  (63.53, 65.51): "korang boleh guna untuk dalam rumah,",
  (65.95, 67.78): "untuk vacuum kereta, untuk vacuum",
  (68.14, 68.68): "semua tempat lah.",
  (69.01, 71.96): "So korang boleh pakai wet, wet vacuum,",
  (72.46, 74.60): "dry vacuum dengan blower.",
  (75.16, 77.40): "So kalau blower, korang cucuk di bahagian depan.",
  (78.10, 80.02): "So bahagian depan ni dia akan jadi blower untuk angin.",
  (80.74, 83.34): "So kalau korang nak dapatkan yang ni, pastikan dia Hetch vacuum,",
  (83.99, 84.86): "korang nak dapatkan dekat",
 },
 "vd": {
  (5.27, 6.26): "Walaupun saya",
  (6.89, 8.96): "baru sedut sekali sahaja,",
  (10.41, 12.32): "awak boleh nampak air dia.",
  (13.36, 16.15): "So memang dia terbuktilah berkesan",
  (16.63, 17.77): "untuk sedut-sedut air dalam ni.",
  (18.13, 20.68): "Nanti saya akan cuci lagi, saya akan bilas lagi guna ni.",
  (21.24, 22.38): "So kalau korang ada yang ni,",
  (23.21, 24.18): "tahun lepas saya dah kena dah.",
  (24.52, 25.85): "So saya upah orang",
  (26.44, 27.16): "untuk tolong cuci kan.",
  (27.51, 29.97): "So upah dia RM280",
  (30.55, 30.92): "untuk",
  (31.89, 33.93): "seat kereta, bukan, untuk bawah sahaja.",
  (34.51, 36.14): "So saya rasa memang",
  (36.55, 37.72): "agak mahal. Dan yang ni",
  (38.26, 39.41): "harganya separuh daripada tu.",
  (39.50, 41.81): "So kalau korang nak dapatkan, saya letak kat beg kuning.",
  (42.91, 44.26): "Korang boleh check dekat beg kuning.",
  (44.48, 45.51): "Doakan saya.",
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
