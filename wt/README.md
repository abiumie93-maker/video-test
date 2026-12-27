# wt: OxyEnergy White Tomato with pomegranate (KINETIC format, tools from jisu/ <- lkref/)

- Source: Drive folder 13edYu8UZ3TIyDcS5GOqLIRUrjYprHzEl, files of 2026-12-27 (`ids.txt`, gitignored).
  wa = VID_20261227_150156 (3:00 talk: new product, taste, ingredients, raya, collagen package, 1 sachet a day),
  wb = VID_20261227_150629 (1:52 talk: "kenapa serbuk?", original = cecair (spoon pour), sellers cheat, look for Mall).
  c261227_144705/144711/144718/144802/144815/151329 = silent b-roll (box back/side/front, sachets, collagen, box close).
  web_* = his Google research screenshots, shop_* = TikTok shop banners (cropped), mall_title = shop title with the Mall badge.
- `bash tools/conv.sh`; transcripts: whisper.cpp spread words evenly here (drift up to 4 s), so `tools/phr.py <clip> a b`
  finds speech phrases from energy and transcribes each alone (`assets/ph_<clip>.json`); `tools/mkwords.py` holds the
  corrected text per phrase and spreads the words over the phrase's speech chunks (`tools/align.py`).
- `python3 tools/gen_w.py w1 w2 w3`; `bash tools/fin.sh wN <NAME>` (NOMUSIC); `bash tools/covers.sh`.
  w1 = kebaikan (white tomato + delima), w2 = cantik sebelum raya, w3 = serbuk itu fake / cari Mall,
  w4 = taste test, w5 = "sunscreen luar, yang ni dari dalam" (w4/w5 end with the wb Mall part, `mall()`).
- kin.py: a tag starting at 0 is already on screen at frame 0 (thumbnail).
