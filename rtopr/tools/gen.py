"""RtopR Mango Blackhead Mask - 2 videos in the "affiliate fast-cut" format (pika/tools/fastcut.py).
  python3 tools/gen.py 1   -> v1  TEST KALI KEDUA: cara pakai (c224226) + teaser hasil (c230015)
  python3 tools/gen.py 2   -> v2  HASIL: tarik kertas selepas 10 minit (c230015) + close-up kertas (c230046 / c230057)
Sound: voice + SFX only -> NOMUSIC=1 python3 tools/mix.py vN render.mp4 out.mp4"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(REPO, "pika", "tools"))
from common import Edit, write_project, ROOT, WORDS
from fastcut import FastCut, r3

V = int(sys.argv[1]) if len(sys.argv) > 1 else 1


def fix(clip, near, new, old=None):
    """Correct a transcript word (spelling / mis-heard) nearest to a source second."""
    c = [x for x in WORDS if x["file"] == clip and (old is None or x["text"].startswith(old))]
    x = min(c, key=lambda x: abs(x["start"] - near))
    x["text"] = new


fix("c230015", 52.81, "Korang", "Kau"); fix("c230015", 53.13, "tengok", "main")
fix("c230015", 36.63, "yang", "ya")

E = Edit()
F = FastCut(E, WORDS)
A, HTML, w, end = E.add, E.html, F.w, F.end
STRIP1, STRIP2 = "assets/footage/c230046.mp4", "assets/footage/c230057.mp4"
BEFORE = "assets/footage/c224226.mp4"


def broll(seg, src, ms, a=None, b=None):
    """Silent b-roll under a voice segment (whole segment or [a,b] output window)."""
    a = seg["out"] if a is None else a
    b = end(seg) if b is None else b
    return E.shot(a, b - a, src, ms)


if V == 2:
    # ------------------------------------------------------------ voice edit (source seconds of c230015)
    C = "c230015"
    h1 = E.say("h1", 81.88, 84.55, clip=C)     # Nah tu. Kiri kanan penuh.            (over strip close-up)
    h2 = E.say("h2", 57.95, 60.72, clip=C)     # Memang syok lah. Hidung rasa macam clean.
    s1 = E.say("s1", 0.75, 5.95, clip=C)       # Okay guys, sekarang dah lebih pada 10 minit. Saya gunakan RtopR Blackhead Remover ni.
    s2 = E.say("s2", 6.05, 9.35, clip=C)       # So apa lagi? Jom. Let's find out macam mana.
    s3 = E.say("s3", 10.05, 14.75, clip=C)     # Bismillahirrahmanirrahim. Tak sakit pun guys. Semua dia melekat-lekat je lah.
    s4 = E.say("s4", 26.0, 30.45, clip=C)      # (tarik kertas) Ooh... Wow.
    s5 = E.say("s5", 34.25, 42.95, clip=C)     # Best. Macam ni yang dia cabut. Memang syok lah. Dua kali pakai, memang puas hati. So ni, korang tengok sendiri.
    s6 = E.say("s6", 43.0, 51.15, clip=C)      # Korang mungkin tak nampak sangat. Nanti saya zoom. So korang, kalau korang tengok kat sini memang ada panjang eh.
    s7 = E.say("s7", 51.36, 55.02, clip=C)      # Dia dapat cabut. Korang tengok dari sini. Wah, tengok tu.
    s8 = E.say("s8", 63.35, 71.4, clip=C)      # Yang dekat tepi-tepi ni ada tapi tak banyak sangat lah. Ha ni yang bahagian tepi ... Dekat sini pun tak ada sangat.
    s9 = E.say("s9", 71.70, 75.85, clip=C)     # Tapi yang dekat tengah-tengah dekat bahagian hidung tu korang tengok.
    s10 = E.say("s10", 81.88, 87.15, clip=C)    # Nah tu. Kiri kanan penuh. So, ha. Barulah rasa macam lapang sikit.
    s11 = E.say("s11", 87.3, 94.95, clip=C)    # So, kalau korang nak dapatkan RtopR ni ... terus dekat beg kuning. Memang terbaik. Memang approve.
    s12 = E.say("s12", 95.8, 97.0, clip=C)     # Dapatkan sekarang.
    T_END = E.hold(1.4)
    TOTAL = round(E.t, 3)

    broll(h1, STRIP1, 0.3)
    for s in (h2, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12):
        E.synced(s)
    E.shot(T_END, TOTAL - T_END, f"assets/footage/{C}.mp4", 97.0)
    F.no_reframe |= {"h1"}

    # ---------------------------------------------------------------- HOOK
    F.vignette("255,40,30", 0, h1["out"] + h1["dur"])
    F.wbox("BLACKHEAD TERCABUT?!", 0, end(h2) - .05, top=150, size=64, sfx=None, instant=True)
    F.chrome('KIRI KANAN<br>PENUH!', w(h1, "Kiri"), end(h1) - .05, top=1050, size=170, tone="hot")
    E.fx("error", w(h1, "penuh") + .05, .45)
    F.ftag("&#10003;", "HIDUNG RASA CLEAN", w(h2, "Hidung"), end(h2) - .05, 70, 1160, cls="good")
    F.chrome("SYOK!", w(h2, "syok"), w(h2, "Hidung") - .05, top=1080, size=200)

    # ---------------------------------------------------------------- S1-S3: 10 minit, jom tarik
    F.wbox("&#9201; 10 MINIT KEMUDIAN&hellip;", s1["out"] + .05, w(s1, "Saya") - .05, top=170, size=60, sfx="whoosh")
    F.chrome('RTOPR<br><span style="font-size:.36em">BLACKHEAD REMOVER</span>', w(s1, "RtopR"), end(s1) - .05, top=1060, size=190)
    F.wbox("LET'S FIND OUT!", w(s2, "Let's"), end(s2) - .05, top=200, size=66, cls="yel")
    F.ftag("&#128524;", "TAK SAKIT PUN", w(s3, "Tak"), end(s3) - .05, 70, 1180, cls="good")
    F.ftag("&#129522;", "MELEKAT RATA", w(s3, "melekat"), end(s3) - .05, 330, 1320, from_x=90)

    # ---------------------------------------------------------------- S4: tarik kertas (meter climbs)
    F.meter("Blackhead keluar", '<span style="font-size:44px">&#129529;</span>', ["0%", "25%", "60%", "100%"],
            [s4["out"], s4["out"] + 1.0, s4["out"] + 2.2, w(s4, "Wow")],
            [(s4["out"] + .1, 30, "#FFB020"), (s4["out"] + 2.0, 62, "#FF8A20"), (w(s4, "Wow") - .2, 100, "#3DDC84")],
            s4["out"], end(s4) - .05, top=1020)
    F.chrome("WOW!", w(s4, "Wow"), end(s4) - .05, top=300, size=220)

    # ---------------------------------------------------------------- S5-S7: tengok kertas
    F.chrome("MEMANG SYOK!", w(s5, "syok"), w(s5, "Dua") - .05, top=1080, size=150)
    F.ftag("2x", "DUA KALI PAKAI", w(s5, "Dua"), w(s5, "tengok") - .1, 70, 1180)
    F.wbox("PUAS HATI &#10003;", w(s5, "puas"), end(s5) - .05, top=200, size=62)
    F.wbox("&#128269; ZOOM", w(s6, "zoom"), w(s6, "zoom") + 1.4, left=620, top=420, size=62)
    F.ftag("&#8597;", "PANJANG!", w(s6, "panjang"), end(s6) - .05, 70, 1180)
    F.icard("assets/img/strip2.jpg", w(s7, "Wah"), end(s7), top=330, size=760)
    F.wbox("DIA DAPAT CABUT!", w(s7, "Dia"), w(s7, "Wah") - .05, top=200, size=62, cls="red")

    # ---------------------------------------------------------------- S8-S10: tepi vs tengah
    F.chips([("SIKIT", "TEPI HIDUNG", "#F29A1F")], w(s8, "tepi-tepi"), end(s8) - .05, top=1200)
    F.wbox("TEPI: SIKIT JE", w(s8, "sikit"), end(s8) - .05, top=200, size=60)
    F.chips([("PENUH", "TENGAH HIDUNG", "#E5383B")], w(s9, "tengah-tengah"), end(s9) - .05, top=1200)
    E.fx("error", w(s9, "tengah-tengah") + .1, .4)
    F.chrome('KIRI KANAN<br>PENUH!', w(s10, "Kiri"), w(s10, "Barulah") - .05, top=1060, size=160, tone="hot")
    F.ftag("&#128067;", "LAPANG SIKIT", w(s10, "lapang"), end(s10) - .05, 70, 1180, cls="good")

    # ---------------------------------------------------------------- S11-S12: product card + beg kuning
    F.ring(640, 900, w(s11, "RtopR") - .1, w(s11, "beg") - .1)
    F.pcard("assets/img/bottle.jpg", "RTOPR", "Mango Blackhead Mask", "&#10003; SIAP KERTAS 100 KEPING", w(s11, "dapatkan") - .05, end(s11) - .05, top=1150)
    F.cta(w(s11, "beg") - .1, TOTAL - .45)
    F.wbox("MEMANG APPROVE &#128077;", w(s11, "approve") - .1, TOTAL - .45, top=200, size=62, cls="yel")
    F.wbox("DAPATKAN SEKARANG!", s12["out"], TOTAL - .45, top=320, size=60)
    F.fade_out(TOTAL)
    for word in [(h1, "penuh"), (s1, "RtopR"), (s3, "sakit"), (s4, "Wow"), (s5, "syok"), (s6, "panjang"), (s7, "Wah"),
                 (s9, "tengah-tengah"), (s10, "penuh"), (s11, "beg")]:
        F.punch(w(*word))
    F.no_caption |= set()

if V == 1:
    # ------------------------------------------------------------ voice edit (source seconds of c224226 unless noted)
    C, R = "c224226", "c230015"
    h = E.say("h", 38.85, 40.85, clip=R)       # Dua kali pakai, memang puas hati.                 (over strip close-up)
    a = E.say("a", 7.20, 19.58, clip=C)        # Guys, ini adalah second test saya menggunakan RtopR blackhead remover ni... puas hati lah dengan RtopR ni
    b = E.say("b", 26.0, 37.45, clip=C)        # so apa lagi kita cuba terus try, dan benda ni sangat simple, korang just buka, lepas tu sapu-sapu je ...
    c = E.say("c", 42.4, 52.85, clip=C)        # Kali pertama memang cabut memang banyak, so saya nak tengok kali kedua ... tepi sini memang banyak.
    e = E.say("e", 73.15, 77.58, clip=C)        # So kalau korang beli RtopR ni korang akan dapat sekali dengan dia punya kertas.
    f = E.say("f", 78.22, 83.2, clip=C)        # So senang kan? Kertas ni ada seratus selai, seratus keping. Simple je macam tu.
    g = E.say("g", 83.4, 86.0, clip=C)         # Korang letak kat tengah-tengah
    g2 = E.say("g2", 91.62, 92.9, clip=C)      # tekan sikit
    k = E.say("k", 105.5, 109.2, clip=C)       # Saya selalu akan pakai tiga keping lah. Sekali pakai.
    i = E.say("i", 115.2, 119.92, clip=C)      # Korang boleh tepek lagi sekali. Sebab dia tak berapa melekat kan?
    i2 = E.say("i2", 120.82, 123.3, clip=C)    # Kita nak bagi dia betul-betul melekat
    j = E.say("j", 125.92, 137.34, clip=C)     # So kita ambil balik RtopR ni, kita apply sekali lagi. Lepas tu kita tunggu sepuluh minit.
    t = E.say("t", 81.88, 84.55, clip=R)       # Nah tu. Kiri kanan penuh.                         (10 minit kemudian, strip close-up)
    l = E.say("l", 139.55, 151.65, clip=C)      # So kalau korang nak dapatkan ... beg kuning. Memang terbaik ... tunggu saja sepuluh minit. Lepas tu cabut and done. (you are good to go: dipotong)
    T_END = E.hold(1.2)
    TOTAL = round(E.t, 3)

    broll(h, STRIP2, 0.2)
    for s in (a, b, c, e, f, g, g2, k, i, i2, j, l):
        E.synced(s)
    broll(t, STRIP1, 0.5)
    E.shot(T_END, TOTAL - T_END, f"assets/footage/{C}.mp4", 151.65)
    F.no_reframe |= {"h", "t"}

    # ---------------------------------------------------------------- HOOK: strip full of blackheads
    F.vignette("255,40,30", 0, end(h))
    F.wbox("TEST KALI KE-2 &#128064;", 0, end(h) - .05, top=150, size=66, sfx=None, instant=True)
    F.chrome("PUAS HATI!", w(h, "puas"), end(h) - .05, top=1090, size=180, tone="hot")
    F.ftag("2x", "DUA KALI PAKAI", w(h, "Dua"), end(h) - .05, 70, 880)

    # ---------------------------------------------------------------- A: second test, RtopR
    E.fx("whoosh", a["out"], .45)
    F.wbox("SECOND TEST", w(a, "second"), w(a, "RtopR") - .05, top=200, size=64, cls="yel")
    F.ring(560, 1000, w(a, "RtopR") - .1, w(a, "suka"))
    F.chrome('RTOPR<br><span style="font-size:.36em">BLACKHEAD REMOVER</span>', w(a, "RtopR"), w(a, "suka") - .05, top=1080, size=190)
    F.ftag("1", "VIDEO PERTAMA: PUAS HATI", w(a, "pertama"), end(a) - .05, 60, 1180)

    # ---------------------------------------------------------------- B: cara pakai (steps)
    F.wbox("SANGAT SIMPLE!", w(b, "simple"), w(b, "buka") - .05, top=200, size=64)
    F.step("1", "BUKA", "CARA PAKAI", w(b, "buka"), w(b, "sapu-sapu") - .05)
    F.step("2", "SAPU KAT HIDUNG", "CARA PAKAI", w(b, "sapu-sapu"), end(b) - .05)
    F.ftag("&#10003;", "ATAU MANA-MANA TEMPAT", w(b, "mana-mana"), end(b) - .05, 50, 1180, cls="good")

    # ---------------------------------------------------------------- C: kali pertama vs kali kedua
    F.wbox("KALI PERTAMA: BANYAK!", w(c, "Kali"), w(c, "kedua") - .05, top=200, size=60, cls="red")
    F.wbox("KALI KEDUA&hellip; MASIH ADA?", w(c, "kedua"), w(c, "perasan") - .05, top=200, size=60)
    F.chips([("BLACK", "HEAD", "#2B2B2B"), ("WHITE", "HEAD", "#8E9AA6")], w(c, "blackhead"), w(c, "perasan") - .05, top=1180, gap=.45)
    F.ftag("&#128073;", "TEPI HIDUNG", w(c, "tepi"), end(c) - .05, 60, 1180)

    # ---------------------------------------------------------------- E/F/G: kertas 100 keping, letak, tekan
    F.ftag("&#128196;", "SIAP DENGAN KERTAS", w(e, "kertas"), end(e) - .05, 60, 1180, cls="good")
    F.chrome('100<br><span style="font-size:.4em">KEPING KERTAS</span>', w(f, "seratus"), end(f) - .05, top=1020, size=230)
    F.step("3", "LETAK KERTAS", "CARA PAKAI", g["out"] + .05, end(g) - .05)
    F.wbox("TEKAN SIKIT &#128070;", g2["out"], end(g2) - .02, top=420, size=64)
    F.chips([("3", "KEPING", "#1E9BFF"), ("1x", "PAKAI", "#22B565")], w(k, "tiga"), end(k) - .05, top=1180, gap=.5)

    # ---------------------------------------------------------------- I/J: tepek lagi, apply sekali lagi, tunggu 10 minit
    F.step("4", "TEPEK LAGI SEKALI", "CARA PAKAI", w(i, "tepek"), end(i) - .05)
    F.wbox("BIAR BETUL-BETUL MELEKAT", i2["out"] + .05, end(i2) - .05, top=200, size=58)
    F.step("5", "APPLY SEKALI LAGI", "CARA PAKAI", w(j, "apply"), w(j, "tunggu") - .05)
    tt = w(j, "tunggu")
    F.meter("Tunggu", '<span style="font-size:44px">&#9201;</span>', ["0:00", "3:00", "7:00", "10:00"],
            [tt, tt + .35, tt + .7, w(j, "minit")], [(tt + .05, 35, "#FFB020"), (tt + .6, 70, "#FF8A20"), (w(j, "minit") - .1, 100, "#3DDC84")],
            tt, end(j) + .2, top=1010)
    F.chrome("10 MINIT", w(j, "sepuluh"), end(j) - .05, top=330, size=170)

    # ---------------------------------------------------------------- T: 10 minit kemudian -> kiri kanan penuh
    F.wbox("&#9201; 10 MINIT KEMUDIAN&hellip;", t["out"], end(t) - .05, top=170, size=60, sfx="whoosh")
    F.chrome('KIRI KANAN<br>PENUH!', w(t, "Kiri"), end(t) - .05, top=1050, size=170, tone="hot")
    E.fx("impact-bass-1", t["out"] + .05, .5)

    # ---------------------------------------------------------------- L: beg kuning + 10 minit, cabut, done
    F.pcard("assets/img/bottle.jpg", "RTOPR", "Mango Blackhead Mask", "&#10003; SIAP KERTAS 100 KEPING", w(l, "dapatkan") - .05, w(l, "sepuluh") - .1, top=1150)
    F.cta(w(l, "beg") - .1, TOTAL - .45)
    F.wbox("MEMANG TERBAIK &#128077;", w(l, "terbaik") - .05, w(l, "sepuluh") - .1, top=200, size=62, cls="yel")
    tl_ = [(w(l, "sepuluh"), "10 MIN"), (w(l, "cabut"), "CABUT"), (w(l, "done"), "DONE &#10003;")]
    F.chips([("10", "MINIT", "#1E9BFF")], tl_[0][0], TOTAL - .45, top=1150)
    F.chips([("CABUT", "TARIK", "#F29A1F")], tl_[1][0], TOTAL - .45, top=980)
    F.chips([("DONE", "&#10003; SIAP", "#22B565")], tl_[2][0], TOTAL - .45, top=810)
    F.fade_out(TOTAL)
    for word in [(h, "puas"), (a, "RtopR"), (b, "simple"), (c, "banyak"), (f, "seratus"), (i, "tepek"), (j, "apply"),
                 (t, "penuh"), (l, "beg"), (l, "done")]:
        F.punch(w(*word))

F.captions()
F.camera()
F.finish(os.path.join(ROOT, f"v{V}"), TOTAL, write_project)
