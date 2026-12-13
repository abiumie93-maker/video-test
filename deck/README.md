# deck/ — Outdoor floor deck (BH Home Life splicing flooring 30×30 cm + edge trim), 4 video (2026-12-13)

Brief: "Buatkan 4 video pasal outdoor floor deck ni.. Guna konsep yang sama (sikat).. Bercerita dan letak video/klip gambar
sebagai b-roll & background". Format EXPLAINER + konsep sikat: talking head, b-roll penuh / b-roll DI BELAKANG dia (cutout,
`X.behind`), kapsyen BM, SFX, muzik ORIGINAL (`tools/music.py`, varian 0–3, tiada sampel pihak ketiga), kad beg kuning + FOLLOW.

| Video | Cerita | Suara dari | Muzik |
|---|---|---|---|
| v1 `DECK_1_120Keping` | hook "Saya pakai 120 keping" → soalan komen → kira sama-sama (kaunter) → beli 4–5 kali → 1 m² ≈ 11 keping → cantik / batu-batu / lepak | e1108 | original0 |
| v2 `DECK_2_TransformasiPorch` | "rumah auto nampak cantik" → intro (deck di belakang dia, cutout) → montaj pasang malam (edit lama e0917, kapsyen burned dipotong) → SIAP → hias pokok → eksklusif | c0916_173541, c1213_125340 | original1 |
| v3 `DECK_3_HujanSenangBasuh` | "tengah hujan" → 1) boleh basuh, pijak, cuci → montaj mop → 2) khas untuk luar, panas hujan → 3) kaki ayam | e1108, c0916_173454/173541, c1213_125554 | original2 |
| v4 `DECK_4_PenutupHujung` | hook "geram kan… gigi-gigi" → komen "tak ada penutup" (cutout) → 1) penutup hujung → beli 20 → 2) cara pasang → kemas/cantik/premium | c1213_125554/125340/125502 | original3 |

Langkah:
```
bash tools/conv.sh                      # raw/ -> assets/footage/<key>.mp4 + a_/a16_<key>.wav (keys.txt)
npx hyperframes@0.9.79 transcribe ...   # -> assets/tr_<key>.json ; python3 tools/mkwords.py -> transcript.json
for v in 0 1 2 3; do python3 tools/music.py 82 $v; done
python3 tools/gen.py                    # v1..v4 (+ cutouts *_cut_*.webm via mediapipe)
NOMUSIC= bash tools/fin.sh v1 DECK_1_120Keping   # dst.
bash tools/covers.sh                    # covers/DECK_*_Cover.jpg
```
Nota:
- e0917_002816 / e1107_211849 = edit lama dia: audio MUZIK (tak guna), kapsyen burned dielak (zoom dari bawah 1.78×).
- e1108: masa perkataan transcript tersasar ~1 s masa mengira; nombor kaunter ikut onset tenaga + whisper (gen.py).
- Gambar kedai (assets/img/deck.jpg, trim.jpg) dipotong dari screenshot TikTok Shop di raw/ (tanpa lencana promo).
