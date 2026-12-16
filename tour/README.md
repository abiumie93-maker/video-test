# Format TOUR — analisa klip rujukan (2026-12-16)

Klip rujukan pengguna: walk-and-talk ejen hartanah, "Kalau anda tengah cari rumah landed betul-betul tengah Bandar Shah
Alam…" (64 s, 576×1024). Fail asal tidak di-commit (kandungan pihak ketiga); analisa di bawah.
Pengguna: "Lepas ni utk video aku.. cuba ikut konsep video ni.. dengan sound effect yang dia pakai.."

## Struktur (masa dalam rujukan)
| Masa | Apa berlaku |
|---|---|
| 0–3 s | Dia (cutout) di depan gambar rumah; tajuk skrip "Cari Rumah Landed di" → bold "Tengah Bandar Shah Alam?" |
| 3 s | Brush/ink wipe ke footage sebenar; "Rumah / sudah siap!" |
| 5–19 s | Drone b-roll penuh skrin, sari kata 1 perkataan; "Tak Perlu Tunggu / 2-3 tahun"; "Superlink / Double-Storey"; anak panah kuning 24 ft × 80 ft |
| 19–28 s | Balik selfie; peta separuh atas + senarai "Dekat / Seksyen 7 / i-City Mall / Sekolah / Masjid" (satu baris satu klik) |
| 28–56 s | Drone + tajuk: "Bandar Shah Alam / 5-10 minit dah sampai", "Rumah Landed / RM400K-RM500K?", "Memang / susah nak dapat!", "Kawasan / Matured", "Harga / RM800K / ke atas", "Gaji bersih / ±RM7,000", "Rumah Impian? / Ada di Sini"; kilatan kuning (light leak) antara bahagian (~10, 37, 45.5, 51.5 s) |
| 56–64 s | Selfie, CTA "DM sekarang"; "Follow for more @handle" + screenshot kad profil |

## Tipografi
- Tajuk di 1/3 atas: baris kecil tulisan tangan (brush script, condong) + baris besar sans tebal putih, bayang lembut.
- Sari kata: SATU perkataan, sans tebal putih, ~70% tinggi frame, tanpa kotak.

## Bunyi (demucs: vocals vs no_vocals, onset + spektrum)
- Suara −23.6 LUFS; selebihnya −40 LUFS (muzik latar sangat perlahan + SFX).
- **tap** (~11×): klik sangat pendek (~10 ms), pusat ~2.3 kHz, pada setiap baris teks yang muncul.
- **shutter** (~8×): 2 klik 0.13–0.14 s berjarak, klik kedua ~6 dB lebih kuat, terang (4–8 kHz), pada cut / tajuk besar baru.
- **flash** (~4×): desir hingar naik ~0.2 s, tahan, reput ~0.4 s + nada berdering (165/330/585/1165/2040 Hz) ~1 s, pada kilatan kuning.
- Kita TIDAK ambil audio rujukan: `tools/sfx3.py` mensintesis bunyi setara (numpy) → `promo/assets/sfx/{tap,shutter,flash}.mp3`.

## Tooling
- `tools/tour.py` — `Tour(X)`: `title`, `captions` (1 perkataan), `flash`, `wipe`, `cut`, `arrow`, `follow` (kad profil).
- Template: `lipo6/tools/gen_tour.py` (demo atas video Lipo-C "3 kesan vitamin C").
