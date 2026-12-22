# Pembalut buku i-Kiddo: 3 video TOUR (2026-12-22)

Brief: "Dari video file ni.. buatkan 3 video.. 2 video yang ada suara aku (lelaki) 1 video dari suara wanita (isteri aku)
guna konsep seperti sebelum ni.. 1 video 1 minit". Produk: i-Kiddo "Pembalut Buku Dengan Pelekat / Book Cover with Tape"
(beg kuning), jadi kad TEKAN BEG KUNING + follow @khalidkacak, TANPA MUZIK.

| projek | suara | hook | render |
|---|---|---|---|
| `a1` | lelaki (154727) | "1 buku tak sampai 1 minit, 20 buku 20 minit" | `PembalutBuku_1Minit` |
| `a2` | lelaki (161831 + 154727) | "inilah hasilnya" (timbunan buku siap) | `PembalutBuku_Hasilnya` |
| `w1` | isteri (155225) | "lagi 2-3 minggu dah nak buka sekolah" | `PembalutBuku_BukaSekolah` |

Suara dikenal pasti dengan pic (F0 median): 154727 ~157 Hz, 161831 ~145 Hz (lelaki), 155225 ~271 Hz (wanita).
Klip 154520, 155437, 161118 hampir senyap, jadi dijadikan b-roll. Gambar label 4 saiz = `assets/img/full_*.jpg`.

    python3 tools/conv.sh; bash tools/tr.sh; python3 tools/mkwords.py
    python3 tools/gen_d.py            # a1 a2 w1
    bash tools/fin.sh a1 PembalutBuku_1Minit   # (etc.)
    bash tools/covers.sh
