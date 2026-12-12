# timbang/: penimbang pintar, "journey turun berat" (3 video, < 1 min, TANPA muzik: suara + SFX, untuk beg kuning)

Sumber: folder Drive pengguna (20 klip, `raw/`, tak di-commit). `tools/conv.sh` → `assets/footage/` (1080×1920, 30 fps, -g 30, senyap).

| klip | isi | bacaan |
|---|---|---|
| u24 | unboxing + app (Julai 2024), suara: vokal demucs (video lama ada muzik) | 83.95 (app 83.85, obese, body age 41) |
| w0813 / w0823 / w0905 | timbang | 84.40 / 82.50 / 81.70 |
| w1031 / w1109 / w1110 / w1116 | timbang | 79.75 / 79.10 / 78.80 / 79.95 |
| w0218 / w1212 | timbang | 79.20 / **72.90** |
| hw / sg / pu1 / pu2 | workout rumah / berjemur + puasa / pull-up | – |
| fw / md / wk | fun walk 5 km (suara) / pingat / jalan kaki | – |

`VID_20251115_234551` (49.90 kg, kaki orang lain) tidak digunakan.

    python3 tools/mkwords.py && python3 tools/gen.py      # v1 v2 v3
    bash tools/fin.sh v1 TIMBANG_1_Journey84ke72          # render + mix (default TANPA muzik; NOMUSIC= untuk versi muzik CC0)
    bash tools/covers.sh                                  # covers/TIMBANG_N_*_Cover.jpg

Muzik (tak dipakai sejak 2026-12-12, TikTok mute muzik bukan-library pada post beg kuning): `assets/music/` (FreePD CC0, lihat CREDITS.txt).
