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
    run(B, 72.15, 77.30)      # Kenapa korang rasa ... dekat dalam peti ais? Siapa tahu, cuba drop komen.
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


if __name__ == "__main__":
    p1()
