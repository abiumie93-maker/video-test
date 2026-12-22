"""Lipo-C Improved Formula: ORI vs FAKE awareness video (2-3 min), TOUR format, beg kuning, NOMUSIC.
User brief (2026-12-22): "buatkan video berkaitan lipo C Improved Formula ni. Sudah ada yang fake di pasaran. Buat video
perbandingan yang ori vs fake. Video ni panjang, jadikan maksimum 2 hingga 3 minit je. Selit semua gambar ori / fake yang aku
dah buat tu. Untuk bagi awareness kepada orang lain jangan tersalah beli macam saya. Nak cari yang original, dekat beg kuning ni."
Footage: M = c261223_003158 (8.6 min talking head at the table: story, box/sachet comparison, thickness + water test, warning),
OP = c261210_231411 (operation day, his own EPFR clip; burned-in text in the first 3 s), FT = c261211_000425 (bandaged foot).
Pictures: the user's ORI/FAKE photos (raw/IMG_*.jpg) -> assets/img/c_*.jpg by tools/cards.cjs (+ email / harga proof cards).
  python3 tools/mkwords.py && node tools/cards.cjs && python3 tools/gen_l.py
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen6
from gen6 import W6, src, FOOT, ROOT, r3, write_project
from tour import Tour

M, OP, FT = "c261223_003158", "c261210_231411", "c261211_000425"
IMG = "assets/img/"
SHOP = (IMG + "src/box_ori.jpg", "Narinar<br><i>Lipo-C</i>", "Improved Formula &middot; ORIGINAL<br>1000 mg vitamin C liposomal",
        "&#10003; ori di beg kuning")
R = lambda t: f'<span style="color:#FF5A5F">{t}</span>'      # red word (FAKE)
G = lambda t: f'<span style="color:#3DDC84">{t}</span>'      # green word (ORI)


def icut(T, img, t0, t1, push=1.06, sfx=True):
    """full-screen picture over his voice."""
    E = T.E
    sid = E.shot(t0, t1 - t0, img, 0, kind="img", layer=1)
    T.A(f'tl.fromTo("#{sid}", {{opacity:0, scale:1.05}}, {{opacity:1, scale:1, duration:.12, ease:"power2.out"}}, {r3(t0)});')
    T.A(f'tl.to("#{sid}", {{scale:{push}, duration:{r3(t1 - t0 - .12)}, ease:"none"}}, {r3(t0 + .12)});')
    if sfx:
        E.fx("shutter", t0, .35)
    return sid


def main():
    v = W6("l1", talk=[M])
    _run = v.run
    v.run = lambda c, a, b, **k: _run(c, a, b, **{"min_gap": .32, "keep": .1, **k})
    T = Tour(v.X)
    X, E = v.X, v.E
    o = lambda t: v.o(t, M)
    s = lambda w, n: v.o(src(M, w, n), M)

    # ---------------------------------------------------------------- spans (source seconds of M)
    v.run(M, 114.8, 127.65)    # HOOK: bila saya beli yang ini pula ... packaging tak sama. Alamak, adakah saya dah terminum yang fake? Aduh.
    v.run(M, 21.2, 31.05)      # korang tengok ni. nampak sama kan? tapi bila tengok betul-betul, lain guys
    v.run(M, 71.8, 77.7)       # STORY: saya dah amalkan yang ni lepas sepuluh hari selepas saya operation
    v.run(M, 88.1, 103.45)     # untuk improve luka, cepatkan penyembuhan, beli lagi Lipo-C ... platform lain, murah RM10
    v.run(M, 31.05, 51.1)      # 1 KOTAK: tulisan improved formula sebaris panjang / ke bawah, oren pekat / cair, belakang tak sama
    v.run(M, 51.5, 61.6)       # tulisan barcode ... yang ini boleh rasa, boleh feel; yang ni tak ada rasa apa-apa, macam printed
    v.run(M, 222.8, 224.15)    # cara buka pun tak sama
    v.run(M, 343.25, 347.55)   # ori ada botanical drink, yang ini tak ada
    v.run(M, 351.65, 363.15)   # email dia: gmail.com vs pgmail com, tak ada dot
    v.run(M, 129.0, 141.75)    # 2 UJI: dengar kata ori lebih pekat, tak campur dengan air sebab salutan lipid
    v.run(M, 146.6, 152.45)    # ini Lipo-C original yang saya beli dari HQ
    v.run(M, 157.9, 162.3)     # yes, color dia macam tu guys. lebih pekat
    v.run(M, 189.5, 196.5)     # ha nampak tak? sepatutnya dia tak bercampur dengan air sebab salutan lipid, iaitu lemak
    v.run(M, 234.4, 241.0)     # FAKE: oh korang nampak tak? cair gila guys ... tengok warna dia
    v.run(M, 251.5, 258.2)     # dia ada juga rasa macam ori tapi macam manis, macam air gula
    v.run(M, 284.6, 296.3)     # korang nampak dia bercampur dengan air; ori tak bercampur ... confirm fake
    v.run(M, 373.1, 389.05)    # 3 DITIRU: nutritional facts sama, EFGEE Wellness sama, warna tulisan & font sahaja berbeza
    v.run(M, 299.05, 303.8)    # AMARAN: tolong jangan jadi macam saya, tolong sangat-sangat jangan beli yang fake
    v.run(M, 408.0, 412.95)    # yang bahaya pada badan adalah kita, saya dah amalkan tujuh paket
    v.run(M, 424.45, 429.7)    # kalau beli yang macam ni tak payah beli lah ... bukan untuk kesihatan, mungkin memudaratkan
    v.run(M, 483.3, 491.45)     # saya tak nak korang tertipu macam saya. tolong guys, beli yang original saja
    v.run(M, 429.8, 436.85)    # CTA: dapatkan Narinar Lipo-C yang original dekat beg kuning ni, saya letak yang original sahaja

    # ---------------------------------------------------------------- hook: him cut out in front of the ORI/FAKE photo
    hend = o(127.65)
    hb = X.behind(IMG + "src/hook_front.jpg", 0, hend, kind="img", height=1250, push=1.1, fade=0)
    T.wipe(hb, hend - .45, rev=True)
    T.title(("Lipo-C saya", 0.0), [(f"ORI vs {R('FAKE?')}", 0.0, 120)], s("Alamak", 121.9) - .05, top=150, cut_sfx=False)
    T.title(("adakah saya dah", s("adakah", 123.4)), [(f"Terminum {R('FAKE?!')}", s("fake", 126.5) - .2, 108)], hend + .15, top=150)

    T.flash(o(21.2) + .02)
    icut(T, IMG + "c_front.jpg", s("Nampak", 22.9), o(31.05))
    T.title(("nampak sama kan?", s("Nampak", 22.9)), [("Tapi LAIN!", s("lain", 30.1) - .1, 150, "y")], o(31.05), top=150, cut_sfx=False)

    # ---------------------------------------------------------------- story
    T.flash(o(71.8) + .02)
    T.cut(FOOT + OP + ".mp4", s("lepas", 74.4), o(77.7), ms=4.0, push=1.08)
    T.title(("saya amalkan lepas", s("lepas", 74.4)), [("Operation", s("operation", 77.3) - .3, 140, "y")], o(77.7), top=150, cut_sfx=False)
    T.cut(FOOT + FT + ".mp4", o(88.1), s("saya", 92.0), ms=0.2, push=1.1)
    T.title(("untuk cepatkan", s("cepatkan", 90.5)), [("Sembuh Luka", s("penyembuhan", 91.1), 130, "y")], s("saya", 92.0), top=150)
    T.title(("tapi kali ni beli dekat", s("beli", 97.7)), [("Platform Lain", s("platform", 98.6), 124, "y")], s("Harga", 99.8), top=150)
    icut(T, IMG + "c_harga.jpg", s("Harga", 99.8), o(103.45))
    T.title(("harga dia", s("Harga", 99.8)), [(f"Murah {R('RM10')}", s("sepuluh", 100.9), 130)], o(103.45), top=150, cut_sfx=False)

    # ---------------------------------------------------------------- 1 KOTAK
    T.flash(o(31.05) + .02)
    icut(T, IMG + "c_front.jpg", s("tulisan", 32.2), s("Lepas", 37.6) - .05)
    T.title(("1. tulisan Improved Formula", s("tulisan", 32.2)), [(G("ORI: 1 Baris"), s("panjang", 35.0), 112),
            (R("FAKE: 2 Baris"), s("bawah", 36.3) - .2, 112)], s("Lepas", 37.6) - .05, top=150, cut_sfx=False)
    T.title(("warna oren", s("colour", 38.0)), [(G("ORI Pekat"), s("pekat", 46.6), 112), (R("FAKE Cair"), s("cair", 48.2), 112)],
            s("Belakang", 49.4) - .05, top=150)
    icut(T, IMG + "c_back.jpg", s("Belakang", 49.4), o(51.1))
    T.title(("belakang pun", s("Belakang", 49.4)), [("Tak Sama", s("sama", 50.9) - .3, 140, "y")], o(51.1), top=150, cut_sfx=False)
    T.title(("tulisan ORI", s("feel", 57.5) - .6), [(G("Boleh Rasa"), s("feel", 57.5), 116), (R("FAKE Macam Printed"), s("printed", 61.0) - .4, 92)],
            o(61.6) + .1, top=150)
    icut(T, IMG + "c_open.jpg", o(222.8), o(224.15) + .15)
    T.title(("cara buka pun", o(222.8) + .1), [("Tak Sama", s("sama", 224.0) - .5, 140, "y")], o(224.15) + .15, top=150, cut_sfx=False)
    T.title(("ORI ada tulisan", s("botanical", 345.2) - .5), [("Botanical Drink", s("botanical", 345.2), 108, "y")], o(347.55) + .1,
            top=150)
    icut(T, IMG + "c_email.jpg", s("Email", 351.8) - .2, o(363.15))
    T.title(("tengok email dia", s("Email", 351.8) - .2), [("Email Lain!", s("Email", 351.8) + .3, 140, "y")], o(363.15), top=150,
            cut_sfx=False)

    # ---------------------------------------------------------------- 2 UJI
    T.flash(o(129.0) + .02)
    T.title(("2. dengar kata yang ori", s("original", 133.8)), [("Lebih Pekat", s("pekat", 136.0), 124, "y"),
            ("Tak Campur Air", s("campur", 137.7), 112)], s("salutan", 140.7) - .1, top=150, cut_sfx=False)
    T.title(("sebab ada", s("salutan", 140.7) - .1), [("Salutan Lipid", s("lipid", 141.3), 124, "y")], o(141.75) + .1, top=150)
    T.title((G("ORIGINAL"), s("original", 148.6)), [("Beli Dari HQ", s("HQ", 151.8) - .2, 124, "y")], o(152.4), top=150)
    T.title(("warna dia", s("color", 158.6)), [(G("Pekat!"), s("pekat", 161.8) - .3, 170)], o(162.3) + .1, top=150, cut_sfx=False)
    T.title(("masuk air,", s("Sepatutnya", 189.6) + .05), [(G("Tak Bercampur"), s("bercampur", 190.7), 116)], s("salutan", 192.8), top=150)
    T.title(("sebab salutan", s("salutan", 192.8)), [("Lipid = Lemak", s("lemak", 194.1) - .3, 124, "y")], o(196.5) + .1, top=150,
            cut_sfx=False)
    T.flash(o(234.4) + .02)
    T.title((R("yang FAKE"), s("Cair", 236.8) - .4), [(R("Cair Gila!"), s("Cair", 236.8), 160)], o(241.0) + .1, top=150)
    T.title(("rasa dia", s("manis", 256.0) - .5), [("Macam Air Gula", s("gula", 257.6) - .4, 116, "y")], o(258.2) + .1, top=150, cut_sfx=False)
    T.title((R("FAKE"), s("bercampur", 286.4) - .2), [(R("Bercampur Air"), s("bercampur", 286.4), 116)], s("original", 289.9) - .3, top=150)
    T.title((G("ORI"), s("original", 289.9) - .3), [(G("Tak Bercampur"), s("bercampur", 291.5), 116)], s("confirm", 295.2), top=150,
            cut_sfx=False)
    T.title(None, [(f"Confirm {R('FAKE!')}", s("confirm", 295.2), 140)], o(296.3) + .15, top=150)

    # ---------------------------------------------------------------- 3 DITIRU (sachets + side panel)
    T.flash(o(373.1) + .02)
    icut(T, IMG + "c_side.jpg", s("kandungan", 373.9) - .2, s("Tulisan", 380.3) - .05)
    T.title(("3. nutrition facts", s("nutritional", 374.8)), [("Sama", s("sama", 376.4) - .2, 150, "y")], s("Tulisan", 380.3) - .05, top=150,
            cut_sfx=False)
    icut(T, IMG + "c_sachet.jpg", s("Tulisan", 380.3), s("Ramuan", 385.1) + .4)
    T.title(("yang beza cuma", s("warna", 381.4)), [("Warna Tulisan", s("tulisan", 382.0), 124, "y")], s("Ramuan", 385.1) + .4, top=150)
    icut(T, IMG + "c_sachet2.jpg", s("Ramuan", 385.1) + .4, o(389.05))
    T.title(("ramuan sama,", s("sama", 387.5) - .3), [("Font Lain", s("font", 388.0), 140, "y")], o(389.05) + .1, top=150, cut_sfx=False)

    # ---------------------------------------------------------------- amaran + HQ + CTA
    T.flash(o(299.05) + .02)
    T.title(("tolong", s("tolong", 299.1)), [("Jangan Jadi", s("jangan", 300.0), 124), ("Macam Saya", s("macam", 300.6), 124, "y")],
            s("tolong", 301.3) - .05, top=150, cut_sfx=False)
    T.title(None, [("Jangan Beli", s("jangan", 302.4), 124), (R("Yang FAKE!"), s("fake", 304.6) - .4, 124)], o(303.8) + .1, top=150)
    T.title(("saya dah minum", s("amalkan", 411.4)), [(R("7 Paket"), s("tujuh", 412.1), 160)], o(412.95) + .1, top=150, cut_sfx=False)
    T.title(("bukan untuk kesihatan,", s("bukan", 426.9)), [(R("Memudaratkan"), s("memudaratkan", 428.7) - .2, 116)], o(429.7) + .1, top=150)
    T.title(("tolong beli yang", s("Beli", 489.8)), [(G("ORIGINAL"), s("original", 490.6), 150)], o(491.45) + .1, top=150)
    T.flash(o(429.8) + .02)
    cta = s("dapatkan", 430.8)
    T.title(("ori dekat", s("dapatkan", 430.8)), [("Beg Kuning", s("beg", 434.2), 140, "y")], s("saya", 435.2), top=150, cut_sfx=False)

    # ---------------------------------------------------------------- end: shop card over him, then follow
    v_end = E.t
    shop_end = r3(v_end + 2.2)
    E.hold(shop_end - v_end)
    E.hold(2.8)
    total = r3(E.t)
    E.shot(v_end, r3(total - v_end), FOOT + M + ".mp4", 437.0, style="filter:blur(6px) brightness(.8); transform:scale(1.08);")
    X.shop(*SHOP, cta, shop_end)
    T.follow(shop_end, total, "assets/img/avatar_khalid.jpg")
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


if __name__ == "__main__":
    main()
