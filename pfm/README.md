# pfm: Republika Exclusive Perfume, Isey Myakie Men (TOUR format, tools from vac/)

- Source: Drive folder 13edYu8UZ3TIyDcS5GOqLIRUrjYprHzEl, files of 2026-12-29 (`ids.txt`, gitignored).
  c261229_094026 = fridge hook ("Oh haus lah... macam sedapnya ni, kita cuba minum ni"), c261229_094158 = kitchen review
  (name, ramai pakai, lelaki jantan/alpha, projection, longevity 5 jam+, peti ais 36 jam + drop komen),
  c261229_094645 = table review (memang sedap, harga berbaloi, untuk lelaki alpha). Other clips = bottle/spray b-roll.
  raw/rv1-6.jpg = TikTok Shop buyer reviews (names already masked by the shop) -> assets/img/r_*.jpg cards.
- Notes on screen (lemon & bergamot -> sandalwood & musk, fresh clean aquatic citrus, indoor & outdoor, budget-friendly)
  come from the user's message, not his voice.
- `python3 tools/mkwords.py && python3 tools/gen_p.py`; `bash tools/fin.sh p1 REPUBLIKA_Isey_Myakie_Men_Peti_Ais` (NOMUSIC);
  `bash tools/covers.sh`.
- p2 / p3 = "gaya perfumer profesional" (user: review berderet ke bawah, gaya lain sikit): `tools/pro.py` (`Pro(T)`):
  gold kicker + Playfair titles, dark studio stage (`assets/img/studio_a/b.jpg`), fragrance profile sheet, notes pyramid,
  main accords, performance meters, scent timeline, verdict, reviews stacked + scrolling (`P.feed`, `assets/img/rc_*.jpg`).
  `python3 tools/gen_p.py p2 p3`; `bash tools/fin.sh p2 REPUBLIKA_Perfumer_Review_Isey_Myakie`,
  `bash tools/fin.sh p3 REPUBLIKA_Scent_Journey_Peti_Ais_36_Jam`. Accord bars follow the notes in the user's message.
- p4 (repeat buyers: rating `P.stat`, occasions `P.grid`) and p5 (confession hook + tip card): `python3 tools/gen_p.py p4 p5`.
