"""Republika Exclusive Perfume, Isey Myakie Men (inspired / dupe), user 2026-12-29. TOUR format, NOMUSIC (beg kuning).
Hook = his fridge joke (094026: 'haus lah... macam sedapnya ni, kita cuba minum ni') -> spray -> name, 'ramai pakai' + buyer
reviews (TikTok Shop screenshots, names already masked) -> notes from his message (lemon & bergamot -> sandalwood & musk,
fresh clean aquatic citrus) -> projection / indoor & outdoor / longevity 5 jam+ -> harga berbaloi (budget-friendly) ->
'letak dalam peti ais 36 jam, kenapa? drop komen' -> beg kuning + follow.
  python3 tools/mkwords.py && python3 tools/gen_p.py && bash tools/fin.sh p1 REPUBLIKA_Isey_Myakie_Men
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen6
from gen6 import W6, src, FOOT, ROOT, r3, write_project
from tour import Tour
from pro import Pro

A, B, C = "c261229_094026", "c261229_094158", "c261229_094645"
gen6.GAIN.update({A: 1.8, C: 1.4})
IMG = "assets/img/"
SPRAY1, SPRAY2 = FOOT + "c261229_094434.mp4", FOOT + "c261229_094455.mp4"
ROT, GOLD = FOOT + "c261229_094301.mp4", FOOT + "c261229_094318.mp4"
SHOP = (IMG + "product.jpg", "Isey Myakie <i>Men</i>", "Republika<br>Exclusive Perfume", "&#10003; beg kuning")


def icut(v, img, t0, t1, push=1.06):
    X, E = v.X, v.E
    t0, t1 = r3(t0), r3(t1)
    sid = E.shot(t0, r3(t1 - t0), img, 0, kind="img", layer=1)
    X.A(f'tl.fromTo("#{sid}", {{opacity:0, scale:1.04}}, {{opacity:1, scale:1, duration:.12}}, {t0});')
    X.A(f'tl.to("#{sid}", {{scale:{push}, duration:{r3(t1 - t0 - .12)}, ease:"none"}}, {r3(t0 + .12)});')
    E.fx("shutter", t0, .35)
    E.fx("tap", t0 + .3, .5)
    X.quiet.append((t0, t1))
    return sid


def p1():
    v = W6("p1", talk=[A, B, C]); X, E = v.X, v.E
    T = Tour(X)
    run = lambda c, a, b, **k: v.run(c, a, b, **{"min_gap": .3, "keep": .1, **k})

    def raw(c, a, b, gain):
        sg = E.say(f"{c[-6:]}_{len(v.segs)}", a, b, clip=c)
        sg["gain"] = gain
        E.synced(sg)
        v.segs.append(sg)
        return sg
    s = lambda w, n, c: v.o(src(c, w, n), c)
    se = lambda w, n, c: v.o(src(c, w, n, end=True), c)

    run(A, 0.75, 4.25)        # HOOK: Oh, haus lah. Kita tengok apa menu ada.
    fr = raw(A, 10.9, 15.1, 1.8)   # fridge: the perfume on the shelf, 'Ini.'
    run(A, 15.15, 20.10)      # Uish, macam sedapnya ni. Kita cuba minum ni ya.
    sp = raw(B, 5.9, 9.55, 1.0)    # spray on the neck + 'Ho!'
    run(B, 11.75, 31.60)      # Isey Myakie Men. Yang ini Republika Exclusive Perfume ... bau dia memang ke arah lelaki-lelaki jantan.
    run(C, 19.15, 21.25)      # Ho! Memang sedap.
    run(C, 30.40, 35.85)      # memang sedap perfume daripada Isey Myakie, Exclusive Republika Perfume ni.
    run(B, 46.55, 59.98)      # So perfume ni ... lelaki alpha ... projection ... longevity lebih daripada 5 jam. Itu yang for sure.
    run(C, 36.50, 41.90)      # So kalau korang memang lelaki-lelaki alpha ... perfume yang harga berbaloi,
    run(C, 43.35, 46.15)      # korang boleh dapatkan Isey Myakie. Memang sedap.
    run(B, 60.30, 65.95)      # So yang ni kalau korang dapat perfume ni, korang kena letak dalam peti ais sekurang-kurangnya 36 jam.
    run(B, 72.15, 77.50)      # Kenapa korang rasa ... dekat dalam peti ais? Siapa tahu, cuba drop komen.
    run(C, 48.40, 50.75)      # Untuk lelaki alpha sahaja.

    # ---- hook: thirsty, opens the fridge, finds the perfume
    T.title(("haus pagi-pagi...", 0.0), [("Buka", 0.0, 128), ("Peti Ais", 0.0, 140, "y")], se("ada.", 4.0, A), cut_sfx=False, top=170)
    f0 = fr["out"]; f1 = r3(f0 + fr["dur"])
    T.arrow(760, 760, 560, 1060, "eh?", r3(f0 + 1.3), f1)
    T.title(("macam sedap je...", s("Uish,", 15.3, A)), [("Perfume", s("sedapnya", 16.1, A), 130), ("Dalam Peti Ais?!", s("sedapnya", 16.1, A) + .35, 112, "y")],
            se("ya.", 19.9, A))
    s0 = sp["out"]
    T.flash(s0)
    T.title(("eh bukan minum...", s0 + .1), [("Spray Lah!", s0 + .6, 150, "y")], s("Ho!", 9.1, B) + .3)

    # ---- the product + 'ramai pakai' + reviews
    t_n = s("Isey", 11.9, B)
    T.flash(t_n)
    T.cut(ROT, t_n, s("Yang", 14.4, B), ms=0.0, push=1.1)
    T.title(("Republika Exclusive Perfume", t_n), [("Isey Myakie", t_n + .1, 126), ("Men", s("Men.", 13.0, B), 160, "y")],
            se("Perfume.", 17.4, B) + .05)
    T.cut(GOLD, s("Yang", 14.4, B), se("Perfume.", 17.4, B) + .05, ms=1.0, push=1.1)
    r0 = s("ramai", 18.1, B); r1 = se("Myakie.", 25.5, B) + .05
    icut(v, IMG + "r_10x.jpg", r0, r1)
    T.title(("ramai gila dah pakai", r0), [("4.7 Bintang", r0 + .4, 120), ("2.2K Review", r0 + .9, 130, "y")], r1, top=150)
    T.title(("bau dia", s("bau", 28.4, B)), [("Lelaki Jantan", s("jantan.", 30.8, B), 136, "y")], se("jantan.", 31.4, B))

    # ---- notes (from his message, not spoken)
    n1 = s("Ho!", 19.3, C)
    T.flash(n1)
    n2 = s("memang", 30.5, C); n3 = r3(n2 + 2.6); n4 = se("ni.", 35.7, C) + .05
    T.cut(SPRAY1, n1, n2, ms=0.0, push=1.12)
    T.title(("mula-mula spray", n1 + .1), [("Lemon &amp;", n1 + .4, 130), ("Bergamot", n1 + .8, 140, "y")], n2, top=170)
    T.cut(SPRAY2, n2, n3, ms=2.6, push=1.12)
    T.title(("lepas tu drying down", n2), [("Sandalwood", n2 + .3, 124), ("&amp; Musk", n2 + .7, 140, "y")], n3, top=170)
    icut(v, IMG + "r_citrus.jpg", n3, n4)
    T.title(("bau dia", n3), [("Fresh &amp; Clean", n3 + .3, 112), ("Aquatic Citrus", n3 + .7, 112, "y")], n4, top=150)

    # ---- projection / indoor-outdoor / longevity
    T.flash(s("So", 46.6, B))
    T.title(("diinspirasikan untuk", s("diinspirasikan", 48.0, B)), [("Lelaki Alpha", s("alpha", 50.0, B), 140, "y")], s("ni", 52.7, B))
    p0 = s("ni", 52.7, B); p1_ = s("dan", 55.9, B)
    icut(v, IMG + "r_indoor.jpg", p0, p1_)
    T.title(("projection dia", p0), [("Indoor &amp;", p0 + .4, 124), ("Outdoor", p0 + .8, 136, "y")], p1_, top=150)
    l1 = se("sure.", 59.9, B) + .05
    icut(v, IMG + "r_8jam.jpg", p1_, l1)
    T.title(("longevity", s("longevity", 56.3, B)), [("Tahan", s("bertahan", 57.0, B), 124), ("5 Jam+", s("5", 58.6, B), 150, "y")], l1, top=150)

    # ---- budget-friendly
    b0 = s("So", 36.6, C)
    T.flash(b0)
    T.title(("paling penting", b0), [("Budget", s("harga", 41.0, C), 136), ("Friendly!", s("berbaloi,", 41.4, C), 150, "y")], se("berbaloi,", 41.8, C) + .1)
    m0 = s("korang", 43.5, C); m1 = se("sedap.", 46.0, C) + .05
    icut(v, IMG + "r_mirip.jpg", m0, m1)
    T.title(("kata yang dah beli", m0), [("Mirip Benar!", m0 + .4, 140, "y")], m1, top=150)

    # ---- fridge tip + comment bait
    k0 = s("So", 60.4, B)
    T.flash(k0)
    T.cut(FOOT + A + ".mp4", s("letak", 63.4, B), se("jam.", 65.8, B) + .05, ms=11.0, push=1.12)
    T.title(("tip: perfume baru", k0), [("Peti Ais", s("peti", 63.9, B), 140), ("36 Jam", s("36", 64.9, B), 160, "y")], se("jam.", 65.8, B) + .05)
    T.title(("kenapa ya?", s("Kenapa", 72.3, B)), [("Drop Komen!", s("drop", 76.8, B), 150, "y")], se("komen.", 77.2, B) + .05)

    # ---- CTA + follow
    cta = s("Untuk", 48.5, C)
    v_end = E.t
    shop_end = r3(v_end + 1.6)
    E.hold(shop_end - v_end)
    E.hold(2.8)
    total = r3(E.t)
    E.shot(v_end, r3(total - v_end), FOOT + "c261229_094249.mp4", 0.5, style="filter:blur(7px) brightness(.72); transform:scale(1.08);")
    X.shop(*SHOP, cta, shop_end)
    T.follow(shop_end, total, IMG + "avatar_khalid.jpg")
    T.captions(fix={})
    X.camera()
    X.fade_out(total)
    E.music = [(0, .08), (total, .08)]
    proj = os.path.join(ROOT, "p1")
    write_project(E, proj, total, card_lift=False, bg="#000")
    p = json.load(open(os.path.join(proj, "edit-plan.json")))
    p["music_file"] = "assets/music/be-chillin.mp3"      # unused: NOMUSIC (beg kuning)
    json.dump(p, open(os.path.join(proj, "edit-plan.json"), "w"), indent=1)
    if not os.path.lexists(os.path.join(proj, "assets")):
        os.symlink("../assets", os.path.join(proj, "assets"))
    X.make_cutouts()
    print("p1 voice ends", r3(v_end), "total", total)


def setup(name):
    v = W6(name, talk=[A, B, C]); X, E = v.X, v.E
    T = Tour(X); P = Pro(T)
    run = lambda c, a, b, **k: v.run(c, a, b, **{"min_gap": .3, "keep": .1, **k})

    def raw(c, a, b, gain):
        sg = E.say(f"{c[-6:]}_{len(v.segs)}", a, b, clip=c)
        sg["gain"] = gain
        E.synced(sg)
        v.segs.append(sg)
        return sg
    s = lambda w, n, c: v.o(src(c, w, n), c)
    se = lambda w, n, c: v.o(src(c, w, n, end=True), c)
    return v, X, E, T, P, run, raw, s, se


def finish(v, X, E, T, name, cta, extra=1.6):
    v_end = E.t
    shop_end = r3(v_end + extra)
    E.hold(shop_end - v_end)
    E.hold(2.8)
    total = r3(E.t)
    E.shot(v_end, r3(total - v_end), FOOT + "c261229_094249.mp4", 0.5, style="filter:blur(7px) brightness(.72); transform:scale(1.08);")
    X.shop(*SHOP, cta, shop_end)
    T.follow(shop_end, total, IMG + "avatar_khalid.jpg")
    T.captions(fix={})
    X.camera()
    X.fade_out(total)
    E.music = [(0, .08), (total, .08)]
    proj = os.path.join(ROOT, name)
    write_project(E, proj, total, card_lift=False, bg="#000")
    p = json.load(open(os.path.join(proj, "edit-plan.json")))
    p["music_file"] = "assets/music/be-chillin.mp3"      # unused: NOMUSIC (beg kuning)
    json.dump(p, open(os.path.join(proj, "edit-plan.json"), "w"), indent=1)
    if not os.path.lexists(os.path.join(proj, "assets")):
        os.symlink("../assets", os.path.join(proj, "assets"))
    X.make_cutouts()
    print(name, "voice ends", r3(v_end), "total", total)


STUDIO_A, STUDIO_B = IMG + "studio_a.jpg", IMG + "studio_b.jpg"
BLUR = "filter:blur(14px) brightness(.55); transform:scale(1.1);"
RV = lambda *k: [IMG + f"rc_{x}.jpg" for x in k]


def p2():
    """Perfumer review: spray hook -> fragrance profile -> taste changed -> notes pyramid -> stacked reviews ->
    alpha + performance -> budget-friendly + verdict -> beg kuning."""
    v, X, E, T, P, run, raw, s, se = setup("p2")
    sp = raw(B, 5.9, 9.55, 1.0)       # HOOK: spray + 'Ho!'
    run(B, 11.75, 16.85)              # Isey Myakie Men. Yang ini Republika Exclusive Perfume.
    run(B, 31.95, 39.75)              # So dulu saya memang tak suka bau-bau yang macam ni... Tapi sekarang ni semenjak kita dah beralih,
    run(B, 40.66, 45.80)              # tahun ni, kita dah semakin suka perfume-perfume yang lebih kelakian macam ni.
    run(C, 19.15, 21.25)              # Ho! Memang sedap.
    run(C, 30.40, 35.85)              # memang sedap perfume daripada Isey Myakie, Exclusive Republika Perfume ni.
    run(B, 16.95, 31.55)              # Memang ramai gila lelaki-lelaki jantan ... So saya pun try. Dan saya rasa bau dia ... lelaki-lelaki jantan.
    run(B, 46.55, 59.98)              # So perfume ni ... lelaki alpha ... projection ... longevity lebih daripada 5 jam. Itu yang for sure.
    run(C, 36.50, 41.90)              # So kalau korang memang lelaki-lelaki alpha ... harga berbaloi,
    run(C, 43.35, 46.15)              # korang boleh dapatkan Isey Myakie. Memang sedap.
    run(C, 48.40, 50.75)              # Untuk lelaki alpha sahaja.

    # hook (title on frame 0)
    P.title("FRAGRANCE REVIEW", [("Bau Tinggal", 0.0, 118), ("<i>Belakang</i>", 0.0, 132)], s("Ho!", 9.1, B) + .35, top=170)
    # 01 profile
    n0 = s("Isey", 11.9, B); n1 = se("Perfume.", 17.4, B) + .05
    T.flash(n0)
    P.stage(STUDIO_A, n0, n1)
    P.title("REPUBLIKA", [("Isey Myakie <i>Men</i>", n0 + .1, 108)], n1, top=150, kt=n0 + .1)
    P.sheet(r3(n0 + .5), n1, "FRAGRANCE PROFILE", [
        ("HOUSE", "Republika <i>Exclusive</i>", n0 + .9),
        ("FAMILY", "Aquatic Citrus", n0 + 1.8),
        ("UNTUK", "Lelaki", n0 + 2.7)], top=760, no="01")
    # taste changed
    d0 = s("dulu", 32.1, B)
    P.title("DULU", [("Tak Suka Bau", d0 + .3, 104), ("<i>Lelaki</i>", s("lelaki", 36.4, B), 120)], se("ni.", 36.8, B), top=170)
    k0 = s("sekarang", 37.3, B)
    P.title("SEKARANG", [("Makin Suka", s("semakin", 41.9, B), 104), ("<i>Kelakian</i>", s("kelakian", 44.6, B), 120)],
            se("ni.", 45.6, B) + .1, top=170, kt=k0)
    # 02 notes
    h0 = s("Ho!", 19.3, C)
    T.flash(h0)
    T.cut(SPRAY1, h0, s("memang", 30.5, C), ms=0.0, push=1.12)
    P.title("FIRST SPRAY", [("Macam Mana <i>Bau</i>?", h0 + .3, 100)], s("memang", 30.5, C), top=170)
    q0 = s("memang", 30.5, C); q1 = se("ni.", 35.7, C) + .05
    P.stage(STUDIO_B, q0, q1)
    P.pyramid(q0 + .1, q1, [("TOP NOTES", "Lemon<br><i>Bergamot</i>", q0 + .5),
                            ("BASE NOTES", "Sandalwood<br><i>Musk</i>", q0 + 2.0)],
              footer=("KARAKTER", "Fresh &middot; Clean &middot; Aquatic Citrus", q0 + 3.4), top=470, no="02")
    # 03 reviews stacked
    r0 = s("Memang", 17.1, B); r1 = se("try.", 26.9, B) + .05
    T.flash(r0)
    E.shot(r0, r1 - r0, STUDIO_B, 0, kind="img", layer=1, style=BLUR)
    P.title("4.7 &#9733; &middot; 2.2K REVIEWS", [("Ramai <i>Dah Pakai</i>", s("ramai", 17.4, B), 100)], r1, top=150, kt=r0)
    P.feed(r0, r1, RV("10x", "3x", "sukan", "mirip", "citrus"), top=430)
    E.fx("shutter", r0, .35)
    P.title("KARAKTER", [("Lelaki <i>Jantan</i>", s("jantan.", 30.8, B), 120)], se("jantan.", 31.4, B), top=170, kt=s("bau", 28.4, B))
    # 04 performance
    a0 = s("So", 46.6, B)
    T.flash(a0)
    P.title("DIINSPIRASIKAN UNTUK", [("Lelaki <i>Alpha</i>", s("alpha", 50.0, B), 124)], s("ni", 52.7, B), top=170, kt=s("diinspirasikan", 48.0, B))
    f0 = s("ni", 52.7, B); f1 = se("sure.", 59.9, B) + .05
    P.stage(STUDIO_A, f0, f1)
    P.title("PERFORMANCE", [("Tahan <i>Lama</i>", f0 + .1, 108)], f1, top=150)
    P.perf(r3(f0 + .3), f1, [
        ("PROJECTION", "Jelas", None, s("projection", 54.6, B)),
        ("LONGEVITY", "<i>5 jam+</i>", .7, s("longevity", 56.2, B)),
        ("SESUAI", "Indoor &amp; Outdoor", None, s("5", 58.4, B))], top=780, no="03")
    # 05 value + verdict
    b0 = s("So", 36.6, C)
    T.flash(b0)
    P.title("PALING PENTING", [("Budget-", s("harga", 41.0, C), 112), ("<i>Friendly</i>", s("berbaloi,", 41.4, C), 124)],
            se("berbaloi,", 41.8, C) + .1, top=170, kt=b0 + .3)
    w0 = s("korang", 43.5, C); w1 = se("sedap.", 46.0, C) + .05
    P.stage(STUDIO_B, w0, w1)
    P.verdict(w0 + .1, w1, ("Berbaloi untuk<br><i>lelaki alpha</i>", w0 + .3),
              [("Fresh &amp; clean", w0 + .9), ("Indoor &amp; outdoor", w0 + 1.4), ("Budget-friendly", w0 + 1.9)], top=600, no="04")
    finish(v, X, E, T, "p2", s("Untuk", 48.5, C))


def p3():
    """Scent journey: fridge-36-jam hook + 'kenapa? drop komen' -> fridge joke + spray -> name -> scent timeline ->
    main accords -> longevity -> stacked reviews over 'harga berbaloi' -> beg kuning."""
    v, X, E, T, P, run, raw, s, se = setup("p3")
    run(B, 60.90, 65.95)              # HOOK: kalau korang dapat perfume ni, korang kena letak dalam peti ais sekurang-kurangnya 36 jam.
    run(B, 72.15, 77.50)              # Kenapa korang rasa kita kena letak perfume ... dalam peti ais? Siapa tahu, cuba drop komen.
    run(A, 15.15, 20.10)              # Uish, macam sedapnya ni. Kita cuba minum ni ya.
    sp = raw(B, 5.9, 9.55, 1.0)       # spray + 'Ho!'
    run(B, 11.75, 16.85)              # Isey Myakie Men. Yang ini Republika Exclusive Perfume.
    run(C, 19.15, 21.25)              # Ho! Memang sedap.
    run(C, 30.40, 35.85)              # memang sedap perfume daripada Isey Myakie ...
    run(B, 25.90, 31.55)              # So saya pun try. Dan saya rasa bau dia memang ke arah lelaki-lelaki jantan.
    run(B, 51.97, 59.98)              # ni bila korang pakai, insyaAllah projection dia dan longevity ... 5 jam. Itu yang for sure.
    run(C, 36.50, 41.90)              # So kalau korang memang lelaki-lelaki alpha ... harga berbaloi,
    run(C, 43.35, 46.15)              # korang boleh dapatkan Isey Myakie. Memang sedap.
    run(C, 48.40, 50.75)              # Untuk lelaki alpha sahaja.

    # hook: fridge b-roll with the title on frame 0
    pz = s("peti", 63.9, B)
    hk = E.shot(0.0, pz, FOOT + A + ".mp4", 11.2, layer=1)
    X.A(f'tl.set("#{hk}", {{opacity:1}}, 0); tl.fromTo("#{hk}", {{scale:1}}, {{scale:1.12, duration:{pz}, ease:"none"}}, 0);')
    E.fx("shutter", pz, .35)
    P.title("PERFUME BARU BELI?", [("Simpan", 0.0, 112), ("<i>Peti Ais</i>", 0.0, 132)], pz, top=170)
    P.title("SEKURANG-KURANGNYA", [("<i>36</i> Jam", s("36", 64.9, B), 150)], se("jam.", 65.8, B) + .05, top=170, kt=pz)
    P.title("KENAPA?", [("Jawab Kat <i>Komen</i>", s("drop", 76.8, B), 108)], se("komen.", 77.2, B) + .05, top=170, kt=s("Kenapa", 72.3, B))
    # fridge joke + spray
    u0 = s("Uish,", 15.3, A)
    T.flash(u0)
    P.title("PAGI-PAGI HAUS", [("Macam <i>Sedap</i>", s("sedapnya", 16.1, A), 110)], se("ya.", 19.9, A), top=170, kt=u0)
    s0 = sp["out"]
    P.title("BUKAN UNTUK MINUM", [("<i>Spray</i> Lah!", s0 + .6, 132)], s("Ho!", 9.1, B) + .3, top=170, kt=s0 + .1)
    # name
    n0 = s("Isey", 11.9, B); n1 = se("Perfume.", 17.4, B) + .05
    T.flash(n0)
    T.cut(GOLD, n0, n1, ms=1.0, push=1.1)
    P.title("REPUBLIKA EXCLUSIVE PERFUME", [("Isey Myakie", n0 + .1, 112), ("<i>Men</i>", s("Men.", 13.0, B), 140)], n1, top=170, kt=n0 + .1)
    # scent journey
    j0 = s("Ho!", 19.3, C); j1 = se("ni.", 35.7, C) + .05
    T.flash(j0)
    P.stage(STUDIO_A, j0, j1)
    P.title("SCENT JOURNEY", [("Perjalanan <i>Bau</i>", j0 + .2, 104)], j1, top=150)
    P.timeline(r3(j0 + .4), j1, [
        ("MULA-MULA SPRAY", "Lemon &amp; <i>Bergamot</i>", "segar, terus naik", j0 + .7),
        ("DRYING DOWN", "Sandalwood &amp; <i>Musk</i>", "lembut, maskulin", s("memang", 30.5, C) + .4),
        ("KARAKTER", "Fresh &middot; <i>Aquatic Citrus</i>", "clean, tak sakit hidung", s("Republika", 33.9, C))], top=640, no="01")
    # accords
    c0 = s("So", 25.9, B); c1 = se("jantan.", 31.4, B)
    P.stage(STUDIO_B, c0, c1)
    P.title("MAIN ACCORDS", [("Bau <i>Lelaki Jantan</i>", s("bau", 28.4, B), 100)], c1, top=150, kt=c0)
    P.accords(r3(c0 + .3), c1, [("CITRUS", 1.0, "#E9D85A", c0 + .6), ("AQUATIC", .86, "#6FC3DF", c0 + 1.1),
                               ("FRESH", .76, "#A9E2CF", c0 + 1.6), ("WOODY", .62, "#A07A4E", c0 + 2.1),
                               ("MUSKY", .52, "#D8C6B4", c0 + 2.6)], top=640, no="02")
    # longevity (talking head)
    l0 = s("ni", 52.7, B)
    T.flash(l0)
    P.title("PROJECTION &amp; LONGEVITY", [("Tahan", s("bertahan", 57.0, B), 112), ("<i>5 Jam+</i>", s("5", 58.6, B), 140)],
            se("sure.", 59.9, B) + .05, top=170, kt=s("projection", 54.6, B))
    # reviews stacked over 'harga berbaloi'
    r0 = s("So", 36.6, C); r1 = se("sedap.", 46.0, C) + .05
    T.flash(r0)
    E.shot(r0, r1 - r0, STUDIO_A, 0, kind="img", layer=1, style=BLUR)
    E.fx("shutter", r0, .35)
    P.title("BUDGET-FRIENDLY &middot; 4.7 &#9733;", [("Kata <i>Pembeli</i>", r0 + .2, 112)], r1, top=150, kt=r0)
    P.feed(r0, r1, RV("8jam", "indoor", "mirip", "3x", "10x"), top=430)
    finish(v, X, E, T, "p3", s("Untuk", 48.5, C))


def p4():
    """Repeat buyers: '10x?!' hook -> rating + stacked reviews -> jantan & misteri -> spray tip -> notes -> occasions ->
    budget-friendly verdict -> beg kuning."""
    v, X, E, T, P, run, raw, s, se = setup("p4")
    run(C, 30.40, 35.85)              # HOOK: memang sedap perfume daripada Isey Myakie, Exclusive Republika Perfume ni.
    run(B, 16.95, 26.95)              # Memang ramai gila lelaki-lelaki jantan ... yang pakai Republika ni, yang Isey Myakie. So saya pun try.
    run(B, 27.35, 31.55)              # Dan saya rasa bau dia memang ke arah lelaki-lelaki jantan.
    sp = raw(B, 5.9, 9.55, 1.0)       # spray on the neck + 'Ho!'
    run(C, 19.15, 21.25)              # Ho! Memang sedap.
    run(B, 46.55, 59.98)              # So perfume ni ... lelaki alpha ... projection ... 5 jam. Itu yang for sure.
    run(C, 36.50, 41.90)              # ... harga berbaloi,
    run(C, 43.35, 46.15)              # korang boleh dapatkan Isey Myakie. Memang sedap.
    run(C, 48.40, 50.75)              # Untuk lelaki alpha sahaja.

    P.title("4.7 &#9733; &middot; 2.2K REVIEW", [("Repeat Sampai", 0.0, 112), ("<i>10 Kali</i>?!", 0.0, 138)], s("Isey", 33.0, C), top=170)
    P.title("ISEY MYAKIE MEN", [("Republika <i>Exclusive</i>", s("Isey", 33.0, C), 104)], se("ni.", 35.7, C) + .05, top=170,
            kt=s("Isey", 33.0, C))
    # rating + stacked reviews
    r0 = s("Memang", 17.1, B); r1 = se("try.", 26.9, B) + .05
    T.flash(r0)
    E.shot(r0, r1 - r0, STUDIO_A, 0, kind="img", layer=1, style=BLUR)
    E.fx("shutter", r0, .35)
    P.stat(r0 + .1, r3(r0 + 3.4), ("4.7", r0 + .3), "2.2K REVIEWS", [("&ldquo;belian ke-10&rdquo;", r0 + 1.0),
           ("&ldquo;kali ke-3 repeat&rdquo;", r0 + 1.6), ("&ldquo;dah 3 botol&rdquo;", r0 + 2.2)], top=520)
    P.title("RAMAI DAH PAKAI", [("Kata <i>Pembeli</i>", r3(r0 + 3.5), 108)], r1, top=150, kt=r3(r0 + 3.5))
    P.feed(r3(r0 + 3.5), r1, RV("10x", "3x", "sukan", "mirip"), top=430)
    P.title("KATA PEMBELI", [("Rasa Jantan", s("bau", 28.4, B), 108), ("&amp; <i>Misteri</i>", s("jantan.", 30.8, B), 124)],
            se("jantan.", 31.4, B), top=170, kt=s("Dan", 27.5, B))
    # spray tip
    s0 = sp["out"]
    T.flash(s0)
    P.title("TIP PAKAI", [("Spray Di <i>Leher</i>", s0 + .4, 112), ("<i>5&ndash;6 pam cukup</i>", s0 + 1.6, 64)], s("Ho!", 9.1, B) + .3,
            top=170, kt=s0 + .1)
    P.title("FIRST IMPRESSION", [("Memang <i>Sedap</i>", s("Memang", 20.8, C), 124)], se("sedap.", 21.1, C) + .05, top=170, kt=s("Ho!", 19.3, C))
    # notes sheet over 'diinspirasikan untuk lelaki alpha'
    q0 = s("So", 46.6, B); q1 = s("ni", 52.7, B)
    T.flash(q0)
    P.stage(STUDIO_B, q0, q1)
    P.title("UNTUK LELAKI ALPHA", [("Nota <i>Bau</i>", q0 + .2, 112)], q1, top=150)
    P.sheet(r3(q0 + .4), q1, "THE NOTES", [("TOP", "Lemon &middot; <i>Bergamot</i>", q0 + .8),
            ("DRY DOWN", "Sandalwood &middot; <i>Musk</i>", q0 + 2.2), ("KARAKTER", "<i>Aquatic Citrus</i>", q0 + 3.6)], top=720, no="01")
    # occasions
    g1 = se("sure.", 59.9, B) + .05
    P.stage(STUDIO_A, q1, g1)
    P.title("PROJECTION &amp; LONGEVITY", [("Tahan <i>5 Jam+</i>", s("5", 58.4, B), 112)], g1, top=150, kt=q1 + .1)
    P.grid(r3(q1 + .3), g1, [("Indoor", "&ldquo;sesuai indoor&rdquo;", q1 + .6), ("Outdoor", "&ldquo;main sukan&rdquo;", q1 + 1.3),
           ("Seharian", "&ldquo;melekat seharian&rdquo;", q1 + 2.0), ("5 jam+", "longevity", s("5", 58.4, B))], top=560, no="02")
    # value + verdict
    b0 = s("So", 36.6, C)
    T.flash(b0)
    P.title("PALING PENTING", [("Budget-", s("harga", 41.0, C), 112), ("<i>Friendly</i>", s("berbaloi,", 41.4, C), 124)],
            se("berbaloi,", 41.8, C) + .1, top=170, kt=b0 + .3)
    w0 = s("korang", 43.5, C); w1 = se("sedap.", 46.0, C) + .05
    P.stage(STUDIO_B, w0, w1)
    P.verdict(w0 + .1, w1, ("Patut <i>cuba</i>", w0 + .3),
              [("Ramai repeat order", w0 + .9), ("Tahan 5 jam+", w0 + 1.4), ("Harga berbaloi", w0 + 1.9)], top=600, no="03")
    finish(v, X, E, T, "p4", s("Untuk", 48.5, C))


def p5():
    """Confession: 'dulu tak suka bau lelaki' hook -> now loves it -> fridge joke -> tip peti ais 36 jam -> name ->
    stacked reviews -> notes pyramid -> performance -> rating over 'harga berbaloi' -> beg kuning."""
    v, X, E, T, P, run, raw, s, se = setup("p5")
    run(B, 31.95, 36.85)              # HOOK: So dulu saya memang tak suka bau-bau yang macam ni, bau-bau yang sangat-sangat lelaki ni.
    run(B, 37.05, 39.75)              # Tapi sekarang ni semenjak kita dah beralih,
    run(B, 40.66, 45.80)              # tahun ni, kita dah semakin suka perfume-perfume yang lebih kelakian macam ni.
    run(A, 0.75, 4.25)                # Oh, haus lah. Kita tengok apa menu ada.
    fr = raw(A, 10.9, 15.1, 1.8)      # the perfume on the fridge shelf
    run(A, 15.15, 20.10)              # Uish, macam sedapnya ni. Kita cuba minum ni ya.
    run(B, 60.90, 65.95)              # kalau korang dapat perfume ni, korang kena letak dalam peti ais sekurang-kurangnya 36 jam.
    run(B, 11.75, 16.85)              # Isey Myakie Men. Yang ini Republika Exclusive Perfume.
    run(B, 16.95, 26.95)              # Memang ramai gila ... So saya pun try.
    run(C, 30.40, 35.85)              # memang sedap perfume daripada Isey Myakie ...
    run(B, 51.97, 59.98)              # Dan memang perfume ni bila korang pakai ... 5 jam. Itu yang for sure.
    run(C, 36.50, 41.90)              # ... harga berbaloi,
    run(C, 43.35, 46.15)              # korang boleh dapatkan Isey Myakie. Memang sedap.
    run(C, 48.40, 50.75)              # Untuk lelaki alpha sahaja.

    P.title("PENGAKUAN", [("Dulu Aku", 0.0, 116), ("<i>Tak Suka</i>", 0.0, 140)], se("ni.", 36.8, B), top=170)
    k0 = s("Tapi", 37.1, B)
    P.title("TAPI SEKARANG", [("Makin Suka", s("semakin", 41.9, B), 110), ("Bau <i>Kelakian</i>", s("kelakian", 44.6, B), 118)],
            se("ni.", 45.6, B) + .05, top=170, kt=k0)
    # fridge joke
    h0 = s("Oh,", 0.9, A)
    T.flash(h0)
    P.title("PAGI-PAGI", [("Haus <i>Lah</i>", h0 + .2, 124)], se("ada.", 4.0, A), top=170, kt=h0)
    f0 = fr["out"]
    P.title("EH, APA NI?", [("Dalam <i>Peti Ais</i>", r3(f0 + 1.2), 120)], r3(f0 + fr["dur"]), top=170, kt=f0 + .3)
    P.title("BUKAN UNTUK MINUM", [("Macam <i>Sedap</i>...", s("sedapnya", 16.1, A), 112)], se("ya.", 19.9, A), top=170, kt=s("Uish,", 15.3, A))
    # tip card
    t0 = s("kalau", 61.0, B); t1 = se("jam.", 65.8, B) + .05
    T.flash(t0)
    P.stage(STUDIO_A, t0, t1)
    P.title("TIP PERFUME BARU", [("Simpan <i>Sejuk</i>", t0 + .2, 112)], t1, top=150)
    P.sheet(r3(t0 + .4), t1, "SEBELUM PAKAI", [("SIMPAN", "Peti <i>ais</i>", t0 + .8),
            ("TEMPOH", "<i>36</i> jam", s("36", 64.9, B)), ("KENAPA?", "Jawab kat <i>komen</i>", se("jam.", 65.8, B) - .35)], top=720, no="01")
    # name
    n0 = s("Isey", 11.9, B); n1 = se("Perfume.", 16.7, B) + .05
    T.flash(n0)
    T.cut(ROT, n0, n1, ms=0.0, push=1.1)
    P.title("REPUBLIKA EXCLUSIVE PERFUME", [("Isey Myakie", n0 + .1, 112), ("<i>Men</i>", s("Men.", 13.0, B), 140)], n1, top=170, kt=n0 + .1)
    # stacked reviews
    r0 = s("Memang", 17.1, B); r1 = se("try.", 26.9, B) + .05
    E.shot(r0, r1 - r0, STUDIO_B, 0, kind="img", layer=1, style=BLUR)
    E.fx("shutter", r0, .35)
    P.title("4.7 &#9733; &middot; 2.2K REVIEWS", [("Ramai <i>Dah Pakai</i>", s("ramai", 17.4, B), 100)], r1, top=150, kt=r0)
    P.feed(r0, r1, RV("8jam", "citrus", "indoor", "sukan", "3x"), top=430)
    # pyramid
    q0 = s("memang", 30.5, C); q1 = se("ni.", 35.7, C) + .05
    T.flash(q0)
    P.stage(STUDIO_B, q0, q1)
    P.pyramid(q0 + .1, q1, [("TOP NOTES", "Lemon<br><i>Bergamot</i>", q0 + .5),
                            ("BASE NOTES", "Sandalwood<br><i>Musk</i>", q0 + 2.0)],
              footer=("KARAKTER", "Fresh &middot; Clean &middot; Aquatic Citrus", q0 + 3.4), top=470, no="02")
    # performance
    f0_ = s("Dan", 52.0, B); f1 = se("sure.", 59.9, B) + .05
    P.stage(STUDIO_A, f0_, f1)
    P.title("PERFORMANCE", [("Tahan <i>Lama</i>", f0_ + .1, 108)], f1, top=150)
    P.perf(r3(f0_ + .3), f1, [
        ("PROJECTION", "Jelas", None, s("projection", 54.6, B)),
        ("LONGEVITY", "<i>5 jam+</i>", .7, s("longevity", 56.4, B)),
        ("SESUAI", "Indoor &amp; Outdoor", None, s("5", 58.4, B))], top=780, no="03")
    # value: rating card
    b0 = s("So", 36.6, C)
    T.flash(b0)
    P.title("PALING PENTING", [("Budget-", s("harga", 41.0, C), 112), ("<i>Friendly</i>", s("berbaloi,", 41.4, C), 124)],
            se("berbaloi,", 41.8, C) + .1, top=170, kt=b0 + .3)
    w0 = s("korang", 43.5, C); w1 = se("sedap.", 46.0, C) + .05
    P.stage(STUDIO_B, w0, w1)
    P.stat(w0 + .1, w1, ("4.7", w0 + .3), "2.2K REVIEWS", [("&ldquo;pembelian yang berbaloi&rdquo;", w0 + 1.0),
           ("&ldquo;tak sakit hidung&rdquo;", w0 + 1.6)], top=620, kicker="VERDICT PEMBELI", no="04")
    finish(v, X, E, T, "p5", s("Untuk", 48.5, C))


if __name__ == "__main__":
    for a in (sys.argv[1:] or ["p1"]):
        globals()[a]()
