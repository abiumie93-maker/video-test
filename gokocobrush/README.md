# Gokoco Kids Electric Toothbrush - 3 video "affiliate fast-cut" (1080x1920, tanpa muzik untuk beg kuning)

Format: `pika/tools/fastcut.py`. Sumber (folder Drive, 3 Dis 2026):
`VID_20261203_232336` (ayah cuba berus + terangkan, 2:55 -> `c232336`), `230714` (unboxing atas meja, senyap -> `c230714`),
`230805` (berus dalam gelas air, senyap -> `c230805`). Gambar produk dipotong dari footage (`assets/img/`).

| Video | Fail | Tempoh | Hook |
|---|---|---|---|
| 1. Unboxing | `GOKOCO_Berus_Unboxing_1080x1920.mp4` | 1:01 | kotak atas meja + "Guys, kita nak guna Gokoco electric toothbrush" (c232336 0:01.5) |
| 2. Test | `GOKOCO_Berus_Test_1080x1920.mp4` | 1:05 | sedang berus, lampu menyala: "Memang... lembut guys" (c232336 0:27.9) |
| 3. 5 Sebab | `GOKOCO_Berus_5Sebab_1080x1920.mp4` | 1:02 | "Dia membantu anak-anak kita untuk cuci gigi dengan lebih bersih" (c232336 2:39.6) atas shot berus |

Baris suara yang dipakai (c232336): 0:01.5-0:05.9, 0:09.2-0:13.8, 0:16.0-0:19.0, 0:19.1-0:22.0, 0:27.9-0:31.6,
2:02.8-2:09.1, 2:10.0-2:15.2, 2:15.5-2:23.6, 2:25.7-2:30.8, 2:31.1-2:34.5, 2:39.6-2:43.9, 2:43.9-2:53.1.
Dibuang: 0:05.9-0:09.2 ("yang ini saya beli untuk anak saya" - berulang dengan "saya dapatkan untuk anak saya Sofia"),
0:13.8-0:16.0 ("So kita cuba"), 0:22.0-0:27.9 ("kita cuba yang satu, kita cuba yang pertama" - berulang),
2:09.1-2:10.0 ("boleh tukar." sisa ayat IPX7), 0:31.6-2:02.8 (berus lama tanpa cakap; sebahagian dipakai sebagai b-roll bunyi asal), 2:34.5-2:39.6 ("Cuma bila dia ada
ultrasonic" - ayat tergantung), 2:23.6-2:25.7 ("Cuma.. dia.." tergagap), 2:53.1-hujung.
Bunyi asal (tanpa cakap) dari `c230714` dipakai di celah unboxing (buka kotak, kabel, lampu).
Perkataan tak pasti: "Kids" dalam ayat CTA ("Gokoco yang ni, Kids memang cantik"), "bergegar" (whisper: "bergegas").

`python3 tools/gen.py 1|2|3`, render, kemudian `NOMUSIC=1 python3 tools/mix.py vN render.mp4 akhir.mp4` + alimiter.
