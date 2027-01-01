# Gaya edit video yang diluluskan: **Versi 1** dan **Versi 2**

Pengguna meluluskan kedua-dua gaya ini pada 2026-11-24 ("Aku suka sangat 2 2 versi ni... kekal versi ni").
Bila pengguna sebut **"Versi 1"** atau **"Versi 2"**, ikut gaya di bawah. Kalau dia minta "2 versi", buat kedua-duanya.
Projek rujukan: `promo/` (video promo Set Alooma Premium). Generator: `promo/tools/gen1.py` (Versi 1) dan
`promo/tools/gen2.py` (Versi 2), helper bersama `promo/tools/common.py`, mixer audio `promo/tools/mix.py`.
Salin dan sesuaikan generator ini untuk video baru; jangan tulis dari kosong.
Contoh kedua: `insole/` (promo tapak kasut, suara dari BEBERAPA klip). `insole/tools/common.py` + `mix.py` menyokong
`E.say(name, a, b, clip="<klip>")` (setiap segmen suara ada klip sendiri, audio `assets/a_<klip>.wav`), dan
`insole/tools/gen1.py` / `gen2.py` memuatkan rupa + helper terus dari `promo/tools/gen1.py` / `gen2.py` (satu sumber).
Guna `insole/tools/` sebagai titik mula untuk projek baru.

**Promo atau kenangan?** Jangan anggap setiap video ialah promosi. Kalau pengguna tak sebut produk dan footage nampak
macam momen keluarga (cth. `pizza/`: anak masak untuk kenangan), buat **video kenangan**: tiada CTA/beg kuning/"komen 1-5",
penutup = kad kertas lukisan tangan (tajuk, nama, tarikh dari nama fail, ucapan sayang) atas shot orang itu sendiri.
Kalau ragu, tanya dulu sebelum render.

Cakap dengan pengguna dalam Bahasa Melayu santai ("awak/korang"). Dalam teks skrin, eja **"supplement"**, bukan "suplimen".

## Aliran kerja (kedua-dua versi)
1. Muat turun sumber (folder Drive yang dikongsi "anyone with link" boleh dimuat turun dengan
   `curl "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"`).
   Probe. Tukar ke H.264 1080×1920 30fps dengan keyframe setiap 1 s (`-g 30`), klip senyap guna `-an`.
2. **Transcribe dulu** (`npx hyperframes@0.9.79 transcribe <wav> --model medium --language ms`; fail ditulis sebelah wav).
   Baca keseluruhannya. Betulkan ejaan jenama/perkataan dalam `transcript.json` (cth. Aloma→Alooma, Lapid→Lapik).
3. Contact sheet (0.5–1 fps) setiap klip: cari teks burned-in, inset, dan shot terbaik untuk hook/montaj.
   Semak spektrogram: bahagian yang hanya muzik (bukan suara) jangan guna audionya.
4. Pilih **hook** paling kuat (masalah/kejutan) dan letak di depan. Buang ayat berulang. Potong pada titik senyap
   (`tools/snap.py`), kemudian **sahkan setiap sambungan** dengan transcribe semula audio mix.
5. Jana, `hyperframes lint` (0 ralat), `snapshot --at ...` momen penting dan **tengok** hasilnya.
6. Render `--quality delivery`, kemudian `python3 tools/mix.py vN render.mp4 akhir.mp4`.
   Hantar fail (SendUserFile) dan PushNotification bila siap kalau pengguna minta.
   **Cover photo WAJIB untuk setiap video siap** (pengguna minta 2026-12-10: "Lepas ni buat siap siap cover photo untuk
   setiap video yang dah siap"), tak payah tunggu diminta. 1080×1920 JPG di `covers/<NAMA>_Cover.jpg`, dibina dengan
   `tools/covers.sh` + `tools/covers.cjs` (salin dari `epfr/tools/` atau `meja/tools/`). Latar = frame terbaik dari footage
   (muka jelas/ekspresi kuat), pill kuning + tajuk chrome Archivo Black + kata kuning (hook video), 2–3 polaroid inset,
   kotak putih + chip + @khalidkacak. **Tajuk di TENGAH-TENGAH cover** (y ≈ 800–1150; pengguna: "Tulisan kat tengah tengah"):
   anjak gambar latar ke atas supaya muka di atas tajuk, latar kabur gelap di bawah (rujuk `epfr/tools/covers.cjs`).
   Jangan tutup muka, tiada emoji
   dalam tajuk chrome. Tengok hasilnya sebelum hantar; hantar cover sekali dengan video.
7. Commit projek (bukan footage/render). Beritahu pengguna: apa dipotong (dengan masa), dari mana hook,
   perkataan audio yang tak pasti, dan sama ada push berjaya.

## Bunyi (kedua-dua versi)
- Semua `<video>` di Hyperframes `muted`; bunyi dibina oleh `tools/mix.py`: suara asal dipotong ikut edit (fade 25–35 ms),
  muzik latar CC0 (FreePD, `assets/music/`) rendah bawah suara (~0.14–0.16) dan naik masa montaj (~0.6), fade di hujung,
  SFX bundel (whoosh, pop, impact, error, notification, click, riser) dengan puncak 1 frame selepas visual.
- Target −15 LUFS, true peak ≤ −1.5 dBTP (loudnorm dua laluan). Jangan guna audio muzik dari footage sumber.
- **Muzik mesti selamat untuk komersial** (TikTok Shop / beg kuning dan YouTube — pengguna minta): guna hanya trek
  public domain / CC0 (FreePD dalam `promo/assets/music/`, `CREDITS.txt`). Jangan guna lagu popular atau muzik "free"
  yang bersyarat (cth. non-commercial, atau perlu atribusi yang mungkin terlupa).
- **TikTok Shop / beg kuning: muzik CC0 pun kena MUTE** (2026-12-02, video Sihaté: "Get more views: Change sounds to unmute").
  TikTok hanya benarkan bunyi dari **Commercial Music Library** dia untuk post affiliate. Jadi untuk video beg kuning,
  hantar **SATU fail sahaja: TANPA MUZIK** (`NOMUSIC=1 python3 tools/mix.py vN render.mp4 out.mp4`: suara + SFX sahaja;
  pengguna: "Tak nak yang ada music.. Hantar 1 je"). Kalau perlu muzik, pengguna tambah sendiri dalam app dari "Commercial sounds".
- **DEFAULT SEMUA VIDEO = TANPA MUZIK** (2026-12-12, video Timbang: "Tak payah letak sound music.. Susah aku nak letak video
  beg kuning"). Walaupun pengguna minta "letak lagu", dia post semua video dengan beg kuning, jadi TikTok mute muzik CC0.
  Sentiasa `NOMUSIC=1` (suara + SFX). Kalau pengguna minta muzik, ingatkan dia dulu yang TikTok akan mute post beg kuning.
- **Kalau pengguna minta "muzik original (tak kena mute)"** (2026-12-13, video sikat GOKOCO): jangan guna trek luar langsung.
  Jana muzik sendiri dengan `sikat/tools/music.py` (sintesis numpy: keys, bass, dram, pluck; tiada sampel). Tiada rakaman
  pihak ketiga, jadi TikTok tak jumpa padanan bunyi. Mix dengan `NOMUSIC= bash tools/fin.sh ...` (~0.13 bawah suara).

---

## VERSI 1 — House style (zoom + kad gelap + kad lukisan tangan)
Rujukan: `promo/v1/`, hasil "ALOOMA_Versi1" (1:25).

**Struktur:** Hook masalah (cold open, ~6 s) → cut pantas ke penyelesaian ("Let's go!") → isi dengan suara asal →
montaj muzik dengan label besar → reveal **SIAP!** (riser + impact) → b-roll suasana ("MEWAH") → kad CTA.

**Hook:** gambar/klip masalah (cth. tilam bertompok) dengan Ken Burns, bulatan dakwat merah dilukis atas masalah + bunyi error,
tajuk Archivo Black di jalur bawah: baris pertama sudah ada pada frame 0 (thumbnail), kata kunci kuning, kata kejutan
merah besar ("PETA DUNIA?!") + garis bawah kuning dilukis + bass impact. Kemudian whoosh ke "Penyelesaian dia? SET ALOOMA".

**Kamera (banyak zoom in/out — pengguna minta):**
- Re-frame keras pada setiap cut (1.0 / 1.08 / 1.04 / 1.1).
- Zoom lancar pada hampir setiap ayat baru (≥2.2 s jarak), 0.7 s `power2.inOut`, skala 1.0–1.22 dengan sedikit drift x.
- **Zoom slam** 1.28 dalam 0.22 s `expo.out` pada kata kunci (jenama, harga/mahal, "tak cantik", "waterproof", "bersih",
  "wajib", "go"), whoosh pada separuh daripadanya.
- Bila kad bawah di skrin: skala ≥1.2 dan angkat frame supaya muka di atas kad. Montaj/b-roll: slow push 1.1–1.15 setiap shot.

**Grafik (jalur bawah, y ≈ 880–1400, x 120–960):**
1. **Kad gelap** `rgba(12,18,38,.88)`, radius 28, Montserrat 800, tajuk Archivo Black, kuning `#FFC928`, merah `#FF4D4D`,
   hijau `#3DDC84`: senarai item ditanda ✓ ikut sebutan, chip (cth. WATERPROOF / NON-WATERPROOF, yang ditolak dipangkah),
   **cop** bersudut (cth. "ALOOMA!" pop setiap kali jenama disebut, "PILIH INI!"), "WAJIB PAKAI!" + perisai dilukis.
2. **Kad kertas lukisan tangan** (pengguna suka): kertas `#FFF8E7` + pita kuning, masuk `back.out(1.4)`, garisan dilukis
   (`pathLength=1`), tulisan Caveat / Permanent Marker dilap kiri ke kanan. Lukis apa yang disebut (orang lidi + belon cakap,
   swatch warna dipangkah/ditanda, kalendar "2-3 bulan" → tilam berkilau).
- Tiada bahagian tanpa grafik: kad baru setiap ~5–10 s, setiap elemen mendarat pada perkataannya.
- Montaj: label Archivo Black 124px tengah bawah (putih + kata kuning), masuk scale 1.5→1 + blur, whoosh setiap cut.
- CTA: kad gelap "Nak bilik cantik macam ni?" + butang kuning bulat dengan ikon beg **TEKAN BEG KUNING** (berdenyut, click)
  + "Komen 1 hingga 5". Fade keluar 0.4 s.

---

## VERSI 2 — Gaya video reference (motion design moden, kanvas bersih)
Rujukan: `promo/v2/`, hasil "ALOOMA_Versi2" (1:08). Diilhamkan oleh klip contoh pengguna
("NAK EDIT VIDEO GUNA AI TAPI TAK TAHU NAK START").

**Fon & warna:** Plus Jakarta Sans 600–800. Neon lime `#C8FF2E` dengan glow berlapis, biru `#2347FF` untuk kata kunci,
merah `#E5383B`, teks gelap `#12131A`, kanvas `#F3F3F0`.

**Elemen tetap:**
- **Pill atas** gelap lut sinar (blur), tengah atas, 2 baris: soalan kecil + tajuk tebal (cth. "Nak bilik cantik macam hotel?" /
  "1 SET ALOOMA"). Muncul bila hook mengecil masuk ke dalamnya, kekal sampai akhir.
- Pemusatan guna `left:0; right:0; margin:0 auto; width:fit-content` (jangan `translateX(-50%)` — GSAP scale merosakkannya).

**Struktur & teknik:**
1. **Hook:** nombor neon gergasi (cth. "6") + "ITEM / 1 SET SAHAJA" putih dengan kata neon, di atas footage;
   **karusel 3D** kad produk (gambar dipotong dari footage, sudut bulat, bingkai putih) berpusing di separuh bawah;
   pill putih kecil ("guys, tengok ni!"). Hujung hook: tajuk mengecil ke pill atas.
2. **Footage bercakap:** nama item putih tebal besar (96px) di bawah, masuk scale 1.25→1 + blur; **pill putih kecil** dengan
   kata kunci biru (cth. "jenama? **ALOOMA** ✓", bunyi notification).
3. **Transisi blur → neon:** footage blur 36px + gelap, label kecil ("brand dia dipanggil"), kata neon gergasi (ALOOMA) + impact,
   pill kaca kecil di bawah.
4. **Scene kanvas putih** (dot grid + blob lavender & lime kabur): lencana seksyen kiri atas (petak putih huruf biru + label),
   **kad kaca** putih dengan gambar, chip lime "✓ cadangan", kad yang ditolak jadi kelabu/kecil, kapsyen tebal hitam
   dengan kata kunci biru di bawah; **petak persamaan** (Lapik + 2–3 bulan = ✓ biru) diikuti kad bukti bergambar.
5. **Masalah:** latar gambar kabur gelap + kad kaca bergambar di tengah, kapsyen putih kata merah, **tag merah** terapung
   ("✗ tompok", "✗ kotor", "✗ peta dunia") + bunyi error, kad bergegar sedikit.
6. **Montaj:** cut 1.6 s dengan pill putih huruf kecil ("pasang cadar"), "LET'S GO!" neon, slow push setiap shot.
7. **Reveal:** "SIAP!" neon + tag kaca terapung "LEMBUT +", "CANTIK +", "PREMIUM +".
8. **Kad akhir:** latar footage kabur, kad kaca putih bergambar produk + nama + senarai isi, **butang pill biru** bercahaya
   "TEKAN BEG KUNING SEKARANG" (click, berdenyut), "klik beg kuning ↓", pill "komen 1 hingga 5".
- Kamera tetap zoom in/out (re-frame pada cut, zoom lancar 1.0–1.16, punch 1.24 pada kata kunci) tapi tiada angkat-frame.

---

## Format "TOUR" (klip rujukan rumah Shah Alam, 2026-12-16) — default lama (sehingga 2027-01-01), guna bila pengguna minta "TOUR"
Pengguna: "Lepas ni utk video aku.. cuba ikut konsep video ni.. dengan sound effect yang dia pakai.."
**DILULUSKAN 2026-12-18** selepas tengok demo LIPOC_2_3Kesan_GAYABARU: "Ok mantap, guna gaya ni untuk semua video lepas ni".
Rujukan: `tour/README.md` (analisa), helper `tour/tools/tour.py` (kelas `Tour(X)` atas `Expl` explainer), SFX sendiri
`tour/tools/sfx3.py` → `promo/assets/sfx/{tap,shutter,flash}.mp3`. Demo/template: `lipo6/tools/gen_tour.py` (projek `lipo6/t1`,
hasil "LIPOC_2_3Kesan_GAYABARU"). Untuk video baru salin `lipo6/tools/` (gen.py, gen6.py: `W6.run` kekal sumber + jeda
dipendekkan, `o()`, `src()`) + `tour/tools/tour.py`, dan pastikan `common.py` ada PEAK/DUR/VOL untuk tap/shutter/flash.
Cutout perlu `pip install mediapipe && apt-get install -y libegl1 libgles2`.
- **Struktur:** walk-and-talk / talking head, suara asal sepanjang video (jeda sahaja dipendekkan). Hook = dia dipotong (cutout)
  di depan gambar/klip produk (`X.behind(..., fade=0)`, teks sudah ada pada frame 0) → brush wipe (`T.wipe(rev=True)`) ke
  footage sebenar → isi ikut seksyen dengan **flash kuning** (`T.flash`) antara seksyen → CTA (kad beg kuning atas klip produk)
  → **"Follow for more @khalidkacak" + kad profil** (`T.follow`, avatar `assets/img/avatar_khalid.jpg`).
- **Tajuk di 1/3 ATAS** (y≈170–480) atas gradient gelap: baris kecil tulisan tangan (Caveat, condong −2°) + baris besar
  Montserrat 800 putih (kata kunci kuning `#FFC928`) yang pop pada perkataannya (scale 1.28→1 + blur). Senarai = baris demi
  baris (cth. "ROS" / "Free Radical"); nombor besar boleh ada ekor skrip kecil ("ke atas"). `T.title(script, bolds, t1, tail=)`.
- **Sari kata SATU perkataan** (Montserrat 800, 74px, putih, tanpa kotak, y≈1290), disembunyi bila tajuk di skrin. `T.captions()`.
- **B-roll PENUH skrin** (`T.cut`, slow push) untuk produk/bukti; anak panah kuning dilukis + label (`T.arrow`, cth. "1000 mg").
- **SFX (wajib, ikut rujukan):** `tap` setiap baris teks muncul, `shutter` (klik berganda) setiap cut / tajuk besar baru,
  `flash` setiap kilatan kuning, whoosh lembut pada brush wipe. Muzik: rujukan sangat perlahan (~16 dB bawah suara); kita
  ikut default NOMUSIC (beg kuning).
- Teks burned-in dalam footage pengguna (tajuk/label CapCut): jangan tindih, tambah `X.quiet` dan atur tajuk di luar masa itu.
- Cover photo tetap wajib (lihat aliran kerja langkah 6).

## Format "STUDIO" (klip rujukan UI explainer Flowmaster, 2027-01-01) — **DEFAULT untuk SEMUA video baru**
Pengguna: "Nanti try edit video aku format macam ni.. Nampak lebih profesional". Rujukan + analisa: `proref/README.md`,
helper `proref/tools/studio.py` (kelas `Studio`), template `plug/tools/gen.py` → "Plug3Pin_Studio".
**DILULUSKAN sebagai default 2027-01-01** selepas tengok Plug3Pin_Studio: "Cantik giler" / "Betul.. Default yang ni..".
Untuk video baru: salin `plug/tools/` (gen.py, vmix.py, vfin.sh, covers.*), symlink `assets/fonts`, `assets/sfx` ke
`promo/assets` dan `node_modules` ke `proref/node_modules`; gen.py import `proref/tools/studio.py` (satu sumber).
- Kanvas kelabu cerah + blob lembut, **lead serif italic** (Instrument Serif) + **kata kunci tebal rapat** (Inter Tight 800,
  `[kata]` = merah `#EF3E2C`), kotak merah `hl`, kad putih bayang lembut, kad kaca gelap (bar / prompt menaip + kursor klik).
- Transisi: **bulatan** masuk/keluar kanvas (`canvas_in/out`), **panel atas** turun tolak footage ke bawah (`panel`, hook
  `instant=True` supaya frame 0 ada tajuk). Footage dalam kad (`vcard`) untuk langkah-langkah. Tag merah ✕ / hitam ✓,
  pil putih, kaunter + cincin, cop APPROVED, butang beg kuning + kursor, kad follow @khalidkacak.
- Sari kata 1–3 perkataan dalam pil gelap, disembunyi dalam kanvas. SFX UI: key, mouse, swish, blip, tickk (`proref/tools/sfx_ui.py`).
- Talking head rumah → `proref/tools/relight.py` (latar gelap biru macam studio). NOMUSIC seperti biasa.

## Format "KINETIC" (klip rujukan reviewer "5 kekurangan", 2026-12-26) — guna bila pengguna minta "macam video ni" / kinetic
Pengguna: "Cuba buat video lipokids macam video lagi 1 ni". Rujukan: `lkref/` (README, `lkref/tools/kin.py`, demo
`lkref/tools/gen_k.py` → "LipoKids_Kisah_Anak"). Bukan default (default = STUDIO).
- Talking head, suara asal sepanjang video, jump cut rapat. **Sari kata kinetik setiap frasa, kiri atas** (x 64, y≈150):
  baris kecil Montserrat 700 + **kata kunci BESAR** (Montserrat 800 ~96px) ditaip huruf demi huruf + baris kecil;
  putih atas footage/biru, hitam atas kertas. `K.captions()`.
- Latar bertukar: footage penuh / **kanvas kertas** (`K.paper`) atau **kanvas biru blueprint** (`K.blue`) dengan footage /
  b-roll dalam kad bulat besar; dissolve **blok piksel biru** (`K.pix`) pada setiap tukar kanvas; **tag merah** seksyen
  (`K.tag`), **label merah + garisan** (`K.label`), hati merah (`K.heart`). Penutup: kad beg kuning + follow (TOUR).

## Format "EXPLAINER" (klip rujukan rupiah/IHSG, 2026-12-10) — format sebelum TOUR, guna bila pengguna minta "explainer"
Pengguna: "Lepas ni follow step up dan konsep video ni.. Tapi kekalkan follow @khalidkacak utk akhir video".
Rujukan: `explainer/` (README, demo `explainer/tools/gen.py` atas footage EPFR). Salin `explainer/tools/` (gen.py, expl.py,
cutout.py, common.py, mix.py) untuk video baru. Setup setiap sesi: `pip install mediapipe && apt-get install -y libegl1 libgles2`.
- **Struktur:** hook = ayat paling kuat/mengejutkan dulu (tajuk campur serif+sans) → light leak → isi, dipecah jadi seksyen
  bernombor **1) 2) 3)** (skrin blur + nombor serif + baris italic merah/emas) → rumusan → "komen kat bawah" →
  **penutup FOLLOW @khalidkacak** (wajib, setiap video).
- **Talking head sepanjang video**, semua jeda/gagap/ulang dibuang (jump cut rapat), re-frame 1.0/1.07/1.03/1.1 pada setiap cut,
  punch kecil 1.13 pada ayat penting.
- **B-roll DI BELAKANG orang** (bukan penuh skrin): gambar/video di bahagian atas frame, pudar ke bawah, orang dipotong
  (cutout) dan berdiri di depan; screenshot/gambar bukti = kad putih bergaris hijau di atas kepala. Tukar b-roll ikut topik.
- **Sari kata kecil** 1–3 perkataan (Montserrat 700, 54px, putih) di paras dada, bukan atas muka. **Ayat penting** = tipografi
  campur Playfair Display italic + Montserrat 800, kata kunci emas `#F7C948` / merah `#E5484D`, masuk perkataan demi perkataan.
- Bunyi: muzik CC0 perlahan (~0.10) bawah suara + whoosh lembut pada seksyen/leak, pop+click pada follow.
  **Beg kuning/TikTok Shop:** masih NOMUSIC, dan tambah kad produk + "TEKAN BEG KUNING" SEBELUM penutup follow.
- Cover photo tetap wajib (lihat aliran kerja langkah 6).

## Format "affiliate fast-cut" (klip contoh phone cooler, 2026-12-03) — format lama, guna bila pengguna minta
Pengguna lulus 2026-12-03 ("Mantap.. Teruskan konsep macam ni"), tapi sekarang default = format STUDIO.
Guna fast-cut hanya bila pengguna minta "fast-cut" / konsep phone cooler.
Salin `pika/tools/gen.py` dan sesuaikan (segmen suara, hook, label, tag, gambar produk, CTA).
Rujukan: `pika/` (`pika/tools/gen.py`, berdiri sendiri, guna `common.py`). Untuk video beg kuning ringkas (~20-25 s):
sari kata SATU perkataan (Montserrat 900 putih, y≈1440), re-frame keras setiap ~1.1 s + punch pada kata kunci,
tajuk chrome (Archivo Black, gradient perak, glow biru / merah), cincin cahaya SVG berputar sekeliling produk,
label kotak putih (lap kiri→kanan), tag ikon terapung (bulatan hitam + jalur putih condong), widget kaca (bar + nombor),
gambar produk kedai sebagai kad bulat atas latar kabur, kad produk kaca + butang "TEKAN BEG KUNING" + anak panah.
Tanpa muzik (NOMUSIC=1).
