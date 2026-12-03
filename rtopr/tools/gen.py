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

F.captions()
F.camera()
F.finish(os.path.join(ROOT, f"v{V}"), TOTAL, write_project)
