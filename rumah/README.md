# Barang rumah: 3 video 30 s TANPA SUARA & TANPA MUZIK (1080x1920, gaya rujukan phone cooler / powerbank)

Semakan 2 (8 Dis): sari kata gaya bercakap (satu perkataan) DIBUANG, tinggal info sahaja; video 1 kini promote LAMPU DINDING EMAS
(bukan cermin: shot di-reframe ke lampu, `shot(fr=...)`); video 3 hanya guna shot cerah & jelas yang sama tona
(002712, 002703, 002311, 002511 4.7 s+, 002254, dengan `filter: brightness()` sikit); semua muzik dibuang (SFX sahaja).

Format: `pika/tools/fastcut.py` + grafik video powerbank (`tools/pbfx.py`, disalin dari `gokocobrush2/`):
re-frame keras ~2-2.4 s setiap shot + punch, tajuk chrome, cincin cahaya,
bracket fokus + label, bulatan titik, meter, chip, checklist, langkah bernombor, tag ikon terapung.
Hujung (25-30 s): tajuk chrome + kad produk kaca + pill **FOLLOW `@khalidkacak`** (butang merah berdenyut) + **TEKAN BEG KUNING**.

Sumber: folder Drive (25 klip, semua tanpa suara bercakap; bunyi asal tidak dipakai). Gambar produk dipotong dari footage (`assets/img/`).

| Video | Fail | Produk | Hook |
|---|---|---|---|
| 1 | `RUMAH_LampuEmas_1080x1920.mp4` | Lampu dinding emas (kon brass) | "POV: lepas pasang lampu ni" + "LAMPU EMAS" + kilat emas (1207_002238, lampu menyala dekat) |
| 2 | `RUMAH_DoaKunci_1080x1920.mp4` | Bingkai "Doa Masuk / Keluar Rumah" + penyangkut kunci | "SELALU LUPA LETAK KUNCI?" + "STOP!" (0909_215316, sangkut kunci) |
| 3 | `RUMAH_SudutDekor_1080x1920.mp4` | Sudut dekor: vas abstrak, lilin, reed diffuser, ranting, dulang kayu | "SUDUT KOSONG JADI MACAM NI" + "AESTHETIC" (1207_002712) |

Shot (klip, detik mula) ada dalam `tools/gen.py`. Video 2: cara pasang 1-2-3 ikut footage (kopek double tape merah -> tampal -> sangkut kunci);
"TAK PERLU DRILL" disimpulkan dari pemasangan double tape dalam video.

## Bunyi
Tiada suara, tiada muzik (pengguna: "Lagu semua buang"). Hanya SFX bundel (whoosh, pop, click), −15 LUFS + limiter.
Pengguna boleh tambah lagu dari "Commercial sounds" dalam TikTok sendiri. (`tools/ambient.py` disimpan tapi tak dipakai.)

`python3 tools/gen.py 1|2|3` · render · `NOMUSIC=1 python3 tools/mix.py vN render.mp4 akhir.mp4` + alimiter.
