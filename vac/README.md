# vac: Hetch V10 wet & dry vacuum, "kereta aku masuk air" (TOUR format, tools from wt/ <- jisu/ <- lkref/)

- Source: Drive folder 13edYu8UZ3TIyDcS5GOqLIRUrjYprHzEl, files of 2026-12-28 (`ids.txt`, gitignored).
  vc = 145605 (story at the car: bau busuk, parked in the open, karpet basah + kulat, sedih, Hetch wet & dry),
  va = 145808 (fits the wet head, then vacuums the floor: clear nozzle full of dark water at ~68-80 s),
  vb = 150857 (tank of rain water, "sedutan kuat gila", wet / dry / blower), vd = 145900 (tank after one pass,
  RM280 paid last year vs half the price, beg kuning, "doakan saya"). c261228_144650 / 151015 = tank close-ups.
  shop_* = seller images (16000Pa, wet/dry/blow), tank/mats/carpet.jpg = his photos.
- Outdoor wind + vacuum noise: `tools/phr.py <clip> a b` for phrase bounds, text by hand in `tools/mkwords.py`.
- `python3 tools/mkwords.py && python3 tools/gen_v.py`; `bash tools/fin.sh v1 HETCH_Vacuum_Kereta_Masuk_Air` (NOMUSIC);
  `bash tools/covers.sh`. Cutout (hook) needs `pip install mediapipe` + `apt-get update && apt-get install -y libegl1 libgles2`.
