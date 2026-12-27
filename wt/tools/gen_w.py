"""OxyEnergy White Tomato (with pomegranate / delima) in the KINETIC format (tools/kin.py) -- user 2026-12-27:
"Buatkan 3 video.. guna Konsep yang sama.. 1, kebaikan white tomato campuran delima.. 2, ambek angle, nak raya, nak cantik
sebelum raya.. 3, oxyenergy white tomato bentuk serbuk? Itu FAKE.. White tomato oxyenergy hanya bentuk cecair..
Pastikan ada tulis 'MALL' sebelum beli..".
Voice: wa = VID_20261227_150156 (3:00 at the table: new product, taste, ingredients, raya, package with collagen, 1 sachet
a day), wb = VID_20261227_150629 (1:52: "kenapa serbuk?", original = cecair (pours a sachet on a spoon), trending ->
sellers cheat, look for "Mall" on TikTok, beg kuning). B-roll (silent): c261227_144705 box back, 144711 box side,
144718 box front, 144802 sachets on the table, 144815 collagen bottle + sachets, 151329 box front close.
Images: shop banners (shop_*), his Google research screenshots (web_*), the TikTok title with the Mall badge.
  python3 tools/mkwords.py && python3 tools/gen_w.py w1 w2 w3
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gen6 import W6, src, FOOT, ROOT, r3, write_project
from tour import Tour
from kin import Kin

A, B = "wa", "wb"
IMG = "assets/img/"
F = lambda k: FOOT + k + ".mp4"
BACK, SIDE, FRONT, SACH, COLL, FRONT2 = ("c261227_144705", "c261227_144711", "c261227_144718", "c261227_144802",
                                        "c261227_144815", "c261227_151329")
SHOP = (IMG + "box_front.jpg", "OxyEnergy <i>White Tomato</i>", "dengan delima &amp; vitamin C<br>10 sachet cecair", "&#10003; Mall &middot; beg kuning")
BIG = """oxyenergy white tomato delima pomegranate vitamin niacinamide sedapnya sejuk kelembapan sekata sunblock
sunscreen raya berseri sachet collagen pencerahan sarapan serbuk cecair original tipu trending menipu mall authorised
kesihatan hati-hati beg kuning supplement sekarang""".split()


def setup(name, clip):
    v = W6(name, talk=[A, B])
    _run = v.run
    v.run = lambda a, b, c=clip, **k: _run(c, a, b, **{"min_gap": .3, "keep": .1, **k})
    T = Tour(v.X)
    K = Kin(v, [A, B])
    K.big.update(BIG)
    K.pairs += [("beg", "kuning"), ("white", "tomato"), ("vitamin", "c"), ("vitamin", "c,"), ("vitamin", "c."), ("mixed", "berry")]
    s = lambda w, n, c=clip: v.o(src(c, w, n), c)
    se = lambda w, n, c=clip: v.o(src(c, w, n, end=True), c)
    return v, T, K, s, se


def finish(v, T, K, cta, punches, clip, bg_ms):
    X, E = v.X, v.E
    v_end = E.t
    shop_end = r3(v_end + 2.0)
    E.hold(shop_end - v_end)
    E.hold(2.8)
    total = r3(E.t)
    E.shot(v_end, r3(total - v_end), F(clip), bg_ms, style="filter:blur(7px) brightness(.72); transform:scale(1.08);")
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




def w1():
    """KEBAIKAN: berita baik -> new White Tomato with delima + vitamin C -> taste -> what's inside -> skin (his words) -> 1 sachet."""
    v, T, K, s, se = setup("w1", A)
    v.run(11.85, 17.62)          # HOOK: Berita baik kepada peminat-peminat OxyEnergy. Sekarang OxyEnergy dah ada produk baru. Baru tak barulah.
    v.run(20.0, 26.0)            # OxyEnergy sekarang ini dah ada produk White Tomato sendiri. Yang ini campuran dengan delima dan juga Vitamin C.
    v.run(26.33, 31.24)          # So dekat sini dia ada rasa White Tomato, campur Vitamin C, campur dengan Mixed Berry Blend.
    v.run(31.58, 33.0)           # So kita cuba rasa sekejap. Bismillah.
    v.run(35.9, 39.6)            # Mmm, sedapnya! Dan ramai yang cakap kalau minum sejuk lagi sedap.
    v.run(43.8, 48.16)           # So dalam ni ada White Tomato, ada Vitamin C, ada Mixed Berry,
    v.run(49.2, 51.03)           # ada Mixed Berry Blend, ada
    v.run(51.5, 53.47)           # pomegranate, pomegranate iaitu delima,
    v.run(56.78, 59.85)          # dan juga dia ada Niacinamide yang mana semua bahan-bahan
    v.run(61.55, 62.76)          # ni membantu untuk
    v.run(64.22, 65.1)           # kelembapan kulit,
    v.run(72.58, 80.36)          # membantu untuk masalah kulit yang tak sekata ... sunscreen kita pakai kat luar, yang ni adalah daripada dalam.
    v.run(139.3, 142.75)         # So kalau korang nak amalkan, korang amalkan satu sachet satu.
    v.run(148.33, 152.12)        # Pastikan korang amalkan White Tomato satu hari sekali selepas sarapan.
    v.run(156.2, 159.08)         # Jangan lupa dapatkan OxyEnergy White Tomato korang sekarang!

    K.tag("BERITA BAIK!", 0.0, se("baru.", 16.71))
    K.tag("WHITE TOMATO + DELIMA", s("OxyEnergy", 20.0), se("Blend.", 31.06))
    K.paper(s("produk", 20.75) - .15, se("sendiri.", 21.77) + .05, F(FRONT2), ms=0.2)
    K.label("WHITE TOMATO", s("White", 21.03), se("sendiri.", 21.77) + .05, 560, 1560, 560, 1150)
    K.blue(s("campuran", 23.18) - .15, se("C.", 25.59) + .1, IMG + "web_150903.jpg", img=True, fit="contain",
           card=dict(x=90, y=560, w=900, h=1040))
    K.label("DELIMA", s("delima", 24.07), se("C.", 25.59) + .1, 640, 1640, 700, 900)
    K.blue(s("campur", 28.93) - .1, se("Blend.", 31.06) + .1, IMG + "shop_145121.jpg", img=True, fit="contain",
           card=dict(x=90, y=640, w=900, h=900))
    K.label("BERRY BLEND", s("Mixed", 30.29), se("Blend.", 31.06) + .1, 90, 1620, 300, 1360)
    K.broll(s("So", 31.61), se("Bismillah.", 32.79) + .05, F(SACH), ms=3.3)
    K.tag("RASA DIA?", s("Mmm,", 35.96), se("sedap.", 39.11))
    K.heart(s("sedapnya!", 36.66), s("sedapnya!", 36.66) + 1.0, x=780, y=1250)
    K.tag("KANDUNGAN", s("So", 43.83), se("Niacinamide", 58.45))
    K.paper(s("White", 44.97) - .15, se("Tomato,", 45.48) + .3, IMG + "web_150853.jpg", img=True, fit="contain",
            card=dict(x=90, y=520, w=900, h=1180))
    K.label("PHYTOENE", s("Tomato,", 45.48), se("Tomato,", 45.48) + .3, 600, 1720, 520, 935)
    K.paper(s("pomegranate", 51.6) - .1, se("delima,", 53.22) + .05, IMG + "web_150903.jpg", img=True, fit="contain",
            card=dict(x=90, y=560, w=900, h=1040))
    K.label("DELIMA", s("pomegranate", 51.6), se("delima,", 53.22) + .05, 640, 1640, 700, 900)
    K.blue(s("dan", 57.08) - .1, se("bahan-bahan", 59.16) + .05, IMG + "shop_145150.jpg", img=True, fit="contain",
           card=dict(x=90, y=640, w=900, h=900))
    K.label("NIACINAMIDE 15mg", s("Niacinamide", 58.45), se("bahan-bahan", 59.16) + .05, 90, 1600, 330, 1500)
    K.tag("DARI DALAM", s("membantu", 72.61), se("dalam.", 79.74))
    K.paper(s("sunblock", 75.77) - .2, se("dalam.", 76.82) + .05, IMG + "web_150934.jpg", img=True, fit="contain",
            card=dict(x=60, y=760, w=960, h=480))
    K.heart(s("daripada", 79.48), se("dalam.", 79.74) + .2)
    K.tag("1 SACHET SEHARI", s("So", 139.32), se("sarapan.", 151.57))
    K.broll(s("satu", 141.4) - .1, se("satu.", 142.43) + .05, F(SACH), ms=0.3)
    K.paper(s("selepas", 151.28) - .3, se("sarapan.", 151.57) + .05, F(FRONT), ms=1.0)
    finish(v, T, K, s("Jangan", 156.23), [s("OxyEnergy.", 13.92), s("delima", 24.07), s("sedapnya!", 36.66), s("Niacinamide", 58.45),
                                          s("sunblock", 75.77), s("sachet", 142.02), s("sekarang!", 158.32)], A, 157.0)


def w2():
    """NAK RAYA: raya tinggal 2 bulan setengah -> new White Tomato -> taste -> what it helps (his words) -> amalkan sebelum raya ->
    package with collagen -> 1 sachet after breakfast -> amalkan sekarang."""
    v, T, K, s, se = setup("w2", A)
    v.run(110.08, 113.62)        # HOOK: Raya tinggal lagi dua bulan setengah aje lagi. Korang mesti nak kulit yang berseri kan?
    v.run(20.0, 26.0)            # OxyEnergy sekarang ini dah ada produk White Tomato sendiri. Yang ini campuran dengan delima dan juga Vitamin C.
    v.run(31.58, 33.0)           # So kita cuba rasa sekejap. Bismillah.
    v.run(35.9, 39.6)            # Mmm, sedapnya! Dan ramai yang cakap kalau minum sejuk lagi sedap.
    v.run(130.1, 138.98)         # Semua yang ada di depan korang ni membantu untuk pencerahan kulit ... kelembapan kulit daripada dalam.
    v.run(80.68, 86.72)          # So kalau korang nak amalkan, amalkan sebelum raya, insyaAllah selepas 2 bulan ... perubahan yang lebih baik.
    v.run(90.65, 91.88)          # So kalau korang nak raya tahun ni,
    v.run(92.87, 100.32)         # raya tahun ni mesti nak nampak lebih berseri kan? So korang amalkan OxyEnergy ni satu hari satu sachet selama sebulan,
    v.run(105.66, 106.86)        # Raya tinggal lagi dua bulan ya.
    v.run(116.64, 118.8)         # Dapatkan package dengan Collagen.
    v.run(148.33, 152.12)        # Pastikan korang amalkan White Tomato satu hari sekali selepas sarapan.
    v.run(113.74, 116.33)        # Jangan lupa amalkan OxyEnergy White Tomato ni sekarang.

    K.tag("NAK RAYA!", 0.0, se("kan?", 113.35))
    K.tag("OXYENERGY WHITE TOMATO", s("OxyEnergy", 20.0), se("C.", 25.59))
    K.paper(s("produk", 20.75) - .15, se("C.", 25.59) + .1, F(FRONT2), ms=0.2)
    K.label("+ DELIMA", s("delima", 24.07), se("C.", 25.59) + .1, 600, 1560, 560, 1200)
    K.broll(s("So", 31.61), se("Bismillah.", 32.79) + .05, F(SACH), ms=3.3)
    K.heart(s("sedapnya!", 36.66), s("sedapnya!", 36.66) + 1.0, x=780, y=1250)
    K.tag("SEMUA DALAM PACKAGE", s("Semua", 130.12), se("dalam.", 138.51))
    K.blue(s("pencerahan", 131.89) - .2, se("dalam,", 133.47) + .05, IMG + "shop_145137.jpg", img=True, fit="contain",
           card=dict(x=90, y=640, w=900, h=900))
    K.broll(s("kelembapan", 137.29) - .3, se("dalam.", 138.51) + .05, F(COLL), ms=5.2)
    K.tag("CANTIK SEBELUM RAYA", s("So", 80.75), se("ya.", 106.62))
    K.paper(s("sebelum", 82.5) - .2, se("baik.", 86.59) + .05, IMG + "shop_145202.jpg", img=True, fit="contain",
            card=dict(x=90, y=640, w=900, h=900))
    K.label("AMALKAN SEBELUM RAYA", s("selepas", 84.0), se("baik.", 86.59) + .05, 90, 1600, 300, 1250)
    K.heart(s("berseri", 94.82), s("berseri", 94.82) + 1.0, x=780, y=1250)
    K.blue(s("satu", 97.41) - .2, se("sebulan,", 99.9) + .05, F(SACH), ms=0.3)
    K.label("1 SACHET SEHARI", s("sachet", 98.39), se("sebulan,", 99.9) + .05, 560, 1560, 540, 1150)
    K.tag("PACKAGE + COLLAGEN", s("Dapatkan", 116.97), se("Collagen.", 118.35) + .3)
    K.paper(s("Dapatkan", 116.97) - .1, se("Collagen.", 118.35) + .05, IMG + "collagen.jpg", img=True)
    K.label("COLLAGEN", s("Collagen.", 118.35) - .2, se("Collagen.", 118.35) + .05, 600, 1560, 560, 1060)
    K.tag("LEPAS SARAPAN", s("Pastikan", 148.53), se("sarapan.", 151.57))
    K.broll(s("satu", 150.34) - .1, se("sarapan.", 151.57) + .05, F(FRONT), ms=0.5)
    finish(v, T, K, s("Jangan", 113.78), [s("setengah", 111.03), s("berseri", 113.01), s("delima", 24.07), s("sedapnya!", 36.66),
                                          s("pencerahan", 131.89), s("raya,", 82.86), s("Collagen.", 118.35), s("sekarang.", 115.87)], A, 157.0)


def w3():
    """SERBUK = FAKE: 'kenapa serbuk?' -> the original is liquid (pours a sachet) -> not liquid = kena tipu -> trending, sellers cheat
    -> original for what goes in your body -> look for MALL on TikTok -> beg kuning."""
    v, T, K, s, se = setup("w3", B)
    v.run(16.4, 20.85)           # HOOK: Khalid, saya dah beli dah OxyEnergy White Tomato. Tapi kenapa dalam bentuk serbuk, eh?
    v.run(21.2, 26.3)            # So sekarang ni saya nak tunjukkan korang White Tomato yang original, dia bukan dalam bentuk serbuk, okey?
    v.run(34.6, 44.28, min_gap=3.5)    # Korang tengok betul-betul. (pours on the spoon) White Tomato yang original ... cecair yang OxyEnergy punya.
    v.run(46.65, 52.38)          # So kalau korang beli yang bukan cecair yang macam ni, bermakna korang dah kena tipu.
    v.run(53.2, 57.95)           # So hati-hati, sebab sekarang ni White Tomato ni dia tengah trending. So bila tengah trending,
    v.run(59.65, 62.17)          # ramai seller-seller yang akan cuba menipu korang.
    v.run(62.54, 63.32)          # So pastikan
    v.run(67.0, 72.2)            # duit yang korang spend untuk kesihatan, terutamanya benda-benda yang masuk badan macam ni, pastikan ... original.
    v.run(74.15, 84.2)           # kalau korang nak tahu dia original ataupun tak, dekat TikTok ... ada tulis Mall ... yang itu sahaja yang original.
    v.run(85.73, 90.13)          # Ataupun korang tengok dekat beg kuning yang saya letak ni, yang ini memang original daripada OxyEnergy.
    v.run(97.7, 104.31)          # badan korang tak mudarat disebabkan pengambilan-pengambilan supplement yang tak original. So hati-hati guys.
    v.run(105.4, 108.42)         # Kalau korang nak dapatkan OxyEnergy ni, korang check dekat beg kuning.

    K.tag("SERBUK? ITU FAKE!", 0.0, se("okey?", 26.16))
    K.label("SERBUK &#10007;", s("serbuk,", 20.43), se("eh?", 20.67) + .1, 560, 1560, 560, 1250)
    K.blue(s("original,", 24.11) - .1, se("okey?", 26.16) + .05, F(FRONT), ms=1.0)
    K.label("BUKAN SERBUK", s("bukan", 24.83), se("okey?", 26.16) + .05, 520, 1600, 540, 1250)
    K.tag("ORIGINAL = CECAIR", s("tengok", 34.7), se("tipu.", 52.25))
    K.label("CECAIR &#10003;", s("cecair", 41.76) - .1, se("punya.", 43.94), 560, 1560, 600, 1150)
    K.paper(s("yang", 48.7) - .1, se("ni,", 50.27) + .05, IMG + "shop_145150.jpg", img=True, fit="contain",
            card=dict(x=90, y=640, w=900, h=900))
    K.label("CECAIR &#10003;", s("cecair", 49.47), se("ni,", 50.27) + .05, 90, 1600, 300, 1000)
    K.tag("HATI-HATI!", s("So", 53.25), se("korang.", 61.96))
    K.tag("PASTIKAN ORIGINAL", s("So", 62.57), se("original.", 71.59))
    K.broll(s("benda-benda", 68.98) - .1, se("original.", 71.59) + .05, F(SACH), ms=3.3)
    K.tag("CARI TULISAN MALL", s("kalau", 74.2), se("original.", 83.6))
    K.blue(s("dekat", 76.12) - .2, se("original.", 83.6) + .05, IMG + "mall_title.jpg", img=True, fit="contain",
           card=dict(x=40, y=760, w=1000, h=231), push=1.0)
    K.ring(s("Mall.", 78.28) - .1, se("original.", 83.6) + .05, 38, 766, 126, 72)
    K.label("MALL &#10003;", s("Mall.", 78.28), se("original.", 83.6) + .05, 90, 1060, 100, 842)
    K.tag("BEG KUNING", s("Ataupun", 85.89), se("OxyEnergy.", 89.53))
    K.paper(s("yang", 87.98) - .1, se("OxyEnergy.", 89.53) + .05, F(FRONT2), ms=0.2)
    K.label("ORIGINAL", s("original", 88.79), se("OxyEnergy.", 89.53) + .05, 600, 1560, 560, 1150)
    K.tag("JANGAN KENA TIPU", s("badan", 97.73), se("guys.", 104.14))
    finish(v, T, K, s("Kalau", 105.44), [s("serbuk,", 20.43), s("original,", 24.11), s("cecair", 41.76), s("tipu.", 52.25),
                                          s("menipu", 61.2), s("Mall.", 78.28), s("Mall,", 79.59), s("supplement", 101.77)], B, 108.0)


if __name__ == "__main__":
    for n in sys.argv[1:] or ["w1", "w2", "w3"]:
        globals()[n]()
