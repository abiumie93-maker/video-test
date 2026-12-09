# Tekanan darah: 3 part (Dr.Beat BP monitor), 1080x1920, tanpa muzik (beg kuning)

Format "affiliate fast-cut" (`pika/tools/fastcut.py` + `tools/pbfx.py`). Bunyi: suara asal + SFX sahaja (`NOMUSIC=1`).
Setiap part berakhir dengan kad produk + **TEKAN BEG KUNING** + **follow @khalidkacak**.

Sumber (folder Drive, 9 Dis 2026):
- `VID..111125` (3:12) -> `c111125`: soalan, pasang cuff, bacaan masa duduk
- `VID..111546` (4:00) -> `c111546`: naik turun tangga 10 kali + kiraan
- `VID..111834` (2:33) -> `c111834`: bacaan lepas tangga + penerangan + CTA
- gambar skrin `111913` (135/84, nadi 82) dan `111924` (164/92, nadi 117) -> `assets/img/bp_135.jpg`, `bp_164.jpg`
- gambar kedai -> `assets/img/drbeat.jpg` (monitor hitam sahaja; cop "MDA APPROVED" dibuang)

`c125fast` / `c546fast` = klip yang sama pada **x8** (`setpts=PTS/8`, audio `atempo` x8).

| Part | Fail | Tempoh | Hook |
|---|---|---|---|
| 1. Kenapa kena rehat | `BP_Part1_KenapaKenaRehat_1080x1920.mp4` | 0:45 | "Korang perasan tak, kenapa setiap kali korang datang klinik ataupun hospital..." (c111125 0:05.3) + tajuk "Kenapa kena REHAT 5-10 MINIT sebelum cek tekanan darah?" |
| 2. Naik turun tangga | `BP_Part2_NaikTurunTangga_1080x1920.mp4` | 1:12 | "sekejap lagi saya akan naik tangga dan turun tangga sebanyak 10 kali" (c111125 0:37.2) atas footage tangga x8 |
| 3. Keputusan | `BP_Part3_Keputusan_1080x1920.mp4` | 1:14 | "Guys nampak tak? 164/92 selepas berjalan 10 tingkat dan terus cek" (c111834 1:10.3) + kilat merah + gambar skrin |

Baris suara (detik sumber) - lihat `tools/gen.py`. Ringkas:
- Part 1: c111125 0:05.3-0:13.0, 0:13.1-0:20.2, 0:24.8-0:25.5 ("Kenapa?"), 0:25.5-0:31.1, 0:31.4-0:48.4; teaser = tangga 2:19-2:40 x8.
- Part 2: c111125 0:37.2-0:41.3 (hook), 0:48.8-1:40 x8 (duduk + pasang cuff), 2:55.9-3:04.3 (bacaan 135/84, "jom jalan-jalan");
  tangga c111546: berjalan x8 di antara kiraan, kiraan suara asal 1x: 0:28.5, 0:47.4, 1:07.4, 1:27.5, 1:48.2, 2:08.5, 2:32.2, 2:55.1,
  3:19.6 ("sembilan, guys, satu lagi"), 3:48.4-3:59.0 ("sepuluh, ibarat naik tangga 10 tingkat ... let's go");
  teaser c111834 0:14.9-0:17.2 ("Korang rasa berapa tekanan darah saya?").
- Part 3: c111834 1:10.3-1:20.9, c111125 2:55.9-3:00.8 (135/84), kad VS, c111834 1:21.1-1:42.4, 1:49.2-1:56.7, 1:57.2-2:11.1, 2:11.1-2:16.2, 2:20.0-2:25.6.

`tools/words.tsv` = masa perkataan (whisper medium per segmen); `tools/mktranscript.py` -> `transcript.json` dengan pembetulan.

## Caption & cover
- `CAPTIONS.md`: caption TikTok / IG / Facebook / YouTube untuk setiap part.
- `covers/BP_PartN_Cover.jpg` (1080x1920): jana semula dengan `bash tools/covers.sh` (frame sumber + `tools/covers.cjs`).
