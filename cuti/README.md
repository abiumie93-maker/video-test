# cuti: vlog cuti keluarga, Monkeys Canopy Resort (New Year 2027)

Footage: folder Drive (97 fail, 30.12.2026 – 1.1.2027, serta beberapa klip/gambar 2024–2025). `raw/` dan `ids.txt` tidak di-commit.

Tiga video daripada satu senarai shot (`tools/vlog.py`):
- `vlog_p`: vlog potrait ~3:00 (Reels)
- `vlog_l`: vlog yang sama dalam landscape 1920×1080 (YouTube). Footage menegak: klip di tengah atas latar kabur dirinya sendiri;
  shot pemandangan/"drone" dipotong penuh lebar; siri gambar jadi jalur 3 keping.
- `short_p`: highlight 1:30 potrait

Aliran kerja:
```
bash tools/conv.sh                      # raw -> assets/footage (1080x1920 30fps -g 30) + assets/a_<key>.wav
python3 tools/vlog.py vlog_p vlog_l short_p
npx hyperframes@0.9.79 lint vlog_p
bash tools/vfin.sh vlog_p MONKEYS_CANOPY_Vlog_NewYear_Reels     # render + tools/vmix.py
bash tools/covers.sh                    # covers/*.jpg (2 potrait + thumbnail YouTube)
```
Bunyi (`tools/vmix.py`): bunyi asal setiap shot (fade 30 ms), SFX bundel, muzik ORIGINAL sintesis (`tools/music.py`, 104 BPM,
D–A–Bm–G, ukulele/glock, tiada sampel pihak ketiga) yang diperlahankan masa bercakap; loudnorm −15 LUFS / −1.5 dBTP.
`NOMUSIC=1 python3 tools/vmix.py <proj> <render> <out>` untuk versi tanpa muzik.

Drone shot = AI (`tools/drone.py`): tiada rakaman drone sebenar, jadi setiap gambar/frame lebar dianggar kedalamannya
(Depth Anything V2 small, `pip install torch transformers opencv-python-headless`) dan kamera 2.5D "terbang" dengan parallax
(benda dekat bergerak lebih laju dari bukit/langit). 6 shot: aerial (FB_IMG_...4482), pool (IMG 191401), view (191359),
cafe (195324), lake (102704), garden (IMG 181216) → `assets/footage/dr_<nama>_{p,l}.mp4`. Time-lapse makan sekeluarga
`VID_20261230_211433` (landscape, dipercepat 2x → `tl_211433_x2`) = jalur berbingkai dalam potrait, penuh skrin dalam landscape.
