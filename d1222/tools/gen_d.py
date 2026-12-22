"""i-Kiddo "Pembalut Buku Dengan Pelekat" (instant book cover with tape) — 3 videos, ~1 min, TOUR format, beg kuning, NOMUSIC.
User brief (2026-12-22): "Dari video file ni.. buatkan 3 video.. 2 video yang ada suara aku (lelaki) 1 video dari suara
wanita (isteri aku) guna konsep seperti sebelum ni.. 1 video 1 minit".
Footage (Drive, 2026-12-22):
  M  = c261222_154727  him at the dining table, full explanation (81 s, male voice)
  R  = c261222_161831  him with the finished stack: "inilah hasilnya" (38 s, male voice)
  W  = c261222_155225  his wife's voice over hands wrapping a book (73 s, female voice, no face)
  silent b-roll: K (154520, hands + covers, 54 s), J (155437, tape strip pressed, 15 s), L (161118, label close-up, 8 s)
  photos: the 4 size labels (Small / Medium / Medium Plus / Large).
  a1 = his voice: hook "1 buku < 1 minit, 20 buku 20 minit" -> old way -> features -> demo -> sizes -> beg kuning
  a2 = his voice: hook "inilah hasilnya" (finished stack) -> no cutting/taping -> demo -> touch-up -> 4 sizes -> beg kuning
  w1 = her voice: hook "2-3 minggu lagi buka sekolah" -> zaman dulu (stres!) -> instant cover demo -> sizes -> check out
  python3 tools/mkwords.py && python3 tools/gen_d.py [a1 a2 w1]
  bash tools/fin.sh a1 PembalutBuku_1Minit   (etc.)
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen6
from gen6 import W6, src, FOOT, ROOT, r3, write_project
from tour import Tour

M, R, W = "c261222_154727", "c261222_161831", "c261222_155225"
K, J, L = "c261222_154520", "c261222_155437", "c261222_161118"
gen6.GAIN.update({R: 1.4, W: .62})
SHOP = ("assets/img/prod.jpg", "Pembalut Buku<br><i>i-Kiddo</i>", "Book cover with tape<br>siap pelekat &middot; banyak saiz",
        "&#10003; ada di beg kuning")
LAB = {"S": "assets/img/full_161101.jpg", "M": "assets/img/full_161115.jpg", "MP": "assets/img/full_161059.jpg",
       "L": "assets/img/full_161105.jpg"}
CAPFIX = {"20": "20"}


def icut(T, img, t0, t1, push=1.08, sfx=True):
    """full-screen photo (TOUR cut) over the voice."""
    E = T.E
    sid = E.shot(t0, t1 - t0, img, 0, kind="img", layer=1)
    T.A(f'tl.fromTo("#{sid}", {{opacity:0, scale:1.05}}, {{opacity:1, scale:1, duration:.12, ease:"power2.out"}}, {r3(t0)});')
    T.A(f'tl.to("#{sid}", {{scale:{push}, duration:{r3(t1 - t0 - .12)}, ease:"none"}}, {r3(t0 + .12)});')
    if sfx:
        E.fx("shutter", t0, .35)
    return sid


def opener(T, src_, ms, t1, push=1.1):
    """full-screen b-roll already on screen at frame 0 (thumbnail), hidden later by a brush wipe."""
    E = T.E
    sid = E.shot(0, t1, src_, ms, layer=1)
    T.A(f'tl.fromTo("#{sid}", {{scale:1}}, {{scale:{push}, duration:{r3(t1)}, ease:"none"}}, 0);')
    return sid


def finish(v, T, cta, cta_src, cta_ms, tail=1.4):
    X, E = v.X, v.E
    v_end = E.t
    shop_end = r3(v_end + tail)
    E.hold(shop_end - v_end)
    E.hold(2.8)
    total = r3(E.t)
    E.shot(v_end, r3(total - v_end), FOOT + K + ".mp4", 0.3, style="transform:scale(1.08);")
    T.cut(FOOT + cta_src + ".mp4", cta - .05, v_end, ms=cta_ms, push=1.06)
    X.shop(*SHOP, cta, shop_end)
    T.follow(shop_end, total, "assets/img/avatar_khalid.jpg")
    T.captions(fix=CAPFIX)
    X.camera()
    X.fade_out(total)
    E.music = [(0, .08), (total, .08)]
    proj = os.path.join(ROOT, v.name)
    write_project(E, proj, total, card_lift=False, bg="#000")
    p = json.load(open(os.path.join(proj, "edit-plan.json")))
    p["music_file"] = "assets/music/original3.wav"
    json.dump(p, open(os.path.join(proj, "edit-plan.json"), "w"), indent=1)
    if not os.path.lexists(os.path.join(proj, "assets")):
        os.symlink("../assets", os.path.join(proj, "assets"))
    X.make_cutouts()
    print(v.name, "voice ends", r3(v_end), "total", total)


# ==================================================================== A: his voice, "1 buku < 1 minit"
def a1():
    v = W6("a1", talk=[M]); X, E = v.X, v.E
    T = Tour(X)
    o = lambda t, c=M: v.o(t, c)
    s = lambda w, n, c=M: v.o(src(c, w, n), c)

    v.run(M, 51.98, 57.33)       # satu buku ni tak sampai satu minit, kalau ada 20 buku, hanya perlukan 20 minit sahaja
    v.run(M, 0.0, 4.14)          # inilah kerja-kerja mak-mak ayah terutamanya bila nak balik sekolah
    v.run(M, 4.14, 11.28)        # so guys tak payah dah korang beli pembalut besar lepas kita kena potong-potong, stapler, selotip
    v.run(M, 11.28, 14.70)       # sekarang ni kita dah ada pembalut buku instant yang macam ni
    v.run(M, 23.98, 27.21)       # tak payah potong, tak payah apa dah, dia memang ngam-ngam size dia
    v.run(M, 27.28, 33.36)       # dan dia ada pelekat siap-siap, so korang boleh lekatkan kat sini, dapat sekali dengan bahagian nama
    v.run(M, 41.18, 51.90)       # lepas tu kita balut, balut ni tak sampai satu minit pun ... selotip, cabut dan tampal
    v.run(M, 58.98, 63.59)       # ada banyak size dan yang isteri saya beli ni adalah yang combo, dapat semua size
    v.run(M, 65.87, 71.56)       # size yang kecil, size yang sederhana, dan yang ini size yang besar
    v.run(M, 71.56, 76.96)       # so kalau korang berminat, dapatkan terus dekat beg kuning sekarang sebab sekolah dah nak buka

    # ---------------------------------------------------------------- hook: him cut out over the label close-up
    hend = o(57.33)
    hb = X.behind(FOOT + L + ".mp4", 0, hend, ms=2.6, height=1250, push=1.1, fade=0)
    T.wipe(hb, hend - .45, rev=True)
    T.title(("balut 1 buku", 0.0), [("Tak Sampai 1 Minit", 0.0, 96, "y")], s("kalau", 54.11) - .05, top=150, cut_sfx=False)
    T.title(("kalau ada 20 buku", s("kalau", 54.11)), [("20 Minit Je!", s("minit", 56.53), 140, "y")], hend, top=150)

    # ---------------------------------------------------------------- old way
    T.title(("kerja mak ayah", s("kerja", .5)), [("Balut Buku Anak", s("sekolah", 3.79), 108, "y")], o(4.14), top=150)
    T.title(("tak payah dah", s("tak", 4.68)), [("Potong-Potong", s("potong", 8.52), 104), ("Stapler", s("stapler", 9.28), 104),
                                                 ("Selotip", s("selotip", 9.73), 104, "y")], o(11.28), top=150, cut_sfx=False)
    # ---------------------------------------------------------------- solution
    T.flash(o(11.28) + .02)
    T.cut(FOOT + L + ".mp4", o(11.28), o(14.70), ms=3.6, push=1.1)
    T.title(("sekarang dah ada", s("sekarang", 11.26)), [("Pembalut Buku", s("pembalut", 12.51), 110),
                                                         ("Instant!", s("instant", 13.30), 150, "y")], o(14.70), top=150, cut_sfx=False)
    # ---------------------------------------------------------------- features
    T.flash(o(23.98) + .02)
    T.cut(FOOT + K + ".mp4", o(23.98), s("ngam", 26.03), ms=2.6, push=1.1)
    T.title(("tak payah potong", s("tak", 24.04)), [("Ngam-Ngam!", s("ngam", 26.03), 140, "y")], o(27.21), top=150)
    T.flash(o(27.28) + .02)
    T.title(("dah ada", s("ada", 27.56)), [("Pelekat Siap!", s("pelekat", 27.74), 124, "y")], o(30.9), top=150, cut_sfx=False)
    T.title(("dapat sekali", s("dapat", 31.25)), [("Label Nama", s("nama", 33.0), 130, "y")], o(33.36) + .1, top=150)
    # ---------------------------------------------------------------- demo (hands)
    T.flash(o(41.18) + .02)
    T.cut(FOOT + W + ".mp4", s("balut", 42.62), s("masukkan", 45.10), ms=44.6, push=1.08)
    T.title(("balut ni", s("balut", 42.62)), [("&lt; 1 Minit", s("minit", 43.96), 150, "y")], s("masukkan", 45.10), top=150)
    T.cut(FOOT + W + ".mp4", s("masukkan", 45.10), s("belakang", 47.59), ms=47.3, push=1.08)
    T.cut(FOOT + J + ".mp4", s("belakang", 47.59), o(51.90), ms=6.6, push=1.1)
    T.title(("selotip belakang", s("selotip", 49.01)), [("Cabut &amp; Tampal", s("cabut", 50.86), 110, "y")], o(51.90), top=150)
    # ---------------------------------------------------------------- sizes
    T.flash(o(58.98) + .02)
    t0 = o(58.98); t1 = o(63.59); d = (t1 - t0) / 4
    for k, key in enumerate(["S", "M", "MP", "L"]):
        icut(T, LAB[key], t0 + k * d, t0 + (k + 1) * d, sfx=k == 0)
    T.title(("ada banyak size", s("banyak", 59.30)), [("Combo", s("combo", 61.73), 160, "y")], t1, top=150, cut_sfx=False)
    T.title(("size", s("size", 65.91)), [("Kecil", s("kecil", 66.45), 110), ("Sederhana", s("sederhana", 68.12), 110),
                                         ("Besar", s("besar", 71.25), 110, "y")], o(71.56) + .3, top=150, cut_sfx=False)
    # ---------------------------------------------------------------- CTA
    T.title(("sekolah dah nak", s("sekolah", 75.76)), [("Buka!", s("buka", 76.63), 150, "y")], o(76.96), top=150)
    finish(v, T, s("dapatkan", 73.32), L, 0.0)


# ==================================================================== B: his voice, "inilah hasilnya"
def a2():
    v = W6("a2", talk=[R, M]); X, E = v.X, v.E
    T = Tour(X)
    o = lambda t, c=R: v.o(t, c)
    s = lambda w, n, c=R: v.o(src(c, w, n), c)
    sm = lambda w, n: s(w, n, M)
    om = lambda t: o(t, M)

    v.run(R, 0.0, 4.84)          # haa mak ayah, inilah hasilnya selepas kami dah balut, sekejap je guys
    v.run(R, 4.86, 13.85)        # korang tengok ni semua buku nampak sangat kemas ... pasang dengan anak-anak / sendiri boleh
    v.run(M, 4.14, 11.28)        # so guys tak payah dah korang beli pembalut besar ... potong-potong, stapler, selotip
    v.run(M, 11.28, 14.70)       # sekarang ni kita dah ada pembalut buku instant yang macam ni
    v.run(M, 41.18, 51.90)       # lepas tu kita balut, balut ni tak sampai satu minit pun ... cabut dan tampal
    v.run(R, 13.85, 18.13)       # untuk buku latihan dia sedikit lebih, nanti kita touch-up sikit, tapi pun mudah
    v.run(R, 18.69, 27.60)       # so kalau ambik combo korang dah tak risau ... dalam 4 balutan ni ada yang muat
    v.run(R, 27.60, 38.12)       # so korang boleh dapatkan ... pelekat siap-siap ... beg kuning, approved, sumpah memudahkan kerja

    # ---------------------------------------------------------------- hook: him cut out over the wrapped books
    hend = o(4.84)
    hb = X.behind(FOOT + W + ".mp4", 0, hend, ms=62.0, height=1250, push=1.1, fade=0)
    T.wipe(hb, hend - .45, rev=True)
    T.title(("balut buku sekolah", 0.0), [("Siap Sekejap Je!", 0.0, 104, "y")], s("hasilnya", 1.40) - .05, top=150, cut_sfx=False)
    T.title(("inilah", s("inilah", .98)), [("Hasilnya!", s("hasilnya", 1.40), 150, "y")], hend, top=150)

    T.title(("semua buku nampak", s("nampak", 6.68)), [("Kemas!", s("kemas", 7.85), 160, "y")], s("senang", 9.86), top=150)
    T.title(("senang nak", s("senang", 9.86)), [("Pasang", s("pasang", 10.35), 150, "y")], s("dengan", 11.53), top=150, cut_sfx=False)
    T.title(("dengan", s("dengan", 11.53)), [("Anak-Anak", s("anak", 11.83), 130), ("Sendiri", s("sendiri", 13.27), 130, "y")],
            o(13.85), top=150, cut_sfx=False)
    # ---------------------------------------------------------------- no more cutting / taping
    T.flash(om(4.14) + .02)
    T.title(("tak payah dah", sm("tak", 4.68)), [("Potong-Potong", sm("potong", 8.52), 104), ("Stapler", sm("stapler", 9.28), 104),
                                                  ("Selotip", sm("selotip", 9.73), 104, "y")], om(11.28), top=150)
    T.cut(FOOT + L + ".mp4", om(11.28), om(14.70), ms=3.6, push=1.1)
    T.title(("sekarang dah ada", sm("sekarang", 11.26)), [("Pembalut Buku", sm("pembalut", 12.51), 110),
                                                          ("Instant!", sm("instant", 13.30), 150, "y")], om(14.70), top=150, cut_sfx=False)
    # ---------------------------------------------------------------- demo (hands)
    T.flash(om(41.18) + .02)
    T.cut(FOOT + W + ".mp4", om(41.18), sm("masukkan", 45.10), ms=41.0, push=1.08)
    T.title(("balut ni", sm("balut", 42.62)), [("&lt; 1 Minit", sm("minit", 43.96), 150, "y")], sm("masukkan", 45.10), top=150, cut_sfx=False)
    T.cut(FOOT + K + ".mp4", sm("masukkan", 45.10), sm("belakang", 47.59), ms=44.0, push=1.08)
    T.cut(FOOT + J + ".mp4", sm("belakang", 47.59), om(51.90), ms=6.6, push=1.1)
    T.title(("selotip belakang", sm("selotip", 49.01)), [("Cabut &amp; Tampal", sm("cabut", 50.86), 110, "y")], om(51.90), top=150)
    # ---------------------------------------------------------------- touch-up + combo, 4 sizes
    T.flash(o(13.85) + .02)
    T.title(("buku latihan", s("latihan", 14.29)), [("Touch-Up Sikit", s("touch", 16.53), 112, "y")], o(18.13), top=150, cut_sfx=False)
    T.title(("ambik", s("ambik", 20.50)), [("Combo", s("combo", 20.82), 160, "y")], s("tadi", 22.88), top=150)
    t0 = s("tadi", 22.88); t1 = o(27.60); d = (t1 - t0) / 4
    for k, key in enumerate(["S", "M", "MP", "L"]):
        icut(T, LAB[key], t0 + k * d, t0 + (k + 1) * d, sfx=k == 0)
    T.title(("dalam", s("dalam", 25.35)), [("4 Saiz", s("4", 25.79), 170, "y")], t1, top=150, cut_sfx=False)
    # ---------------------------------------------------------------- CTA
    T.title(("dengan", s("dengan", 30.22)), [("Pelekat Siap", s("pelekat", 30.71), 120, "y")], s("dapatkan", 32.66) - .05, top=150)
    finish(v, T, s("dapatkan", 32.66), L, 0.0)


# ==================================================================== C: her voice, "2-3 minggu lagi buka sekolah"
def w1():
    v = W6("w1", talk=[W]); X, E = v.X, v.E
    T = Tour(X)
    o = lambda t, c=W: v.o(t, c)
    s = lambda w, n, c=W: v.o(src(c, w, n), c)

    v.run(W, 0.0, 8.88)          # lagi dua ke tiga minggu dah nak buka sekolah, apa lagi mak ayah? cepat tengok ... life saver
    v.run(W, 13.77, 17.14)       # antara benda yang penting? mestilah nak balut buku anak
    v.run(W, 21.52, 33.09)       # tak macam zaman dulu, pembalut besar gila, potong satu-satu, selotip ... ah, stres!
    v.run(W, 33.56, 61.29)       # sekarang ni tak payah macam tu dah, mudah ... pembalut buku instant ... dah settle guys ... dah siap
    v.run(W, 61.32, 69.87)       # dia ada banyak size, combo ... buku tulis, buku teks, buku latihan. jangan lupa check out

    # ---------------------------------------------------------------- hook: finished stack on screen at frame 0
    hend = s("cepat", 4.10)
    hb = opener(T, FOOT + R + ".mp4", 0.2, hend)
    T.wipe(hb, hend - .45, rev=True)
    T.title(("lagi 2-3 minggu", 0.0), [("Buka Sekolah!", 0.0, 128, "y")], s("apa", 2.81) - .05, top=150, cut_sfx=False)
    T.title(("apa lagi", s("apa", 2.81)), [("Mak Ayah?", s("mak", 3.28), 140, "y")], hend, top=150, cut_sfx=False)
    T.title(("cepat tengok,", s("cepat", 4.10)), [("Life Saver!", s("life", 8.29), 150, "y")], o(8.88), top=150)

    T.flash(o(13.77) + .02)
    T.title(("benda paling penting", s("antara", 13.68)), [("Balut Buku Anak", s("balut", 16.08), 108, "y")], o(17.14), top=150, cut_sfx=False)
    # ---------------------------------------------------------------- zaman dulu
    T.flash(o(21.52) + .02)
    T.cut(FOOT + K + ".mp4", o(21.52), s("potong", 27.52), ms=13.0, push=1.1)
    T.title(("zaman dulu", s("zaman", 22.23)), [("Pembalut Besar", s("pembalut", 24.61), 104), ("Potong 1-1", s("potong", 27.52), 104),
                                                ("Selotip", s("selotip", 29.74), 104, "y")], s("stres", 32.42) - .1, top=150, cut_sfx=False)
    T.title(None, [("STRES!", s("stres", 32.42), 200, "y")], o(33.09) + .2, top=170)
    # ---------------------------------------------------------------- now: instant cover
    T.flash(o(33.56) + .02)
    T.title(("sekarang", s("sekarang", 33.66)), [("Mudah!", s("mudah", 36.06), 150, "y")], o(37.0), top=150, cut_sfx=False)
    icut(T, LAB["S"], s("tengok", 37.97), s("dia", 41.44))
    T.title(("ada", s("ada", 38.84)), [("Pembalut Buku", s("pembalut", 39.58), 110), ("Instant", s("instant", 40.66), 150, "y")],
            s("dia", 41.44), top=150, cut_sfx=False)
    T.title(("dah ada", s("ada", 42.12)), [("Sticker", s("sticker", 42.31), 120), ("Selotip", s("selotip", 43.59), 120, "y")],
            o(44.4), top=150)
    T.title(("masukkan", s("masukkan", 46.56)), [("Page Depan", s("page", 48.24), 120, "y")], o(49.9), top=150)
    T.title(("cover dengan", s("cover", 51.39)), [("Selotip", s("selotip", 52.88), 140, "y")], o(53.9), top=150, cut_sfx=False)
    T.title(("tak sampai", s("sampai", 56.91)), [("Seminit!", s("seminit", 57.34), 160, "y")], o(58.95), top=150)
    T.cut(FOOT + R + ".mp4", s("tengoklah", 59.24), o(61.29), ms=4.6, push=1.08)
    T.title(("tengoklah,", s("tengoklah", 59.24)), [("Dah Siap!", s("siap", 60.94), 150, "y")], o(61.29), top=150, cut_sfx=False)
    # ---------------------------------------------------------------- sizes
    T.flash(o(61.32) + .02)
    T.title(("banyak size", s("banyak", 61.88)), [("Combo", s("combo", 64.14), 160, "y")], s("ada", 64.77) - .05, top=150, cut_sfx=False)
    icut(T, LAB["S"], s("ada", 64.77), s("ada", 65.90))
    icut(T, LAB["M"], s("ada", 65.90), s("ada", 66.85), sfx=False)
    icut(T, LAB["L"], s("ada", 66.85), s("jangan", 68.50), sfx=False)
    T.title(("ada size buku", s("ada", 64.77)), [("Tulis", s("tulis", 65.44), 120), ("Teks", s("text", 66.45), 120),
                                                 ("Latihan", s("latihan", 67.80), 120, "y")], s("jangan", 68.50), top=150, cut_sfx=False)
    finish(v, T, s("jangan", 68.50), L, 0.0, tail=1.8)


if __name__ == "__main__":
    which = sys.argv[1:] or ["a1", "a2", "w1"]
    for n in which:
        globals()[n]()
