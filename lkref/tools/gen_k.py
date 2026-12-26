"""Lipo-Kids testimonial in the KINETIC format (tools/kin.py) -- user 2026-12-26: "Cuba buat video lipokids macam video
lagi 1 ni" (reference: tech reviewer talking head with kinetic top-left captions, paper / blueprint canvases + cards,
pixel dissolves, red tags).
Voice: main = lv_0_20241206142116 (his 4-min Lipo-Kids story: daughter born with weak lungs -> NICU -> 5x in the ward ->
tried Lipo-Kids). B-roll: his own clips of her (ward, nebulizer, playground, pool, sleeping), lv26 (baby -> now),
product clips (c261215_*), images (sachet ingredients, picky eater).
  python3 tools/mkwords.py && python3 tools/gen_k.py k1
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
SHOP = (IMG + "kotak.jpg", "Lipo<i>-Kids</i>", "Rosswell &middot; 30 sachet<br>rasa oren &amp; mixberries", "&#10003; ada di beg kuning")
BIG = """gagal paru-paru 70% nicu ett ditidurkan risau jangkitan wad ubat gas aktif ceria bermain halang batuk tidur rehat
frontliner covid cuti tambahan lipo kids cuba menjanjikan bagus selsema demam hari-hari makan berkurangan tiruan sedap manis
250 24 multivitamin turmeric broccoli elderberry stevia memilih berkesan alhamdulillah ikhtiar""".split()


def k1():
    v = W6("k1", talk=[M])
    _run = v.run
    v.run = lambda a, b, **k: _run(M, a, b, **{"min_gap": .3, "keep": .1, **k})
    T = Tour(v.X)
    K = Kin(v, [M])
    K.big.update(BIG)
    X, E = v.X, v.E
    o = lambda t: v.o(t, M)
    s = lambda w, n: v.o(src(M, w, n), M)
    se = lambda w, n: v.o(src(M, w, n, end=True), M)

    # ---------------------------------------------------------------- voice edit (source seconds of main)
    v.run(0.02, 3.66)          # HOOK: Kami sedikit gagal sebagai ibu dan ayah, apa yang berlaku pada anak saya?
    v.run(3.72, 16.62)         # lahir paru-paru tak kuat, SpO2 70% ... NICU ... ETT ditidurkan
    v.run(25.46, 27.42)        # So kita sangat risau.
    v.run(27.42, 41.95)        # mudah dapat jangkitan paru-paru, 2 tahun pertama 5 kali masuk wad untuk jangkitan
    v.run(42.45, 43.3)         # paru-paru
    v.run(47.62, 55.6)          # budak yang baru 2-3 tahun macam-macam ubat ... sedut gas banyak kali
    v.run(55.8, 75.3)          # aktif, periang ... halang bermain ... batuk ... tak cukup rehat
    v.run(75.29, 84.4)         # susah untuk kami sebagai frontliner / medical healthcare untuk bekerja dan menjaga anak
    v.run(105.88, 118.55)      # wife fikir: makanan tambahan ... jumpa Lipo Kids. So kami cuba.
    v.run(118.52, 121.06)      # Lipo Kids ini dia tak menjanjikan apa-apa kepada kami.
    v.run(131.5, 149.84)        # perasan: start batuk/selsema/demam -> bagi hari-hari -> kuat makan, kurang sikit jatuh sakit, bukan tak jatuh sakit
    v.run(150.24, 155.95)       # tetap akan jatuh sakit juga. Tapi kekerapan semakin berkurangan.
    v.run(161.28, 174.58)      # tak ada gula tiruan; rasa sedap masam manis, anak suka
    v.run(174.62, 184.0)       # 250 mg vitamin C, 24 multimineral & multivitamin  (burned text in the talk shot -> card)
    v.run(198.78, 200.17)      # So dalam ni juga
    v.run(200.6, 211.62)      # dia ada turmeric ... olive oil. Pemanisnya honey dan stevia.
    v.run(214.66, 227.98)      # Mungkin korang ... ikhtiar Lipo Kids. Alhamdulillah ... berkesan.
    v.run(238.58, 242.55)      # So, boleh cuba, boleh dapatkan dekat beg kuning di bawah.

    # ---------------------------------------------------------------- scenes
    K.tag("CERITA KAMI", 0.0, s("Anak", 3.72) - .05)
    K.paper(s("SpO2-nya", 6.73), se("ditidurkan", 15.84) + .05, F("lv26"), ms=16.0)          # baby
    K.label("NICU", s("NICU", 12.44), se("ditidurkan", 15.84) + .05, 560, 1500, 470, 1320)
    K.paper(s("So", 25.46), se("risau.", 26.6) + .05)          # talking head in card
    K.tag("5 KALI MASUK WAD", s("dalam", 35.42), se("paru-paru", 42.49))
    K.paper(s("masa", 35.95), se("paru-paru", 42.49) + .05, F("c260806_112825"), ms=2.0)        # ward, nebulizer
    K.broll(s("macam-macam", 50.27), se("kali", 54.96) + .05, F("c260806_112825"), ms=6.0)      # sedut gas
    K.broll(s("Dia", 55.82), se("ceria.", 58.73) + .05, F("c260704_234304"), ms=0.5)            # climbing the door
    K.broll(s("Budak-budak", 59.33), se("bermain", 61.22) + .05, F("c260516_164332"), ms=8.0)    # pool
    K.paper(s("Bila", 71.11), se("sebagainya.", 74.44) + .05, F("c260804_065441"), ms=6.0)      # sleeping, coughing
    K.paper(s("frontliner", 77.89) - .2, se("anak", 84.19) + .05, F("c260807_085422"), ms=3.0)  # dad at her ward bed
    t_lk = s("Lipo", 116.27)
    K.blue(t_lk - .25, se("cuba.", 117.92) + .05, F("c261215_212225"), ms=0.3)                  # the box
    K.label("LIPO-KIDS", t_lk + .2, se("cuba.", 117.92) + .05, 560, 1470, 520, 1240)
    K.tag("PENGALAMAN KAMI", s("Yang", 131.52), se("demam.", 138.86))
    K.paper(s("Kami", 139.55), s("So", 141.65), F("c250312_163524"), ms=1.0)                    # eating the sachet
    K.paper(s("So", 141.65), se("makan.", 145.84) + .05, F("c250907_143511"), ms=0.5, pix=False, pop=False)
    K.tag("BERKURANGAN", s("kekerapan", 152.12), se("berkurangan.", 154.88))
    K.blue(s("tak", 164.24) - .2, se("pertama.", 167.52) + .05, F("c261215_212203"), ms=0.2)     # sachet in hand
    K.label("TIADA GULA TIRUAN", s("gula", 164.83) + .1, se("pertama.", 167.52) + .05, 380, 1500, 560, 1300)
    K.broll(s("Dia", 170.64), se("suka.", 174.19) + .05, F("c250312_163524"), ms=7.0)            # she likes it
    K.paper(s("So", 174.64), se("lain.", 183.59) + .05, F("c261215_212236"), ms=0.5)             # label (hides burned text)
    K.label("250 mg VITAMIN C", s("250", 176.36), se("lain.", 183.59) + .05, 300, 1520, 320, 960)
    K.blue(s("So", 198.8), se("stevia.", 210.94) + .05, IMG + "sachet5.jpg", img=True, fit="contain",
           card=dict(x=60, y=700, w=960, h=750))
    K.label("TURMERIC", s("turmeric,", 201.54), se("stevia.", 210.94) + .05, 90, 1520, 241, 1057)
    K.label("HONEY + STEVIA", s("Pemanisnya", 208.95), se("stevia.", 210.94) + .05, 400, 1520, 241, 1310)
    K.paper(s("anak", 218.09), se("sakit", 221.24) + .05, IMG + "picky.jpg", img=True)           # picky eater
    K.paper(s("Alhamdulillah", 225.32) - .3, se("berkesan.", 227.3) + .05, F("lv26"), ms=55.0)    # her now, laughing
    K.heart(s("berkesan.", 227.3), se("berkesan.", 227.3) + .5)

    # ---------------------------------------------------------------- end: shop card + follow
    cta = s("boleh", 239.06)
    v_end = E.t
    shop_end = r3(v_end + 2.0)
    E.hold(shop_end - v_end)
    E.hold(2.8)
    total = r3(E.t)
    E.shot(v_end, r3(total - v_end), F(M), 236.0, style="filter:blur(7px) brightness(.72); transform:scale(1.08);")
    X.shop(*SHOP, cta, shop_end)
    T.follow(shop_end, total, IMG + "avatar_khalid.jpg")
    K.captions()
    K.camera(punches=[s("gagal", 0.84), s("70%", 8.37), s("risau.", 26.6), s("5", 39.22), s("halang", 63.53),
                      s("menjanjikan", 119.58), s("berkurangan.", 154.88), s("sedap.", 170.21)])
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


if __name__ == "__main__":
    for n in sys.argv[1:] or ["k1"]:
        globals()[n]()
