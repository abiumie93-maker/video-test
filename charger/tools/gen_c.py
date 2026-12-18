"""GOOJODOQ HD002 auto-release charger — 1 video, ~1 min, TOUR format (default since 2026-12-18), beg kuning, NOMUSIC.
User brief (2026-12-18): "Buatkan 1 video padat pasal auto release charger dari GOOJODOQ HD002 / Support 100W /
Auto-Disconnect Charging Head / Auto ejects or disconnects when your device reaches full charge. Guna video yang ada ni..
Video 1 minit je".
Footage (Drive, 2026-12-18): H = talking head (92 s), M = 2-mode demo with his voice, W = back label "AUTO RELEASE /
Power: 100W Max" with his voice, silent b-roll: P (phone charging 92%, blue -> green), F (plug in, 27% 80W SuperCharge),
B (box), N (blue ring close-up), U (manual), EJ (sent later, "untuk fungsi auto eject": phone at 100%, the green
ring switches off = the head cuts the power) under "phone dah penuh ... dia akan auto release", ring-off on "release".
Dropped: "kita panggil apa nama benda ni? ... Bu?" (asking his wife), "120W" (product = 100W max; he corrects himself),
"auto discharge" (slip, he says "auto release" right after), "cas handphone" in the GREEN list (contradicts blue),
"nanti saya tunjukkan video" (no such video), repeats.
The talking head is shifted 300 px down (a blurred still of the plain wall fills the top) so the TOUR titles in the top third sit above
his head instead of on his face.
  python3 tools/mkwords.py && python3 tools/gen_c.py   -> c1/
  bash tools/fin.sh c1 GOOJODOQ_AutoRelease
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen6
from gen6 import W6, src, FOOT, ROOT, r3, write_project
from tour import Tour

H, M, W = "c261218_160936", "c261218_161830", "c261218_161927"
P, F, B, N = "c261218_161527", "c261218_164114", "c261218_161749", "c261218_161857"
EJ = "h1218"          # added by the user later: phone at 100%, green ring goes OFF at 5.37 s (= auto disconnect)
EJ_OFF = 5.37
gen6.GAIN.update({M: 1.25, W: 1.12})
SHOP = ("assets/img/box.jpg", "GOOJODOQ<br><i>HD002</i>", "Auto Release Charger<br>100W max &middot; auto-disconnect",
        "&#10003; ada di beg kuning")
SHIFT = 300
HSTYLE = (f"top:{SHIFT}px; -webkit-mask-image:linear-gradient(180deg, transparent 0, #000 120px); "
          f"mask-image:linear-gradient(180deg, transparent 0, #000 120px);")

def c1():
    v = W6("c1", talk=[H]); X, E = v.X, v.E
    T = Tour(X)
    o = lambda t, c=H: v.o(t, c)
    s = lambda w, n, c=H: v.o(src(c, w, n), c)

    # ---------------------------------------------------------------- voice (source order of the edit)
    v.run(H, 11.80, 18.14)       # saya masih lagi paranoid, masih lagi rasa takut kalau saya charge phone saya sepanjang malam
    v.run(H, 71.05, 78.10)       # yalah kita beli handphone ni beribu-ribu, takkanlah ... phone rosak ataupun bateri health menurun
    v.run(H, 18.20, 20.68)       # so disebabkan itulah saya dapatkan
    v.run(H, 34.98, 38.10)       # auto release charger daripada GOOJODOQ ni
    v.run(W, 0.12, 3.44)         # dia boleh support sampai 100 watt maksimum   (picture: the AUTO RELEASE label)
    v.run(H, 46.90, 50.12)       # maksudnya dia boleh support sistem fast charging phone kita lah
    v.run(H, 50.14, 55.42)       # dan the best part adalah kita cucuk kat sini, dan kat sini andai kata phone dah penuh
    v.run(H, 58.15, 59.95)       # dia akan auto release
    E.hold(.7)                   # let the ring-off moment (eject clip) breathe
    v.run(M, 0.10, 7.10)         # so dia ada 2 mode, hijau dan biru. kalau biru ni sesuai untuk handphone / screen
    v.run(M, 7.40, 7.95)         # kalau yang
    v.run(M, 8.25, 11.68)        # hijau ni dia sesuai untuk macam cas mainan ke   (his slip "bi-" cut out)
    v.run(M, 13.35, 15.93)       # cas powerbank ke
    v.run(M, 22.10, 25.32)       # so nanti dekat seratus nanti dia akan auto eject
    v.run(H, 78.20, 83.00)       # so benda ni tak mahal, korang just invest sedikit sahaja supaya hati korang lapang
    v.run(H, 88.08, 90.32)       # korang boleh check out kat beg kuning

    # talking head: picture shifted down, blurred copy of itself fills the top (titles live there)
    for sh in E.shots:
        if sh["src"].endswith(H + ".mp4") and sh.get("layer", 0) == 0:
            sh["style"] = HSTYLE

    # ---------------------------------------------------------------- hook: him cut out over the phone charging
    hb = X.behind(FOOT + P + ".mp4", 0, o(15.6), ms=8.4, height=1250, push=1.1, fade=0)
    T.wipe(hb, o(15.1), rev=True)
    T.title(("takut nak charge phone", 0.0), [("Sepanjang Malam?", 0.0, 100, "y")], o(15.9), top=150, cut_sfx=False)
    T.title(("phone mahal", s("beli", 71.5)), [("Beribu-ribu", s("beribu", 72.3), 130, "y")], o(73.4), top=150)
    T.title(("takkanlah sebab", s("takkanlah", 73.12)), [("Charge Lama", s("charge", 74.43), 130)], o(75.15), top=150, cut_sfx=False)
    T.title(("phone rosak /", s("rosak", 76.28)), [("Bateri Health &#8595;", s("bateri", 77.21), 118, "y")], o(78.1), top=150, cut_sfx=False)

    # ---------------------------------------------------------------- solution: GOOJODOQ auto release
    T.flash(o(18.25))
    T.cut(FOOT + B + ".mp4", s("auto", 35.0), o(38.1), ms=.2, push=1.1)
    T.title(("auto release charger", s("auto", 35.0)), [("GOOJODOQ", s("GOOJODOQ", 37.5), 140, "y")], o(38.1), top=150, cut_sfx=False)

    # ---------------------------------------------------------------- 100W (his own clip on the back label)
    T.flash(o(0.12, W) + .02)
    T.title(("support sampai", o(0.72, W)), [("100W", o(1.87, W), 210, "y")], o(3.44, W), top=150, tail=("maksimum", o(3.06, W)))
    T.arrow(190, 1250, 330, 950, "100W Max", o(2.1, W), o(3.44, W), lx=200, ly=1270)
    T.cut(FOOT + F + ".mp4", s("maksudnya", 47.0), o(50.12), ms=7.9, push=1.08)
    T.title(("support sistem", s("sistem", 48.7)), [("Fast Charging", s("fast", 48.97), 118, "y")], o(50.12), top=150)

    # ---------------------------------------------------------------- best part: auto release when full
    T.flash(o(50.2))
    T.cut(FOOT + F + ".mp4", s("cucuk", 51.3) - .1, o(52.95), ms=.4, push=1.1)
    T.title(("the best part", s("best", 50.32)), [("Cucuk &amp; Tinggal", s("cucuk", 51.3), 118)], o(52.95), top=150, cut_sfx=False)
    T.title(("bila phone dah", s("phone", 53.71)), [("Penuh 100%", s("penuh", 54.48) + .2, 140, "y")], o(55.42), top=150)
    T.title(("dia akan", s("dia", 58.12)), [("Auto Release!", s("release", 59.25) + .2, 130, "y")], o(59.95) + .7, top=150, cut_sfx=False)
    # the real thing: his eject clip, the ring switches off on "release" (whisper is ~.2 s early here)
    t0e, toff, t1e = o(52.95), s("release", 59.25) + .2, o(59.95) + .7
    tpen = s("penuh", 54.48) + .2 + .5                  # "100%" charging screen (clip 0-2.55 s) stays up past "Penuh 100%"
    T.cut(FOOT + EJ + ".mp4", t0e, tpen, ms=max(0, 2.5 - (tpen - t0e)), push=1.08)
    T.cut(FOOT + EJ + ".mp4", tpen, t1e, ms=EJ_OFF - (toff - tpen), push=1.1)
    E.fx("click-soft", toff + .03, .55)
    E.fx("pop", toff + .08, .35)
    T.arrow(880, 1700, 640, 1480, "AUTO PUTUS", toff, t1e, lx=860, ly=1720)

    # ---------------------------------------------------------------- 2 modes (his demo clip, ring lights up)
    T.flash(o(0.15, M) + .02)
    T.title(("dia ada", o(0.38, M)), [("2 Mode", o(0.69, M), 160, "y")], o(2.8, M), top=150, cut_sfx=False)
    T.title(("biru untuk", o(3.05, M)), [("Phone &amp; Tablet", o(4.0, M), 110, "y")], o(7.1, M), top=150)
    T.title(("hijau untuk", o(8.3, M)), [("Mainan", o(10.95, M), 110), ("Powerbank", o(13.93, M), 110, "y")], o(15.93, M), top=150)
    T.title(("bila dekat 100%", o(22.68, M)), [("Auto Eject", o(24.34, M), 150, "y")], o(25.32, M), top=150)
    X.quiet.append((o(0.1, M), o(25.32, M)))      # the ring sits at caption height in this clip

    # ---------------------------------------------------------------- CTA + follow
    T.flash(o(78.2) + .02)
    T.cut(FOOT + N + ".mp4", o(78.2), s("invest", 80.67), ms=.8, push=1.1)
    T.title(("benda ni", s("benda", 78.23)), [("Tak Mahal", s("mahal", 79.38), 140, "y")], s("invest", 80.67), top=150)
    T.title(("supaya hati korang", s("supaya", 82.0)), [("Lapang", s("lapang", 82.69), 150, "y")], o(83.0), top=150, cut_sfx=False)
    cta = o(88.1)
    v_end = E.t
    shop_end = r3(v_end + 1.4)
    E.hold(shop_end - v_end)
    E.hold(2.8)
    total = r3(E.t)
    E.shot(v_end, r3(total - v_end), FOOT + P + ".mp4", 17.0, style="transform:scale(1.08);")
    T.cut(FOOT + P + ".mp4", cta - .05, v_end, ms=13.5, push=1.06)
    X.shop(*SHOP, cta, shop_end)
    T.follow(shop_end, total, "assets/img/avatar_khalid.jpg")
    T.captions(fix={"auto-cut": "auto-cut", "kuning": "kuning"})
    X.camera()
    X.fade_out(total)
    E.music = [(0, .08), (total, .08)]
    # clean wall strip (still from the top rows of his frame, blurred) under the shifted talking head
    E.shots.insert(0, dict(id="wall", start=0, dur=total, src="assets/img/wall.jpg", ms=0, kind="img", cls="",
                           style="height:460px; transform:scale(1.15); transform-origin:50% 0%;", layer=0))
    proj = os.path.join(ROOT, "c1")
    write_project(E, proj, total, card_lift=False, bg="#000")
    p = json.load(open(os.path.join(proj, "edit-plan.json")))
    p["music_file"] = "assets/music/original3.wav"
    json.dump(p, open(os.path.join(proj, "edit-plan.json"), "w"), indent=1)
    if not os.path.lexists(os.path.join(proj, "assets")):
        os.symlink("../assets", os.path.join(proj, "assets"))
    X.make_cutouts()
    print("c1 voice ends", r3(v_end), "total", total)


if __name__ == "__main__":
    c1()
