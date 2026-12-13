# vitc/ — Narinar LIPO-C (liposomal vitamin C, improved formula, 10 sachet), 3 video (2026-12-13)

Brief: "Buatkan 3 video narinar liposomal Vitamin C.. Guna konsep yang sama" (konsep sikat/deck): talking head bercerita,
b-roll penuh + b-roll DI BELAKANG dia (cutout mediapipe, `X.behind`), kad artikel (`proof`, latar talking head di-blur),
kapsyen BM, SFX, muzik ORIGINAL (`tools/music.py`, tiada sampel), kad beg kuning + FOLLOW @khalidkacak.

| Video | Cerita | Suara dari | Muzik |
|---|---|---|---|
| v1 `VITC_1_LepasOperasi` | hook katil hospital "Dah keluar dah OT" → lepas operasi kaki 3 hari (tongkat di belakang) → jaga luka / infeksi → 1) collagen + vitamin C (kad artikel) → liposomal, 1 sachet 2 hari sekali → 2) penjagaan utama: luka, rehat, ubat, fizio → beg kuning | c1210_214735, c1213_181542 | original0 |
| v2 `VITC_2_PackagingBaru` | packaging baru → 10 sachet, tak perlu hari-hari → hari ni ✓ esok ✗ lusa ✓ → ≈20 hari → penyerapan liposomal (usus) → improved formula → beg kuning | c1213_181641, c1213_181826 | original1 |
| v3 `VITC_3_Kajian` | hook "kajian meta-analisis" (kad rujukan BJN 2022) → vitamin C darah turun 39% / 52% lepas bedah tulang (kad key takeaways) → consider vitamin C → 1) collagen & imuniti, badan tak boleh hasilkan → makanan / supplement → teknologi liposomal → beg kuning | c1213_181826 | original2 |

Langkah:
```
bash tools/conv.sh ; transcribe -> assets/tr_<key>.json ; python3 tools/mkwords.py
for v in 0 1 2; do python3 tools/music.py 80 $v; done
python3 tools/gen.py                          # v1..v3 (+ cutouts)
NOMUSIC= bash tools/fin.sh v1 VITC_1_LepasOperasi   # dst.
bash tools/covers.sh                          # covers/VITC_*_Cover.jpg
```
Nota tuntutan kesihatan:
- Tidak dipakai: "penyerapan sehingga 90%", "2x lebih baik daripada tablet", "mesra perut/gastrik" (tiada bukti dalam bahan).
- Dia sebut "39% orang ... kekurangan vitamin C" — artikel kata *paras vitamin C plasma turun 39%* (52% lepas pembedahan
  ortopedik). Ayat salah baca itu dipotong; skrin ikut artikel + sumber (British Journal of Nutrition 2022, 23 kajian).
- Disclaimer kecil "supplement · bukan pengganti rawatan doktor" pada bahagian produk/CTA.
- c1213_181826: masa perkataan whisper tersasar (~0.4 s); 11–22 s diganti dengan `whisper -ml 1` + onset tenaga.
- c1211_125309 / c1213_181556 senyap (transcript halusinasi, tak dipakai).
