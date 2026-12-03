"""Gokoco Kids Electric Toothbrush - 3 videos in the "affiliate fast-cut" format (pika/tools/fastcut.py).
  python3 tools/gen.py 1  -> v1  UNBOXING: c230714 (senyap, atas meja) + c230805 (berus dalam gelas air), suara dari c232336
  python3 tools/gen.py 2  -> v2  TEST: ayah cuba berus (c232336) - lembut, IPX7, 3 kepala, ultrasonic
  python3 tools/gen.py 3  -> v3  5 SEBAB pilih berus gigi elektrik ni untuk anak (talking + b-roll)
Sound: voice + SFX only -> NOMUSIC=1 python3 tools/mix.py vN render.mp4 out.mp4"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(REPO, "pika", "tools"))
from common import Edit, write_project, ROOT, WORDS
from fastcut import FastCut

V = int(sys.argv[1]) if len(sys.argv) > 1 else 1
E = Edit()
F = FastCut(E, WORDS)
A, HTML, w, end = E.add, E.html, F.w, F.end
T, U, G = "c232336", "c230714", "c230805"          # talk, unboxing (silent), glass of water (silent)
FT = lambda c: f"assets/footage/{c}.mp4"


def broll(seg, src, ms, a=None, b=None):
    a = seg["out"] if a is None else a
    b = end(seg) if b is None else b
    return E.shot(a, b - a, FT(src), ms)


def amb(name, a, b, clip=U):
    """Ambient (natural sound, no words) stretch of a silent b-roll clip, picture in sync."""
    s = E.say(name, a, b, clip=clip)
    E.synced(s)
    F.no_caption.add(name)
    F.no_reframe.add(name)
    return s


# shared voice lines (source seconds of c232336, cut on silences / checked by window transcription)
L = dict(intro=(1.50, 5.85),          # Guys, kita nak guna Gokoco electric toothbrush,
         sofia=(9.22, 13.80),         # Yang ini saya dapatkan untuk anak saya Sofia, so warna pink, memang cantik
         lembut=(16.00, 18.95),       # yang kanak-kanak punya, dan berus dia memang lembut lah
         level=(19.08, 21.95),        # So kita cuba level satu,
         wow=(27.85, 31.62),          # Memang ... lembut guys,
         ipx7=(122.75, 129.05),       # jangan risau, boleh kena air sebab dia IPX7. Boleh kena air, boleh basuh, boleh cabut dan boleh tukar.
         kepala=(129.20, 135.22),     # Dan korang beli, korang akan dapat tiga kepala brush ini. Boleh tukar selepas beberapa bulan.
         selesa=(135.45, 143.58),     # So yang ini memang jenis lembut, bila pakai memang rasa sedap, memang rasa selesa, tak ada rasa macam kasar ...
         sonic=(143.62, 150.82),      # Cuma dia menggunakan ultrasonic guys, jadi dia bukan berpusing ... dia bergegar, dia bergegar.
         gosok=(151.08, 154.45),      # So kita still kena gosok lah, kena gosok.
         bersih=(159.60, 163.88),     # Dia membantu anak-anak kita untuk cuci gigi dengan lebih bersih lah
         sonic2=(143.62, 163.88),     # ultrasonic ... lebih bersih lah (whole)
         cta=(163.88, 173.10))        # So korang boleh dapatkan Gokoco yang ni, Kids memang cantik ... beg kuning. Approved!


def say(name, key):
    a, b = L[key]
    return E.say(name, a, b, clip=T)


def cta_block(j, img="assets/img/light.jpg"):
    F.pcard(img, "GOKOCO KIDS", "Electric Toothbrush &middot; Sonic", "&#10003; IPX7 &middot; 3 KEPALA BERUS", w(j, "dapatkan") - .05, w(j, "pilihan") - .05, top=1150)
    F.wbox("CANTIK &amp; COMEL &#128151;", w(j, "cantik"), w(j, "pilihan") - .05, top=200, size=62, cls="yel")
    F.chips([("&#128151;", "PINK", "#F06BA8"), ("&#128153;", "BIRU", "#3B82F6")], w(j, "pilihan"), w(j, "beg") - .1, top=1180, gap=.25)
    F.cta(w(j, "beg") - .1, TOTAL - .45)
    F.wbox("APPROVED &#128077;", w(j, "Approved") - .05, TOTAL - .45, top=200, size=64, cls="yel")
    F.fade_out(TOTAL)


if V == 1:
    # ------------------------------------------------------------ UNBOXING
    h = say("h", "intro")                      # over the box on the table
    s1 = say("s1", "sofia")                    # opening the box
    a1 = amb("a1", 16.4, 20.6)                 # pulling the tray out (natural sound)
    s2 = say("s2", "kepala")                   # packets / brush heads
    a2 = amb("a2", 31.0, 34.0)                 # cable + packets
    s3 = say("s3", "lembut")                   # unwrapped brush
    s4 = say("s4", "selesa")                   # brush head in palm
    s5 = say("s5", "sonic")                    # lights on
    a3 = amb("a3", 92.0, 95.5)                 # light colours
    s6 = say("s6", "ipx7")                     # glass of water (c230805)
    a4 = amb("a4", 115.0, 118.5)               # charging cable
    j = say("j", "cta")                        # brush on the table
    T_END = E.hold(1.0)
    TOTAL = round(E.t, 3)
    broll(h, U, 0.2); broll(s1, U, 9.0); broll(s2, U, 21.0, s2["out"], s2["out"] + 3.0); broll(s2, U, 27.0, s2["out"] + 3.0)
    broll(s3, U, 39.0); broll(s4, U, 64.5, s4["out"], s4["out"] + 4.0); broll(s4, U, 84.0, s4["out"] + 4.0)
    broll(s5, U, 81.0, s5["out"], s5["out"] + 3.8); broll(s5, U, 96.0, s5["out"] + 3.8)
    broll(s6, G, 1.5, s6["out"], s6["out"] + 3.2); broll(s6, G, 7.5, s6["out"] + 3.2)
    broll(j, U, 120.0, j["out"], j["out"] + 4.0); broll(j, U, 124.5, j["out"] + 4.0, TOTAL)
    F.no_reframe |= {"h", "s1", "s2", "s3", "s4", "s5", "s6", "j"}

    # hook: box on the table
    F.wbox("UNBOXING &#128230;", 0, h["out"] + 2.0, top=150, size=70, sfx=None, instant=True)
    F.chrome('GOKOCO<br><span style="font-size:.26em">KIDS ELECTRIC TOOTHBRUSH</span>', w(h, "Gokoco"), end(h) - .05, top=1060, size=200)
    F.ring(540, 860, w(h, "electric"), end(h) - .05, size=700)
    F.ftag("&#128103;", "UNTUK SOFIA", w(s1, "Sofia"), end(s1) - .05, 60, 1180)
    F.wbox("WARNA PINK &#128151;", w(s1, "pink"), end(s1) - .05, top=200, size=64)
    F.wbox("APA DALAM KOTAK? &#128064;", a1["out"] + .1, end(a1) - .05, top=200, size=62, sfx="whoosh")
    F.checklist("DALAM KOTAK", [("Berus gigi elektrik", a1["out"] + 1.2), ("Kepala berus ganti", w(s2, "tiga")),
                                ("Kabel USB", a2["out"] + .4), ("Manual", a2["out"] + 1.6)], a1["out"] + .8, end(a2) - .05, top=560)
    F.chrome("3 KEPALA", w(s2, "tiga"), w(s2, "tukar", 133.85) - .05, top=330, size=150)
    F.ftag("&#128197;", "TUKAR SELEPAS BEBERAPA BULAN", w(s2, "tukar", 133.85), end(s2) - .05, 40, 1180)
    F.ftag("&#10003;", "UNTUK KANAK-KANAK", w(s3, "kanak-kanak"), w(s3, "berus") - .05, 60, 1180, cls="good")
    F.chrome("LEMBUT", w(s3, "memang"), end(s3) - .05, top=1080, size=190, tone="pink")
    F.ftag("&#10003;", "RASA SEDAP", w(s4, "sedap"), w(s4, "selesa") - .05, 60, 1180, cls="good")
    F.ftag("&#10003;", "SELESA", w(s4, "selesa"), w(s4, "kasar") - .05, 60, 1180, cls="good")
    F.ftag("&#10007;", "TAK KASAR", w(s4, "kasar"), end(s4) - .05, 60, 1180, cls="bad")
    F.chrome("ULTRASONIC", w(s5, "ultrasonic"), w(s5, "bukan") - .05, top=1060, size=140)
    F.ftag("&#10007;", "BUKAN BERPUSING", w(s5, "bukan"), w(s5, "bergegar") - .05, 60, 1180, cls="bad")
    F.ftag("&#10003;", "BERGEGAR (SONIC)", w(s5, "bergegar"), end(s5) - .05, 60, 1180, cls="good")
    F.chips([("&#128308;", "MERAH", "#E5383B"), ("&#128994;", "HIJAU", "#22B565"), ("&#128309;", "BIRU", "#1E9BFF")], a3["out"] + .2, end(a3) - .05, top=1180, gap=.4)
    F.wbox("LAMPU WARNA-WARNI &#10024;", a3["out"] + .1, end(a3) - .05, top=200, size=62)
    F.chrome("IPX7", w(s6, "IPX7"), w(s6, "basuh") - .05, top=1060, size=230)
    F.ftag("&#128167;", "KALIS AIR, BOLEH BASUH", w(s6, "basuh"), end(s6) - .05, 40, 1180)
    F.wbox("&#128268; USB CHARGING", a4["out"] + .1, end(a4) - .05, top=200, size=64, sfx="click-soft")
    cta_block(j)
    for word in [(h, "Gokoco"), (s2, "tiga"), (s3, "memang"), (s5, "ultrasonic"), (s6, "IPX7"), (j, "beg")]:
        F.punch(w(*word))

if V == 2:
    # ------------------------------------------------------------ TEST (talking + brushing)
    h = say("h", "wow")                        # Memang ... lembut guys  (brushing, light on)
    a = say("a", "intro")
    b = say("b", "sofia")
    c = say("c", "lembut")
    d = say("d", "level")
    m = amb("m", 46.0, 49.8, clip=T)           # brushing buzz (no words)
    e = say("e", "ipx7")
    f = say("f", "kepala")
    g = say("g", "selesa")
    i = say("i", "sonic2")
    j = say("j", "cta")
    T_END = E.hold(1.0)
    TOTAL = round(E.t, 3)
    for s in (h, a, b, c, d, e, f, g, i, j):
        E.synced(s)
    E.shot(T_END, TOTAL - T_END, FT(T), 173.1)
    F.no_caption.discard("m")

    F.vignette("255,80,170", 0, end(h))
    F.wbox("TEST BERUS GIGI ANAK &#10024;", 0, end(h) - .05, top=150, size=62, sfx=None, instant=True)
    F.chrome("LEMBUT!", w(h, "lembut"), end(h) - .05, top=1080, size=210, tone="pink")
    E.fx("whoosh", a["out"], .45)
    F.ring(760, 700, w(a, "Gokoco") - .1, end(a) - .05)
    F.chrome('GOKOCO<br><span style="font-size:.26em">KIDS ELECTRIC TOOTHBRUSH</span>', w(a, "Gokoco"), end(a) - .05, top=1060, size=200)
    F.ftag("&#128103;", "UNTUK SOFIA", w(b, "Sofia"), end(b) - .05, 60, 1180)
    F.wbox("WARNA PINK &#128151;", w(b, "pink"), end(b) - .05, top=200, size=64)
    F.ftag("&#10003;", "BERUS LEMBUT", w(c, "berus"), end(c) - .05, 60, 1180, cls="good")
    F.step("1", "LEVEL 1", "MOD", w(d, "level"), end(d) - .05)
    F.meter("Ultrasonic", '<span style="font-size:44px">&#12316;</span>', ["ON", "ON", "ON"], [m["out"], m["out"] + 1, m["out"] + 2],
            [(m["out"] + .1, 70, "#FF6BB5"), (m["out"] + 1.2, 95, "#1E9BFF"), (m["out"] + 2.4, 85, "#3DDC84")], m["out"], end(m) - .05, top=1050, shake=False)
    F.wbox("BERGEGAR &#12316;&#12316;", m["out"] + .1, end(m) - .05, top=200, size=64)
    F.chrome("IPX7", w(e, "IPX7"), w(e, "basuh") - .05, top=1060, size=230)
    F.icard("assets/img/water.jpg", w(e, "basuh"), end(e) - .05, top=330, size=760)
    F.ftag("&#128167;", "BOLEH BASUH &amp; CABUT", w(e, "basuh"), end(e) - .05, 40, 1180)
    F.icard("assets/img/heads.jpg", w(f, "tiga"), w(f, "tukar", 133.85) - .05, top=330, size=760)
    F.chrome("3 KEPALA", w(f, "tiga"), w(f, "tukar", 133.85) - .05, top=1090, size=150)
    F.ftag("&#128197;", "TUKAR SELEPAS BEBERAPA BULAN", w(f, "tukar", 133.85), end(f) - .05, 40, 1180)
    F.ftag("&#10003;", "RASA SEDAP", w(g, "sedap"), w(g, "selesa") - .05, 60, 1180, cls="good")
    F.ftag("&#10003;", "SELESA", w(g, "selesa"), w(g, "kasar") - .05, 60, 1180, cls="good")
    F.ftag("&#10007;", "TAK KASAR", w(g, "kasar"), end(g) - .05, 60, 1180, cls="bad")
    F.chrome("ULTRASONIC", w(i, "ultrasonic"), w(i, "bukan") - .05, top=1060, size=140)
    F.ftag("&#10007;", "BUKAN BERPUSING", w(i, "bukan"), w(i, "bergegar") - .05, 60, 1180, cls="bad")
    F.ftag("&#10003;", "BERGEGAR", w(i, "bergegar"), w(i, "still") - .05, 60, 1180, cls="good")
    F.wbox("TETAP KENA GOSOK &#128077;", w(i, "still"), w(i, "Untuk") - .05, top=200, size=60)
    F.chrome("LEBIH BERSIH", w(i, "bersih"), end(i) - .05, top=1080, size=130)
    F.ftag("&#129490;", "BANTU ANAK CUCI GIGI", w(i, "membantu"), end(i) - .05, 40, 1180)
    cta_block(j)
    for word in [(h, "lembut"), (a, "Gokoco"), (d, "level"), (e, "IPX7"), (f, "tiga"), (i, "ultrasonic"), (i, "bersih"), (j, "beg")]:
        F.punch(w(*word))

if V == 3:
    # ------------------------------------------------------------ 5 SEBAB
    h = say("h", "bersih")                     # Dia membantu anak-anak kita ... lebih bersih lah  (brushing, light)
    a = say("a", "intro")
    r1 = say("r1", "lembut"); r1b = say("r1b", "wow"); r1c = say("r1c", "selesa")
    r2 = say("r2", "kepala")
    r3 = say("r3", "ipx7")
    r4 = say("r4", "sonic"); r4b = say("r4b", "gosok")
    r5 = say("r5", "sofia"); r5b = amb("r5b", 84.0, 87.6)
    j = say("j", "cta")
    T_END = E.hold(1.0)
    TOTAL = round(E.t, 3)
    E.shot(h["out"], h["dur"], FT(T), 47.0)                            # brushing with the green light (b-roll)
    for s in (a, r1, r1b, r4, r4b, r5, j):
        E.synced(s)
    broll(r1c, U, 84.5, r1c["out"], r1c["out"] + 4.0); broll(r1c, T, 62.0, r1c["out"] + 4.0)
    broll(r2, U, 21.5, r2["out"], r2["out"] + 3.0); broll(r2, U, 64.0, r2["out"] + 3.0)
    broll(r3, G, 1.0, r3["out"], r3["out"] + 3.2); broll(r3, G, 8.0, r3["out"] + 3.2)
    E.shot(T_END, TOTAL - T_END, FT(T), 173.1)
    F.no_reframe |= {"h", "r1c", "r2", "r3"}

    F.vignette("255,80,170", 0, end(h))
    F.wbox("BERUS ELEKTRIK UNTUK ANAK? &#129300;", 0, end(h) - .05, top=150, size=56, sfx=None, instant=True)
    F.chrome('5 SEBAB<br><span style="font-size:.4em">SAYA PILIH INI</span>', 0.3, w(h, "bersih") - .05, top=940, size=210, tone="pink")
    F.chrome("LEBIH BERSIH!", w(h, "bersih"), end(h) - .05, top=1080, size=130)
    F.chrome('GOKOCO<br><span style="font-size:.26em">KIDS ELECTRIC TOOTHBRUSH</span>', w(a, "Gokoco"), end(a) - .05, top=1060, size=200)
    F.step("1", "BERUS LEMBUT", "SEBAB", r1["out"], end(r1c) - .05)
    F.chrome("LEMBUT", w(r1b, "lembut"), end(r1b) - .05, top=1080, size=190, tone="pink")
    F.ftag("&#10003;", "SELESA, TAK KASAR", w(r1c, "selesa"), end(r1c) - .05, 60, 1180, cls="good")
    F.step("2", "3 KEPALA BERUS", "SEBAB", r2["out"], end(r2) - .05)
    F.chrome("3 KEPALA", w(r2, "tiga"), w(r2, "tukar", 133.85) - .05, top=1090, size=150)
    F.ftag("&#128197;", "BOLEH TUKAR", w(r2, "tukar", 133.85), end(r2) - .05, 60, 1180)
    F.step("3", "KALIS AIR IPX7", "SEBAB", r3["out"], end(r3) - .05)
    F.chrome("IPX7", w(r3, "IPX7"), w(r3, "basuh") - .05, top=1060, size=230)
    F.ftag("&#128167;", "BOLEH BASUH", w(r3, "basuh"), end(r3) - .05, 60, 1180)
    F.step("4", "ULTRASONIC", "SEBAB", r4["out"], end(r4b) - .05)
    F.ftag("&#10007;", "BUKAN BERPUSING", w(r4, "bukan"), w(r4, "bergegar") - .05, 60, 1180, cls="bad")
    F.ftag("&#10003;", "BERGEGAR", w(r4, "bergegar"), end(r4) - .05, 60, 1180, cls="good")
    F.wbox("TETAP KENA GOSOK &#128077;", r4b["out"], end(r4b) - .05, top=330, size=60)
    F.step("5", "CANTIK &amp; BERLAMPU", "SEBAB", r5["out"], end(r5b) - .05)
    F.wbox("WARNA PINK &#128151;", w(r5, "pink"), end(r5) - .05, top=330, size=64)
    F.chips([("&#128308;", "MERAH", "#E5383B"), ("&#128994;", "HIJAU", "#22B565"), ("&#128309;", "BIRU", "#1E9BFF")], r5b["out"] + .1, end(r5b) - .05, top=1180, gap=.4)
    cta_block(j)
    for word in [(h, "bersih"), (a, "Gokoco"), (r1b, "lembut"), (r2, "tiga"), (r3, "IPX7"), (r4, "ultrasonic"), (j, "beg")]:
        F.punch(w(*word))

F.captions()
F.camera()
F.finish(os.path.join(ROOT, f"v{V}"), TOTAL, write_project)
