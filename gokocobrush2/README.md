# Gokoco Electric Toothbrush DEWASA (F519) - 3 video (1080x1920, tanpa muzik untuk beg kuning)

Format: `pika/tools/fastcut.py` + grafik ikut video rujukan powerbank pengguna (`tools/pbfx.py`):
dail jejarum berangka (kiraan mod 1→5, timer 0:30→2:00), bracket fokus sudut + kotak label, bulatan titik + label perisai,
kilat merah pada "harga", nombor gergasi ("6 JENIS KEPALA", "5 MOD", "1-2 BULAN SEKALI"), lencana laju + jam.
Grafik yang ikut produk diletak dalam kamera (`E.cam_html`) supaya zoom bersama footage.

Sumber (folder Drive, 7 Dis 2026): `VID_20261205_220049` (unboxing + terangkan, 1:32 -> `c220049`),
`220433` (gosok gigi + basuh, 3:26 -> `c220433`), b-roll senyap `220629` (berus dipusing), `220652` (label mod + LED bateri),
`220658` (bawah berus: F519, 5V 1A, IPX7), `220712` (kepala berus), `220730` (berus putih + pink kids).
Gambar produk dipotong dari footage (`assets/img/`).

| Video | Fail | Tempoh | Hook |
|---|---|---|---|
| 1. Unboxing | `GOKOCO_Dewasa_Unboxing_1080x1920.mp4` | 1:05 | kotak dilambung + "Ha, hari ni saya dapatkan Gokoco electric brush untuk dewasa pula" (c220049 0:00) |
| 2. Cara gosok gigi | `GOKOCO_Dewasa_CaraGosok_1080x1920.mp4` | 1:04 | "So the best part pakai Gokoco ni, dia memang dah set timer 2 minit" (c220433 0:00) atas shot berus dipusing |
| 3. Ciri-ciri | `GOKOCO_Dewasa_CiriCiri_1080x1920.mp4` | 1:06 | "Memang nampak sangat mahal, tapi harganya sangat bajet" (c220049 0:37.6) + kilat merah |

**Gosok gigi TIDAK dipotong** (v2): seluruh `c220433` 0:21.2-2:27.4 (126 s, dari berus masuk mulut sampai keluar) dimainkan
**x8 laju** sebagai satu shot 15.8 s (`assets/footage/c433fast.mp4`, `setpts=PTS/8`), bunyi asal dilajukan (`atempo` x8, 55%),
jam menunjukkan masa sebenar 0:00 → 2:06. Video 3 guna 3.3 s dari shot laju yang sama sebagai b-roll "SONIC".

Baris suara (detik sumber):
- c220049: 0:00.1-0:05.9 (intro), 0:05.9-0:12.9 (versi kids Sofia), 0:33.1-0:37.6 (cantik, premium), 0:37.6-0:41.0 (mahal/bajet),
  0:42.5-0:49.8 (6 kepala + charging), 0:51.8-0:56.5 (5 mod), 0:56.5-1:01.3 (indicator battery), 1:06.1-1:10.7 + 1:11.6-1:21.6
  (tekan setiap mod), 1:21.6-1:28.3 (let's go).
- c220433: 0:00.1-0:07.3 (timer 2 minit), 0:07.3-0:10.6 (stop sendiri), 0:10.6-0:13.1 (pakai Clean), 0:13.1-0:21.1 (gosok macam biasa,
  bergegar), 2:45.8-2:52.1 (IPX7, basuh), 2:54.8-3:04.6 (tukar kepala 1-2 bulan, 6 kepala), 3:04.6-3:08.8 (hidup walaupun kena air),
  3:19.4-3:24.9 (CTA beg kuning + Approved).

Dibuang:
- c220049 0:12.9-0:33.1: cerita Sofia bawa berus ke rumah nenek ("Ayah, mana brush ... warna pink?") - beberapa perkataan tak jelas
  ("brush kiki", "saya terlalu bawa", "yang potos"); gambar buka dulang 0:26-0:28 dipakai sebagai b-roll.
- c220049 0:41.0-0:42.5, 0:49.8-0:51.8 ("so korang boleh guna"), 1:01.3-1:06.1 ("korang akan ... dengan ..." tak jelas), 1:28.3-hujung ("matikan dulu").
- c220433 2:27.4-2:45.8: "Dah ... So kita basuh / masukkan ke dalam" (whisper tak konsisten) + "Okay, yang ni juga guys, boleh kan?" (diulang).
- c220433 2:52.1-2:54.8: "Nah, dan kalau kalau contoh yang ni dah habis" (tergagap).
- c220433 3:08.8-3:19.4: "Ini aku angkat" (tak jelas) + "So korang boleh dapat." (tersasul; ayat betul diambil selepasnya).

Perkataan tak pasti: "dia tak ada **pusing(?)** sini, dia hanya bergegar" (whisper: "bubuk"; sari kata untuk perkataan ni disorok, tag "TAK BERPUSING" ikut "dia hanya bergegar"),
"set siap" selepas "timer 2 minit", "So korang gosok **dia pergi** sampai dah ada stop sendiri".
Fakta dari kotak/footage: model F519, input 5V 1A, IPX7, 5 mod (Clean, Soft, Whiten, Polishing, Massage), LED bateri.

`python3 tools/gen.py 1|2|3`, render, kemudian `NOMUSIC=1 python3 tools/mix.py vN render.mp4 akhir.mp4` + alimiter.
`tools/mix.py` kini sokong `gain` per segmen suara (untuk bunyi x8).

Semakan akhir: ketiga-tiga mix ditranscribe semula, semua sambungan bersih (tiada ulang/tergagap). Kekuatan bunyi -15.4/-15.5 LUFS, true peak <= -2.3 dBTP.
