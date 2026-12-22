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

## Revisi 2026-12-22 + 2 video gaya suspense / marah
- l1: label warna paket ditukar (oren **pekat = FAKE**, oren **cair = ORI**; isi ORI = "likat"), hook "adakah saya dah terminum
  yang fake?" di frame 0, klip tuang ORI ke dalam air (170.4–196.2) satu shot penuh tanpa potong. 2:59.
- s1 `LipoC_FAKE_Suspense` (c261223_023708): selfie hook "senang kena tipu" → fail kes (taip) → BUKTI #1–#4 → cop FAKE.
- s2 `LipoC_FAKE_Marah` (023809 + 023729 + M + N): rant "benda masuk badan, janganlah" (carutan di-bleep) → reaksi → ditiru →
  makin sakit → jahat → CTA.
- Rupa gelap: `tools/dark.py` (grade, casefile, evidence, stamp, glitch, shake, redflash, heartbeat, drone);
  SFX sintesis sendiri `tools/sfx_dark.py` → promo/assets/sfx/{heartbeat,drone,glitch,stamp,boom,tick,sting,bleep}.mp3.
```
python3 tools/mkwords.py && python3 tools/gen_l.py && python3 tools/gen_s.py s1 s2
bash tools/fin.sh s1 LipoC_FAKE_Suspense; bash tools/fin.sh s2 LipoC_FAKE_Marah; bash tools/covers.sh
```
