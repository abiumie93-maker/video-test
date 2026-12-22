# Lipo-C Improved Formula: ORI vs FAKE (awareness, 2:55, TOUR, beg kuning, tanpa muzik)

Sumber: folder Drive `13edYu8UZ3TIyDcS5GOqLIRUrjYprHzEl` (`ids.txt`, `dl.sh`).
- `c261223_003158`: talking head 8.6 min (cerita, banding kotak/sachet, uji pekat + uji air, amaran). Transkrip dibuat ikut
  ketulan 55 s (`assets/tr_c261223_003158.json`); bahagian email / pembukaan / cair disemak dengan large-v3.
- `c261210_231411` (operation day) + `c261211_000425` (kaki berbalut): b-roll bila dia sebut "selepas operation".
- 6 gambar ORI/FAKE pengguna -> `tools/cards.cjs` -> `assets/img/c_*.jpg` (+ kad bukti email & harga/tarikh luput dari
  gambar belakang kotak: ori `@gmail.com` RM99 OCTO 2028, fake `@pgmail com` RM89 MAY 2028).

```
python3 tools/mkwords.py && node tools/cards.cjs && python3 tools/gen_l.py   # projek l1
bash tools/fin.sh l1 LipoC_ORI_vs_FAKE                                         # render + mix (NOMUSIC)
bash tools/covers.sh                                                            # covers/LipoC_ORI_vs_FAKE_Cover.jpg
```
