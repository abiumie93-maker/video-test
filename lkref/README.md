# Lipo-Kids testimonial, KINETIC format (reference clip from the user, 2026-12-26)

User: "Cuba buat video lipokids macam video lagi 1 ni" -- reference = `19226eef...mp4` in the Drive folder
(tech reviewer "5 kekurangan" talking head). Look rebuilt in `tools/kin.py`:
kinetic top-left captions for every phrase (small line + BIG key word typed in + small trailing line; dark on paper,
white on footage / blue), paper and blueprint canvases with the footage in a big rounded card, blue pixel-block
dissolve, red section tags, red labels with a leader line, heart pop, then beg kuning shop card + follow @khalidkacak.

- `bash dl.sh` (ids.txt, gitignored) -> `raw/`; `bash tools/conv.sh` -> `assets/footage/<key>.mp4` + `assets/a_<key>.wav`
  (main = lv_0_20241206142116, lv26 = lv_0_20260807113201 "7 years ago vs now", VID_* -> cYYMMDD_HHMMSS).
- Transcript: hyperframes transcribe (medium, ms) in 50 s chunks -> `assets/tr_main.json`; `python3 tools/mkwords.py`.
- `python3 tools/gen_k.py k1` -> `k1/`; `bash tools/fin.sh k1 LipoKids_Kisah_Anak` (NOMUSIC); `bash tools/covers.sh`.
- `python3 tools/gen_k.py k2 k3` -> `k2/` ("kenapa kami pilih", 4 sebab) and `k3/` ("anak susah makan & mudah sakit?"), same main clip, different cut; `fin.sh k2 LipoKids_Kenapa_Pilih`, `fin.sh k3 LipoKids_Anak_Susah_Makan`.
- Canvases: `assets/img/paper.jpg`, `blueprint.jpg` (numpy, generated in this repo). Images: `sachet5.jpg`
  (ingredients, no claims), `picky.jpg`, `kotak.jpg`. Claim images ("meningkatkan imun", "mencegah demam") not used.
