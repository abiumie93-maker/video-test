"""Gokoco Electric Toothbrush (dewasa, F519) - 3 videos, "affiliate fast-cut" + powerbank-reference graphics (tools/pbfx.py).
  python3 tools/gen.py 1  -> v1  UNBOXING (c220049 talking + b-roll)
  python3 tools/gen.py 2  -> v2  CARA GOSOK GIGI: whole brushing stretch of c220433 (21.2-147.4 s) played x8, NOT cut
  python3 tools/gen.py 3  -> v3  CIRI-CIRI (7 features)
Sound: voice + SFX only -> NOMUSIC=1 python3 tools/mix.py vN render.mp4 out.mp4"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(REPO, "pika", "tools"))
from common import Edit, write_project, ROOT, WORDS
from fastcut import FastCut
from pbfx import PB

V = int(sys.argv[1]) if len(sys.argv) > 1 else 1
E = Edit()
F = FastCut(E, WORDS)
P = PB(F)
w, end = F.w, F.end
U, T, FAST = "c220049", "c220433", "c433fast"        # unboxing talk, brushing talk, brushing x8 (made with ffmpeg setpts=PTS/8)
ROT, MODES, PORT, HEAD, DUO = "c220629", "c220652", "c220658", "c220712", "c220730"   # silent b-roll
FT = lambda c: f"assets/footage/{c}.mp4"
SPEED = 8
F.cap_fix.update({"Gokoco": "GOKOCO", "mode": "MOD", "mode,": "MOD", "pusing": ""})   # "pusing": whisper heard "bubuk", unsure -> no caption

# voice lines (source seconds, snapped to silences with tools/snap.py, checked by window transcription)
L = dict(
    intro=(U, 0.05, 5.94),       # (box toss) Ha, hari ni saya dapatkan Gokoco electric brush untuk dewasa pula.
    kids=(U, 5.94, 12.86),       # Hari tu kita dah unboxing yang untuk kanak-kanak warna pink untuk anak saya Sofia, memang sangat suka.
    design=(U, 33.08, 37.64),    # Korang tengok ni, bentuk ni memang sangat cantik, memang premium.
    mahal=(U, 37.64, 40.96),     # Memang nampak sangat mahal, tapi harganya sangat bajet.
    kepala=(U, 42.45, 49.82),    # Korang dapat 6 jenis kepala, korang boleh tukar-tukar, ada 6, dapat sekali dengan charging.
    mode=(U, 51.83, 56.54),      # Ada 5 mode: Clean, Soft, Whiten, Polishing dan Massage.
    batt=(U, 56.54, 61.28),      # Dan dia ada indicator battery, so bila korang tekan, dia terus hidup.
    garis=(U, 66.12, 70.73),     # So setiap garis tu, kalau korang tengok sini, dia ada warna. Clean.
    press=(U, 71.62, 81.58),     # Contoh macam ni korang tekan: Clean, Soft, Whiten, Polishing dan Massage.
    letsgo=(U, 81.58, 88.32),    # So kita nak try gosok gigi hari ni menggunakan Gokoco electric toothbrush dewasa ni. Let's go!
    timer=(T, 0.05, 7.28),       # So the best part pakai Gokoco ni, dia memang dah set timer 2 minit, set siap.
    stop=(T, 7.28, 10.56),       # So korang gosok dia pergi sampai dah ada stop sendiri.
    clean=(T, 10.56, 13.14),     # So saya akan pakai Clean dulu.
    gosok=(T, 13.14, 21.14),     # Gosok semua macam biasa, dia tak ada pusing sini, dia hanya bergegar, so korang still kena gosok lah.
    ipx7=(T, 165.76, 172.14),    # So yang ni juga guys, dia IPX7. So korang boleh basuh macam biasa, korang boleh basuh semua je.
    tukar=(T, 174.77, 184.57),   # Selepas sebulan atau dua bulan, korang boleh cabut dan tukar kepala brush yang dia bagi sekali. Ada enam kepala brush ...
    air=(T, 184.57, 188.82),     # So tengok, masih boleh hidup macam biasa walaupun kena air.
    cta=(T, 199.37, 204.93),     # So korang boleh dapatkan Gokoco Electric Toothbrush ni dekat beg kuning. Approved!
)


def say(name, key, sync=True):
    clip, a, b = L[key]
    s = E.say(name, a, b, clip=clip)
    if sync:
        E.synced(s)
    return s


def broll(seg, src, ms, a=None, b=None):
    a = seg["out"] if a is None else a
    b = end(seg) if b is None else b
    F.no_reframe.add(seg["name"])
    return E.shot(a, b - a, FT(src), ms)


def cta_block(j):
    F.pcard("assets/img/brush.jpg", "GOKOCO F519", "Electric Toothbrush &middot; Dewasa", "&#10003; 5 MOD &middot; 6 KEPALA &middot; IPX7",
            w(j, "dapatkan") - .05, w(j, "beg") - .1, top=1060)
    F.cta(w(j, "beg") - .1, TOTAL - .45)
    F.wbox("APPROVED &#128077;", w(j, "Approved") - .05, TOTAL - .45, top=200, size=64, cls="yel")
    F.fade_out(TOTAL)


if V == 1:
    # ------------------------------------------------------------ UNBOXING
    h = say("h", "intro")
    k = say("k", "kids")
    d = say("d", "design", sync=False)
    m = say("m", "mahal")
    kp = say("kp", "kepala")
    md = say("md", "mode", sync=False)
    bt = say("bt", "batt", sync=False)
    g = say("g", "garis")
    pr = say("pr", "press")
    lg = say("lg", "letsgo")
    j = say("j", "cta")
    E.hold(1.0)
    TOTAL = round(E.t, 3)
    E.shot(TOTAL - 1.0, 1.0, FT(T), 204.93)
    broll(d, U, 26.0, d["out"], d["out"] + 2.2)                 # unwrapping the tray
    E.synced(d, a=d["src_in"] + 2.2)
    broll(md, MODES, 0.3)
    broll(bt, MODES, 4.6)

    F.wbox("UNBOXING &#128230;", 0, end(h) - .05, top=150, size=70, sfx=None, instant=True)
    P.brackets(80, 440, 470, 660, "GOKOCO F519", .6, 2.3)
    F.chrome('GOKOCO<br><span style="font-size:.26em">ELECTRIC TOOTHBRUSH</span>', w(h, "Gokoco"), w(h, "dewasa") - .05, top=880, size=200)
    F.chrome("DEWASA", w(h, "dewasa"), end(h) - .05, top=1080, size=190, tone="green")
    F.ftag("&#128103;", "VERSI KIDS: PINK", w(k, "kanak-kanak"), w(k, "Sofia") - .05, 40, 1180)
    F.wbox("SOFIA SUKA &#128151;", w(k, "Sofia"), end(k) - .05, top=200, size=64)
    F.wbox("APA DALAM KOTAK? &#128064;", d["out"], d["out"] + 2.2, top=200, size=62, sfx="whoosh")
    F.chrome("CANTIK", w(d, "cantik"), w(d, "premium") - .05, top=1080, size=200)
    F.chrome("PREMIUM", w(d, "premium"), end(d) - .05, top=1080, size=190, tone="green")
    F.ftag("&#128176;", "NAMPAK MAHAL", w(m, "mahal"), w(m, "harganya") - .05, 40, 1180)
    P.flash(w(m, "harganya") - .05)
    F.chrome("HARGA BAJET", w(m, "harganya"), end(m) - .05, top=1080, size=150, tone="hot")
    P.bigc("6", "JENIS KEPALA", w(kp, "6"), w(kp, "tukar") - .05, top=260, size=300)
    F.checklist("DALAM KOTAK", [("Berus elektrik", w(kp, "6")), ("6 kepala berus", w(kp, "jenis")),
                                ("Charging", w(kp, "charging"))], w(kp, "tukar"), end(kp) - .05, top=330)
    P.bigc("5", "MOD", w(md, "5"), w(md, "Clean") - .05, top=260, size=300)
    for word, nxt in [("Clean", "Soft"), ("Soft", "Whiten"), ("Whiten", "Polishing"), ("Polishing", "Massage")]:
        P.brackets(450, 700 + ["Clean", "Soft", "Whiten", "Polishing"].index(word) * 108, 320, 130, None, w(md, word), w(md, nxt) - .03)
    P.brackets(450, 1135, 320, 130, None, w(md, "Massage"), end(md) - .05)
    F.wbox("CLEAN &middot; SOFT &middot; WHITEN &middot; POLISHING &middot; MASSAGE", w(md, "Clean"), end(md) - .05, top=200, size=34)
    P.brackets(500, 1290, 230, 160, None, w(bt, "indicator") - .1, end(bt) - .05)
    F.wbox("INDICATOR BATTERY &#128267;", w(bt, "indicator") - .1, end(bt) - .05, top=200, size=56)
    F.ftag("&#9889;", "TEKAN, TERUS HIDUP", w(bt, "tekan"), end(bt) - .05, 40, 1520)
    F.wbox("SETIAP MOD ADA LAMPU &#128161;", w(g, "garis"), end(g) - .05, top=200, size=58)
    P.dial(730, 900, 300, [(w(pr, "Clean", 73.7), "1"), (w(pr, "Soft", 74.7), "2"), (w(pr, "Whiten", 75.3), "3"),
                           (w(pr, "Polishing", 77.0), "4"), (w(pr, "Massage", 80.4), "5")], w(pr, "tekan") - .1, end(pr) - .05, unit="MOD", num_dx=-330, num_dy=-60)
    for word, near, nxt in [("Clean", 73.7, ("Soft", 74.7)), ("Soft", 74.7, ("Whiten", 75.3)), ("Whiten", 75.3, ("Polishing", 77.0)),
                            ("Polishing", 77.0, ("Massage", 80.4))]:
        F.wbox(word.upper(), w(pr, word, near), w(pr, *nxt) - .05, top=1560, size=60, sfx=None)
    F.wbox("MASSAGE", w(pr, "Massage", 80.4), end(pr) - .05, top=1560, size=60, sfx=None)
    F.no_reframe.add("pr")
    F.chrome("LET'S GO!", w(lg, "let's"), end(lg) - .05, top=1060, size=190, tone="green")
    F.wbox("NEXT: CARA GOSOK GIGI &#129701;", w(lg, "gosok"), w(lg, "let's") - .05, top=200, size=56)
    cta_block(j)
    for word in [(h, "Gokoco"), (d, "premium"), (m, "harganya"), (kp, "6"), (lg, "let's"), (j, "beg")]:
        F.punch(w(*word))

if V == 2:
    # ------------------------------------------------------------ CARA GOSOK GIGI (brushing x8, not cut)
    h = say("h", "timer", sync=False)
    s = say("s", "stop")
    c = say("c", "clean", sync=False)
    g = say("g", "gosok", sync=False)
    f = E.say("f", 0, 15.77, clip=FAST)
    f["gain"] = .55
    E.synced(f)
    F.no_caption.add("f"); F.no_reframe.add("f")
    i = say("i", "ipx7")
    t = say("t", "tukar")
    a = say("a", "air")
    j = say("j", "cta")
    E.hold(1.0)
    TOTAL = round(E.t, 3)
    E.shot(TOTAL - 1.0, 1.0, FT(T), 204.93)
    broll(c, MODES, 0.2)
    broll(g, HEAD, 0.5, g["out"], g["out"] + 3.3); E.synced(g, a=g["src_in"] + 3.3); F.no_reframe.discard("g")
    broll(h, ROT, 0.0, 0.0, 3.0); E.synced(h, a=h["src_in"] + 3.0); F.no_reframe.discard("h")

    F.wbox("CARA GOSOK GIGI &#129701;", 0, end(s) - .05, top=150, size=66, sfx=None, instant=True)
    F.wbox("guna electric toothbrush", 0, end(s) - .05, top=250, size=46, sfx=None, instant=True)
    F.chrome("TIMER 2 MINIT", w(h, "timer"), end(h) - .05, top=1100, size=118, tone="green")
    P.dial(830, 480, 165, [(w(h, "timer"), "0:30"), (w(h, "timer") + .45, "1:00"), (w(h, "timer") + .9, "1:30"), (w(h, "2") + .2, "2:00")],
           w(h, "timer") - .1, end(h) - .05, size=68, track=False)
    F.ftag("&#9209;", "STOP SENDIRI", w(s, "stop"), end(s) - .05, 40, 1180, cls="good")
    F.step("1", "PILIH MOD CLEAN", "LANGKAH", c["out"], end(c) - .05)
    P.brackets(470, 740, 290, 140, "Clean", c["out"] + .1, end(c) - .05)
    F.step("2", "GOSOK MACAM BIASA", "LANGKAH", g["out"], end(g) - .05)
    F.ftag("&#10007;", "TAK BERPUSING", w(g, "pusing"), w(g, "bergegar") - .05, 40, 1180, cls="bad")
    F.ftag("&#10003;", "BERGEGAR (SONIC)", w(g, "bergegar"), w(g, "still") - .05, 40, 1180, cls="good")
    F.wbox("TETAP KENA GOSOK &#128077;", w(g, "still"), end(g) - .05, top=330, size=60)
    # sped-up brushing: real clock 0:00 -> 2:06 while 126 s play in 15.8 s
    P.speed(f"x{SPEED} LAJU", f["out"], end(f) - .05, 147.4 - 21.2, SPEED)
    F.wbox("GOSOK SEMUA GIGI", f["out"] + .4, f["out"] + 5.0, top=1560, size=58)
    F.wbox("ATAS &middot; BAWAH &middot; DEPAN &middot; BELAKANG", f["out"] + 5.2, f["out"] + 10.5, top=1560, size=48)
    F.wbox("SAMPAI DIA STOP SENDIRI &#9209;", f["out"] + 10.7, end(f) - .05, top=1560, size=52, cls="yel")
    E.fx("impact-bass-1", end(f) - .3, .45)
    F.step("3", "BASUH", "LANGKAH", i["out"], end(i) - .05)
    F.chrome("IPX7", w(i, "IPX7"), w(i, "basuh") - .05, top=1060, size=230)
    F.ftag("&#128167;", "BOLEH BASUH", w(i, "basuh"), end(i) - .05, 40, 1180)
    F.step("4", "TUKAR KEPALA", "LANGKAH", t["out"], end(t) - .05)
    P.bigc("1-2", "BULAN SEKALI", w(t, "sebulan"), w(t, "cabut") - .05, top=330, size=230)
    F.ftag("&#128260;", "CABUT &amp; TUKAR", w(t, "cabut"), w(t, "enam") - .05, 40, 1180)
    F.icard("assets/img/head.jpg", w(t, "enam"), end(t) - .05, top=330, size=640)
    F.chrome("6 KEPALA", w(t, "enam"), end(t) - .05, top=1060, size=150)
    F.ftag("&#10003;", "MASIH HIDUP WALAUPUN BASAH", w(a, "hidup"), end(a) - .05, 30, 1180, cls="good")
    cta_block(j)
    for word in [(h, "timer"), (g, "bergegar"), (i, "IPX7"), (t, "enam"), (j, "beg")]:
        F.punch(w(*word))

if V == 3:
    # ------------------------------------------------------------ CIRI-CIRI (7 features)
    h = say("h", "mahal")
    a = say("a", "intro")
    f1 = say("f1", "design", sync=False)
    f2 = say("f2", "mode", sync=False)
    f3 = say("f3", "batt", sync=False)
    f4 = say("f4", "timer", sync=False); f4b = say("f4b", "stop")
    f5 = say("f5", "gosok", sync=False)
    f6 = say("f6", "kepala", sync=False)
    f7 = say("f7", "ipx7", sync=False); f7b = say("f7b", "air")
    j = say("j", "cta")
    E.hold(1.0)
    TOTAL = round(E.t, 3)
    E.shot(TOTAL - 1.0, 1.0, FT(T), 204.93)
    broll(f1, ROT, 0.0, f1["out"], f1["out"] + 3.1)
    E.synced(f1, a=f1["src_in"] + 3.1)
    broll(f2, MODES, 0.3)
    broll(f3, MODES, 4.6)
    broll(f6, HEAD, 0.5, f6["out"], f6["out"] + 4.0)
    E.synced(f6, a=f6["src_in"] + 4.0)
    broll(f4, DUO, 0.0, f4["out"], f4["out"] + 3.0); E.synced(f4, a=f4["src_in"] + 3.0)
    broll(f5, FAST, 0.6, f5["out"], f5["out"] + 3.3); E.synced(f5, a=f5["src_in"] + 3.3)
    F.no_reframe -= {"f4", "f5"}
    broll(f7, PORT, 0.0, f7["out"], f7["out"] + 2.6)
    E.synced(f7, a=f7["src_in"] + 2.6)

    F.wbox("CIRI-CIRI GOKOCO F519 &#128071;", 0, end(a) - .05, top=150, size=58, sfx=None, instant=True)
    F.chrome("NAMPAK MAHAL", .1, w(h, "harganya") - .05, top=1080, size=140)
    P.flash(w(h, "harganya") - .05)
    F.chrome("HARGA BAJET!", w(h, "harganya"), end(h) - .05, top=1080, size=150, tone="hot")
    F.chrome('GOKOCO<br><span style="font-size:.26em">ELECTRIC TOOTHBRUSH DEWASA</span>', w(a, "Gokoco"), end(a) - .05, top=880, size=200)
    P.brackets(80, 440, 470, 660, "F519", .6 + a["out"], min(2.3 + a["out"], end(a) - .05))
    F.step("1", "DESIGN PREMIUM", "CIRI", f1["out"], end(f1) - .05)
    P.brackets(330, 300, 500, 1560, "Cantik", f1["out"] + .1, f1["out"] + 3.0, lbl_y=.04)
    F.chrome("PREMIUM", w(f1, "premium"), end(f1) - .05, top=1080, size=190, tone="green")
    F.step("2", "5 MOD", "CIRI", f2["out"], end(f2) - .05)
    P.dial(615, 1020, 330, [(w(f2, "Clean"), "1"), (w(f2, "Soft"), "2"), (w(f2, "Whiten"), "3"), (w(f2, "Polishing"), "4"), (w(f2, "Massage"), "5")],
           w(f2, "5") - .05, end(f2) - .05, unit="MOD", num_dx=-330, num_dy=-120)
    F.wbox("CLEAN &middot; SOFT &middot; WHITEN &middot; POLISHING &middot; MASSAGE", w(f2, "Clean"), end(f2) - .05, top=1560, size=34)
    F.step("3", "INDICATOR BATTERY", "CIRI", f3["out"], end(f3) - .05)
    P.dotring(612, 1367, 120, "&#9889;", "Battery", w(f3, "indicator") - .1, end(f3) - .05, lbl_dy=-300)
    F.ftag("&#9889;", "TEKAN, TERUS HIDUP", w(f3, "tekan"), end(f3) - .05, 40, 1560)
    F.step("4", "TIMER 2 MINIT", "CIRI", f4["out"], end(f4b) - .05)
    P.dial(830, 480, 165, [(w(f4, "timer"), "0:30"), (w(f4, "timer") + .45, "1:00"), (w(f4, "timer") + .9, "1:30"), (w(f4, "2") + .2, "2:00")],
           w(f4, "timer") - .1, end(f4) - .05, size=68, track=False)
    F.ftag("&#9209;", "STOP SENDIRI", w(f4b, "stop"), end(f4b) - .05, 40, 1180, cls="good")
    F.step("5", "SONIC", "CIRI", f5["out"], end(f5) - .05)
    F.ftag("&#10007;", "TAK BERPUSING", w(f5, "pusing"), w(f5, "bergegar") - .05, 40, 1180, cls="bad")
    F.ftag("&#10003;", "BERGEGAR", w(f5, "bergegar"), w(f5, "still") - .05, 40, 1180, cls="good")
    F.wbox("TETAP KENA GOSOK &#128077;", w(f5, "still"), end(f5) - .05, top=330, size=60)
    F.step("6", "6 KEPALA BERUS", "CIRI", f6["out"], end(f6) - .05)
    P.dotring(625, 750, 230, "6", "Kepala berus", w(f6, "6") - .1, f6["out"] + 3.95, lbl_dy=330)
    F.ftag("&#128260;", "BOLEH TUKAR-TUKAR", w(f6, "tukar"), w(f6, "charging") - .05, 40, 1180)
    F.ftag("&#128268;", "+ CHARGING", w(f6, "charging"), end(f6) - .05, 40, 1180)
    F.step("7", "IPX7", "CIRI", f7["out"], end(f7b) - .05)
    P.dotring(557, 881, 190, "&#128167;", "IPX7", f7["out"] + .1, f7["out"] + 2.55, lbl_dy=-330)
    F.chrome("IPX7", w(f7, "IPX7"), w(f7, "basuh") - .05, top=1060, size=230)
    F.ftag("&#128167;", "BOLEH BASUH", w(f7, "basuh"), end(f7) - .05, 40, 1180)
    F.ftag("&#10003;", "HIDUP WALAUPUN BASAH", w(f7b, "hidup"), end(f7b) - .05, 40, 1180, cls="good")
    cta_block(j)
    for word in [(h, "harganya"), (a, "Gokoco"), (f1, "premium"), (f4, "timer"), (f5, "bergegar"), (f7, "IPX7"), (j, "beg")]:
        F.punch(w(*word))

F.captions()
F.camera()
F.finish(os.path.join(ROOT, f"v{V}"), TOTAL, write_project)
