"""DEMO of the TOUR format (user's reference clip, 2026-12-16; helpers in ../tour/tools/tour.py) on the Lipo-C
"3 kesan vitamin C" walk-and-talk (e0617_184503). Same cut as c2 (only pauses tightened), new look + new SFX.
  python3 tools/gen_tour.py   -> t1/
  bash tools/fin.sh t1 LIPOC_2_3Kesan_TOUR   (NOMUSIC default: beg kuning)
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(os.path.dirname(os.path.dirname(HERE)), "tour", "tools"))
import gen6
from gen6 import W6, src, LIPO, DISC, FOOT, ROOT, r3, write_project
from tour import Tour

C2 = gen6.C2


def t1():
    v = W6("t1", talk=[C2]); X, E = v.X, v.E
    T = Tour(X)
    v.run(C2, 0.0, src(C2, "dapatkan", 57.0) - .1)
    v.run(C2, src(C2, "dapatkan", 57.0) - .06, 59.45)
    o = lambda t: v.o(t, C2)
    s = lambda w, n: o(src(C2, w, n))
    X.quiet += [(0, o(3.7)), (o(4.9), o(8.3)), (o(17.9), o(20.9)), (o(39.8), o(42.4))]   # his burned hook / labels 1. 2. 3.

    # ---- hook: him cut out in front of the Lipo-C sachet, brush wipe back to the park
    hb = X.behind(FOOT + "c260616_080644.mp4", 0, o(3.55), ms=13.0, height=1150, push=1.1, fade=0)   # on screen at frame 0
    T.wipe(hb, o(3.0), rev=True)
    T.title(("bila korang amalkan", 0.0), [("Vitamin C", s("vitamin", 3.0), 150, "y")], o(3.6), cut_sfx=False, top=170)

    # ---- 1) kawal stres (his label "1. Kawal Stress" carries the section)
    T.flash(o(3.66))
    T.cut(FOOT + "c261213_181556.mp4", o(9.4), o(11.4), ms=.6)
    T.title(("penghasilan hormon", s("penghasilan", 10.4)), [("Kortisol", s("cortisol", 11.6), 140)], o(13.8))
    T.title(("korang boleh", s("boleh", 14.5)), [("Kawal Stres", s("kawal", 14.7), 120, "y")], o(16.85), cut_sfx=False)

    # ---- 2) antioksidan
    T.flash(o(16.95))
    T.title(("lindungi sel badan daripada", s("melindungi", 22.3)),
            [("ROS", s("ROS", 25.1), 130), ("Free Radical", s("free", 25.9), 112, "y")], o(27.0))
    T.cut(FOOT + "e0617_150952.mp4", o(27.1), o(31.0), ms=2.0)
    X.quiet.append((o(27.1), o(31.0)))          # that clip has its own burned caption
    T.title(("badan jadi", s("jadi", 33.0)), [("Lebih Sihat", s("sihat", 33.6), 112), ("Awet Muda", s("awet", 35.2), 120, "y")], o(36.4))

    # ---- 3) collagen
    T.flash(o(36.5))
    T.cut(FOOT + "c260616_080644.mp4", o(42.5), o(45.85), ms=14.0, push=1.06)
    T.arrow(860, 1450, 600, 1060, "1000 mg", o(43.2), o(45.85), both=False, lx=880, ly=1480)
    T.title(("membantu penghasilan", s("penghasilan", 44.1)), [("Collagen", s("collagen", 45.0), 140, "y")], o(45.85))
    T.title(("kulit korang lagi", s("kulit", 47.9)), [("Plumpy", s("plumpy", 49.1), 140)], o(51.0))
    T.cut(FOOT + "c261213_182408.mp4", o(52.8), o(56.0), ms=.5)
    T.title(("kulit kekal", s("kekal", 54.4)), [("Sihat &amp; Awet Muda", s("awet", 55.4), 92, "y")], o(56.0))
    v.disc(DISC, o(3.7), o(56.0))

    # ---- CTA (beg kuning) + follow card
    cta = s("dapatkan", 57.2)
    v_end = E.t
    shop_end = r3(v_end + 1.2)
    E.hold(shop_end - v_end)
    E.hold(2.8)
    total = r3(E.t)
    E.shot(v_end, r3(total - v_end), FOOT + C2 + ".mp4", 45.0, style="transform:scale(1.08);")
    T.cut(FOOT + "c260616_080644.mp4", cta - .1, v_end, ms=20.0, push=1.06)   # covers his burned infographic
    X.shop(*LIPO, cta, shop_end)
    T.follow(shop_end, total, "assets/img/avatar_khalid.jpg")
    T.captions(fix={"Kuning": "kuning"})
    X.camera()
    X.fade_out(total)
    E.music = [(0, .08), (total, .08)]
    proj = os.path.join(ROOT, "t1")
    write_project(E, proj, total, card_lift=False, bg="#000")
    p = json.load(open(os.path.join(proj, "edit-plan.json")))
    p["music_file"] = "assets/music/original3.wav"
    json.dump(p, open(os.path.join(proj, "edit-plan.json"), "w"), indent=1)
    if not os.path.lexists(os.path.join(proj, "assets")):
        os.symlink("../assets", os.path.join(proj, "assets"))
    X.make_cutouts()
    print("t1 voice ends", r3(v_end), "total", total)


if __name__ == "__main__":
    t1()
