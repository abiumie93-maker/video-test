"""Hetch V10 wet & dry vacuum -- 'kereta aku masuk air' (user 2026-12-28): rainy season, car parked in the open 2 weeks
(after his foot operation), carpet soaked + mouldy + smelly; sad, but the Hetch vacuum (wet, dry, blower) sucks the water
out. Focus: suction power on the water in the car. TOUR format (tools/tour.py), NOMUSIC (beg kuning).
Voice: vc = 145605 (story at the car), va = 145808 (fits the wet head, then vacuums: clear nozzle full of dark water),
vb = 150857 (tank of rain water, 'sedutan kuat gila', wet/dry/blower), vd = 145900 (opens the tank after one pass,
RM280 to have it cleaned last year vs half the price, beg kuning, 'doakan saya').
  python3 tools/mkwords.py && python3 tools/gen_v.py
  bash tools/fin.sh v1 HETCH_Vacuum_Kereta_Masuk_Air
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gen6 import W6, src, FOOT, ROOT, r3, write_project
from tour import Tour

A, B, C, D = "va", "vb", "vc", "vd"
IMG = "assets/img/"
TANK = FOOT + "c261228_144650.mp4"
SHOP = (IMG + "product.jpg", "Hetch <i>V10</i>", "wet, dry &amp; blower<br>vacuum cleaner", "&#10003; beg kuning")


def v1():
    v = W6("v1", talk=[A, B, C, D]); X, E = v.X, v.E
    T = Tour(X)
    run = lambda c, a, b, **k: v.run(c, a, b, **{"min_gap": .3, "keep": .1, **k})

    def raw(c, a, b, gain):           # vacuum running, no speech: keep as is (natural sound, lower)
        sg = E.say(f"{c}_{len(v.segs)}", a, b, clip=c)
        sg["gain"] = gain
        E.synced(sg)
        v.segs.append(sg)

    s = lambda w, n, c: v.o(src(c, w, n), c)
    se = lambda w, n, c: v.o(src(c, w, n, end=True), c)

    run(C, 0.80, 3.62)       # HOOK: Aduh, kereta saya bau busuk guys, jadi balik.
    run(C, 7.25, 14.40)      # So saya letak kereta dekat bawah tempat yang sentiasa hujan ... bau busuk sangat.
    run(C, 14.95, 24.70)     # Sebab dah lama. Lepas tu bila buka bawah ni, sini dah basah, tengok ni. Dah naik kulat. Bila tekan, basah tangan saya.
    run(C, 29.95, 38.30)     # Sedih, tapi kita kena cuci juga ... Nasib baiklah saya ada Hetch vacuum ni ... dry dengan clean.
    run(C, 39.42, 40.98)     # Dry dengan wet. So kita terus pakai.
    run(A, 0.12, 3.55)       # Kalau korang nak pakai untuk yang wet, pakai yang macam ni.
    raw(A, 68.30, 74.00, .5)  # SUCTION: dark water up the clear nozzle
    raw(A, 75.40, 79.30, .5)
    run(B, 57.45, 60.88)     # So sedutan dia memang kuat gila.
    run(D, 5.20, 17.85)      # Walaupun saya baru sedut sekali sahaja, awak boleh nampak air dia ... sedut air dalam ni.
    run(B, 25.35, 31.62)     # Nampak tak? Ini adalah air daripada air hujan,
    run(D, 23.10, 30.02)     # Tahun lepas saya dah kena dah. So saya upah orang untuk tolong cuci kan. So upah dia RM280
    run(D, 36.48, 39.45)     # agak mahal. Dan yang ni harganya separuh daripada tu.
    run(B, 68.95, 74.65)     # So korang boleh pakai wet, wet vacuum, dry vacuum dengan blower.
    run(B, 75.10, 80.08)     # So kalau blower, korang cucuk di bahagian depan. So bahagian depan ni dia akan jadi blower untuk angin.
    run(D, 39.46, 45.60)     # So kalau korang nak dapatkan, saya letak kat beg kuning. Korang boleh check dekat beg kuning. Doakan saya.

    # ---- hook: him cut out in front of the tank of brown rain water, title on frame 0
    hook_end = se("balik.", 3.0, C)
    hb = X.behind(IMG + "tank.jpg", 0, hook_end + .1, kind="img", height=1150, push=1.1, fade=0)
    T.wipe(hb, hook_end - .35, rev=True)
    T.title(("musim hujan ni...", 0.0), [("Kereta Aku", 0.0, 128), ("Masuk Air", s("busuk", 2.5, C), 140, "y")], hook_end,
            cut_sfx=False, top=170)

    # ---- story: parked in the open, 2 weeks (foot operation), smell, wet carpet, mould
    T.flash(r3(hook_end + .05))
    T.title(("parking tempat terbuka", s("letak", 7.5, C)), [("2 Minggu", s("tempat", 9.0, C), 132), ("Tak Gerak", s("sentiasa", 9.5, C), 132, "y")],
            se("kan.", 10.9, C), tail=("sebab operation kaki", s("sekarang", 10.2, C)))
    T.title(("bila buka pintu...", s("bila", 11.7, C)), [("Bau Busuk!", s("busuk", 13.8, C), 140, "y")], se("sangat.", 14.1, C))
    T.arrow(820, 640, 560, 1150, "basah", s("basah", 18.3, C), se("ni.", 19.0, C) + .2)
    T.title(("karpet dah", s("Dah", 19.7, C)), [("Naik Kulat", s("kulat.", 20.1, C), 140, "y")], se("saya.", 24.3, C))
    T.title(("sedih...", s("Sedih,", 30.1, C)), [("Tapi Kena Cuci", s("cuci", 31.1, C), 118, "y")], se("sangat.", 32.5, C))

    # ---- the vacuum
    T.flash(s("Nasib", 33.2, C))
    pc = E.shot(s("Nasib", 33.2, C), se("clean.", 38.0, C) - s("Nasib", 33.2, C), IMG + "shop_a_full.jpg", 0, kind="img", layer=1)
    X.A(f'tl.fromTo("#{pc}", {{opacity:0, scale:1.05}}, {{opacity:1, scale:1, duration:.12}}, {r3(s("Nasib", 33.2, C))});')
    X.A(f'tl.to("#{pc}", {{scale:1.1, duration:{r3(se("clean.", 38.0, C) - s("Nasib", 33.2, C))}, ease:"none"}}, {r3(s("Nasib", 33.2, C) + .12)});')
    E.fx("shutter", s("Nasib", 33.2, C), .35)
    X.quiet.append((s("Nasib", 33.2, C), se("clean.", 38.0, C)))
    T.title(("nasib baik ada", s("Nasib", 33.2, C)), [("Hetch Vacuum", s("Hetch", 35.0, C), 120, "y")], se("clean.", 38.0, C), top=150)
    T.title(None, [("Wet", s("Dry", 39.5, C), 120), ("&amp; Dry", s("wet.", 39.9, C), 120, "y")], se("pakai.", 40.7, C))
    T.title(("nak sedut air?", s("Kalau", 0.2, A)), [("Pakai Kepala Wet", s("macam", 3.0, A), 104, "y")], se("ni.", 3.3, A))

    # ---- SUCTION (the focus): clear nozzle full of dark water
    t_s = v.o(68.3, A)
    t_e = v.o(79.3, A)
    T.flash(t_s)
    T.title(("tengok air ni...", t_s + .2), [("Kuasa Sedutan", t_s + .6, 124), ("16000Pa", t_s + 1.4, 150, "y")], t_s + 4.6, top=170)
    T.arrow(900, 700, 640, 1180, "air kotor", v.o(70.6, A), v.o(73.9, A))
    T.arrow(900, 700, 640, 1180, "disedut!", v.o(76.2, A), t_e)
    X.punch(t_s + 1.4, 1.18)
    X.punch(v.o(75.5, A), 1.15)
    T.cut(FOOT + "va.mp4", v.o(57.45, B), se("gila.", 60.5, B) + .1, ms=80.6, push=1.15)   # his own shot is white sky here
    T.title(("sedutan dia", s("sedutan", 58.0, B)), [("Kuat Gila!", s("kuat", 59.8, B), 150, "y")], se("gila.", 60.5, B))

    # ---- result: one pass already, rain water in the tank
    T.flash(s("Walaupun", 5.3, D))
    T.title(("baru sedut", s("baru", 6.9, D)), [("Sekali Je!", s("sekali", 7.6, D), 140, "y")], se("dia.", 12.0, D))
    T.cut(TANK, s("So", 13.4, D) - .1, se("ni.", 17.5, D) + .05, ms=0.0, push=1.12)
    T.title(None, [("Berkesan", s("berkesan", 15.0, D), 130, "y")], se("ni.", 17.5, D) + .05)
    T.title(("ini semua", s("Ini", 28.6, B)), [("Air Hujan", s("hujan,", 30.5, B), 150, "y")], se("hujan,", 31.2, B) + .2)

    # ---- price: paid RM280 last year, this one half of that
    T.flash(s("tahun", 23.2, D))
    T.title(("tahun lepas upah orang cuci", s("upah", 24.6, D)), [("RM280", s("RM280", 28.3, D), 170, "y")], se("mahal.", 37.0, D),
            tail=("bawah kereta je", s("RM280", 28.3, D) + .5))
    T.title(("yang ni harga dia", s("Dan", 37.3, D)), [("Separuh!", s("separuh", 38.5, D), 160, "y")], se("tu.", 39.2, D))

    # ---- wet / dry / blower
    T.flash(s("So", 69.0, B))
    T.title(("3 dalam 1", s("So", 69.0, B)), [("Wet", s("wet", 69.6, B), 120), ("Dry", s("dry", 72.5, B), 120),
                                              ("Blower", s("blower.", 73.9, B), 130, "y")], se("blower.", 74.4, B) + .05)
    pb = E.shot(s("So", 75.2, B), se("angin.", 79.8, B) - s("So", 75.2, B), IMG + "shop_b_full.jpg", 0, kind="img", layer=1)
    X.A(f'tl.fromTo("#{pb}", {{opacity:0, scale:1.05}}, {{opacity:1, scale:1, duration:.12}}, {r3(s("So", 75.2, B))});')
    X.A(f'tl.to("#{pb}", {{scale:1.08, duration:{r3(se("angin.", 79.8, B) - s("So", 75.2, B))}, ease:"none"}}, {r3(s("So", 75.2, B) + .12)});')
    E.fx("shutter", s("So", 75.2, B), .35)

    # ---- CTA (beg kuning) + follow
    cta = s("dapatkan,", 40.5, D)
    v_end = E.t
    shop_end = r3(v_end + 1.6)
    E.hold(shop_end - v_end)
    E.hold(2.8)
    total = r3(E.t)
    E.shot(v_end, r3(total - v_end), TANK, 0.3, style="filter:blur(7px) brightness(.72); transform:scale(1.08);")
    X.shop(*SHOP, cta, shop_end)
    T.follow(shop_end, total, IMG + "avatar_khalid.jpg")
    T.captions(fix={"Hetch": "Hetch"})
    X.camera()
    X.fade_out(total)
    E.music = [(0, .08), (total, .08)]
    proj = os.path.join(ROOT, "v1")
    write_project(E, proj, total, card_lift=False, bg="#000")
    p = json.load(open(os.path.join(proj, "edit-plan.json")))
    p["music_file"] = "assets/music/be-chillin.mp3"      # unused: NOMUSIC (beg kuning)
    json.dump(p, open(os.path.join(proj, "edit-plan.json"), "w"), indent=1)
    if not os.path.lexists(os.path.join(proj, "assets")):
        os.symlink("../assets", os.path.join(proj, "assets"))
    X.make_cutouts()
    kept = sum(x["dur"] for x in v.segs)
    print("v1 voice ends", r3(v_end), "total", total, "kept src", r3(kept))


if __name__ == "__main__":
    v1()
