# Lipo-Kids (Rosswell): 10 promo videos, EXPLAINER format, beg kuning

- Source: Drive folder from the user (footage `dl/`, converted to `assets/footage/<code>.mp4`, codes in `dl/map.tsv`).
- `python3 tools/mkwords.py` -> `transcript.json` (whisper word timings `assets/w_*.json` + spelling fixes).
- `python3 tools/gen.py [v01 ..]` -> `vNN/` Hyperframes projects (helpers from `../explainer/tools/expl.py`,
  speaker cutouts made by `../explainer/tools/cutout.py`; needs `pip install mediapipe` + `apt-get install -y libegl1 libgles2`).
- `bash tools/fin_all.sh` -> `renders/LIPOKIDS_NN_*.mp4` (render + `NOMUSIC=1` mix: voice + SFX only, for TikTok Shop).
- `bash tools/covers.sh` -> `covers/LIPOKIDS_NN_*_Cover.jpg`. Captions: `CAPTIONS.md`.

Images used (no health claims): `assets/img/bahan5.jpg`, `sachet_bahan.png`, `kotak_tangan.jpg` (cropped, claim list removed),
`kotak.jpg` (shop card). Rejected: the Drive images with "imun", "mencegah demam", "7 kebaikan", probiotic claims.
Voice not used: t1 (CapCut music bed), t0/t19 (burned claim text), t15/t16 (other product), lines with "baik untuk kesihatan",
"korbankan kesihatan", "dah cukup nutrien semua".
