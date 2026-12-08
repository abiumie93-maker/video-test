# Barang rumah: 3 video 30 s TANPA SUARA (1080x1920, gaya rujukan powerbank)

Format: `pika/tools/fastcut.py` + grafik video powerbank (`tools/pbfx.py`, disalin dari `gokocobrush2/`):
re-frame keras ~2-2.4 s setiap shot + punch, sari kata satu perkataan (teks kinetik, bukan suara), tajuk chrome,
bracket fokus + label, bulatan titik, meter, chip, checklist, langkah bernombor, tag ikon terapung.
Hujung (25-30 s): tajuk chrome + kad produk kaca + pill **FOLLOW `@khalidkacak`** (butang merah berdenyut) + **TEKAN BEG KUNING**.

Sumber: folder Drive (25 klip, semua tanpa suara bercakap; bunyi asal tidak dipakai). Gambar produk dipotong dari footage (`assets/img/`).

| Video | Fail | Produk | Hook |
|---|---|---|---|
| 1 | `RUMAH_Kaligrafi_1080x1920.mp4` | Cermin bulat kaligrafi emas + lampu dinding | "POV: dinding rumah lepas upgrade" + "MEWAH GILA" + kilat emas (0823_185837) |
| 2 | `RUMAH_DoaKunci_1080x1920.mp4` | Bingkai "Doa Masuk / Keluar Rumah" + penyangkut kunci | "SELALU LUPA LETAK KUNCI?" + "STOP!" (0909_215316, sangkut kunci) |
| 3 | `RUMAH_SudutDekor_1080x1920.mp4` | Sudut dekor: vas abstrak, lilin, reed diffuser, ranting, dulang kayu | "SUDUT KOSONG JADI MACAM NI" + "AESTHETIC" (1207_002712) |

Shot (klip, detik mula) ada dalam `tools/gen.py`. Video 2: cara pasang 1-2-3 ikut footage (kopek double tape merah -> tampal -> sangkut kunci);
"TAK PERLU DRILL" disimpulkan dari pemasangan double tape dalam video.

## Bunyi
Tiada suara. Latar **ambient original** yang dijana sendiri dengan kod (`tools/ambient.py`: pad + bell + sub + reverb, numpy sahaja;
tiada sampel / lagu pihak ketiga, jadi tiada apa untuk sistem copyright padankan), satu trek berbeza setiap video
(`assets/music/ambient_v1..3.wav`, seed 11/12/13), + SFX bundel (whoosh, pop, click). −15 LUFS, limiter.
Nota: TikTok kadang-kadang tetap mute bunyi bukan dari Commercial Music Library pada post affiliate. Kalau jadi,
pilih "Commercial sounds" dalam app.

`python3 tools/ambient.py 11 62 30.5 assets/music/ambient_v1.wav` · `python3 tools/gen.py 1|2|3` · render ·
`python3 tools/mix.py vN render.mp4 akhir.mp4` (TANPA `NOMUSIC`) + alimiter.
