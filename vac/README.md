# vac: Hetch V10 wet & dry vacuum, "kereta aku masuk air" (TOUR format, tools from wt/ <- jisu/ <- lkref/)

- Source: Drive folder 13edYu8UZ3TIyDcS5GOqLIRUrjYprHzEl, files of 2026-12-28 (`ids.txt`, gitignored).
  vc = 145605 (story at the car: bau busuk, parked in the open, karpet basah + kulat, sedih, Hetch wet & dry),
  va = 145808 (fits the wet head, then vacuums the floor: clear nozzle full of dark water at ~68-80 s),
  vb = 150857 (tank of rain water, "sedutan kuat gila", wet / dry / blower), vd = 145900 (tank after one pass,
  RM280 paid last year vs half the price, beg kuning, "doakan saya"). c261228_144650 / 151015 = tank close-ups.
  rain = 123412 (his car in the rain, 5.9 s, rain sound only), raw/wa_upah.jpg = WhatsApp to a carpet-cleaning service
  (location line blurred -> assets/img/wa_full.jpg / wa_crop.jpg; never show it unblurred).
  shop_* = seller images (16000Pa, wet/dry/blow), tank/mats/carpet.jpg = his photos.
- Outdoor wind + vacuum noise: `tools/phr.py <clip> a b` for phrase bounds, text by hand in `tools/mkwords.py`.
- Videos (tools/gen_v.py): v1 HETCH_Vacuum_Kereta_Masuk_Air (sedih + kuasa sedutan), v2 HETCH_Upah_RM280_vs_Buat_Sendiri
  (hook RM280 in front of the rain, WhatsApp, separuh harga, DIY), v3 HETCH_Kuasa_Sedutan_Cara_Guna_Wet (hook nozzle, steps 1-4).
- `python3 tools/mkwords.py && python3 tools/gen_v.py [v1 v2 v3]`; `bash tools/fin.sh vN NAME` (NOMUSIC);
  `bash tools/covers.sh`. Cutout (hook) needs `pip install mediapipe` + `apt-get update && apt-get install -y libegl1 libgles2`.
