# Format "explainer" (rujukan: klip rupiah/IHSG pengguna, 2026-12-10) — DEFAULT video baru

Demo: `renders/DEMO_GayaExplainer_1080x1920.mp4` (17.7 s, footage EPFR). Generator template: `tools/gen.py`,
helper gaya: `tools/expl.py`, cutout orang: `tools/cutout.py`, `common.py` (shot ada `layer`), `mix.py` biasa.

## Setup sekali setiap sesi (container baru)
    pip install mediapipe && apt-get install -y libegl1 libgles2
Model `selfie_multiclass_256x256.tflite` dimuat turun sendiri ke `tools/models/` (storage.googleapis.com).

## Lapisan
0 = footage bercakap (jump cut, jeda dibuang) / b-roll penuh skrin; 1 = b-roll DI BELAKANG orang (atas frame, pudar ke bawah,
atau kad putih + garis hijau untuk screenshot/gambar); 2 = cutout orang (VP9 alpha, `<klip>_cut_<src>.webm`, dibuat automatik
oleh `X.make_cutouts()`). Kamera (`#cam`) zoom semua lapisan sekali.

## Elemen (`tools/expl.py`)
- `X.captions()`: sari kata kecil 1–3 perkataan (Montserrat 700, 54px, putih, bayang lembut), di paras dada.
- `X.title(lines, t0, t1)`: ayat penting, campur **Playfair Display italic** (`sr`) + **Montserrat 800** (`sn`), aksen
  emas `gd` #F7C948 / merah `rd` #E5484D; setiap bahagian masuk ikut suara (blur → jelas), punch 1.13.
- `X.section(n, [(teks, t)], t0, t1, color)`: skrin blur, "1)" serif besar + baris italic merah/emas, whoosh.
- `X.leak(t)`: light leak oren (transisi lepas hook).
- `X.behind(src, t0, t1, kind, ms, card)`: b-roll di belakang kepala.
- `X.follow(t0, t1, bg=...)`: penutup "jangan lupa / follow" + pill **@khalidkacak** (berdenyut, pop + click), latar kabur.
- `X.camera()`: re-frame setiap jump cut (1.0 / 1.07 / 1.03 / 1.1). `text_top` = paras tulisan (bawah dagu).
