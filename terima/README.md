# terima/ — Video ucapan terima kasih (Wad Anggerik, KPJ Seremban, 9–11 Dis 2026)

Brief (2026-12-13): "Buatkan 1 video ucapan terima kasih saya.. Selitkan video video klip di background.." + nama:
Assoc. Prof. Dr. Syah Irwan (Pakar Bedah, Foot & Ankle Surgeon), Assoc. Prof. Dr. Azizul (Pakar Bius), Staff Bilik Bedah,
Staff Wad Anggerik, seluruh warga KPJ Seremban, isteri (jaga di wad), PRU BSN Takaful.

Video kenangan/penghargaan (BUKAN promo): tiada beg kuning. Suara = c1211_192843 (dia bertongkat di wad, hari balik).
Bahagian isteri = klip isteri suapkan dia makan (c1210_222513). Klip penginapan lain sebagai b-roll penuh + b-roll di belakang dia (cutout). Kad kredit nama (doktor, takaful). Penutup kad kertas
"Terima kasih" (semua nama, "Keluarga tercinta & semua yang mendoakan saya", tarikh) atas montaj malap, kemudian FOLLOW @khalidkacak. Muzik ORIGINAL lembut
(`tools/music.py 100 4`, varian 4 = tanpa dram), ~0.12 bawah suara.

```
bash tools/conv.sh; transcribe -> assets/tr_c1211_192843.json; python3 tools/mkwords.py
python3 tools/music.py 100 4; python3 tools/gen.py
NOMUSIC= bash tools/fin.sh v1 TERIMAKASIH_KPJSeremban; bash tools/covers.sh
```
Potongan (masa sumber 192843): simpan 0.05–16.50, 16.80–31.95, 32.30–39.75, 42.70–57.25, 57.50–69.15, 77.16–82.40,
88.42–90.95, 91.62–92.75. Dibuang: bunyi "Minculkan" (16.5–16.8), "So, saya nak ucapkan, ucapan saya," (39.8–42.7),
ulangan "ucapan ini adalah ucapan penghargaan saya kepada semua warga KPJ Seremban dan Prudential BSN Takaful, terima kasih"
(69.2–77.2), "dan semua yang (?) saya, mendoakan saya, tak berhenti putus mesej" (82.4–88.4, perkataan tak jelas), "Okay?", "Bye".
Tak pasti: "abang juru X-ray" (~19 s; whisper dengar "Jurul Isri / X-Ray"), "semua (staff) OT, bilik pembedahan" (~25 s).

## Video 2: POV_KPJSeremban (1:00, tanpa suara)
Kompilasi POV dari masuk wad (9 Dis 6:48 ptg) sampai discharge (11 Dis 7:28 mlm). Tiada audio klip (ada orang bercakap):
bunyi = muzik ORIGINAL (`tools/music.py 60 5`, varian 5: 84 BPM, lembut -> rentak ringan hari operation -> break masuk OT ->
penuh dari "selesai operation") + SFX. Setiap cut atas grid bar muzik (1 bar = 2.857 s). Cap "HARI n · tarikh · masa" diambil
dari nama fail klip. 18 babak ikut urutan masa + kad hitam "beberapa jam kemudian..." semasa operation, penutup FOLLOW.
```
python3 tools/music.py 60 5; python3 tools/gen_pov.py; NOMUSIC= bash tools/fin.sh pov POV_KPJSeremban; bash tools/covers.sh
```
