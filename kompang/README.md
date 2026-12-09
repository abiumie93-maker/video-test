# Kompang 5 Beradik: 2 persembahan majlis -> 20 klip TikTok (1 lagu 1 video)

Sumber (folder Drive, 9 Dis 2026, tidak di-commit, `dl/`):
- `VID_20261205_134816.mp4` -> `dl/a_134816.mp4` (majlis **Hijau**, baju hijau, 15:24, 1920x1080 29.97 fps)
- `HnVideoEditor_2026_12_08_084220558.mp4` -> `dl/b_hn.mp4` (majlis **Biru**, baju biru, 16:35, 1920x1080 30 fps, sudah diedit)

Format klip (`tools/clip.sh`): 1080x1920, latar = shot yang sama dikaburkan + digelapkan, video penuh 16:9 (dibesarkan
1240 px, tepi dipotong sikit) di tengah, atas: "KOMPANG 5 BERADIK" + tajuk lagu + pill "Lagu N / 10",
5 s terakhir: "JOM FOLLOW!" + kad **@kompang5beradik_official** (`tools/cards.js`, Chromium -> PNG lutsinar).
Bunyi = bunyi asal persembahan (tiada muzik tambahan), fade in/out, -14 LUFS.

## Cara cari sempadan lagu
Whisper (medium) tersangkut berulang pada muzik, jadi: `whisper-cli -mc 0` model small (tanpa konteks) untuk lirik/MC,
`tools/songseg.py` (chroma + tempo + novelty, numpy sahaja), `tools/dips.py` (titik senyap + kunci/tempo setiap bahagian).
Kedua-dua majlis guna **set lagu yang sama** (pembukaan "Don't You Want Me", lawak "cukup ke tak cukup garam", "Marry You",
"lagu ni kami khas untuk abang"...), dan panjang setiap lagu hampir sama di kedua-dua video (cth. 2:02/2:01, 1:23/1:24,
1:24/1:25, 37/38 s), jadi sempadan disahkan silang. Bahagian MC bercakap antara lagu dibuang.

| # | Tajuk | Hijau (a) | Biru (b) |
|---|---|---|---|
| 1 | Masuk Pengantin! | 0:00.3-0:50.0 | 0:00.0-1:41.0 |
| 2 | Pembuka Persembahan | 1:25-2:15 | 2:12-2:42 |
| 3 | Persembahan Khas Pengantin | 2:16-4:18 | 2:45-4:46 |
| 4 | Meriahkan Majlis | 4:21-5:51 | 4:52-6:28 |
| 5 | Marry You Versi Kompang | 6:36.5-7:25 | 7:05-7:58 |
| 6 | Lagu Untuk Pengantin (Perempuan) | 7:54.5-8:49 | 8:30-9:26 |
| 7 | Lagu Cinta Versi Kompang | 8:50-10:10 | 9:27-10:58 |
| 8 | Lagu Khas Untuk Pengantin Lelaki | 11:10-12:33 | 12:00-13:24 |
| 9 | Meriah Sampai Habis | 12:38-14:02 | 13:28-14:53 |
| 10 | Penutup Penuh Semangat | 14:08-14:44 | 14:55-15:33 |

Dibuang: MC/perkenalan (a 0:50-1:25, b 1:41-2:12), lawak garam (a 5:51-6:36, b 6:28-7:05), dedikasi/"perhatian"
(a 7:25-7:54, b 7:58-8:30), sesi soalan "abang" (a 10:10-11:10, b 10:58-12:00), ucapan penutup & perkenalan ahli
(a 14:44-hujung, b 15:33-hujung).
Tajuk lagu ialah label deskriptif (nama lagu sebenar tak dapat dipastikan dari rakaman live, kecuali "Marry You").

`tools/batch.sh` render semua baris `segments.tsv`.
