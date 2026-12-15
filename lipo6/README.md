# lipo6 — 3 video Lipo-Kids + 3 video Lipo-C (format EXPLAINER)

Sumber: folder Drive pengguna (33 fail, `dl.sh` + `ids.txt`). Footage/render tidak di-commit.
Permintaan: Lipo-Kids **jangan potong banyak** — kekalkan video panjang, selit klip kecil / gambar di belakang dia.

| Video | Sumber | Panjang | Catatan |
|---|---|---|---|
| LIPOKIDS_1_UjianSemut | e1107_125353 (2:04) | 1:52 | hanya jeda dibuang (~10.7 s); tail "Thanks for watching" dibuang |
| LIPOKIDS_2_RM3Sehari | e1223_205447 (0:55) | 0:46 | buang "korbankan kesihatan", "baik untuk kesihatan", Lipo Max + kad follow asal |
| LIPOKIDS_3_Selesema | e0511_205554 (1:10) | 1:14 | tiada potongan; tuntutan imun dikekalkan + disclaimer |
| LIPOC_1_ManusiaVitaminC | e0617_131552 (1:40) | 1:44 | tiada potongan selain jeda |
| LIPOC_2_3Kesan | e0617_184503 (1:00) | 1:04 | jeda sahaja; label 1./2./3. asal dia dikekalkan |
| LIPOC_3_TakBercampur | e0617_180539 (0:55) | 0:54 | jeda sahaja; kad beg kuning ditambah (video asal tiada CTA) |

- Muzik CapCut dalam e1107/e1223 dibuang dengan demucs (`tools/vox.sh`), kemudian transcribe semula.
- B-roll: `v.back` (di belakang dia, cutout mediapipe) untuk shot luar; `v.cut` (cutaway penuh) bila muka terlalu dekat
  (cutout rosak) atau bila klip ada sari kata sendiri.
- Muzik original (`tools/music.py`, sintesis, tiada sampel) bawah suara. Render: `bash render_all.sh` (`NOMUSIC= bash tools/fin.sh`).
- Cover: `bash tools/covers.sh` → `covers/<NAMA>_Cover.jpg`.
