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
    finish(v, T, "v1", s("dapatkan,", 40.5, D))


def finish(v, T, name, cta, bg=TANK, bg_ms=0.3):
    X, E = v.X, v.E
    v_end = E.t
    shop_end = r3(v_end + 1.6)
    E.hold(shop_end - v_end)
    E.hold(2.8)
    total = r3(E.t)
    E.shot(v_end, r3(total - v_end), bg, bg_ms, style="filter:blur(7px) brightness(.72); transform:scale(1.08);")
    X.shop(*SHOP, cta, shop_end)
    T.follow(shop_end, total, IMG + "avatar_khalid.jpg")
    T.captions(fix={"Hetch": "Hetch"})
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
    kept = sum(x["dur"] for x in v.segs)
    print(name, "voice ends", r3(v_end), "total", total, "kept src", r3(kept))


def helpers(v):
    E = v.E
    run = lambda c, a, b, **k: v.run(c, a, b, **{"min_gap": .3, "keep": .1, **k})

    def raw(c, a, b, gain):           # no speech (vacuum / rain): keep as is
        sg = E.say(f"{c}_{len(v.segs)}", a, b, clip=c)
        sg["gain"] = gain
        E.synced(sg)
        v.segs.append(sg)
        return sg
    s = lambda w, n, c: v.o(src(c, w, n), c)
    se = lambda w, n, c: v.o(src(c, w, n, end=True), c)
    return run, raw, s, se


def icut(v, img, t0, t1, push=1.08):
    """full-screen still (T.cut is video only), slow push + shutter."""
    X, E = v.X, v.E
    t0, t1 = r3(t0), r3(t1)
    sid = E.shot(t0, r3(t1 - t0), img, 0, kind="img", layer=1)
    X.A(f'tl.fromTo("#{sid}", {{opacity:0, scale:1.04}}, {{opacity:1, scale:1, duration:.12}}, {t0});')
    X.A(f'tl.to("#{sid}", {{scale:{push}, duration:{r3(t1 - t0 - .12)}, ease:"none"}}, {r3(t0 + .12)});')
    E.fx("shutter", t0, .35)
    X.quiet.append((t0, t1))
    return sid


def wa(v, T, t0, t1, label_t=None):
    """WhatsApp chat (location blurred) full screen, tap per bubble, arrow on 'air masuk ... hujan terlalu lebat'."""
    X, E = v.X, v.E
    icut(v, IMG + "wa_full.jpg", t0, t1, push=1.06)
    for k, y in enumerate([700, 960, 1260, 1420, 1610]):
        E.fx("tap", t0 + .25 + k * .32, .5)
    if label_t is not None:          # yellow box round 'Air masuk dalam karpet lantai kereta.. Hujan terlalu lebat..'
        i = f"wab{int(label_t * 100)}"
        X.HTML.append(f'      <div id="{i}" style="position:absolute;left:176px;top:640px;width:884px;height:240px;border:9px solid #FFC928;'
            f'border-radius:34px;box-shadow:0 0 24px rgba(255,201,40,.7);opacity:0;z-index:40"></div>')
        X.A(f'tl.fromTo("#{i}", {{opacity:0, scale:1.15}}, {{opacity:1, scale:1, duration:.25, ease:"back.out(2)"}}, {r3(label_t)});')
        X.A(f'tl.to("#{i}", {{opacity:0, duration:.15}}, {r3(t1 - .15)});')
        E.fx("pop", label_t, .5)


def v2():
    """Angle: upah orang cuci RM280 (WhatsApp servis cuci karpet) vs buat sendiri dengan Hetch (separuh harga)."""
    v = W6("v2", talk=[A, B, C, D]); X, E = v.X, v.E
    T = Tour(X)
    run, raw, s, se = helpers(v)
    run(D, 23.10, 30.02)     # HOOK: Tahun lepas saya dah kena dah. So saya upah orang untuk tolong cuci kan. So upah dia RM280
    run(D, 30.45, 33.99)     # untuk seat kereta, bukan, untuk bawah sahaja.
    rn = raw("rain", 0.2, 5.8, .8)       # rain on his car (natural sound)
    run(C, 4.15, 7.02)       # So saya ingat kereta ni dah okay, rupa-rupanya jadi balik.
    run(C, 14.95, 24.70)     # Sebab dah lama. Lepas tu bila buka bawah ni, sini dah basah ... basah tangan saya.
    run(D, 34.45, 39.45)     # So saya rasa memang agak mahal. Dan yang ni harganya separuh daripada tu.
    run(A, 4.00, 11.05)      # Yang kepala, bahagian dalam tu korang buang. Keluarkan. So masukkan je. So dia akan jadi macam ni lah bentuk dia.
    raw(A, 75.00, 80.00, .5)  # suction: dark water in the clear nozzle
    run(B, 25.35, 31.62)     # Nampak tak? Ini adalah air daripada air hujan,
    run(B, 38.15, 39.98)     # Tapi alang-alang tu kita deep clean terus lah.
    run(B, 63.45, 68.80)     # korang boleh guna untuk dalam rumah, untuk vacuum kereta, untuk vacuum semua tempat lah.
    run(D, 39.46, 45.60)     # CTA ... beg kuning ... Doakan saya.

    # hook: him cut out in front of the rain on his car; title on frame 0
    h_end = se("RM280", 29.9, D)
    hb = X.behind(FOOT + "rain.mp4", 0, se("sahaja.", 33.9, D) + .05, kind="video", ms=0.0, height=1100, push=1.1, fade=0)
    T.title(("upah orang cuci karpet", 0.0), [("Kena Bayar", 0.0, 124), ("RM280!", s("RM280", 28.3, D), 170, "y")], h_end + .3,
            cut_sfx=False, top=170)
    T.title(None, [("Bawah", s("bawah", 33.0, D), 130), ("Kereta Je!", s("sahaja.", 33.4, D), 130, "y")], se("sahaja.", 33.9, D) + .05)
    T.wipe(hb, se("sahaja.", 33.9, D) - .3, rev=True)

    # rain + WhatsApp
    r0 = rn["out"]; r1 = r3(r0 + rn["dur"])
    T.flash(r0)
    T.title(("musim hujan ni...", r0 + .15), [("Air Masuk", r0 + .5, 140), ("Kereta Lagi", r0 + 1.0, 140, "y")], r0 + 2.7, top=170)
    wa(v, T, r3(r0 + 2.7), r1, label_t=r3(r0 + 3.4))
    T.title(("terus WhatsApp", r0 + 2.8), [("Servis Cuci", r0 + 3.1, 124, "y")], r1, top=60)
    T.title(None, [("Jadi Balik!", s("jadi", 6.3, C), 140, "y")], se("balik.", 6.9, C) + .05)
    T.arrow(820, 640, 560, 1150, "basah", s("basah", 18.3, C), se("ni.", 19.0, C) + .2)
    T.title(("karpet dah", s("Dah", 19.7, C)), [("Naik Kulat", s("kulat.", 20.1, C), 140, "y")], se("saya.", 24.3, C))

    # price vs DIY
    T.flash(s("So", 34.5, D))
    T.title(("upah orang?", s("So", 34.5, D)), [("Agak Mahal", s("mahal.", 36.6, D), 140)], se("mahal.", 37.0, D))
    pc0 = s("Dan", 37.3, D); pc1 = se("tu.", 39.2, D) + .05
    icut(v, IMG + "shop_a_full.jpg", pc0, pc1)
    T.title(("Hetch V10 ni", pc0), [("Separuh Harga", s("separuh", 38.5, D), 124, "y")], pc1, top=150)
    T.flash(s("Yang", 4.1, A))
    T.title(("buat sendiri je", s("Yang", 4.1, A)), [("Pasang Kepala", s("buang.", 5.6, A), 116), ("Wet", s("masukkan", 7.4, A), 150, "y")],
            se("dia.", 10.9, A))

    # suction
    t_s = v.o(75.0, A); t_e = v.o(80.0, A)
    T.title(("tengok ni...", t_s + .15), [("Air Kotor", t_s + .5, 140), ("Disedut!", t_s + 1.2, 150, "y")], t_s + 4.0, top=170)
    T.arrow(900, 700, 640, 1180, "air hujan", t_s + 1.8, t_e)
    X.punch(t_s + 1.2, 1.18)
    T.title(("dalam tangki", s("Nampak", 25.5, B)), [("Air Hujan", s("hujan,", 30.5, B), 150, "y")], se("hujan,", 31.2, B) + .2)
    T.title(None, [("Deep Clean", s("deep", 38.9, B), 140, "y")], se("lah.", 39.9, B) + .05)
    T.flash(s("korang", 63.5, B))
    T.title(("boleh guna untuk", s("korang", 63.5, B)), [("Rumah", s("rumah,", 65.0, B), 130), ("Kereta", s("kereta,", 66.4, B), 130),
                                                       ("Semua Tempat", s("semua", 68.1, B), 120, "y")], se("lah.", 68.7, B) + .05)
    finish(v, T, "v2", s("dapatkan,", 40.5, D))


def v3():
    """Angle: kuasa sedutan + cara guna kepala wet (demo), story short (hujan + WhatsApp)."""
    v = W6("v3", talk=[A, B, C, D]); X, E = v.X, v.E
    T = Tour(X)
    run, raw, s, se = helpers(v)
    run(B, 57.45, 60.88)     # HOOK: So sedutan dia memang kuat gila.
    raw(A, 68.30, 74.00, .5)  # dark water up the clear nozzle
    run(D, 5.20, 17.85)      # Walaupun saya baru sedut sekali sahaja ... untuk sedut-sedut air dalam ni.
    rn = raw("rain", 0.6, 3.4, .8)
    run(C, 7.25, 14.40)      # So saya letak kereta dekat bawah tempat yang sentiasa hujan ... bau busuk sangat.
    run(D, 23.10, 30.02)     # Tahun lepas saya dah kena dah. So saya upah orang untuk tolong cuci kan. So upah dia RM280
    run(C, 33.05, 38.30)     # Nasib baiklah saya ada Hetch vacuum ni, yang ni memang boleh guna untuk dry dengan clean.
    run(A, 0.12, 3.55)       # Kalau korang nak pakai untuk yang wet, korang pakai kepala macam ni.
    run(A, 4.00, 11.05)      # Yang kepala, bahagian dalam tu korang buang ... bentuk dia.
    run(A, 12.25, 14.20)     # Nah, dah jadi bentuk macam ni. Kita on sajalah.
    raw(A, 75.40, 79.30, .5)
    run(D, 17.95, 20.75)     # Nanti saya akan cuci lagi, saya akan bilas lagi guna ni.
    run(B, 68.95, 74.65)     # So korang boleh pakai wet, wet vacuum, dry vacuum dengan blower.
    run(B, 80.60, 83.40)     # So kalau korang nak dapatkan yang ni, pastikan dia Hetch vacuum,
    run(D, 41.85, 45.60)     # Korang boleh check dekat beg kuning. Doakan saya.

    # hook: him in front of the nozzle full of dark water; title on frame 0
    h_end = se("gila.", 60.5, B)
    T.cut(FOOT + "va.mp4", 0, h_end + .05, ms=81.0, push=1.12)      # his own shot here is white sky
    T.title(("sedut air dalam kereta", 0.0), [("Kuasa Sedutan", 0.0, 124), ("Kuat Gila!", s("kuat", 59.8, B), 150, "y")], h_end,
            cut_sfx=False, top=170)
    t_s = v.o(68.3, A)
    T.title(("tengok air ni...", t_s + .2), [("16000Pa", t_s + .7, 160, "y")], t_s + 4.2, top=170)
    T.arrow(900, 700, 640, 1180, "air kotor", t_s + 2.0, v.o(73.9, A))
    X.punch(t_s + .7, 1.18)
    T.flash(s("Walaupun", 5.3, D))
    T.title(("baru sedut", s("baru", 6.9, D)), [("Sekali Je!", s("sekali", 7.6, D), 140, "y")], se("dia.", 12.0, D))
    T.cut(TANK, s("So", 13.4, D) - .1, se("ni.", 17.5, D) + .05, ms=0.0, push=1.12)
    T.title(None, [("Berkesan", s("berkesan", 15.0, D), 130, "y")], se("ni.", 17.5, D) + .05)

    # story: rain, parked, smell, WhatsApp / RM280
    r0 = rn["out"]; r1 = r3(r0 + rn["dur"])
    T.flash(r0)
    T.title(("kenapa?", r0 + .15), [("Musim Hujan", r0 + .5, 140, "y")], r1, top=170)
    T.title(("parking tempat terbuka", s("letak", 7.5, C)), [("Air Masuk", s("tempat", 9.0, C), 132), ("Kereta", s("sentiasa", 9.5, C), 132, "y")],
            se("kan.", 10.9, C))
    T.title(("bila buka pintu...", s("bila", 11.7, C)), [("Bau Busuk!", s("busuk", 13.8, C), 140, "y")], se("sangat.", 14.1, C))
    w0 = s("upah", 24.6, D); w1 = s("RM280", 28.3, D) - .05
    wa(v, T, w0, w1, label_t=r3(w0 + .8))
    T.title(("nak upah orang cuci?", w0), [("Servis Karpet", w0 + .3, 120, "y")], w1, top=60)
    T.title(("tahun lepas upah", s("RM280", 28.3, D)), [("RM280", s("RM280", 28.3, D), 170, "y")], se("RM280", 29.9, D) + .1)

    # the vacuum + how to fit the wet head
    T.flash(s("Nasib", 33.2, C))
    pc0 = s("Nasib", 33.2, C); pc1 = se("clean.", 38.0, C)
    icut(v, IMG + "shop_b_full.jpg", pc0, pc1)
    T.title(("nasib baik ada", pc0), [("Hetch Vacuum", s("Hetch", 35.0, C), 120, "y")], pc1, top=150)
    T.flash(s("Kalau", 0.2, A))
    T.title(("cara guna wet", s("Kalau", 0.2, A)), [("1. Kepala Wet", s("macam", 3.0, A), 112, "y")], se("ni.", 3.3, A))
    T.title(None, [("2. Buang", s("buang.", 5.6, A), 120), ("Kepala Dalam", s("buang.", 5.6, A) + .3, 120, "y")], se("Keluarkan.", 6.7, A))
    T.title(None, [("3. Masukkan", s("masukkan", 7.4, A), 120, "y")], se("dia.", 10.9, A))
    T.title(None, [("4. On!", s("on", 13.5, A), 150, "y")], v.o(14.2, A))
    T.arrow(900, 700, 640, 1180, "disedut!", v.o(75.9, A), v.o(79.3, A))
    X.punch(v.o(75.5, A), 1.15)
    T.title(("lepas ni", s("Nanti", 18.0, D)), [("Bilas Lagi", s("bilas", 19.4, D), 140, "y")], se("ni.", 20.6, D))

    # wet / dry / blower
    T.flash(s("So", 69.0, B))
    T.title(("3 dalam 1", s("So", 69.0, B)), [("Wet", s("wet", 69.6, B), 120), ("Dry", s("dry", 72.5, B), 120),
                                              ("Blower", s("blower.", 73.9, B), 130, "y")], se("blower.", 74.4, B) + .05)
    T.title(("pastikan", s("pastikan", 82.3, B)), [("Hetch Vacuum", s("Hetch", 82.5, B), 120, "y")], se("vacuum,", 83.3, B) + .05)
    finish(v, T, "v3", s("Korang", 42.9, D))

if __name__ == "__main__":
    for n in (sys.argv[1:] or ["v1", "v2", "v3"]):
        globals()[n]()
