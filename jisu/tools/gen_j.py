"""JisuLife x Butterbear handheld fan (Pro1) unboxing in the KINETIC format (tools/kin.py, from lkref/) -- user 2026-12-26:
"Sekarang dah ada video baru.. Tolong editkan guna Konsep yang sama.. Utk produk jisulife butterbear".
Voice: main = VID_20261226_221427 (5-min unboxing at the table: gift box, sticker, cable, pouch, lanyard, the fan,
wind 1-100 demo + paper test, 5000 mAh, beg kuning). B-roll (silent, fan noise only): c261226_221516 (close-up fan,
selfie with the wind on his face, flat lay), c261226_221647 (selfie, fan on the lanyard), c261226_221744 / 221839 /
222009 (box + contents close-ups). Images: his photos (IMG_*), shop screenshots (specs).
  python3 tools/mkwords.py && python3 tools/gen_j.py j1 j2 j3
  j1 = full unboxing, j2 = "hadiah wife dari boss dia" (gift angle), j3 = plastic reveal hook -> functions.
  User 2026-12-26 for j2/j3: the part where he pulls the fan out of the plastic (excited face) is the most important;
  also put in the part about the wife's gift from her boss.
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gen6 import W6, src, FOOT, ROOT, r3, write_project
from tour import Tour
from kin import Kin

M = "main"
IMG = "assets/img/"
F = lambda k: FOOT + k + ".mp4"
CU, SELF, BOX, IN, FL = "c261226_221516", "c261226_221647", "c261226_221744", "c261226_221839", "c261226_222009"
SHOP = (IMG + "kotak.jpg", "JisuLife <i>Pro1</i>", "Butterbear edition<br>kipas tangan 5000 mAh", "&#10003; ada di beg kuning")
BIG = """cantiknya tergugat iman secantik semewah kotak hadiah masyaallah kipas sticker kabel comelnya butterbear komen bag
mahal unboxing bear berat steady hidupkan belakang lama-lama 100 tolak kuat type-c lima menarik beg suka""".split()


def setup(name):
    v = W6(name, talk=[M])
    _run = v.run
    v.run = lambda a, b, **k: _run(M, a, b, **{"min_gap": .3, "keep": .1, **k})
    T = Tour(v.X)
    K = Kin(v, [M])
    K.big.update(BIG)
    K.pairs += [("beg", "kuning"), ("lima", "ribu"), ("tergugat", "iman"), ("tempat", "gantung")]
    s = lambda w, n: v.o(src(M, w, n), M)
    se = lambda w, n: v.o(src(M, w, n, end=True), M)
    return v, T, K, s, se


def finish(v, T, K, cta, punches, bg_ms=283.0):
    X, E = v.X, v.E
    v_end = E.t
    shop_end = r3(v_end + 2.0)
    E.hold(shop_end - v_end)
    E.hold(2.8)
    total = r3(E.t)
    E.shot(v_end, r3(total - v_end), F(M), bg_ms, style="filter:blur(7px) brightness(.72); transform:scale(1.08);")
    X.shop(*SHOP, cta, shop_end)
    T.follow(shop_end, total, IMG + "avatar_khalid.jpg")
    K.captions()
    K.camera(punches=punches)
    X.fade_out(total)
    E.music = [(0, .08), (total, .08)]
    proj = os.path.join(ROOT, v.name)
    write_project(E, proj, total, card_lift=False, bg="#000")
    p = json.load(open(os.path.join(proj, "edit-plan.json")))
    p["music_file"] = "assets/music/be-chillin.mp3"      # unused: NOMUSIC (beg kuning)
    json.dump(p, open(os.path.join(proj, "edit-plan.json"), "w"), indent=1)
    if not os.path.lexists(os.path.join(proj, "assets")):
        os.symlink("../assets", os.path.join(proj, "assets"))
    kept = sum(x["dur"] for x in v.segs)
    print(v.name, "voice ends", r3(v_end), "total", total, "kept src", r3(kept))


def j1():
    v, T, K, s, se = setup("j1")
    # ---------------------------------------------------------------- voice edit (source seconds of main)
    v.run(150.0, 160.92)       # HOOK: Ya Allah cantiknya, saya lelaki ni pun tergugat iman.
    v.run(22.72, 29.95)         # Saya pun tak pernah beli. Pernah nampak kipas secantik dan semewah ini? Tahu tak?
    v.run(30.78, 34.2)         # Kau tengok kotak dia. Kalau nak bagi hadiah, cara buka dia macam ni.
    v.run(35.9, 44.95)         # Tengok dalam dia, MasyaAllah. Ini adalah dia punya kipas tu sendiri.
    v.run(47.1, 49.98)        # Korang akan dapat, wife saya dapat sticker,
    v.run(74.95, 80.95)        # Ini dia punya charging, dia punya kabel. So ni kabel dia.
    v.run(81.2, 85.15)         # Tengok kabel dia cantik tak? Wah, comelnya!
    v.run(85.18, 89.95)        # Butterbear, JisuLife Butterbear. Butterbear ni apa? Kalau korang tahu cuba komen.
    v.run(100.15, 103.0)       # dia punya bag guys. Allah, comelnya.
    v.run(129.94, 132.7)       # wah, ni dapat dia punya tempat gantung.
    v.run(138.85, 149.4)       # wah cantiknya. Berapa harga ni, kalau dah lawa macam ni mesti mahal kan. So kita unboxing benda yang paling kita tunggu
    v.run(161.0, 167.7)        # JisuLife Butterbear, korang tengoklah betapa cantiknya, ada bear dekat atas tu.
    v.run(169.88, 173.15)      # rasa memang sangat berat dan steady ya.
    v.run(178.25, 182.45)       # kita onkan kat belakang ni. Lepas tu, kita tekan lama-lama.
    v.run(229.38, 238.6)       # tengok kekuatan dia ok tak kalau untuk tolak. Oh! boleh guys!
    v.run(244.05, 248.05)       # boleh boleh tolak kuat kuat kuat
    v.run(258.25, 262.45)      # So ni tempat charging dia Type-C. Dapat charger Type-C.
    v.run(264.35, 265.38)      # Bateri dia
    v.run(265.98, 267.15)      # Lima ribu mAh.
    v.run(275.85, 277.5)       # Hmm menarik menarik menarik.
    v.run(278.4, 286.15)       # So kalau korang berminat ... ada beg kuning bermakna korang boleh belikan wife korang ataupun anak korang
    v.run(288.03, 294.75)      # Butterbear memang cantik. Confirm isteri korang ataupun anak korang akan suka.

    # ---------------------------------------------------------------- canvases, b-roll, tags, labels
    K.tag("JISULIFE &times; BUTTERBEAR", 0.0, s("JisuLife", 23.0) - .05)
    K.tag("UNBOXING", s("JisuLife", 23.0), se("ni", 34.24))
    K.paper(s("Pernah", 26.1) - .2, se("ni.", 29.58) + .05, F(BOX), ms=0.3)                      # the gift box
    K.blue(s("Tengok", 35.94) - .1, se("MasyaAllah", 38.72) + .3, F(IN), ms=5.0)                    # box open: fan inside
    K.broll(s("Ini", 41.19), se("sendiri", 44.63) + .05, F(CU), ms=3.0)                           # close-up fan
    K.tag("DALAM KOTAK", s("Korang", 47.29), se("dia.", 80.8))
    K.paper(s("Korang", 47.29) - .1, se("sticker,", 49.52) + .05, F(BOX), ms=9.0)                  # sticker sheet
    K.label("STICKER", s("sticker,", 49.52), se("sticker,", 49.52) + .05, 560, 1520, 540, 1150)
    K.blue(s("charging,", 76.79) - .3, se("dia.", 80.8) + .05, F(IN), ms=11.0)                     # bear cable
    K.label("KABEL BEAR", s("kabel", 78.3), se("dia.", 80.8) + .05, 520, 1520, 540, 1200)
    K.tag("KOMEN!", s("Butterbear", 86.98) - .1, se("komen", 89.57) + .3)
    K.paper(s("bag", 100.67) - .2, se("comelnya", 102.69) + .05, F(CU), ms=29.0)                   # pouch flat lay
    K.broll(s("wah,", 129.96), se("gantung", 132.09) + .1, F(SELF), ms=0.5)                         # lanyard selfie
    K.tag("BERAPA HARGA?", s("berapa", 140.87), se("kan", 144.43))
    K.heart(s("cantiknya", 139.38), s("cantiknya", 139.38) + .9, x=760, y=1300)
    K.tag("KIPAS PRO1", s("JisuLife", 161.04), se("steady", 172.38) + .3)
    K.blue(s("bear", 165.68) - .3, se("tu.", 167.56) + .05, F(FL), ms=5.5)                         # bear on top
    K.label("BEAR ATAS KIPAS", s("bear", 165.68), se("tu.", 167.56) + .05, 300, 1540, 440, 690)
    K.tag("ANGIN 1 - 100", s("onkan", 178.68), se("kuat!", 247.11))
    K.blue(s("onkan", 178.68) - .2, se("lama-lama.", 181.94) + .1, IMG + "shop_000325.jpg", img=True, fit="contain",
           card=dict(x=90, y=640, w=900, h=900))
    K.label("100 TAHAP ANGIN", s("tekan", 181.49) - .4, se("lama-lama.", 181.94) + .1, 90, 1600, 280, 1060)
    K.broll(s("boleh", 244.0) - .05, se("kuat!", 247.11) + .05, F(CU), ms=17.0)                        # wind on his face
    K.tag("BATERI", s("So", 258.3), se("menarik.", 277.04))
    K.paper(s("charging", 258.86) - .2, se("Type-C.", 261.79) + .05, F(IN), ms=14.0)
    K.label("TYPE-C", s("Type-C.", 259.6), se("Type-C.", 261.79) + .05, 560, 1520, 540, 1250)
    K.blue(s("Bateri", 264.4) - .1, se("mAh.", 266.75) + .4, IMG + "shop_000332.jpg", img=True, fit="contain",
           card=dict(x=90, y=640, w=900, h=900))
    K.label("5000 mAh", s("Lima", 266.08), se("mAh.", 266.75) + .4, 560, 1600, 860, 1000)
    K.tag("HADIAH PALING CUN", s("belikan", 283.57), se("cantik.", 289.79))
    K.paper(s("belikan", 283.57) - .15, se("cantik.", 289.79) + .05, IMG + "p221953.jpg", img=True)
    K.heart(s("cantik.", 289.79) - .3, se("cantik.", 289.79) + .1)

    finish(v, T, K, s("Confirm", 290.36), [s("tergugat", 159.17), s("semewah", 28.94), s("komen", 89.57), s("mahal", 144.15),
                                         s("berat", 171.56), s("boleh", 237.06), s("menarik", 276.06)])


def reveal(v, K, s, se, start=145.5):
    """the fan coming out of its plastic (his favourite part): the silent pull 149.4-150.8 is kept whole, talking head only."""
    v.run(start, 149.5)                     # So, kita unboxing benda yang paling kita mahu tunggu.
    v.run(149.5, 156.0, min_gap=2.5)        # (pulls the plastic) Wuuu! Ya Allah, cantiknya! Fuh!
    v.run(157.1, 160.7)                     # Saya yang lelaki ni pun tergugat iman.
    K.heart(s("cantiknya!", 153.0), se("cantiknya!", 153.0) + .4, x=780, y=1250)


def gift(v, K, s, se, short=False):
    """'Sebenarnya ini adalah hadiah wife daripada dia punya klinik (her boss). Tapi biasalah ... kita yang unboxingkan.'"""
    v.run(11.5, 16.45)
    v.run(16.65, 20.3)


def j2():
    """HADIAH WIFE DARI BOSS: Ooooh! + gift line -> box -> inside -> price -> PLASTIC REVEAL -> bear -> 'belikan wife korang'."""
    v, T, K, s, se = setup("j2")
    v.run(8.6, 11.1)                        # HOOK: Ooooooh! (lifts the box, excited)
    gift(v, K, s, se)                       # Sebenarnya ini adalah hadiah wife daripada dia punya klinik. Tapi biasalah, kita yang unboxingkan.
    v.run(22.95, 29.95)                     # JisuLife Butterbear. Saya pun tak pernah beli. Pernah nampak kipas secantik dan semewah ni.
    v.run(30.78, 34.2)                      # korang tengok kotak dia. Kalau nak bagi hadiah, cara buka dia macam ni.
    v.run(35.9, 44.95)                      # Tengok dalam dia, MasyaAllah. Ini adalah dia punya kipas tu sendiri.
    v.run(47.1, 49.98)                      # Korang akan dapat, wife saya dapat sticker,
    v.run(100.15, 103.0)                    # dia punya bag guys. Allah, comelnya.
    v.run(138.85, 145.0)                    # wah cantiknya. Berapa harga ni, kalau dah lawa macam ni mesti mahal kan?
    reveal(v, K, s, se)
    v.run(161.0, 167.7)                     # JisuLife Butterbear, korang tengoklah betapa cantiknya, ada bear dekat atas tu.
    v.run(278.4, 286.15)                    # So kalau korang berminat ... beg kuning ... boleh belikan wife korang ataupun anak korang
    v.run(288.03, 294.75)                   # Butterbear memang cantik. Confirm isteri korang ataupun anak korang akan suka.

    K.tag("HADIAH WIFE DARI BOSS", 0.0, se("unboxingkan.", 19.5))
    K.paper(s("hadiah", 13.32) - .2, se("klinik.", 15.92) + .05, IMG + "p221936.jpg", img=True)       # the gift box
    K.label("SET HADIAH", s("wife", 14.1), se("klinik.", 15.92) + .05, 560, 1560, 560, 1150)
    K.tag("UNBOXING", s("JisuLife", 23.0), se("ni", 34.24))
    K.blue(s("Pernah", 26.1) - .2, se("ni.", 29.58) + .05, F(IN), ms=0.5)                              # box
    K.paper(s("Tengok", 35.94) - .1, se("MasyaAllah", 38.72) + .3, F(FL), ms=5.0)                      # fan in the box
    K.broll(s("Ini", 41.19), se("sendiri", 44.63) + .05, F(CU), ms=6.0)
    K.tag("DALAM KOTAK", s("Korang", 47.29), se("comelnya", 102.69))
    K.blue(s("Korang", 47.29) - .1, se("sticker,", 49.52) + .05, F(FL), ms=2.5)                        # sticker
    K.label("STICKER", s("sticker,", 49.52), se("sticker,", 49.52) + .05, 560, 1520, 540, 1150)
    K.broll(s("bag", 100.67) - .2, se("comelnya", 102.69) + .05, F(IN), ms=3.5)                         # pouch
    K.tag("BERAPA HARGA?", s("berapa", 140.87), se("kan", 144.43))
    K.tag("MOMEN PALING DITUNGGU", s("So,", 145.55), se("iman.", 160.25))
    K.tag("KIPAS PRO1", s("JisuLife", 161.04), se("tu.", 167.56))
    K.blue(s("bear", 165.68) - .3, se("tu.", 167.56) + .05, F(CU), ms=1.0)
    K.label("BEAR ATAS KIPAS", s("bear", 165.68), se("tu.", 167.56) + .05, 560, 1560, 540, 680)
    K.tag("HADIAH UNTUK WIFE", s("belikan", 283.57), se("cantik.", 289.79))
    K.paper(s("belikan", 283.57) - .15, se("cantik.", 289.79) + .05, IMG + "p221953.jpg", img=True)
    K.heart(s("cantik.", 289.79) - .3, se("cantik.", 289.79) + .1)
    finish(v, T, K, s("Confirm", 290.36), [s("Ooooooh!", 8.68), s("klinik.", 15.92), s("unboxingkan.", 19.5), s("semewah", 28.94),
                                         s("mahal", 144.15), s("Allah,", 152.07), s("cantiknya!", 153.0), s("tergugat", 159.15)],
           bg_ms=283.0)


def j3():
    """PLASTIC REVEAL HOOK -> wife's gift from her boss -> bear, wind 1-100, push test, Type-C, 5000 mAh -> komen -> beg kuning."""
    v, T, K, s, se = setup("j3")
    reveal(v, K, s, se, start=146.8)        # HOOK: So kita unboxing benda yang paling kita tunggu ... Ya Allah cantiknya ... tergugat iman
    gift(v, K, s, se)
    v.run(161.0, 167.7)                     # JisuLife Butterbear, korang tengoklah betapa cantiknya, ada bear dekat atas tu.
    v.run(169.88, 173.15)                   # rasa memang sangat berat dan steady ya.
    v.run(178.25, 182.45)                   # kita onkan kat belakang ni. Lepas tu, kita tekan lama-lama.
    v.run(229.38, 238.6)                    # tengok kekuatan dia ok tak kalau untuk tolak. Woah, boleh guys!
    v.run(244.05, 248.05)                   # boleh boleh tolak kuat kuat kuat!
    v.run(258.25, 262.45)                   # So ni tempat charging dia Type-C. Dapat charger Type-C.
    v.run(264.35, 265.38)                   # Bateri dia
    v.run(265.98, 267.15)                   # Lima ribu mAh.
    v.run(275.85, 277.5)                    # Hmm menarik menarik menarik.
    v.run(85.18, 89.95)                     # Butterbear, JisuLife Butterbear. Butterbear ni apa? Kalau korang tahu cuba komen.
    v.run(278.4, 286.15)                    # So kalau korang berminat ... beg kuning ... boleh belikan wife korang ataupun anak korang
    v.run(290.33, 294.75)                   # Confirm isteri korang ataupun anak korang akan suka.

    K.tag("JISULIFE &times; BUTTERBEAR", 0.0, se("tunggu.", 149.04))
    K.tag("MOMEN PALING DITUNGGU", s("Wuuu!", 150.8), se("iman.", 160.25))
    K.tag("HADIAH WIFE DARI BOSS", s("Sebenarnya,", 11.56), se("unboxingkan.", 19.5))
    K.paper(s("hadiah", 13.32) - .2, se("klinik.", 15.92) + .05, F(BOX), ms=0.3)                       # gift box
    K.label("HADIAH DARI BOSS", s("wife", 14.1), se("klinik.", 15.92) + .05, 520, 1540, 560, 1100)
    K.tag("KIPAS PRO1", s("JisuLife", 161.04), se("steady", 172.38) + .3)
    K.broll(s("bear", 165.68) - .3, se("tu.", 167.56) + .05, F(CU), ms=8.0)                           # close-up, bear on top
    K.tag("ANGIN 1 - 100", s("onkan", 178.68), se("kuat!", 247.11))
    K.blue(s("onkan", 178.68) - .2, se("lama-lama.", 181.94) + .1, IMG + "shop_000325.jpg", img=True, fit="contain",
           card=dict(x=90, y=640, w=900, h=900))
    K.label("100 TAHAP ANGIN", s("tekan", 181.49) - .4, se("lama-lama.", 181.94) + .1, 90, 1600, 280, 1060)
    K.broll(s("boleh", 244.0) - .05, se("kuat!", 247.11) + .05, F(CU), ms=20.0)                        # wind on his face
    K.tag("BATERI", s("So", 258.3), se("menarik.", 277.04))
    K.paper(s("charging", 258.86) - .2, se("Type-C.", 261.79) + .05, F(IN), ms=14.0)
    K.label("TYPE-C", s("Type-C.", 259.6), se("Type-C.", 261.79) + .05, 560, 1520, 540, 1250)
    K.blue(s("Bateri", 264.4) - .1, se("mAh.", 266.75) + .4, IMG + "shop_000332.jpg", img=True, fit="contain",
           card=dict(x=90, y=640, w=900, h=900))
    K.label("5000 mAh", s("Lima", 266.08), se("mAh.", 266.75) + .4, 560, 1600, 860, 1000)
    K.tag("KOMEN!", s("Butterbear", 86.98) - .1, se("komen", 89.57) + .3)
    K.broll(s("Butterbear,", 85.21) - .05, se("komen", 89.57) + .05, F(SELF), ms=1.5)                  # lanyard selfie
    finish(v, T, K, s("Confirm", 290.36), [s("Allah,", 152.07), s("cantiknya!", 153.0), s("tergugat", 159.15), s("klinik.", 15.92),
                                         s("berat", 171.56), s("boleh", 237.06), s("menarik", 276.06), s("komen", 89.57)])


if __name__ == "__main__":
    for n in sys.argv[1:] or ["j1"]:
        globals()[n]()
