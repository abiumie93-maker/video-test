"""Lipo-C FAKE: 2 extra videos in a dark style (user 2026-12-22: "Buat lagi 2 video.. Total 3 video.. Buat versi macam
suspense / marah"). TOUR skeleton (top titles, 1-word captions, shop card, follow) + tools/dark.py looks + our own
synthesised dark SFX (tools/sfx_dark.py: heartbeat, drone, glitch, stamp, boom, tick, sting, bleep). NOMUSIC.
  s1  SUSPENSE "siasatan": N = c261223_023708 (2-min table walkthrough: selfie hook, box / email / print / water test)
  s2  MARAH: J = c261223_023809 (rant: "nak jual fake beg, jam boleh terima, tapi benda masuk badan..."),
      K = c261223_023729 ("sepatutnya makin sihat, tapi makin sakit"), M = c261223_003158 (talking head reactions), N
  python3 tools/mkwords.py && python3 tools/gen_s.py s1 s2
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gen6 import W6, src, FOOT, ROOT, r3, write_project
from tour import Tour
from dark import Dark

M, N, J, K = "c261223_003158", "c261223_023708", "c261223_023809", "c261223_023729"
IMG = "assets/img/"
SHOP = (IMG + "src/box_ori.jpg", "Narinar<br><i>Lipo-C</i>", "Improved Formula &middot; ORIGINAL<br>1000 mg vitamin C liposomal",
        "&#10003; ori di beg kuning")
R = lambda t: f'<span style="color:#FF4040">{t}</span>'
G = lambda t: f'<span style="color:#3DDC84">{t}</span>'


def icut(T, img, t0, t1, push=1.06):
    E = T.E
    sid = E.shot(t0, t1 - t0, img, 0, kind="img", layer=1)
    T.A(f'tl.fromTo("#{sid}", {{scale:1.1, opacity:0}}, {{scale:1, opacity:1, duration:.12, ease:"power2.out"}}, {r3(t0)});')
    T.A(f'tl.to("#{sid}", {{scale:{push}, duration:{r3(t1 - t0 - .12)}, ease:"none"}}, {r3(t0 + .12)});')
    E.fx("shutter", t0, .35)
    return sid


def setup(name, talk):
    v = W6(name, talk=talk)
    _run = v.run
    v.run = lambda c, a, b, **k: _run(c, a, b, **{"min_gap": .3, "keep": .09, **k})
    T = Tour(v.X)
    return v, T


def finish(v, T, D, bg, cta):
    X, E = v.X, v.E
    v_end = E.t
    shop_end = r3(v_end + 2.2)
    E.hold(shop_end - v_end)
    E.hold(2.8)
    total = r3(E.t)
    E.shot(v_end, r3(total - v_end), FOOT + bg[0] + ".mp4", bg[1], style="filter:blur(7px) brightness(.72); transform:scale(1.08);")
    X.shop(*SHOP, cta, shop_end)
    T.follow(shop_end, total, "assets/img/avatar_khalid.jpg")
    D.drone(total, .09)
    T.captions()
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


# ==================================================================== s1: SUSPENSE (siasatan)
def s1():
    v, T = setup("s1", [N])
    X, E = v.X, v.E
    D = Dark(T, "suspense")
    o = lambda t: v.o(t, N)
    s = lambda w, n: v.o(src(N, w, n), N)

    v.run(N, 0.4, 4.2)        # HOOK (selfie): guys, zaman sekarang ni paling senang kita nak kena tipu
    v.run(N, 4.25, 10.5)      # korang tengok ni, saya ada beli Lipo-C sebelum ni ... saya ingat yang ni dah original dah
    v.run(N, 13.15, 16.75)    # saya beli yang ni, yang ni memang betul-betul daripada Narinar Lipo-C
    v.run(N, 16.75, 19.4)     # tengok, korang tengok, tak sama guys
    v.run(N, 22.5, 28.15)     # colour tak sama, tulisan tak sama, kotak memang hampir sama
    v.run(N, 28.15, 35.2)     # BUKTI 1: improved formula panjang / ke bawah
    v.run(N, 35.2, 52.95)     # BUKTI 2: email @pgmail.com vs @gmail.com; bila saya email, yang ini dapat, yang ini tak dapat
    v.run(N, 54.3, 60.7)      # tak ada dalam email. so korang kena hati-hati, pastikan ambil yang betul-betul original
    v.run(N, 60.7, 74.1)      # BUKTI 3: tulisan ORI boleh rasa (tenggelam sikit); yang ini macam printed biasa je
    v.run(N, 74.1, 74.72)     # so kalau
    v.run(N, 75.45, 83.4)     # sekali imbas memang sebiji guys ... dah tersalah beli, baru tahu
    v.run(N, 83.4, 93.55)     # BUKTI 4: yang ini air dia cair sangat, campur air pun bercampur; Lipo-C sebenar tak bercampur
    v.run(N, 94.9, 102.4)     # dan dia sangat-sangat likat. so ini Lipo-C yang sebenar. yang ini adalah Lipo-C yang FAKE
    v.run(N, 102.4, 104.85)    # saya dah makan dekat 10
    v.run(N, 107.0, 111.15)   # tinggal 2 je. memang jahatlah orang-orang yang jual benda-benda fake macam ni
    v.run(N, 111.15, 112.25)  # so korang dapatkan
    v.run(N, 112.84, 119.65)  # dekat beg kuning sahaja. yang saya letak ni memang original daripada Narinar ...
    v.run(N, 119.85, 125.0)   # jangan beli daripada tempat-tempat lain dan tak original macam ni. memang mengarut

    # whole video: cold grade + low drone (finish)
    D.grade(0, E.t + 5.0, .9)

    # ---- hook (selfie, text on frame 0), heartbeat, glitch on "tipu"
    T.title(("zaman sekarang ni", 0.0), [("Senang Kena", 0.0, 112), (R("TIPU!"), 0.0, 180)], o(4.2) + .05, top=150, cut_sfx=False)
    D.heartbeat(0.0, o(4.2), bpm=80, gain=.55)
    D.glitch(s("tipu", 3.83))
    D.glitch(o(4.25) - .05, sfx=False)
    # ---- case file (typed) while he sets up the story
    D.casefile([("FAIL KES: LIPO-C", False), ("2 KOTAK. SAMA RUPA.", False), ("1 DISYAKI FAKE", True)],
               o(4.25) + .2, s("Narinar", 15.94) - .1, top=230)
    E.fx("sting", o(4.25) + .1, .4)
    T.title(("tapi tengok betul-betul", s("tengok", 17.9)), [(R("Tak Sama!"), s("sama", 18.48), 150)], o(19.4) + .1, top=150)
    T.title(None, [("Colour", s("color", 22.6), 110), ("Tulisan", s("tulisan", 24.1), 110), ("Kotak Hampir Sama", s("kotak", 25.94), 96, "y")],
            o(28.15) + .1, top=150, cut_sfx=False)

    # ---- BUKTI 1
    D.glitch(o(28.15))
    D.evidence(1, "TULISAN", o(28.15) + .05, o(35.2))
    T.title(("improved formula", s("formula", 29.88)), [(G("1 Baris Panjang"), s("panjang", 32.46), 104),
            (R("2 Baris Ke Bawah"), s("bawah", 34.41) - .2, 104)], o(35.2) + .1, top=150, cut_sfx=False)
    # ---- BUKTI 2 (email proof card)
    D.glitch(o(35.2))
    D.evidence(2, "EMAIL", o(35.2) + .05, o(52.95))
    T.title(("tengok email dia", s("perasan", 36.34)), [(R("@pgmail.com"), s("pgmail", 42.39), 110), (G("@gmail.com"), s("gmail", 48.66) - .1, 110)],
            s("email", 50.15) - .1, top=150)
    icut(T, IMG + "c_email.jpg", s("email", 50.15) - .1, o(52.95) + .1)
    T.title(("bila saya email", s("email", 50.15)), [(f"{G('ORI')} Dapat", s("dapat", 51.14), 118), (f"{R('FAKE')} Tak Dapat", s("dapat", 52.46) - .2, 118)],
            o(52.95) + .1, top=150, cut_sfx=False)
    T.title(("korang kena", s("hati-hati", 56.94) - .3), [("Hati-Hati!", s("hati-hati", 56.94), 150, "y")], o(60.7) + .1, top=150)
    # ---- BUKTI 3
    D.glitch(o(60.7))
    D.evidence(3, "CETAKAN", o(60.7) + .05, o(74.1))
    T.title(("tulisan ORI", s("rasa", 65.1) - .4), [(G("Boleh Rasa"), s("rasa", 65.1), 124)], s("tenggelam", 69.47) + .6, top=150, cut_sfx=False)
    T.title(("yang FAKE", s("printed", 72.97) - .6), [(R("Macam Printed"), s("printed", 72.97), 118)], o(74.1) + .1, top=150)
    # ---- sekali imbas
    T.title(("kalau sekali imbas", s("imbas", 75.77)), [("Memang Sebiji", s("sebiji", 76.76), 130, "y")], s("tapi", 79.15), top=150)
    T.title(("bila dah tersalah beli", s("tersalah", 81.61)), [(R("Baru Tahu..."), s("tahu", 83.1) - .2, 140)], o(83.4) + .1, top=150, cut_sfx=False)
    D.heartbeat(s("tersalah", 81.61), o(83.4) + .2, bpm=96, gain=.5)
    # ---- BUKTI 4: water test -> verdict stamp
    D.glitch(o(83.4))
    D.evidence(4, "UJI AIR", o(83.4) + .05, o(93.55))
    T.title(("yang ini", s("cair", 86.32) - .4), [(R("Cair Sangat"), s("cair", 86.32), 130)], s("bercampur", 90.04) - .1, top=150, cut_sfx=False)
    T.title((R("FAKE"), s("bercampur", 90.04) - .1), [(R("Bercampur Air"), s("bercampur", 90.04), 116)], s("sebenar", 91.74) - .1, top=150)
    T.title((G("ORI"), s("sebenar", 91.74)), [(G("Tak Bercampur"), s("bercampur", 92.57), 116), ("Sangat Likat", s("likat", 96.13) - .2, 116, "y")],
            o(98.95) + .2, top=150, cut_sfx=False)
    D.heartbeat(s("ini", 97.42), s("fake", 102.03) - .1, bpm=110, gain=.6)
    D.stamp("FAKE", s("fake", 102.03), o(102.4) + 1.2, top=720)
    D.redflash(s("fake", 102.03))
    # ---- after
    T.title(("saya dah makan", s("makan", 103.58)), [(R("Tinggal 2 Je"), s("tinggal", 106.57), 130)], s("Memang", 107.76) - .05, top=150, cut_sfx=False)
    T.title(("memang", s("Memang", 107.76)), [(R("JAHAT!"), s("jahatlah", 108.3), 190)], o(111.15) + .1, top=150)
    D.shake(s("jahatlah", 108.3), 16)
    # ---- CTA
    D.glitch(o(111.15))
    cta = s("beg", 113.05)
    T.title(("yang ORIGINAL dekat", s("dapatkan", 111.84)), [("Beg Kuning", s("beg", 113.05), 150, "y")], s("Pastikan", 116.94), top=150, cut_sfx=False)
    T.title(("jangan beli", s("Jangan", 119.98)), [(R("Tempat Lain"), s("tempat", 121.06), 130), ("Mengarut!", s("mengarut", 124.55) - .1, 130, "y")],
            o(125.0) + .15, top=150)
    finish(v, T, D, (N, 124.0), cta)


# ==================================================================== s2: MARAH
def s2():
    v, T = setup("s2", [J, M, K, N])
    X, E = v.X, v.E
    D = Dark(T, "marah")
    oM, oJ, oK, oN = (lambda c: (lambda t: v.o(t, c)))(M), (lambda t: v.o(t, J)), (lambda t: v.o(t, K)), (lambda t: v.o(t, N))
    sM = lambda w, n: v.o(src(M, w, n), M)
    sJ = lambda w, n: v.o(src(J, w, n), J)
    sK = lambda w, n: v.o(src(K, w, n), K)
    sN = lambda w, n: v.o(src(N, w, n), N)

    v.run(J, 0.0, 9.72)       # HOOK: korang kalau nak jual barang-barang fake, beg ke tali pinggang ke jam ke boleh terima, tapi benda
                              # yang masuk dalam badan ni, janganlah jual benda-benda yang fake macam ni
    b0 = E.t                  # [BLEEP] over his swear word (source 9.75-10.62)
    E.hold(.62)
    E.shot(b0, .62, FOOT + J + ".mp4", 9.75)
    v.run(J, 10.62, 11.45)    # ... betullah
    v.run(M, 61.8, 69.6)      # aduh, saya salah beli ke? saya dah kena scam ke guys? Allah.
    v.run(M, 234.4, 241.0)    # oh korang nampak tak? cair gila guys. cair gila-gila. cair sangat-sangat
    v.run(M, 393.35, 395.7)   # ditiru semua guys, ditiru semua
    v.run(M, 399.3, 407.2)     # barcode pun sama guys, manufaktur semua sama. Allahuakbar. kenapalah ada orang buat fake macam ni kan
    v.run(M, 408.0, 412.95)   # sekarang ni yang bahaya pada badan adalah kita guys. saya dah amalkan tujuh paket
    v.run(K, 0.0, 8.15)       # sebab itulah bila korang makan, sepatutnya jadi makin sihat. tapi ambil benda salah, makin sakit
    v.run(N, 107.65, 111.15)  # memang jahatlah orang-orang yang jual benda-benda fake macam ni
    v.run(M, 421.25, 429.75)  # kalau korang beli yang macam ni, tak payah belilah guys ... mengarut, mungkin memudaratkan kesihatan
    v.run(K, 9.35, 10.95)     # dapatkan yang original guys
    v.run(M, 494.2, 502.95)   # so kalau korang nak dapatkan, dapatkan dekat beg kuning. okey, tolong jangan tertipu dengan produk fake

    D.grade(0, E.t + 5.0, .85)
    # ---- hook (rant over the boxes): text on frame 0
    T.title(("korang nak jual barang fake?", 0.0), [("Beg? Jam?", 0.0, 130, "y")], sJ("boleh", 3.95) - .05, top=150, cut_sfx=False)
    T.title(None, [("Boleh Terima.", sJ("boleh", 3.95), 120)], sJ("tapi", 4.94) - .05, top=150)
    T.title(("tapi benda masuk", sJ("tapi", 4.94)), [(R("BADAN?!"), sJ("badan", 6.56), 190)], sJ("janganlah", 7.34) - .05, top=150, cut_sfx=False)
    D.shake(sJ("badan", 6.56), 20)
    E.fx("impact-bass-1", sJ("badan", 6.56), .5)
    D.redflash(sJ("badan", 6.56), .45)
    D.stamp("JANGAN!", sJ("janganlah", 7.34), b0 + .62, top=640, rot=-8)
    E.fx("bleep", b0 + .02, .28)
    T.title(None, [(R("#@!%"), b0 + .02, 170)], b0 + .62, top=150, cut_sfx=False)
    # ---- reaction
    D.glitch(oM(61.8))
    T.title(("aduh, saya", sM("salah", 64.7) - .3), [(R("Salah Beli?"), sM("salah", 64.7), 140)], sM("kena", 67.5) - .05, top=150, cut_sfx=False)
    T.title(("saya dah", sM("kena", 67.5)), [(R("Kena SCAM?"), sM("scam", 68.0), 150)], oM(69.6) + .1, top=150)
    D.heartbeat(sM("kena", 67.5), oM(69.6) + .3, bpm=100)
    T.title(("yang FAKE", sM("Cair", 236.8) - .4), [(R("Cair Gila!"), sM("Cair", 236.8), 170)], oM(241.0) + .1, top=150)
    D.shake(sM("Cair", 236.8), 12)
    # ---- ditiru
    D.glitch(oM(393.35))
    D.stamp("DITIRU", oM(393.75), oM(395.7) + .1, top=700, rot=-10)
    T.title(("barcode, manufaktur", sM("sama", 399.6)), [("Semua Sama", sM("sama", 402.9) - .3, 140, "y")], sM("Kenapalah", 405.2) - .05,
            top=150, cut_sfx=False)
    T.title(("kenapalah ada orang", sM("Kenapalah", 405.2)), [(R("Buat FAKE?!"), sM("fake", 406.3), 160)], oM(407.2) + .1, top=150)
    D.shake(sM("fake", 406.3), 18)
    E.fx("impact-bass-1", sM("fake", 406.3), .45)
    T.title(("yang bahaya", sM("bahaya", 409.1)), [(R("Badan KITA"), sM("badan", 409.7), 150)], sM("amalkan", 411.4) - .3, top=150, cut_sfx=False)
    T.title(("saya dah amalkan", sM("amalkan", 411.4) - .3), [(R("7 Paket"), sM("tujuh", 412.1), 170)], oM(412.95) + .1, top=150)
    # ---- sihat vs sakit
    D.glitch(oK(0.0) + .02)
    T.title(("sepatutnya makin", sK("sepatutnya", 2.52)), [(G("SIHAT"), sK("sihat", 3.72), 170)], sK("tapi", 4.28) - .05, top=150, cut_sfx=False)
    T.title(("tapi ambil yang salah", sK("tapi", 4.28)), [(R("Makin SAKIT"), sK("sakit", 7.21) - .2, 150)], oK(8.15) + .1, top=150)
    D.redflash(sK("sakit", 7.21) - .2, .4)
    E.fx("sting", sK("sakit", 7.21) - .2, .4)
    T.title(("memang", sN("Memang", 107.76)), [(R("JAHAT!"), sN("jahatlah", 108.3), 190)], oN(111.15) + .1, top=150)
    D.shake(sN("jahatlah", 108.3), 18)
    E.fx("impact-bass-1", sN("jahatlah", 108.3), .45)
    # ---- tak payah beli
    D.glitch(oM(421.25))
    T.title(("kalau macam ni", sM("payah", 423.4) - .3), [("Tak Payah Beli!", sM("payah", 423.4), 130, "y")], sM("Memang", 425.8) - .05, top=150,
            cut_sfx=False)
    T.title(("bukan untuk kesihatan,", sM("bukan", 426.9)), [(R("Memudaratkan"), sM("memudaratkan", 428.7) - .2, 120)], oM(429.75) + .1, top=150)
    # ---- CTA
    T.title(("dapatkan yang", oK(9.35) + .05), [(G("ORIGINAL"), oK(9.35) + .5, 160)], oK(10.95) + .1, top=150)
    cta = sM("dapatkan", 497.5)
    T.title(("ori dekat", sM("dapatkan", 497.5)), [("Beg Kuning", sM("Kuning", 498.2) - .2, 150, "y")], sM("tolong", 499.4) - .05, top=150,
            cut_sfx=False)
    T.title(("tolong jangan", sM("tolong", 499.4)), [(R("Tertipu!"), sM("tertipu", 500.6), 160)], oM(502.95) + .1, top=150)
    finish(v, T, D, (M, 503.5), cta)


if __name__ == "__main__":
    for a in sys.argv[1:] or ["s1", "s2"]:
        {"s1": s1, "s2": s2}[a]()
