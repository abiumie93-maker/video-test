# Gokoco Oral Irrigator - 3 video "affiliate fast-cut" (1080x1920, tanpa muzik untuk beg kuning)

Format: `pika/tools/fastcut.py`. Sumber (folder Drive, 3 Dis 2026):
`VID_20261203_232712` (terangkan + cuba, 3:19 -> `c232712`), `230958` (unboxing atas meja, senyap), `231129` (pancutan ke cermin),
`231335` (pasang/tanggal tangki), `231143` (pegang dalam bilik air), `231209` / `231216` (butang close-up), `231354` (port cas).
Gambar produk dipotong dari footage (`assets/img/`).

| Video | Fail | Tempoh | Hook |
|---|---|---|---|
| 1. Unboxing | `GOKOCO_Irrigator_Unboxing_1080x1920.mp4` | 1:13 | kotak atas meja + "Guys, tak lengkaplah kalau ada electric toothbrush daripada Gokoco tapi korang tak dapatkan oral irrigator..." (c232712 0:00.9) |
| 2. Test | `GOKOCO_Irrigator_Test_1080x1920.mp4` | 1:22 | pancutan ke cermin (c231129) + "Wah, sampai ke atas tu. Memang kuat" (c232712 1:55.2) |
| 3. Stop cungkil gigi | `GOKOCO_Irrigator_StopCungkil_1080x1920.mp4` | 1:13 | "Oh, dulu-dulu dia suka sangat cungkil gigi. So itu adalah tindakan yang kurang bagus" (c232712 1:02.4) |

Baris suara (c232712): 0:00.9-0:09.7, 0:11.8-0:14.3, 0:18.2-0:24.8, 0:42.9-0:45.8, 0:49.8-0:52.7, 0:56.6-1:02.4, 1:02.4-1:07.6,
1:15.0-1:19.4, 1:19.5-1:23.8, 1:23.9-1:25.9, 1:31.7-1:35.8, 1:43.5-1:46.3, 1:46.3-1:49.7, 1:55.2-1:57.4, 1:58.0-2:00.7,
2:01.0-2:02.4, 2:03.1-2:06.8, 2:08.0-2:11.0, 2:11.0-2:17.0, 2:17.1-2:23.0, 2:23.0-2:24.4, 2:24.4-2:29.4 (demo dalam mulut,
bunyi asal), 2:38.5-2:43.3, 2:54.7-2:59.9 (CTA), 3:03.7-3:07.1.

Dibuang:
- 0:09.7-0:11.8: jeda senyap dalam ayat intro.
- 0:14.3-0:18.2: "Yang ini adalah pencuci mulut selepas pencuci gigi. Pencuci gigi," (tersasul; ayat betul diambil selepasnya).
- 0:24.8-0:42.9: "Dan dia bagi korang empat jenis kepala, sekejap", kemudian pergi ambil kepala.
- 0:45.8-0:49.8: "So, empat jenis kepala ni menggun.." (tersekat, diulang betul).
- 0:52.7-0:56.6: "kita nak cuba guna kepala yang lembut".
- 1:07.6-1:15.0: "itu adalah benda yang kurang bagus, itu adalah perkara.." (berulang).
- 1:25.9-1:31.7: "Contoh macam ini kan, daripada korang daripada isi air".
- 1:35.8-1:43.5: "So korang dah lock macam ini" x2.
- 1:49.7-1:55.2: "Korang tengok kan?" x2.
- 1:57.4-1:58.0: "so" di hujung hook.
- 2:29.4-2:38.5 dan 2:43.3-2:54.7: demo panjang, "Haa, macam itu".
- 3:07.1-hujung: "Kalau korang nak gigi ... kurang berbau" (berulang), "korang kena dapatkan ... Memang terbaik".

Perkataan tak pasti: "**dulu-dulu** dia suka sangat cungkil gigi" (whisper: lulu-lulu / dulu-dulu),
"dia boleh **membuatkan** pendarahan" (whisper: membuatkan / memiliki), "Oh" di depan hook v3.

`python3 tools/gen.py 1|2|3`, render, kemudian `NOMUSIC=1 python3 tools/mix.py vN render.mp4 akhir.mp4` + alimiter.
