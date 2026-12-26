# jisu: JisuLife x Butterbear handheld fan (KINETIC format, tools from lkref/)

- Source: Drive folder 13edYu8UZ3TIyDcS5GOqLIRUrjYprHzEl, files of 2026-12-26 22:14-22:20 (`dl` ids in `ids.txt`, gitignored).
  main = VID_20261226_221427 (5:05 unboxing at the table, the only clip with speech); c261226_221516 / 221647 / 221744 /
  221839 / 222009 = silent b-roll (fan noise only; whisper hallucinated on them). IMG_* = his photos, shop_* = shop
  screenshots (specs, cropped to the banner).
- `bash tools/conv.sh` (footage), transcript: hyperframes transcribe (medium, ms) in 50 s chunks -> `assets/tr_main.json`;
  `python3 tools/mkwords.py` (spelling fixes + `REPL`: whisper drifted up to 2 s at 18-31 s and in the noisy fan demo,
  re-timed from short re-transcriptions and loudness).
- `python3 tools/gen_j.py j1` -> `j1/`; `bash tools/fin.sh j1 JisuLife_Butterbear_Unboxing` (NOMUSIC); `bash tools/covers.sh`.
